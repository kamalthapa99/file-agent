# 🤖 File Agent — Free AI File Analyzer

> Upload any file. Ask anything. Get instant AI-powered analysis — completely free, no subscriptions.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Free](https://img.shields.io/badge/AI-100%25%20Free-orange?style=flat-square)
![No API Cost](https://img.shields.io/badge/Cost-$0-brightgreen?style=flat-square)

---
<img width="1233" height="1124" alt="Screenshot 2026-05-03 205450" src="https://github.com/user-attachments/assets/cf0185d6-4e95-4479-b03e-6f81f87f63d0" />


## ✨ What is File Agent?

File Agent is a **local AI-powered file analysis tool** that runs entirely in your browser. Drop in a CSV, PDF, Excel, text, or image file — then chat with AI to summarize, analyze, extract, or transform your data.

- 🆓 **Completely free** — uses [OpenRouter](https://openrouter.ai) free-tier models
- 🔒 **Private** — your files never leave your machine
- ⚡ **Streaming** — responses appear word by word in real time
- 🧠 **Smart** — powered by Llama 3.3 70B, Gemma 3, Qwen and more
- 🖥️ **Local** — runs as a tiny Python server on your machine

---

## 🚀 Quick Start

### 1. Get a free OpenRouter API key
1. Go to [openrouter.ai](https://openrouter.ai) and create a free account
2. Click your avatar → **Keys** → **Create Key**
3. Copy the key (starts with `sk-or-`)

> No credit card required. Free models have generous daily limits.

### 2. Run the server

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/file-agent.git
cd file-agent

# Run — no pip install needed, uses Python built-ins only
python server.py
```

> On Mac/Linux use `python3 server.py`

### 3. Open your browser
Browser opens automatically at **http://localhost:8765**

Paste your OpenRouter key → Upload a file → Start chatting!

---

## 📋 Features

- **Multi-file support** — upload and query multiple files at once
- **6+ free AI models** — auto-selects the best available free model
- **Conversation history** — follow-up questions remember context
- **Streaming responses** — real-time word-by-word output
- **Markdown rendering** — tables, headers, code blocks rendered beautifully
- **Zero dependencies** — just Python standard library, nothing to install
- **Works on Windows, Mac, Linux**

---

## 💬 Example Prompts

```
Summarize this file and list the key points
Analyze the data and find patterns or trends
What are the top 5 rows by sales?
Extract all important information
Reformat this as a clean markdown report
```

---

## 🗂️ Project Structure

```
file-agent/
├── server.py              # Main app — Python server + full UI in one file
├── README.md              # This file
├── LICENSE                # MIT License
├── .gitignore             # Git ignore rules
└── sample_data/
    └── Walmart_sample.csv # Sample dataset to try
```

---

## 🤖 Supported AI Models (all free)

| Model | Best for |
|---|---|
| ⚡ Auto (openrouter/free) | Always picks a working free model |
| Llama 3.3 70B | Best overall quality |
| Llama 3.1 8B | Fastest responses |
| Gemma 3 27B | Great reasoning |
| Mistral 7B | Lightweight tasks |
| Qwen 2.5 72B | Strong multilingual |

---

## 🔧 How It Works

```
Browser → localhost:8765 → Python Server → OpenRouter API → AI Model
   ↑                              |
   └──────── Streaming ───────────┘
```

The Python server acts as a **local proxy** — no CORS issues, API key never exposed in browser.

---

## 📦 Requirements

- **Python 3.8+** (zero external dependencies)
- **Free OpenRouter account** — [sign up here](https://openrouter.ai)
- **Any modern browser**

---

## 🔒 Privacy

- Files are read locally and sent only to your local Python server
- Nothing is stored — no database, no logs, no cloud storage
- API key stored only in your browser's `localStorage`

---

## 🤝 Contributing

Ideas for contributions:
- [ ] Add DOCX / PPTX support
- [ ] Export chat as markdown
- [ ] File preview panel
- [ ] Theme toggle

---

## 📄 License

MIT — see [LICENSE](LICENSE)

---

⭐ **If you find this useful, give it a star!**

Built with ❤️ using Python, vanilla JavaScript, and free AI via OpenRouter.
