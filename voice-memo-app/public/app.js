// Voice Memo AI — front end.
// Modules (top to bottom): storage, audio processing, export formats, recorder,
// live transcription, AI client, UI rendering.

// ───────────────────────── Storage (IndexedDB) ─────────────────────────
const DB_NAME = "voice-memo-ai";
const STORE = "memos";

function openDb() {
  return new Promise((resolve, reject) => {
    const req = indexedDB.open(DB_NAME, 1);
    req.onupgradeneeded = () => req.result.createObjectStore(STORE, { keyPath: "id" });
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
}
const dbPromise = openDb();

async function tx(mode, fn) {
  const db = await dbPromise;
  return new Promise((resolve, reject) => {
    const t = db.transaction(STORE, mode);
    const result = fn(t.objectStore(STORE));
    t.oncomplete = () => resolve(result?.result ?? result);
    t.onerror = () => reject(t.error);
  });
}
const saveMemo = (memo) => tx("readwrite", (s) => s.put(memo));
const deleteMemo = (id) => tx("readwrite", (s) => s.delete(id));
const getAllMemos = async () => {
  const all = await tx("readonly", (s) => s.getAll());
  return all.sort((a, b) => b.createdAt - a.createdAt);
};

// ───────────────────────── Audio processing ─────────────────────────
const AI_SAMPLE_RATE = 16000; // what Whisper-class speech models expect

async function decodeBlob(blob) {
  const ctx = new AudioContext();
  try {
    return await ctx.decodeAudioData(await blob.arrayBuffer());
  } finally {
    ctx.close();
  }
}

// Downmix to mono and resample to 16 kHz with an OfflineAudioContext.
async function toMono16k(buffer) {
  const length = Math.max(1, Math.ceil(buffer.duration * AI_SAMPLE_RATE));
  const off = new OfflineAudioContext(1, length, AI_SAMPLE_RATE);
  const src = off.createBufferSource();
  src.buffer = buffer;
  src.connect(off.destination);
  src.start();
  const rendered = await off.startRendering();
  return rendered.getChannelData(0);
}

function encodeWav(samples, sampleRate) {
  const bytes = new ArrayBuffer(44 + samples.length * 2);
  const v = new DataView(bytes);
  const str = (o, s) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
  str(0, "RIFF"); v.setUint32(4, 36 + samples.length * 2, true); str(8, "WAVE");
  str(12, "fmt "); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
  v.setUint32(24, sampleRate, true); v.setUint32(28, sampleRate * 2, true);
  v.setUint16(32, 2, true); v.setUint16(34, 16, true);
  str(36, "data"); v.setUint32(40, samples.length * 2, true);
  for (let i = 0; i < samples.length; i++) {
    const s = Math.max(-1, Math.min(1, samples[i]));
    v.setInt16(44 + i * 2, s < 0 ? s * 0x8000 : s * 0x7fff, true);
  }
  return new Blob([bytes], { type: "audio/wav" });
}

const toDb = (x) => (x > 0 ? 20 * Math.log10(x) : -Infinity);
const round = (x, d = 1) => (Number.isFinite(x) ? Math.round(x * 10 ** d) / 10 ** d : null);

// Signal-level metrics from 50 ms frames: loudness, silence ratio, speech segments, pauses.
function audioMetrics(mono, sampleRate) {
  const frame = Math.round(sampleRate * 0.05);
  const frames = [];
  let peak = 0, sumSq = 0;
  for (let i = 0; i < mono.length; i += frame) {
    let fs = 0;
    const end = Math.min(i + frame, mono.length);
    for (let j = i; j < end; j++) {
      const a = Math.abs(mono[j]);
      if (a > peak) peak = a;
      fs += mono[j] * mono[j];
    }
    sumSq += fs;
    frames.push(Math.sqrt(fs / Math.max(1, end - i)));
  }
  const rmsDb = toDb(Math.sqrt(sumSq / Math.max(1, mono.length)));
  // Adaptive silence threshold: 30 dB below the loud end of the frame distribution, floored at -55 dBFS.
  const sorted = frames.map(toDb).filter(Number.isFinite).sort((a, b) => a - b);
  const p90 = sorted.length ? sorted[Math.floor(sorted.length * 0.9)] : -60;
  const threshold = Math.max(-55, p90 - 30);
  const voiced = frames.map((r) => toDb(r) > threshold);

  // Group voiced frames into segments, bridging gaps under 300 ms.
  const segs = [];
  let start = -1, gap = 0;
  voiced.forEach((on, i) => {
    if (on) { if (start < 0) start = i; gap = 0; }
    else if (start >= 0 && ++gap > 6) { segs.push([start, i - gap]); start = -1; gap = 0; }
  });
  if (start >= 0) segs.push([start, voiced.length - 1 - gap]);
  const speech = segs.filter(([a, b]) => (b - a + 1) * 0.05 >= 0.3);
  const pauses = speech.slice(1).map(([a], i) => (a - speech[i][1]) * 0.05);

  return {
    durationSec: round(mono.length / sampleRate, 2),
    peakDbfs: round(toDb(peak)),
    rmsDbfs: round(rmsDb),
    clipping: peak >= 0.999,
    silencePct: round((100 * voiced.filter((x) => !x).length) / Math.max(1, voiced.length)),
    speechSegments: speech.length,
    longestPauseSec: round(pauses.length ? Math.max(...pauses) : 0, 2),
  };
}

const STOPWORDS = new Set(("a an and are as at be but by for from has have i if in is it its of on or so that the this to was we were will with you your " +
  "my me our they them he she his her um uh like just yeah okay ok really very about what which who do did not no can").split(" "));

function textMetrics(text, durationSec) {
  const words = (text.toLowerCase().match(/[a-z0-9']+/g) || []);
  const freq = {};
  for (const w of words) if (w.length > 2 && !STOPWORDS.has(w)) freq[w] = (freq[w] || 0) + 1;
  const fillers = words.filter((w) => ["um", "uh", "like", "basically", "actually"].includes(w)).length;
  return {
    words: words.length,
    wordsPerMinute: durationSec > 0 ? Math.round(words.length / (durationSec / 60)) : 0,
    fillerWords: fillers,
    topKeywords: Object.entries(freq).sort((a, b) => b[1] - a[1]).slice(0, 8).map(([w]) => w),
  };
}

async function analyzeLocally(memo) {
  const buffer = await decodeBlob(memo.blob);
  const mono = await toMono16k(buffer);
  const metrics = {
    ...audioMetrics(mono, AI_SAMPLE_RATE),
    sourceSampleRate: buffer.sampleRate,
    channels: buffer.numberOfChannels,
    ...textMetrics(memo.transcript.text, buffer.duration),
  };
  return { metrics, mono };
}

// ───────────────────────── Export formats ─────────────────────────
const fmtTime = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
const slug = (s) => (s || "memo").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 50) || "memo";
const extFor = (mime) => (mime.includes("mp4") ? "m4a" : mime.includes("ogg") ? "ogg" : mime.includes("wav") ? "wav" : mime.includes("mpeg") ? "mp3" : "webm");
const baseName = (m) => `${new Date(m.createdAt).toISOString().slice(0, 10)}_${slug(m.title)}`;

function transcriptTxt(memo) {
  const { segments, text } = memo.transcript;
  const body = segments.length ? segments.map((s) => `[${fmtTime(s.start)}] ${s.text}`).join("\n") : text;
  return `${memo.title}\nRecorded: ${new Date(memo.createdAt).toISOString()}\n\n${body || "(no transcript)"}\n`;
}

// One self-describing record per memo: easy to feed to an LLM, a RAG index, or a pipeline.
function aiBundle(memo) {
  return {
    schema: "voice-memo/v1",
    id: memo.id,
    title: memo.title,
    createdAt: new Date(memo.createdAt).toISOString(),
    audio: {
      originalFile: `${baseName(memo)}.${extFor(memo.mimeType)}`,
      aiReadyFile: `${baseName(memo)}.16k.wav`,
      mimeType: memo.mimeType,
      sizeBytes: memo.blob.size,
      durationSec: memo.metrics?.durationSec ?? memo.durationSec,
    },
    transcript: { source: memo.transcript.source, text: memo.transcript.text, segments: memo.transcript.segments },
    metrics: memo.metrics || null,
    analysis: memo.analysis || null,
  };
}

function download(blob, filename) {
  const url = URL.createObjectURL(blob);
  const a = Object.assign(document.createElement("a"), { href: url, download: filename });
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}

// Minimal store-only ZIP writer (no compression — audio is already compressed).
const CRC_TABLE = Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});
function crc32(bytes) {
  let c = 0xffffffff;
  for (let i = 0; i < bytes.length; i++) c = CRC_TABLE[(c ^ bytes[i]) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}
async function makeZip(files) {
  const enc = new TextEncoder();
  const parts = [], central = [];
  let offset = 0;
  for (const f of files) {
    const data = f.data instanceof Blob ? new Uint8Array(await f.data.arrayBuffer()) : enc.encode(f.data);
    const name = enc.encode(f.name);
    const crc = crc32(data);
    const local = new DataView(new ArrayBuffer(30));
    local.setUint32(0, 0x04034b50, true); local.setUint16(4, 20, true); local.setUint16(6, 0x0800, true);
    local.setUint32(14, crc, true); local.setUint32(18, data.length, true); local.setUint32(22, data.length, true);
    local.setUint16(26, name.length, true);
    parts.push(local, name, data);
    const cen = new DataView(new ArrayBuffer(46));
    cen.setUint32(0, 0x02014b50, true); cen.setUint16(4, 20, true); cen.setUint16(6, 20, true); cen.setUint16(8, 0x0800, true);
    cen.setUint32(16, crc, true); cen.setUint32(20, data.length, true); cen.setUint32(24, data.length, true);
    cen.setUint16(28, name.length, true); cen.setUint32(42, offset, true);
    central.push(cen, name);
    offset += 30 + name.length + data.length;
  }
  const cenSize = central.reduce((n, p) => n + p.byteLength, 0);
  const end = new DataView(new ArrayBuffer(22));
  end.setUint32(0, 0x06054b50, true); end.setUint16(8, files.length, true); end.setUint16(10, files.length, true);
  end.setUint32(12, cenSize, true); end.setUint32(16, offset, true);
  return new Blob([...parts, ...central, end], { type: "application/zip" });
}

// ───────────────────────── Recorder ─────────────────────────
const $ = (id) => document.getElementById(id);
const recBtn = $("recBtn"), pauseBtn = $("pauseBtn"), stopBtn = $("stopBtn");
const canvas = $("wave"), cctx = canvas.getContext("2d");

const rec = { stream: null, recorder: null, chunks: [], audioCtx: null, analyser: null, raf: 0,
  startedAt: 0, pausedTotal: 0, pausedAt: 0, timerId: 0 };

function pickMime() {
  const options = ["audio/webm;codecs=opus", "audio/mp4", "audio/ogg;codecs=opus", "audio/webm"];
  return options.find((t) => window.MediaRecorder?.isTypeSupported?.(t)) || "";
}
const elapsed = () => ((rec.pausedAt || performance.now()) - rec.startedAt - rec.pausedTotal) / 1000;

function drawWave() {
  const { width, height } = canvas;
  const style = getComputedStyle(document.documentElement);
  cctx.clearRect(0, 0, width, height);
  if (rec.analyser) {
    const data = new Uint8Array(rec.analyser.fftSize);
    rec.analyser.getByteTimeDomainData(data);
    cctx.strokeStyle = style.getPropertyValue("--accent");
    cctx.lineWidth = 2;
    cctx.beginPath();
    data.forEach((v, i) => {
      const x = (i / (data.length - 1)) * width, y = (v / 255) * height;
      i ? cctx.lineTo(x, y) : cctx.moveTo(x, y);
    });
    cctx.stroke();
    rec.raf = requestAnimationFrame(drawWave);
  }
}

async function startRecording() {
  $("recError").textContent = "";
  if (!navigator.mediaDevices?.getUserMedia || !window.MediaRecorder) {
    $("recError").textContent = "This browser can't record audio. Try a current Chrome, Edge, Firefox or Safari.";
    return;
  }
  try {
    rec.stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } });
  } catch (e) {
    $("recError").textContent = e.name === "NotAllowedError"
      ? "Microphone access was blocked. Allow it in the browser's site settings, then try again."
      : `Couldn't open the microphone: ${e.message}`;
    return;
  }
  const mimeType = pickMime();
  rec.recorder = new MediaRecorder(rec.stream, mimeType ? { mimeType } : undefined);
  rec.chunks = [];
  rec.recorder.ondataavailable = (e) => e.data.size && rec.chunks.push(e.data);
  rec.recorder.onstop = finishRecording;
  rec.recorder.start(1000); // 1 s chunks so a crash loses at most a second

  rec.audioCtx = new AudioContext();
  rec.analyser = rec.audioCtx.createAnalyser();
  rec.analyser.fftSize = 2048;
  rec.audioCtx.createMediaStreamSource(rec.stream).connect(rec.analyser);
  drawWave();

  rec.startedAt = performance.now(); rec.pausedTotal = 0; rec.pausedAt = 0;
  rec.timerId = setInterval(() => ($("timer").textContent = fmtTime(elapsed())), 250);
  recBtn.disabled = true; recBtn.classList.add("recording"); recBtn.textContent = "● Recording";
  pauseBtn.disabled = false; stopBtn.disabled = false;
  speech.start();
}

