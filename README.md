# NEXUS AI

A self-hostable AI chat application with a configurable OpenAI-compatible model backend.

## Features
- Responsive mobile and desktop chat interface
- Multi-turn conversations
- Configurable AI provider, endpoint and model
- Server-side API key storage; secrets are never sent to the browser
- Simple setup for local use and deployment

## Run locally
1. Install Python 3.11+.
2. Run `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and set your provider's API key, endpoint and model.
4. Run `uvicorn server:app --reload`.
5. Open http://127.0.0.1:8000.

## Configuration
- `AI_API_KEY`: API key from your chosen provider
- `AI_BASE_URL`: OpenAI-compatible API base URL
- `AI_MODEL`: model name supported by that provider

Never commit `.env` or put API keys in frontend code.

## Hosting
GitHub stores the source code, but GitHub Pages cannot run this Python backend. Deploy to a Python-capable host and configure the environment variables there.

The model's capabilities, availability and usage limits depend on the provider, model and hosting plan. NEXUS is designed to be configurable, not literally unlimited.
