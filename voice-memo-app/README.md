# Voice Memo AI

Record voice memos in the browser, download them in formats AI tools can read, and analyze them locally or with Claude.

## Quick start

```bash
cd voice-memo-app
npm install
export ANTHROPIC_API_KEY=sk-ant-...   # optional: enables "Analyze with Claude"
npm start                             # http://localhost:5173
```

Recording, transcription, downloads and local analysis all work without a key. Only the Claude button needs one.

## Architecture

```
┌──────────────────────── Browser (public/) ────────────────────────┐
│ Recorder ── MediaRecorder (opus/webm or m4a) + live waveform      │
│ Transcriber ── Web Speech API, timestamped segments               │
│ Storage ── IndexedDB (audio blob + transcript + metrics + AI)     │
│ Audio DSP ── decode → mono 16 kHz → metrics / WAV encode          │
│ Exporters ── original · 16k WAV · .txt · JSON bundle · ZIP+JSONL  │
└───────────────┬───────────────────────────────────────────────────┘
                │ POST /api/analyze  {title, transcript, metrics}
┌───────────────▼──────── Node server (server.mjs) ─────────────────┐
│ Holds the API key · validates input · calls Claude with a JSON    │
│ schema (structured outputs) · maps errors to friendly messages    │
└───────────────────────────────────────────────────────────────────┘
```

The browser never sees the API key. Audio never leaves the device: only the transcript and metrics go to the server.

## Downloads

| Button | File | Use it for |
|---|---|---|
| Original audio | `.webm` / `.m4a` | Archiving; smallest file |
| AI-ready WAV | `.16k.wav` (16 kHz, mono, 16-bit) | Speech-to-text models (Whisper, Deepgram, AssemblyAI and others), audio ML |
| Transcript .txt | `[mm:ss] text` lines | Pasting into any chat assistant |
| AI bundle .json | `voice-memo/v1` record | Pipelines, RAG ingestion, agents |
| Export all (.zip) | All of the above per memo + `manifest.jsonl` | Batch jobs, vector-store loaders, evals |

### `voice-memo/v1` bundle

```json
{
  "schema": "voice-memo/v1",
  "id": "uuid", "title": "…", "createdAt": "ISO-8601",
  "audio": { "originalFile": "…", "aiReadyFile": "….16k.wav", "mimeType": "…", "sizeBytes": 0, "durationSec": 0 },
  "transcript": { "source": "browser-speech-recognition | manual | none", "text": "…", "segments": [{ "start": 0, "end": 2.4, "text": "…" }] },
  "metrics": { "durationSec": 0, "rmsDbfs": 0, "peakDbfs": 0, "clipping": false, "silencePct": 0,
               "speechSegments": 0, "longestPauseSec": 0, "words": 0, "wordsPerMinute": 0,
               "fillerWords": 0, "topKeywords": [] },
  "analysis": { "title": "…", "summary": "…", "key_points": [], "action_items": [{ "task": "…", "owner": "…", "due": "…" }],
                "topics": [], "sentiment": "positive | neutral | negative | mixed", "questions_raised": [] }
}
```

## Analysis

- **Local (free, offline):** loudness, peak and clipping, silence %, speech segments, longest pause, word count, speaking rate, filler words, top keywords.
- **Claude:** summary, key points, action items (owner and due date), topics, sentiment, open questions. Uses `claude-opus-5-5` with a JSON schema, so the response always parses. A server-side refusal fallback is on. Set `CLAUDE_MODEL` to use another model.

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `ANTHROPIC_API_KEY` | none | Claude credentials (or run `ant auth login`) |
| `CLAUDE_MODEL` | `claude-opus-5-5` | Model used for analysis |
| `PORT` | `5173` | Server port |

## Known limits

- **Live transcription** uses the browser's speech engine. It works in Chrome, Edge and Safari but not Firefox. In Chrome it sends audio to Google's speech service. You can always type or paste a transcript, or run the 16k WAV through a speech-to-text model.
- **Chrome WebM files** have no duration in their header, so some players show `--:--`. The WAV export doesn't have this problem.
- **Storage** is per browser profile (IndexedDB). Clearing site data deletes memos, so export regularly.
- **Microphone access** needs `localhost` or HTTPS.
