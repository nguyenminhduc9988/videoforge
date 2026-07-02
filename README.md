<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11+" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="MIT License" />
  <a href="https://github.com/nguyenminhduc9988/videoforge/stargazers"><img src="https://img.shields.io/github/stars/nguyenminhduc9988/videoforge?style=for-the-badge&logo=github&color=gold" alt="GitHub Stars" /></a>
  <a href="https://github.com/nguyenminhduc9988/videoforge/issues"><img src="https://img.shields.io/github/issues/nguyenminhduc9988/videoforge?style=for-the-badge&logo=github&color=important" alt="GitHub Issues" /></a>
</p>

<h1 align="center">🎬 VideoForge</h1>

<p align="center">
  <strong>Automated Short Video Generation Engine</strong><br/>
  Turn any topic or set of keywords into a polished HD short video — powered by AI.
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#configuration">Configuration</a> •
  <a href="#cli-usage">CLI Usage</a> •
  <a href="#api-docs">API Docs</a> •
  <a href="#docker-deployment">Docker</a> •
  <a href="#license">License</a>
</p>

---

## Overview

VideoForge is an end-to-end engine that transforms a simple topic or list of keywords into a complete, publication-ready short video. It orchestrates multiple AI services to handle scriptwriting, voiceover, subtitles, footage sourcing, and final composition — all from a single command or API call.

### Pipeline

```
Topic / Keywords
       │
       ▼
┌──────────────┐
│  Script Gen   │  ← LLM (OpenAI, Claude, Gemini, DeepSeek, …)
└──────┬───────┘
       ▼
┌──────────────┐
│   Voiceover   │  ← TTS (Edge TTS, Azure, ElevenLabs, Whisper, Chatterbox)
└──────┬───────┘
       ▼
┌──────────────┐
│   Subtitles   │  ← Auto-aligned with audio timestamps
└──────┬───────┘
       ▼
┌──────────────┐
│Stock Footage  │  ← Pexels · Pixabay · Coverr
└──────┬───────┘
       ▼
┌──────────────┐
│     Music     │  ← Background music mixed into final track
└──────┬───────┘
       ▼
┌──────────────┐
│  Composition  │  ← FFmpeg — HD 9:16 portrait or 16:9 landscape
└──────┬───────┘
       ▼
┌──────────────┐
│  Publishing   │  ← Upload-Post (TikTok · Instagram · YouTube)
└──────────────┘
```

---

## Features