function togglePause() {
  if (rec.recorder.state === "recording") {
    rec.recorder.pause(); rec.pausedAt = performance.now(); pauseBtn.textContent = "Resume"; speech.stop();
  } else {
    rec.recorder.resume(); rec.pausedTotal += performance.now() - rec.pausedAt; rec.pausedAt = 0;
    pauseBtn.textContent = "Pause"; speech.start();
  }
}

function stopRecording() {
  if (rec.pausedAt) { rec.pausedTotal += performance.now() - rec.pausedAt; rec.pausedAt = 0; }
  rec.durationSec = elapsed();
  speech.stop();
  rec.recorder.stop();
}

async function finishRecording() {
  clearInterval(rec.timerId);
  cancelAnimationFrame(rec.raf);
  rec.stream.getTracks().forEach((t) => t.stop());
  rec.audioCtx.close(); rec.analyser = null;
  drawWave();
  recBtn.disabled = false; recBtn.classList.remove("recording"); recBtn.textContent = "● Record";
  pauseBtn.disabled = true; pauseBtn.textContent = "Pause"; stopBtn.disabled = true;
  $("timer").textContent = "00:00";
  $("liveText").textContent = "";

  const mimeType = rec.recorder.mimeType || rec.chunks[0]?.type || "audio/webm";
  const blob = new Blob(rec.chunks, { type: mimeType });
  const now = new Date();
  const memo = {
    id: crypto.randomUUID(),
    title: `Memo ${now.toLocaleDateString()} ${now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}`,
    createdAt: now.getTime(),
    mimeType,
    durationSec: rec.durationSec,
    blob,
    transcript: speech.collect(),
    metrics: null,
    analysis: null,
  };
  await saveMemo(memo);
  await render();
  runLocalAnalysis(memo.id); // compute metrics in the background
}

