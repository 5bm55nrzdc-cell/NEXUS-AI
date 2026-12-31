# Deploy NEXUS AI

## Deploy on Render

1. Open https://render.com/ and sign in.
2. Choose **New → Blueprint** and connect the repository `5bm55nrzdc-cell/NEXUS-AI`.
3. Render reads `render.yaml` and creates the web service.
4. In the service environment settings, set:
   - `AI_API_KEY`: your API key from the model provider
   - `AI_MODEL`: the exact model identifier supported by that provider
   - `AI_BASE_URL`: keep the default or enter the provider's OpenAI-compatible API URL
5. Deploy. Open the public service URL shown by Render.

## Important

- Never put a provider key in browser JavaScript or commit it to GitHub.
- GitHub Pages cannot host the Python API server.
- A hosting provider's free tier may sleep or have resource limits. Model APIs may require billing and can impose usage limits.
- Do not share your API key in chat. Enter it only in the hosting provider's private environment-variable settings.