- **AI Script Generation** — Generates engaging video scripts from any topic using your preferred LLM.
- **Multi-Source Stock Footage** — Aggregates clips from Pexels, Pixabay, and Coverr with a unified search API.
- **Flexible Voiceover** — Five TTS backends with a consistent interface: Edge TTS, Azure Cognitive Services, ElevenLabs, OpenAI Whisper, and Chatterbox.
- **Auto-Generated Subtitles** — Word-level timestamps from Whisper for pixel-perfect subtitle burn-in.
- **Background Music** — Blends a music bed behind voiceover with configurable ducking.
- **HD Output** — Produces 1080p video in 9:16 (portrait) or 16:9 (landscape) formats.
- **Social Publishing** — Cross-posts finished videos to TikTok, Instagram Reels, and YouTube Shorts via [Upload-Post](https://github.com/nicehash/Upload-Post).
- **CLI & API** — Run from the command line or integrate into your own Python applications.
- **Docker-Ready** — Fully containerized deployment for CI/CD or cloud workflows.

---

## Supported Providers

| Category        | Supported Services                                                                 |
|-----------------|------------------------------------------------------------------------------------|
| **LLM**         | OpenAI, Anthropic Claude, Google Gemini, DeepSeek, and any OpenAI-compatible API |
| **TTS**         | Edge TTS, Azure Speech, ElevenLabs, OpenAI Whisper, Chatterbox                   |
| **Video**       | Pexels, Pixabay, Coverr                                                            |
| **Publishing**  | TikTok, Instagram Reels, YouTube Shorts (via Upload-Post)                        |

---

## Quick Start

### Prerequisites

- Python 3.11 or newer
- [FFmpeg](https://ffmpeg.org/) installed and on your `$PATH`
- An API key for at least one LLM provider

### Installation

**Via pip (recommended inside a virtual environment):**

```bash
git clone https://github.com/nguyenminhduc9988/videoforge.git
cd videoforge
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Via uv:**

```bash
git clone https://github.com/nguyenminhduc9988/videoforge.git
cd videoforge
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

### Run

```bash
python main.py --topic "The future of space exploration"
```

That's it — VideoForge will generate the script, source footage, record voiceover, render subtitles, and compose the final video.

---

## Configuration

Copy the included example and fill in your credentials:

```bash
cp config.example.json config.json
```

### Example `config.json`

```json
{
  "llm": {
    "provider": "openai",
    "model": "gpt-4o",
    "api_key": "sk-..."
  },
  "tts": {
    "provider": "edge_tts",
    "voice": "en-US-AvaNeural",
    "rate": "+0%"
  },
  "video_sources": {
    "pexels": { "api_key": "YOUR_PEXELS_KEY" },
    "pixabay": { "api_key": "YOUR_PIXABAY_KEY" },
    "coverr": { "enabled": true }
  },
  "subtitles": {
    "enabled": true,
    "font_size": 48,
    "font_color": "#FFFFFF",
    "stroke_color": "#000000",
    "stroke_width": 2
  },
  "background_music": {
    "enabled": true,
    "volume": 0.15
  },
  "output": {
    "resolution": "1080x1920",
    "fps": 30,
    "format": "mp4"
  },
  "publishing": {
    "enabled": false,
    "platforms": ["tiktok", "instagram", "youtube"]
  }
}
```

| Section            | Key Fields                                                    |
|--------------------|---------------------------------------------------------------|
| `llm`              | `provider`, `model`, `api_key`, `base_url` (for self-hosted)  |
| `tts`              | `provider`, `voice`, `rate`, `api_key` (Azure/ElevenLabs)     |
| `video_sources`    | Per-provider API keys and enable/disable flags                |
| `subtitles`        | Font, color, stroke, position                                 |
| `background_music` | Toggle, volume level                                          |
| `output`           | Resolution (`1080x1920` or `1920x1080`), FPS, container       |
| `publishing`       | Toggle, platform list, credentials (via Upload-Post config)    |

---

## CLI Usage

```bash
# Generate a video from a topic
python main.py --topic "10 tips for better sleep"

# Use a specific LLM and TTS provider
python main.py \
  --topic "How volcanoes work" \
  --llm-provider deepseek \
  --llm-model deepseek-chat \
  --tts-provider elevenlabs \
  --tts-voice "Rachel"

# Landscape (16:9) output
python main.py \
  --topic "Ocean documentary" \
  --resolution 1920x1080

# Generate script only (no rendering)
python main.py --topic "AI in healthcare" --script-only

# Use a custom config file
python main.py --config my_config.json --topic "Machine learning basics"

# Publish to social platforms after rendering
python main.py \
  --topic "Street food around the world" \
  --publish
```

### CLI Options

| Flag                | Description                                    | Default              |
|---------------------|------------------------------------------------|----------------------|
| `--topic`           | Video topic or keywords                        | *(required)*         |
| `--config`          | Path to config JSON                             | `config.json`        |
| `--llm-provider`    | Override LLM provider from config               | *(from config)*      |
| `--llm-model`       | Override LLM model from config                  | *(from config)*      |
| `--tts-provider`    | Override TTS provider from config               | *(from config)*      |
| `--tts-voice`       | Override TTS voice from config                  | *(from config)*      |
| `--resolution`      | Output resolution                               | `1080x1920`          |
| `--fps`             | Output frame rate                               | `30`                 |
| `--script-only`     | Generate script without rendering the video     | `false`              |
| `--publish`         | Auto-publish to configured social platforms     | `false`              |
| `--output-dir`      | Directory for the output video                  | `./output`           |
| `--verbose`         | Enable debug logging                            | `false`              |

---

## API Docs

VideoForge can also be used as a Python library in your own projects:

```python
from videoforge import VideoForge

engine = VideoForge(config_path="config.json")

# Generate a video from a topic
video_path = engine.generate(
    topic="The science of black holes",
    resolution="1080x1920",
    publish=False,
)

print(f"Video saved to: {video_path}")

# Generate only the script
script = engine.generate_script(topic="Climate change explained")
print(script)

# Customize at every step
video_path = engine.generate(
    topic="Ocean deep dive",
    llm_provider="claude",
    llm_model="claude-sonnet-4-20250514",
    tts_provider="azure",
    tts_voice="en-US-JennyNeural",
    resolution="1920x1080",
)
```

### Web API (Experimental)

Start the built-in API server:

```bash
python -m videoforge.api --host 0.0.0.0 --port 8000
```

**Generate a video via HTTP:**

```bash
curl -X POST http://localhost:8000/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "The history of the internet",
    "resolution": "1080x1920",
    "publish": false
  }'
```

**Response:**

```json
{
  "status": "completed",
  "video_path": "./output/2026-07-02_the_history_of_the_internet.mp4",
  "duration_seconds": 58.4,
  "resolution": "1080x1920"
}
```

---

## Docker Deployment

### Build

```bash
docker build -t videoforge .
```

### Run (one-off generation)

```bash
docker run --rm \
  -v $(pwd)/config.json:/app/config.json \
  -v $(pwd)/output:/app/output \
  videoforge \
  --topic "The beauty of the northern lights"
```

### Run as a background service

```bash
docker run -d \
  --name videoforge-api \
  -p 8000:8000 \
  -v $(pwd)/config.json:/app/config.json \
  -v $(pwd)/output:/app/output \
  videoforge \
  python -m videoforge.api --host 0.0.0.0 --port 8000
```

### Docker Compose

```yaml
version: "3.9"

services:
  videoforge:
    build: .
    container_name: videoforge
    ports:
      - "8000:8000"
    volumes:
      - ./config.json:/app/config.json
      - ./output:/app/output
    command: python -m videoforge.api --host 0.0.0.0 --port 8000
    restart: unless-stopped
```

```bash
docker compose up -d
```

---

## Project Structure

```
videoforge/
├── main.py                # CLI entry point
├── config.example.json    # Example configuration
├── videoforge/            # Core library
│   ├── engine.py          # Main orchestration engine
│   ├── llm/               # LLM provider adapters
│   ├── tts/               # TTS provider adapters
│   ├── video/             # Stock footage sources
│   ├── subtitle/          # Subtitle generation & burn-in
│   ├── compose/           # Final video composition (FFmpeg)
│   ├── publish/           # Social media publishing
│   └── api/               # Web API server
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2025 Duc Nguyen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Built with ❤️ by <a href="https://github.com/nguyenminhduc9988">Duc Nguyen</a>
</p>