recBtn.addEventListener("click", startRecording);
pauseBtn.addEventListener("click", togglePause);
stopBtn.addEventListener("click", stopRecording);

// ───────────────────────── Live transcription (Web Speech API) ─────────────────────────
const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
$("txSupport").textContent = SpeechRec ? "" : "— not supported in this browser; you can paste a transcript later.";
if (!SpeechRec) { $("liveTx").checked = false; $("liveTx").disabled = true; }

const speech = {
  engine: null, active: false, segments: [], segStart: 0,
  start() {
    if (!SpeechRec || !$("liveTx").checked) return;
    this.active = true;
    const engine = new SpeechRec();
    engine.continuous = true;
    engine.interimResults = true;
    engine.lang = navigator.language || "en-US";
    engine.onresult = (e) => {
      let interim = "";
      for (let i = e.resultIndex; i < e.results.length; i++) {
        const r = e.results[i];
        if (r.isFinal) {
          const t = elapsed();
          this.segments.push({ start: round(this.segStart, 2), end: round(t, 2), text: r[0].transcript.trim() });
          this.segStart = t;
        } else interim += r[0].transcript;
      }
      $("liveText").textContent = interim || this.segments.at(-1)?.text || "";
    };
    // Engines stop on silence; restart while we're still recording.
    engine.onend = () => { if (this.active && rec.recorder?.state === "recording") try { engine.start(); } catch {} };
    engine.onerror = (e) => { if (e.error === "not-allowed") $("txSupport").textContent = "— speech recognition blocked."; };
    this.segStart = elapsed();
    try { engine.start(); this.engine = engine; } catch {}
  },
  stop() { this.active = false; this.engine?.stop(); this.engine = null; },
  collect() {
    const segments = this.segments.filter((s) => s.text);
    this.segments = [];
    return { source: segments.length ? "browser-speech-recognition" : "none", text: segments.map((s) => s.text).join(" "), segments };
  },
};

