// Voice Memo AI — local server.
// Serves the static front end and exposes POST /api/analyze, which sends a
// memo's transcript + audio metrics to Claude and returns structured JSON.
// The API key stays on this server; the browser never sees it.

import http from "node:http";
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import Anthropic from "@anthropic-ai/sdk";

const here = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC_DIR = path.join(here, "public");
const PORT = Number(process.env.PORT || 5173);
const MODEL = process.env.CLAUDE_MODEL || "claude-opus-5-5";
const MAX_TRANSCRIPT_CHARS = 400_000; // ~100K tokens; reject rather than silently truncate

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".svg": "image/svg+xml",
  ".json": "application/json",
};

// Credentials resolve from ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN or an `ant auth login` profile.
const client = new Anthropic();
// "checking" until a cheap startup probe confirms the credentials work.
let aiState = { ready: false, reason: "checking" };
const NO_CREDS = "No working Claude credentials on the server. Set ANTHROPIC_API_KEY (or run `ant auth login`) and restart.";
client.models
  .retrieve(MODEL)
  .then(() => (aiState = { ready: true, reason: "ok" }))
  .catch((err) => {
    aiState = { ready: false, reason: err instanceof Anthropic.APIError ? `API error ${err.status ?? ""}`.trim() : "no-credentials" };
    console.warn(`Claude analysis disabled: ${err.message}`);
  });

// The shape Claude must return. Structured outputs guarantee it parses.
const ANALYSIS_SCHEMA = {
  type: "object",
  additionalProperties: false,
  required: ["title", "summary", "key_points", "action_items", "topics", "sentiment", "questions_raised"],
  properties: {
    title: { type: "string", description: "Short descriptive title, max 8 words" },
    summary: { type: "string", description: "2-4 sentence summary" },
    key_points: { type: "array", items: { type: "string" } },
    action_items: {
      type: "array",
      items: {
        type: "object",
        additionalProperties: false,
        required: ["task", "owner", "due"],
        properties: {
          task: { type: "string" },
          owner: { type: "string", description: "Person named, or 'unassigned'" },
          due: { type: "string", description: "Due date/time if stated, else 'none'" },
        },
      },
    },
    topics: { type: "array", items: { type: "string" } },
    sentiment: { type: "string", enum: ["positive", "neutral", "negative", "mixed"] },
    questions_raised: { type: "array", items: { type: "string" } },
  },
};

const SYSTEM_PROMPT = `You analyze voice memos. You receive a speech-to-text transcript (which may contain recognition errors) plus audio metrics.
Return only what the transcript supports: do not invent owners, dates or facts. If the transcript is too short to support a field, return an empty list or a brief note.
Keep the summary plain and concrete.`;

async function analyze({ transcript, title, metrics }) {
  const userContent = [
    `Memo title: ${title || "(untitled)"}`,
    `Audio metrics (computed locally): ${JSON.stringify(metrics || {})}`,
    "",
    "<transcript>",
    transcript,
    "</transcript>",
  ].join("\n");

  const response = await client.beta.messages.create({
    model: MODEL,
    max_tokens: 16000,
    output_config: {
      effort: "medium",
      format: { type: "json_schema", schema: ANALYSIS_SCHEMA },
    },
    // Server-side refusal fallback: if a safety classifier declines, the API retries on a default fallback model.
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    system: SYSTEM_PROMPT,
    messages: [{ role: "user", content: userContent }],
  });

  if (response.stop_reason === "refusal") {
    const err = new Error("Claude declined to analyze this memo.");
    err.status = 422;
    throw err;
  }
  if (response.stop_reason === "max_tokens") {
    const err = new Error("Analysis was cut off (max_tokens). Try a shorter memo.");
    err.status = 502;
    throw err;
  }
  const text = response.content
    .filter((b) => b.type === "text")
    .map((b) => b.text)
    .join("");
  return {
    analysis: JSON.parse(text),
    model: response.model,
    usage: { input_tokens: response.usage.input_tokens, output_tokens: response.usage.output_tokens },
  };
}

function sendJson(res, status, body) {
  res.writeHead(status, { "content-type": "application/json" });
  res.end(JSON.stringify(body));
}

async function readJson(req, limitBytes = 2_000_000) {
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > limitBytes) throw Object.assign(new Error("Request too large"), { status: 413 });
    chunks.push(chunk);
  }
  return JSON.parse(Buffer.concat(chunks).toString("utf8") || "{}");
}

async function serveStatic(req, res) {
  const urlPath = decodeURIComponent(new URL(req.url, "http://x").pathname);
  const rel = urlPath === "/" ? "index.html" : urlPath.replace(/^\/+/, "");
  const filePath = path.normalize(path.join(PUBLIC_DIR, rel));
  if (!filePath.startsWith(PUBLIC_DIR + path.sep)) return sendJson(res, 403, { error: "Forbidden" });
  try {
    const data = await fs.readFile(filePath);
    res.writeHead(200, { "content-type": MIME[path.extname(filePath)] || "application/octet-stream" });
    res.end(data);
  } catch {
    sendJson(res, 404, { error: "Not found" });
  }
}

const server = http.createServer(async (req, res) => {
  try {
    if (req.method === "GET" && req.url === "/api/health") {
      return sendJson(res, 200, { ai: aiState.ready, status: aiState.reason, model: MODEL });
    }
    if (req.method === "POST" && req.url === "/api/analyze") {
      if (!aiState.ready && aiState.reason !== "checking") return sendJson(res, 503, { error: NO_CREDS });
      const body = await readJson(req);
      const transcript = String(body.transcript || "").trim();
      if (!transcript) return sendJson(res, 400, { error: "Transcript is empty — nothing to analyze." });
      if (transcript.length > MAX_TRANSCRIPT_CHARS) return sendJson(res, 413, { error: "Transcript too long for one analysis." });
      return sendJson(res, 200, await analyze({ transcript, title: body.title, metrics: body.metrics }));
    }
    if (req.method === "GET") return serveStatic(req, res);
    sendJson(res, 405, { error: "Method not allowed" });
  } catch (err) {
    if (err instanceof Anthropic.AuthenticationError || /authentication method/i.test(err.message)) err = Object.assign(new Error(NO_CREDS), { status: 503 });
    else if (err instanceof Anthropic.RateLimitError) err = Object.assign(new Error("Claude rate limit hit — wait a moment and retry."), { status: 429 });
    else if (err instanceof Anthropic.APIConnectionError) err = Object.assign(new Error("Couldn't reach the Claude API from the server."), { status: 502 });
    const status = err.status && err.status >= 400 && err.status < 600 ? err.status : 500;
    console.error("[voice-memo]", err.message);
    sendJson(res, status, { error: err.message || "Server error" });
  }
});

server.listen(PORT, () => {
  console.log(`Voice Memo AI running at http://localhost:${PORT}`);
  console.log(`Model for analysis: ${MODEL}`);
});
