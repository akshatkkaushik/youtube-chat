# Add FastAPI Backend + React Frontend to YouTube Chat

Your RAG pipeline currently works via CLI (`src/main.py`). We'll wrap it in a FastAPI backend and add a React frontend — giving you a full-stack app while keeping your existing Python modules untouched.

## Folder Structure Change

> [!IMPORTANT]
> Yes, a folder restructure is needed. Your existing `src/app/` modules stay exactly as they are — they just move under `backend/`.

```
youtube-chat/
├── backend/                    ← FastAPI server (Python)
│   ├── app/                    ← your existing modules (UNCHANGED)
│   │   ├── __init__.py
│   │   ├── transcriptLoader.py
│   │   ├── chunker.py
│   │   ├── embedder.py
│   │   ├── vector_store.py
│   │   └── generator.py
│   ├── main.py                 ← FastAPI app (NEW)
│   └── requirements.txt        ← Python deps (MOVED)
│
├── frontend/                   ← React app (NEW)
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── .env                        ← shared env vars (stays at root)
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

**Files removed:**
- `src/main.py` — replaced by `backend/main.py`
- `main.py` (root) — the placeholder "Hello from youtube-chat!" file
- `src/` directory — replaced by `backend/`

---

## Proposed Changes

### Backend — FastAPI Server

#### [NEW] [main.py](file:///c:/Users/hp/Desktop/Master/AI/PROJECTS/youtube-chat/backend/main.py)

The FastAPI app with these endpoints:

| Method | Endpoint | Request Body | Response | What it does |
|--------|----------|--------------|----------|-------------|
| `POST` | `/api/load` | `{ "video_id": "abc123" }` | `{ "success": true, "message": "..." }` | Fetches transcript → chunks → creates retriever, stores retriever in a dict keyed by `video_id` |
| `POST` | `/api/chat` | `{ "video_id": "abc123", "query": "..." }` | `{ "answer": "..." }` | Looks up the stored retriever → gets context → generates response |
| `GET`  | `/api/health` | — | `{ "status": "ok" }` | Health check |

**State management:** We'll store retrievers in a simple in-memory `dict[str, VectorStoreRetriever]`. This is appropriate for a learning/dev project. (In production you'd use Redis or a persistent vector DB.)

**CORS middleware** will be added so the React dev server (port 5173) can talk to FastAPI (port 8000).

#### [UNCHANGED] All files in `app/`
- `transcriptLoader.py`, `chunker.py`, `embedder.py`, `vector_store.py`, `generator.py` — **zero changes**. FastAPI's `main.py` just imports and calls their functions, exactly like your current `src/main.py` does.

---

### Frontend — React + Vite

#### [NEW] React app scaffolded with Vite

A clean chat UI with two screens/states:

1. **Load screen** — Input field for YouTube video ID/URL, a "Load" button. Shows loading spinner while transcript is being processed.
2. **Chat screen** — Chat interface with message bubbles. User types a question, gets an answer displayed as a chat message.

**Design approach:**
- Dark theme with modern aesthetics
- Chat bubble UI (user messages right-aligned, bot messages left-aligned)
- Smooth transitions between load and chat states
- Responsive layout

---

### Config Changes

#### [MODIFY] [.gitignore](file:///c:/Users/hp/Desktop/Master/AI/PROJECTS/youtube-chat/.gitignore)
Add `node_modules/` for the React frontend.

#### [MODIFY] [pyproject.toml](file:///c:/Users/hp/Desktop/Master/AI/PROJECTS/youtube-chat/pyproject.toml)
Add `fastapi` and `uvicorn` as dependencies.

#### [DELETE] [main.py](file:///c:/Users/hp/Desktop/Master/AI/PROJECTS/youtube-chat/main.py) (root)
The placeholder file — no longer needed.

#### [DELETE] [src/main.py](file:///c:/Users/hp/Desktop/Master/AI/PROJECTS/youtube-chat/src/main.py)
Replaced by `backend/main.py`. (We can keep it as a commented reference if you want.)

---

## Open Questions

> [!IMPORTANT]
> 1. **Video ID vs full URL?** Should the frontend accept just video IDs (like `AVlww2uJHAc`) or also full YouTube URLs (like `https://youtube.com/watch?v=AVlww2uJHAc`)? I can add URL parsing to extract the ID automatically.
> 2. **Keep `src/main.py` as reference?** Do you want me to keep the old CLI entry point, or delete it since the backend replaces it?

---

## Verification Plan

### Manual Verification
1. Start FastAPI server: `uvicorn backend.main:app --reload`
2. Start React dev server: `cd frontend && npm run dev`
3. Test loading a video transcript via the UI
4. Test asking questions and receiving answers
5. Test error cases (invalid video ID, empty query)