// ───────────────────────── AI client ─────────────────────────
let aiEnabled = false;
fetch("/api/health").then((r) => r.json()).then((h) => {
  aiEnabled = h.ai;
  $("aiStatus").textContent = h.ai ? `Claude: ${h.model}` : "Claude: not configured";
  $("aiStatus").classList.toggle("on", h.ai);
}).catch(() => ($("aiStatus").textContent = "Claude: server offline"));

async function analyzeWithClaude(memo) {
  const res = await fetch("/api/analyze", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ title: memo.title, transcript: memo.transcript.text, metrics: memo.metrics }),
  });
  const body = await res.json();
  if (!res.ok) throw new Error(body.error || `HTTP ${res.status}`);
  return { ...body.analysis, _model: body.model, _usage: body.usage, _at: new Date().toISOString() };
}

// ───────────────────────── UI ─────────────────────────
const list = $("memoList"), tpl = $("memoTpl");
const memoCache = new Map();

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

function metricsHtml(m) {
  if (!m) return "";
  const cells = [
    ["Duration", fmtTime(m.durationSec)], ["Words", m.words], ["Words/min", m.wordsPerMinute],
    ["Loudness", `${m.rmsDbfs} dBFS`], ["Peak", `${m.peakDbfs} dBFS${m.clipping ? " ⚠ clipping" : ""}`],
    ["Silence", `${m.silencePct}%`], ["Speech segments", m.speechSegments], ["Longest pause", `${m.longestPauseSec}s`],
    ["Filler words", m.fillerWords], ["Keywords", m.topKeywords.join(", ") || "—"],
  ];
  return cells.map(([k, v]) => `<div class="metric"><b>${esc(v)}</b><span>${k}</span></div>`).join("");
}

