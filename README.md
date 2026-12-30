# AETHER AI — starter workspace

A cross-platform starter for a manually controlled AI development assistant.

## What is included
- React + Vite responsive web interface (works as the shared UI foundation).
- FastAPI backend with a chat endpoint, upload endpoint, and explicit manual-approval task model.
- Environment-based provider configuration; no API keys are embedded.
- Capacitor configuration for Android packaging.
- Tauri configuration for Windows desktop packaging.
- A build-runner boundary and safety notes. The initial runner is intentionally a stub: it does not execute uploaded code or build APKs yet.

## Requirements
- Node.js 20+
- Python 3.11+
- For Android APKs: Android Studio + Android SDK + Java 17
- For Windows EXE: Windows machine with Rust toolchain and WebView2 (Tauri prerequisites)

## Run the web app
1. Copy `server/.env.example` to `server/.env` and configure your AI provider.
2. Start the backend:
   ```bash
   cd server
   python -m venv .venv
   # Windows: .venv\\Scripts\\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```
3. In another terminal:
   ```bash
   npm install
   npm run dev
   ```

## AI provider
Set `OPENAI_API_KEY` in `server/.env`. The backend uses the OpenAI Responses API. Never place the key in frontend code or commit `.env`.

## Packaging
- Android: `npm run build`, `npx cap sync android`, then open `android/` in Android Studio and build an APK.
- Windows: install Tauri prerequisites, then `npm run tauri build`.
- Website: deploy the Vite frontend and FastAPI backend separately; configure `VITE_API_BASE_URL` for the deployed backend.

## Important scope boundary
This is a working project foundation, not yet a complete autonomous coding agent. APK/EXE compilation, sandboxed code execution, internet research connectors, project memory, and robust project editing are planned next. Uploaded files are stored locally in `server/uploads` in this starter. Do not expose this development server publicly or upload secrets.
