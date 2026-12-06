# 🤖 Multi-AiModels
<p align="center">
  <b>An interactive Streamlit workspace for summarization, sentiment analysis, and AI text generation.</b>
</p>

<p align="center">
  <a href="https://github.com/Bilall2003/Multi-AiModels">
    <img src="https://img.shields.io/badge/GitHub-Repository-black?style=for-the-badge&logo=github" alt="GitHub Repository">
  </a>
  <img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Hugging%20Face-Transformers-yellow?style=for-the-badge&logo=huggingface" alt="Hugging Face">
  <img src="https://img.shields.io/badge/OpenRouter-API-purple?style=for-the-badge" alt="OpenRouter">
</p>

## Overview

**Multi-AiModels** brings three NLP capabilities into a polished, single-page Streamlit interface:

- **Text Summarization** - Generates concise summaries with DistilBART.
- **Sentiment Analysis** - Classifies text as positive or negative with DistilBERT.
- **Text Generation** - Creates conversational responses through the OpenRouter API.

The application combines locally loaded Hugging Face pipelines with API-based language model generation.

## Latest Updates

- Redesigned glass-style interface with animated gradients and a dark theme.
- Added a sidebar loading status and model-ready indicators.
- Added selectable text-generation effort levels: Low, Moderate, and High.
- Added per-session message limits for generation requests.
- Added persistent chat history within each Streamlit session.
- Added a **Save chat** button to download conversation history as a Markdown (`.md`) file.
- Added professional download-button help text and clearer response warnings.
- Improved sidebar branding and navigation.

## Features

### Text Summarization

Uses `sshleifer/distilbart-cnn-12-6` to convert longer text into a concise summary.

### Sentiment Analysis

Uses `distilbert/distilbert-base-uncased-finetuned-sst-2-english` to classify text sentiment.

### Text Generation

Uses `openrouter/free` through the OpenAI-compatible Python SDK.

Available effort modes:

| Mode | Temperature | Intended use |
| --- | --- | --- |
| Low | `0.1` | Focused and consistent responses |
| Moderate | `0.4` | Balanced creativity and accuracy |
| High | `0.8` | More varied and creative responses |

Each mode also displays its session usage state, and the complete conversation can be exported in Markdown format.

> Text generation is based on model knowledge available to the provider and may not include the latest real-time information.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Core application language |
| Streamlit | Interactive web interface and session state |
| Hugging Face Transformers | Local summarization and sentiment models |
| PyTorch | Model runtime |
| OpenRouter | LLM API provider |
| OpenAI Python SDK | OpenAI-compatible API client |
| Streamlit Secrets | Secure API-key storage |

## Project Structure

```text
Multi-AiModels/
├── .streamlit/
│   └── secrets.toml
├── src/
│   ├── ui.py
│   ├── sentiment.py
│   ├── summarization.py
│   └── textgeneration.py
├── dockerfile
├── requirements.txt
└── README.md
```

### File Responsibilities

- `src/ui.py` - Main Streamlit interface, navigation, chat state, styling, and downloads.
- `src/summarization.py` - Hugging Face summarization pipeline.
- `src/sentiment.py` - Hugging Face sentiment-analysis pipeline.
- `src/textgeneration.py` - OpenRouter API integration for Low, Moderate, and High generation modes.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Bilall2003/Multi-AiModels.git
cd Multi-AiModels
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Streamlit Secrets

Create `.streamlit/secrets.toml` and add:

```toml
OPENROUTER_API_KEY = "your_api_key_here"
```

Do not commit API keys or secrets to the repository.

### 5. Run the Application

```bash
streamlit run src/ui.py
```

The app will open at `http://localhost:8501` by default.

## How It Works

### Local Hugging Face Models

```text
User input
  -> Hugging Face pipeline
  -> Local model inference
  -> Streamlit result
```

Models are cached with `@st.cache_resource`, so they are loaded once and reused during the Streamlit session.

### OpenRouter Text Generation

```text
User prompt
  -> Effort mode selection
  -> OpenRouter API request
  -> Generated response
  -> Streamlit chat history
  -> Optional Markdown download
```

## Models

| Task | Model | Provider | Execution |
| --- | --- | --- | --- |
| Summarization | `sshleifer/distilbart-cnn-12-6` | Hugging Face | Local |
| Sentiment Analysis | `distilbert/distilbert-base-uncased-finetuned-sst-2-english` | Hugging Face | Local |
| Text Generation | `openrouter/free` | OpenRouter | API |

## Limitations

- Local models require sufficient memory and may take time to download on the first run.
- Text-generation quality and availability depend on OpenRouter and the currently selected free model.
- API responses require internet connectivity and may be affected by rate limits or provider outages.
- Chat history is stored in Streamlit session state and resets when the session or page is refreshed.
- Generation limits are session-based and may reset after a refresh.

## Future Improvements

- Add configurable generation parameters.
- Improve per-mode request limits and reset behavior.
- Add chat-history deletion and rename options.
- Add model selection for summarization and sentiment analysis.
- Add named entity recognition and translation.
- Add Docker deployment instructions and a production-ready container setup.
- Add automated tests and CI/CD workflows.
- Add RAG-based question answering.

## Author

**Bilal Ahmed**
Computer Science Student | AI/ML and NLP Enthusiast

- [GitHub](https://github.com/Bilall2003)

## License

Educational and portfolio use.