function analysisHtml(a) {
  if (!a) return "";
  const ul = (items) => (items.length ? `<ul>${items.map((i) => `<li>${esc(i)}</li>`).join("")}</ul>` : `<p class="muted">None</p>`);
  return `<h4>Summary</h4><p>${esc(a.summary)}</p>
    <h4>Key points</h4>${ul(a.key_points)}
    <h4>Action items</h4>${ul(a.action_items.map((x) => `${x.task} — ${x.owner}${x.due !== "none" ? `, due ${x.due}` : ""}`))}
    <h4>Topics · Sentiment</h4><p>${esc(a.topics.join(", ") || "—")} · ${esc(a.sentiment)}</p>
    ${a.questions_raised.length ? `<h4>Open questions</h4>${ul(a.questions_raised)}` : ""}
    <p class="muted" style="margin-top:8px;font-size:.75rem">${esc(a._model || "")} · ${a._usage ? `${a._usage.input_tokens}+${a._usage.output_tokens} tokens` : ""}</p>`;
}

async function runLocalAnalysis(id, button) {
  const memo = memoCache.get(id);
  if (!memo) return;
  if (button) { button.disabled = true; button.textContent = "Analyzing…"; }
  try {
    const { metrics } = await analyzeLocally(memo);
    memo.metrics = metrics;
    await saveMemo(memo);
    await render();
  } catch (e) {
    console.error(e);
    if (button) { button.textContent = "Couldn't decode audio"; }
  }
}

async function wavFor(memo) {
  const mono = await toMono16k(await decodeBlob(memo.blob));
  return encodeWav(mono, AI_SAMPLE_RATE);
}

