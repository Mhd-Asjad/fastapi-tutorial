# Backend Lab — Zero to Hero

Interactive FastAPI course matching the **BACKEND DEVELOPMENT FROM ZERO TO HERO** roadmap:

| Stage | Focus |
|-------|--------|
| **01 ZERO** | Client + network (DNS / IP / how devices talk) |
| **02 HTTP** | Request/response + API waiter metaphor |
| **03 ENGINE** | Python backend machine — auth + business logic |
| **04 VAULT** | SQL / NoSQL + schemas (permanent storage) |
| **05 HERO** | Docker, cloud, security, launch & scale |

Each lesson has detailed explanations, diagrams, quizzes, a **live sandbox**, and an **HTML sample page** under `app/static/samples/`.

Architecture copy-paste starters live in `templates/` (layered + hexagonal + docker stack).

---

## Quick start

```bash
python -m venv .venv

# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8001
```

Open **http://127.0.0.1:8001**  
(Use another port if `8000` is already taken on your machine. On some Windows setups, prefer `python -m uvicorn` over the `uvicorn` executable.)

| URL | What |
|-----|------|
| `/` | Interactive course UI |
| `/api/docs` | OpenAPI (Swagger) |
| `/api/course/modules` | Curriculum JSON |
| `/api/sandbox/*` | Live demos used by the UI |
| `/health` | Process health |

### Docker

```bash
docker compose up --build
```

---

## Repo map

```
app/
  main.py                 # Course sandbox app
  course/                 # Curriculum + lesson API
  sandbox/                # Interactive demo endpoints
  static/                 # Course UI (HTML/CSS/JS)
templates/
  layered-api/            # Routes → services → repos starter
  hexagonal-api/          # Ports & adapters starter
  docker/                 # Prod Dockerfile + compose stack sketch
Dockerfile
docker-compose.yml
```

---

## Teaching flow

1. Start the server and open the UI  
2. Walk modules in the left nav  
3. On lessons with a **sandbox** badge, use the right panel to call live APIs  
4. Point students at `templates/` when they scaffold their own service  
5. Use `/api/docs` to show how FastAPI documents contracts automatically  

Reset in-memory demo data anytime with **Reset store** in the top bar (or `POST /api/sandbox/reset`).

---

## Auth demo tokens

| Token | Role |
|-------|------|
| `student-token` | student |
| `admin-token` | admin |

Send as `Authorization: Bearer <token>` from the auth lesson sandbox.