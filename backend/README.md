# NOVA CORE — foundation v0.1

First backend foundation for NOVA AI. GitHub Pages hosts static files and cannot run this Python API.

## Included
- FastAPI orchestration API (/api/chat)
- SQLite conversation memory
- Skill proposal and explicit approval workflow; proposed instructions are stored, never executed
- Improvement proposal log; no self-modifying code or automatic deployment
- Optional OpenAI-compatible model endpoint, configured only on the server
- Optional Tavily web search integration
- Bearer-token protection when NOVA_API_KEY is configured

## Run locally
1. Create a virtual environment and install requirements.txt.
2. Copy .env.example to .env and set a long random NOVA_API_KEY.
3. Optionally set NOVA_MODEL_BASE_URL, NOVA_MODEL_NAME and NOVA_MODEL_API_KEY.
4. Run: uvicorn nova.main:app --reload --port 8080
5. Open /docs and /api/health.

## Deploy
Deploy this folder as a container to Cloud Run or another Python host. Configure secrets as environment variables or secret-manager entries. Never commit .env, API keys or database files.

## Limitations
- No language model is bundled or trained here. A compatible inference endpoint must be configured.
- Search requires a Tavily API key.
- SQLite is for prototype/single instance; use managed PostgreSQL for production/multiple instances.
- Skill approval currently adds its description to trusted context; it does not execute arbitrary code.
- Self-improvement is proposal-only. Production code changes require review, tests and deployment approval.
- The existing GitHub Pages UI is not connected to this API yet.