function bindMemo(li, memo) {
  const q = (sel) => li.querySelector(sel);
  const title = q(".memo-title");
  title.value = memo.title;
  title.addEventListener("change", async () => { memo.title = title.value.trim() || memo.title; await saveMemo(memo); });

  const audio = q("audio");
  audio.src = URL.createObjectURL(memo.blob);
  const dur = memo.metrics?.durationSec ?? memo.durationSec;
  q(".memo-meta").textContent = `${new Date(memo.createdAt).toLocaleString()} · ${fmtTime(dur || 0)} · ${(memo.blob.size / 1024).toFixed(0)} KB`;

  const txt = q(".tx-edit");
  txt.value = memo.transcript.text;
  if (memo.transcript.text) q(".tx").open = false;
  txt.addEventListener("change", async () => {
    memo.transcript = { source: "manual", text: txt.value.trim(), segments: [] };
    if (memo.metrics) Object.assign(memo.metrics, textMetrics(memo.transcript.text, memo.metrics.durationSec));
    await saveMemo(memo);
    render();
  });

  q(".dl-orig").onclick = () => download(memo.blob, `${baseName(memo)}.${extFor(memo.mimeType)}`);
  q(".dl-wav").onclick = async (e) => {
    e.target.disabled = true;
    try { download(await wavFor(memo), `${baseName(memo)}.16k.wav`); } finally { e.target.disabled = false; }
  };
  q(".dl-txt").onclick = () => download(new Blob([transcriptTxt(memo)], { type: "text/plain" }), `${baseName(memo)}.txt`);
  q(".dl-json").onclick = () => download(new Blob([JSON.stringify(aiBundle(memo), null, 2)], { type: "application/json" }), `${baseName(memo)}.json`);
  q(".analyze").onclick = (e) => runLocalAnalysis(memo.id, e.target);

  const aiBtn = q(".ai"), out = q(".ai-out");
  if (!aiEnabled) aiBtn.title = "Start the server with ANTHROPIC_API_KEY set to enable";
  aiBtn.onclick = async () => {
    if (!memo.transcript.text) { out.innerHTML = `<p class="error">Add a transcript first (open “Transcript” and type or paste it).</p>`; return; }
    aiBtn.disabled = true; aiBtn.textContent = "Asking Claude…";
    try {
      memo.analysis = await analyzeWithClaude(memo);
      if (memo.title.startsWith("Memo ") && memo.analysis.title) memo.title = memo.analysis.title;
      await saveMemo(memo);
      await render();
    } catch (e) {
      out.innerHTML = `<p class="error">${esc(e.message)}</p>`;
      aiBtn.disabled = false; aiBtn.textContent = "Analyze with Claude";
    }
  };

  q(".del").onclick = async () => {
    if (!confirm(`Delete “${memo.title}”? This can't be undone.`)) return;
    await deleteMemo(memo.id);
    render();
  };

  q(".metrics").innerHTML = metricsHtml(memo.metrics);
  out.innerHTML = analysisHtml(memo.analysis);
}

async function render() {
  const memos = await getAllMemos();
  list.querySelectorAll("audio").forEach((a) => URL.revokeObjectURL(a.src));
  list.replaceChildren();
  memoCache.clear();
  $("emptyState").hidden = memos.length > 0;
  for (const memo of memos) {
    memoCache.set(memo.id, memo);
    const li = tpl.content.firstElementChild.cloneNode(true);
    bindMemo(li, memo);
    list.append(li);
  }
}

$("exportAll").addEventListener("click", async (e) => {
  const memos = await getAllMemos();
  if (!memos.length) return;
  e.target.disabled = true; e.target.textContent = "Building zip…";
  try {
    const files = [];
    const manifest = [];
    for (const m of memos) {
      const dir = `${baseName(m)}_${m.id.slice(0, 8)}`;
      files.push({ name: `${dir}/${baseName(m)}.${extFor(m.mimeType)}`, data: m.blob });
      try { files.push({ name: `${dir}/${baseName(m)}.16k.wav`, data: await wavFor(m) }); } catch {}
      files.push({ name: `${dir}/${baseName(m)}.txt`, data: transcriptTxt(m) });
      const bundle = aiBundle(m);
      files.push({ name: `${dir}/${baseName(m)}.json`, data: JSON.stringify(bundle, null, 2) });
      manifest.push(JSON.stringify({ ...bundle, dir }));
    }
    // JSONL manifest: one memo per line — drop-in for batch jobs, vector-store loaders and evals.
    files.push({ name: "manifest.jsonl", data: manifest.join("\n") + "\n" });
    download(await makeZip(files), `voice-memos_${new Date().toISOString().slice(0, 10)}.zip`);
  } finally {
    e.target.disabled = false; e.target.textContent = "Export all (.zip)";
  }
});

$("importFile").addEventListener("change", async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  const memo = {
    id: crypto.randomUUID(), title: file.name.replace(/\.[^.]+$/, ""), createdAt: Date.now(),
    mimeType: file.type || "audio/webm", durationSec: 0, blob: file,
    transcript: { source: "none", text: "", segments: [] }, metrics: null, analysis: null,
  };
  await saveMemo(memo);
  await render();
  runLocalAnalysis(memo.id);
  e.target.value = "";
});

drawWave();
render();
