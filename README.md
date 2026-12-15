# 🎬 AI Video Assistant

Turn any video or meeting recording into structured insights, then chat with it.

Paste a YouTube link or a local video/audio file, and the assistant transcribes it, writes a title and summary, pulls out action items, key decisions and open questions, and lets you ask follow-up questions about the content through a RAG (Retrieval-Augmented Generation) chat.

> **Language support:** English only. Hindi/Hinglish and other languages are not supported yet 

---

## Features

- **Flexible input**: YouTube URLs or local audio/video files
- **Speech-to-text**: local transcription with OpenAI Whisper (no audio is sent to a third-party transcription API)
- **Auto title and summary**: a concise overview of the whole recording
- **Structured extraction**:
  - Action items
  - Key decisions
  - Open questions
- **Chat with your video**: ask questions and get answers grounded in the transcript (RAG over a local vector store)
- **Two interfaces**: a Streamlit web app and a command-line tool

---

## How It Works

```
YouTube URL / local file
        │
        ▼
 Audio extraction & chunking   (yt-dlp, FFmpeg, pydub)
        │
        ▼
 Transcription                 (OpenAI Whisper, local)
        │
        ├──► Title generation ─────┐
        ├──► Summarisation ────────┤
        ├──► Action items ─────────┼──► Results dashboard
        ├──► Key decisions ────────┤
        ├──► Open questions ───────┘
        │
        ▼
 Chunk + embed transcript      (HuggingFace embeddings → ChromaDB)
        │
        ▼
 RAG chat                      (LangChain + Mistral)
```

---

## Tech Stack

| Layer | Tools |
|---|---|
| UI | Streamlit |
| Audio / video | yt-dlp, FFmpeg, pydub |
| Speech-to-text | OpenAI Whisper (local), PyTorch |
| LLM orchestration | LangChain, Mistral AI |
| Embeddings / vector store | sentence-transformers (HuggingFace), ChromaDB |
| Config | python-dotenv |

---

## Project Structure

```
.
├── app.py              # Streamlit web interface
├── main.py             # CLI entry point and pipeline runner
├── test.py             # Quick tests / experiments
├── core/
│   ├── transcriber.py  # Whisper transcription
│   ├── summarizer.py   # Title + summary generation
│   ├── extractor.py    # Action items, decisions, open questions
│   └── rag_engine.py   # Vector store + question answering
├── utils/
│   └── audio_processor.py  # Download / convert / chunk audio
├── requirements.txt
└── .gitignore
```

---

## Prerequisites

- **Python 3.10+**
- **FFmpeg** installed and available on your `PATH`
  - macOS: `brew install ffmpeg`
  - Ubuntu/Debian: `sudo apt install ffmpeg`
  - Windows: `winget install ffmpeg` or download from [ffmpeg.org](https://ffmpeg.org/download.html)
- A **Mistral API key** from [console.mistral.ai](https://console.mistral.ai)

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key_here
```

> Never commit your `.env` file. It is already listed in `.gitignore`.

---

## Usage

### Web app (recommended)

```bash
streamlit run app.py
```

Then in the browser:

1. Paste a YouTube URL or a local file path in the sidebar.
2. Click **Analyse**.
3. Watch the pipeline progress (audio → transcript → title → summary → extraction → RAG).
4. Read the summary, action items, key decisions and open questions.
5. Use **Chat with your Meeting** to ask questions about the content.

### Command line

```bash
python main.py
```

You will be prompted for a YouTube URL or file path. The tool prints the title, summary, action items, decisions and open questions, then starts an interactive chat. Type `exit` to quit.

### Use as a library

```python
from main import run_pipeline
from core.rag_engine import ask_question

result = run_pipeline("https://www.youtube.com/watch?v=...")

print(result["title"])
print(result["summary"])

answer = ask_question(result["rag_chain"], "What were the main decisions?")
print(answer)
```

`run_pipeline` returns a dictionary with: `title`, `transcript`, `summary`, `action_items`, `key_decisions`, `open_questions`, and `rag_chain`.

---

## Limitations

- **English only.** Transcription and analysis assume English audio. Hindi, Hinglish and other languages are not supported, and there is no translation step.
- Long videos take time to transcribe, especially on CPU. A GPU speeds up Whisper considerably.
- Answer quality depends on transcript accuracy. Noisy audio, heavy accents or overlapping speakers reduce it.
- The pipeline needs an internet connection for YouTube downloads and Mistral API calls.

---

## Roadmap

- [ ] Hindi → English translation
- [ ] Multilingual transcription and summaries
- [ ] Speaker diarization
- [ ] Export results to PDF / TXT
- [ ] Timestamps in transcript and chat answers

---


