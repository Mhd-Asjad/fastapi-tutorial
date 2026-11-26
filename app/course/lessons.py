"""
BACKEND DEVELOPMENT FROM ZERO TO HERO

Easy-to-catch curriculum:
  01 ZERO   — Who starts the chat + how the message travels
  02 HTTP   — The shared language + the API waiter
  03 ENGINE — The brain that decides
  04 VAULT  — The memory that keeps data
  05 HERO   — Put it online safely
"""

from __future__ import annotations

from typing import Any

Curriculum = list[dict[str, Any]]

CURRICULUM: Curriculum = [
    {
        "id": "m1-zero",
        "order": 1,
        "stage": "ZERO",
        "title": "ZERO — Client & Network",
        "subtitle": "Who asks for data, and how the ask travels across the internet",
        "icon": "zero",
        "color": "#5b8def",
        "lessons": [
            {
                "id": "m1-l1",
                "title": "The client: who starts the chat?",
                "duration": "8 min",
                "sandbox": "client-sim",
                "sample_html": "/static/samples/01-client.html",
                "objectives": [
                    "Spot the client in everyday examples",
                    "Say why the browser should not talk to the database alone",
                    "Try one real request from this page",
                ],
                "body_md": """
## In one sentence

A **client** is whoever asks for something first — usually your browser or phone app.

## Plain English

Think of food delivery:

- **You** open the app and tap “Order” → that is the **client**
- The restaurant kitchen is later (the backend)
- The fridge in the kitchen is the database (we cover that later)

Right now we only care about **who starts the chat**.

### Common clients

| Client | Everyday example |
|--------|------------------|
| Browser | Chrome opening a website |
| Phone app | Instagram loading your feed |
| Command line | A developer typing `curl` |
| Another server | Payment service calling your shop |

### Remember

1. Client = the starter of the request  
2. Client asks over the internet  
3. Client waits for an answer, then shows it to the user  

### Why not let the browser open the database?

Because that would be like giving every customer the kitchen fridge key.

- They could read or delete everything
- Passwords and private data would leak
- Rules like “only pay if stock exists” would be skipped

So we put a **backend** in the middle. But first, the ask must travel on the network.
""",
                "code": {
                    "label": "Tiny client example (browser)",
                    "language": "javascript",
                    "source": '''// This runs in YOUR browser — you are the client
const res = await fetch("https://api.example.com/products");
const data = await res.json();
console.log(data); // answer came back from the server
''',
                },
                "diagram": "zero-client",
                "quiz": [
                    {
                        "q": "What is a client?",
                        "choices": [
                            "Only the database",
                            "Anyone/anything that starts a request (browser, app, curl…)",
                            "Only Docker",
                        ],
                        "answer": 1,
                        "explain": "If it starts the ask, it is a client.",
                    }
                ],
            },
            {
                "id": "m1-l2",
                "title": "The network: how does the ask travel?",
                "duration": "10 min",
                "sandbox": "network-trace",
                "sample_html": "/static/samples/01-network.html",
                "objectives": [
                    "Explain DNS like a phone book",
                    "Explain IP like a street address",
                    "Follow the path from click → server",
                ],
                "body_md": """
## In one sentence

Your app uses a **name**, the internet finds a **number (IP)**, then connects to a **door (port)** on that computer.

## Plain English — phone book story

1. You want to call “Mom”
2. Your phone book turns “Mom” into a phone number
3. The call connects to that number

On the internet:

| Everyday idea | Tech word | Example |
|---------------|-----------|---------|
| Contact name | **Hostname / domain** | `api.shop.com` |
| Phone book | **DNS** | finds the number |
| Phone number | **IP address** | `48.29.2.23` |
| Apartment door | **Port** | `443` (HTTPS) or `8000` (local learning) |

### The path (click → answer)

```
You click "Load products"
        ↓
DNS: api.shop.com  →  48.29.2.23
        ↓
Connect to that computer, door 443
        ↓
Send the HTTP message
        ↓
Backend answers
```

### Easy catch phrase

**Name → Number → Door → Message**

That is all “how devices talk” means at this stage.
""",
                "code": {
                    "label": "Your learning server opens a door",
                    "language": "bash",
                    "source": '''# Python listens on door (port) 8001 on your computer
python -m uvicorn app.main:app --reload --port 8001

# Now clients can visit: http://127.0.0.1:8001
''',
                },
                "diagram": "zero-network",
                "quiz": [
                    {
                        "q": "DNS is most like…",
                        "choices": [
                            "A password manager",
                            "A phone book (name → number)",
                            "A shopping cart",
                        ],
                        "answer": 1,
                        "explain": "DNS turns a website name into an IP number.",
                    }
                ],
            },
        ],
    },
    {
        "id": "m2-http",
        "order": 2,
        "stage": "HTTP",
        "title": "HTTP & APIs — The Waiter",
        "subtitle": "The shared language of the web, and the menu your server offers",
        "icon": "http",
        "color": "#3dd6c6",
        "lessons": [
            {
                "id": "m2-l1",
                "title": "HTTP: ask and answer",
                "duration": "10 min",
                "sandbox": "http-cycle",
                "sample_html": "/static/samples/02-http-cycle.html",
                "objectives": [
                    "Name the 4 common request verbs",
                    "Read a status code without fear",
                    "Know JSON is the usual API answer format",
                ],
                "body_md": """
## In one sentence

**HTTP** is the simple rule: client sends a request, server sends a response.

## Plain English

It is like texting:

- You send a message → **request**
- They reply → **response**

### Request verbs (what you want to do)

| Verb | Meaning | Like saying… |
|------|---------|--------------|
| **GET** | Read | “Show me the list” |
| **POST** | Create | “Add this new thing” |
| **PUT / PATCH** | Update | “Change this thing” |
| **DELETE** | Remove | “Delete this thing” |

### Response status (how it went)

| Code | Meaning | Easy memory |
|------|---------|-------------|
| **200** | OK | Success |
| **201** | Created | New thing saved |
| **400 / 422** | Bad input | Your message was wrong |
| **401** | Not logged in | Who are you? |
| **403** | Not allowed | I know you, but no |
| **404** | Missing | Not found |
| **500** | Server bug | Our fault |

### What is inside the reply?

For APIs, usually **JSON** (structured text):

```json
{ "id": 42, "name": "Keyboard" }
```

Websites often return **HTML** (a page). Same HTTP idea, different body.
""",
                "code": {
                    "label": "What the conversation looks like",
                    "language": "http",
                    "source": '''GET /products/42 HTTP/1.1
Host: api.shop.com

HTTP/1.1 200 OK
Content-Type: application/json

{"id":42,"name":"Keyboard","price":79}
''',
                },
                "diagram": "http-cycle",
                "quiz": [
                    {
                        "q": "You only want to read a product list. Which verb?",
                        "choices": ["POST", "GET", "DELETE"],
                        "answer": 1,
                        "explain": "GET means read without changing data.",
                    }
                ],
            },
            {
                "id": "m2-l2",
                "title": "API = the waiter",
                "duration": "9 min",
                "sandbox": "api-waiter",
                "sample_html": "/static/samples/02-api-waiter.html",
                "objectives": [
                    "Explain API with the restaurant waiter story",
                    "See endpoints as menu items",
                    "Prefer clear paths like /orders",
                ],
                "body_md": """
## In one sentence

An **API** is the menu + waiter between the customer (client) and the kitchen (your backend).

## Restaurant story (easy catch)

| Restaurant | Backend world |
|------------|---------------|
| Customer | Client (browser/app) |
| Menu | List of endpoints (`/orders`, `/products`) |
| Waiter | API layer (FastAPI routes) |
| Kitchen | Business logic |
| Fridge / pantry | Database (vault) |

The waiter:

1. Takes your order (request)
2. Checks it makes sense
3. Talks to the kitchen
4. Brings the plate back (JSON response)

The waiter does **not** own the fridge. The waiter **passes messages**.

### Good menu style

```
GET    /orders       → list orders
POST   /orders       → create order
GET    /orders/12    → one order
DELETE /orders/12    → cancel order
```

Harder to learn (avoid): `/getAllOrders`, `/makeNewOrderPlease`
""",
                "code": {
                    "label": "One menu item in FastAPI",
                    "language": "python",
                    "source": '''from fastapi import APIRouter

router = APIRouter(prefix="/orders")

@router.get("")
async def list_orders():
    # Waiter: "Here is the list"
    ...

@router.post("", status_code=201)
async def create_order(payload: OrderCreate):
    # Waiter: "New order taken"
    ...
''',
                },
                "diagram": "api-waiter",
                "quiz": [
                    {
                        "q": "In the waiter story, the database is like…",
                        "choices": [
                            "The customer",
                            "The fridge / pantry",
                            "The menu paper only",
                        ],
                        "answer": 1,
                        "explain": "The vault/database stores ingredients (data) for the kitchen.",
                    }
                ],
            },
        ],
    },
    {
        "id": "m3-engine",
        "order": 3,
        "stage": "ENGINE",
        "title": "ENGINE — The Backend Brain",
        "subtitle": "Where Python decides: who are you, and what is allowed?",
        "icon": "engine",
        "color": "#f0b429",
        "lessons": [
            {
                "id": "m3-l1",
                "title": "Meet the backend machine",
                "duration": "9 min",
                "sandbox": "engine-echo",
                "sample_html": "/static/samples/03-engine.html",
                "objectives": [
                    "Point to where the brain sits in the roadmap",
                    "Split ‘receive HTTP’ from ‘make decisions’",
                    "Know this course builds the brain with Python",
                ],
                "body_md": """
## In one sentence

The **engine** is your server code — the brain that decides what should happen.

## Plain English

After the waiter takes the order, someone must think:

- Is this person logged in?
- Is there enough stock?
- Is the price correct?

That thinking happens in the **backend machine**.

Other languages exist (Node, Java, Go). **This course uses Python + FastAPI.**

### Simple structure (keep this picture)

```
Route (waiter)     → receives HTTP
Service (brain)    → applies rules
Repository (door)  → talks to database
```

### Easy catch

- Routes = doors for messages  
- Services = decisions  
- Repositories = storage helpers  
""",
                "code": {
                    "label": "Route is thin; brain does the work",
                    "language": "python",
                    "source": '''@router.post("/checkout")
async def checkout(cart: CartIn, svc=Depends(get_orders)):
    # Door only — then call the brain
    return await svc.checkout(cart)
''',
                },
                "diagram": "engine",
                "quiz": [],
            },
            {
                "id": "m3-l2",
                "title": "Login check: is this user real?",
                "duration": "9 min",
                "sandbox": "auth-demo",
                "sample_html": "/static/samples/03-auth.html",
                "objectives": [
                    "Tell authentication and authorization apart",
                    "Try student vs admin tokens in the lab",
                    "Never trust a role typed only in JSON",
                ],
                "body_md": """
## In one sentence

**Authentication** asks “who are you?” · **Authorization** asks “are you allowed?”

## Two questions (don’t mix them)

| Word | Question | If no → |
|------|----------|---------|
| Authentication | Who are you? | **401** |
| Authorization | Can you do this? | **403** |

### Everyday example

1. Security checks your ID at the building door → authentication  
2. Only staff can enter the server room → authorization  

### How APIs often do it

Client sends:

```
Authorization: Bearer student-token
```

Server checks the token. If valid, it knows the user.

### Try in this lab

| Token | Who |
|-------|-----|
| `student-token` | student |
| `admin-token` | admin |

Student can open `/auth/me`.  
Only admin can open `/auth/admin`.
""",
                "code": {
                    "label": "Check the token (idea)",
                    "language": "python",
                    "source": '''# If no Bearer token → 401 "who are you?"
# If token unknown → 401
# If user is not admin for an admin route → 403
''',
                },
                "quiz": [
                    {
                        "q": "A student sends JSON `{ \"role\": \"admin\" }`. Should the server believe it?",
                        "choices": [
                            "Yes, JSON is always true",
                            "No — trust the verified token / server data",
                            "Only on weekends",
                        ],
                        "answer": 1,
                        "explain": "Anyone can type “admin” in JSON. Real role comes from verified login data.",
                    }
                ],
            },
            {
                "id": "m3-l3",
                "title": "Business rules: stock & payment",
                "duration": "10 min",
                "sandbox": "business-logic",
                "sample_html": "/static/samples/03-business.html",
                "objectives": [
                    "See business rules as ‘if this, then that’",
                    "Run a checkout that fails when stock is low",
                    "Keep price checks on the server",
                ],
                "body_md": """
## In one sentence

**Business logic** is your product rules — the brain saying yes or no.

## Plain English examples

From the roadmap poster:

- “Is there stock?”
- “Is the pay correct?”

More examples:

- Coupon only works once  
- Kids cannot buy age-restricted items  
- You cannot order qty `99` if stock is `5`  

### Important habit

**Never trust the client for money or stock.**

The browser can lie. The server must recalculate.

### In this lab

1. Checkout `KB-01` with qty `1` → should work  
2. Try qty `99` → server answers **409** (conflict / not enough stock)  
""",
                "code": {
                    "label": "Rule in plain Python",
                    "language": "python",
                    "source": '''if product["stock"] < qty:
    # Not enough items in the vault
    raise error  # API returns 409
''',
                },
                "diagram": "layered",
                "quiz": [],
            },
        ],
    },
    {
        "id": "m4-vault",
        "order": 4,
        "stage": "VAULT",
        "title": "VAULT — The Database",
        "subtitle": "Where data sleeps safely after the request is finished",
        "icon": "vault",
        "color": "#6dd48c",
        "lessons": [
            {
                "id": "m4-l1",
                "title": "The vault: memory that lasts",
                "duration": "9 min",
                "sandbox": "vault-crud",
                "sample_html": "/static/samples/04-vault.html",
                "objectives": [
                    "Explain why RAM-only data is not enough for real apps",
                    "Save and list notes in the practice vault",
                    "See the repository as the door to storage",
                ],
                "body_md": """
## In one sentence

The **vault** is permanent storage — the place data stays after you close the app.

## Plain English

If the engine is a brain, the vault is a **notebook that doesn’t erase** when you restart the computer.

| Place | Survives restart? | Use |
|-------|-------------------|-----|
| Python memory (`dict`) | No | Learning labs (this sandbox) |
| Real database | Yes | Real products |

### Two big families (from the poster)

- **SQL** — Postgres, MySQL → tables like Excel sheets that link together  
- **NoSQL** — Mongo → flexible document folders  

### Easy catch

Request ends → process can die → **vault must still hold the order**.
""",
                "code": {
                    "label": "Door to the vault",
                    "language": "python",
                    "source": '''# Save through a repository (door), not from random places
await repo.insert(order)
''',
                },
                "diagram": "vault",
                "quiz": [
                    {
                        "q": "Why is saving only in a Python dict risky in production?",
                        "choices": [
                            "It is too secure",
                            "Data disappears when the server restarts",
                            "JSON is illegal",
                        ],
                        "answer": 1,
                        "explain": "Memory is temporary. Real apps need a real vault.",
                    }
                ],
            },
            {
                "id": "m4-l2",
                "title": "Schemas: the shape of data",
                "duration": "9 min",
                "sandbox": "schema-lab",
                "sample_html": "/static/samples/04-schemas.html",
                "objectives": [
                    "Treat a schema like a form template",
                    "Compare SQL table vs NoSQL document",
                    "See why API input shape ≠ database shape",
                ],
                "body_md": """
## In one sentence

A **schema** is the agreed shape of data — which fields exist and what type they are.

## Form analogy

A paper form says: Name (text), Age (number).  
If someone writes a drawing in Age, you reject it.

Same for backends:

- API schema checks what clients send  
- Database schema checks what you store  

### SQL feel

```
orders
id | sku   | qty
1  | KB-01 | 2
```

### NoSQL feel

```json
{ "sku": "KB-01", "qty": 2, "note": "gift wrap" }
```

### Easy catch

- **DTO** = shape for the wire (HTTP)  
- **DB schema** = shape for the vault  
- Map between them on purpose. Don’t dump everything publicly.
""",
                "code": {
                    "label": "API shape (what client may send)",
                    "language": "python",
                    "source": '''class OrderCreate(BaseModel):
    sku: str
    qty: int   # must be a number, 1 or more
''',
                },
                "quiz": [],
            },
        ],
    },
    {
        "id": "m5-hero",
        "order": 5,
        "stage": "HERO",
        "title": "HERO — Launch & Scale",
        "subtitle": "Package it, protect it, put it on the internet",
        "icon": "hero",
        "color": "#ff8f6b",
        "lessons": [
            {
                "id": "m5-l1",
                "title": "Docker: a lunchbox for your app",
                "duration": "9 min",
                "sandbox": "health-probe",
                "sample_html": "/static/samples/05-hero-docker.html",
                "objectives": [
                    "Explain a container as a packed lunchbox for code",
                    "Know why health checks matter",
                    "Find the Dockerfile in this repo",
                ],
                "body_md": """
## In one sentence

**Docker** packs your app + its tools into a box so it runs the same everywhere.

## Lunchbox analogy

Without Docker: “It works on my laptop”… but breaks on another computer.  
With Docker: you ship the **whole lunchbox** (code + Python + settings style).

```
Dockerfile  →  recipe
Image       →  packed lunch
Container   →  lunch being eaten (running)
Cloud       →  cafeteria that runs many lunches (AWS and friends)
```

### Health check

Cloud systems keep asking: “Are you alive?”

That is `GET /health`.  
If the answer is bad, traffic goes elsewhere.

Try the lab buttons: shallow health vs deeper check.
""",
                "code": {
                    "label": "Run this course in Docker",
                    "language": "bash",
                    "source": '''docker compose up --build
# then open the printed local URL
''',
                },
                "diagram": "hero",
                "quiz": [],
            },
            {
                "id": "m5-l2",
                "title": "Go live safely (then wear the crown)",
                "duration": "10 min",
                "sandbox": "capstone-echo",
                "sample_html": "/static/samples/05-hero-security.html",
                "objectives": [
                    "List 5 safety basics before launch",
                    "Retell the full Zero → Hero path",
                    "Run the end-to-end trace lab",
                ],
                "body_md": """
## In one sentence

Hero stage means: ship it, protect it, watch it.

## Safety checklist (short)

1. **HTTPS** — encrypt traffic  
2. **Secrets out of code** — passwords in env / secret manager  
3. **Login checks** — auth from Module 03  
4. **Validate input** — don’t trust raw client data  
5. **Logs + health** — notice when things break  

## The whole story (easy catch)

```
ZERO   Client asks + network finds the server
HTTP   Waiter understands the request
ENGINE Brain checks user + rules
VAULT  Data is saved for real
HERO   Box runs in the cloud, safely
```

Press **Trace** in the sandbox. Read each step. That is the whole backend journey.
""",
                "code": None,
                "diagram": "e2e",
                "quiz": [
                    {
                        "q": "Where should the real database password live?",
                        "choices": [
                            "Inside a public GitHub file",
                            "Hardcoded in Python source",
                            "In environment / secret storage at runtime",
                        ],
                        "answer": 2,
                        "explain": "Secrets should be injected when the app runs, not committed to the repo.",
                    }
                ],
            },
        ],
    },
]


def get_modules() -> list[dict[str, Any]]:
    return [
        {
            "id": m["id"],
            "order": m["order"],
            "stage": m.get("stage"),
            "title": m["title"],
            "subtitle": m["subtitle"],
            "icon": m["icon"],
            "color": m.get("color"),
            "lesson_count": len(m["lessons"]),
            "lessons": [
                {
                    "id": les["id"],
                    "title": les["title"],
                    "duration": les["duration"],
                    "sandbox": les.get("sandbox"),
                    "sample_html": les.get("sample_html"),
                    "has_quiz": bool(les.get("quiz")),
                }
                for les in m["lessons"]
            ],
        }
        for m in CURRICULUM
    ]


def get_lesson(lesson_id: str) -> dict[str, Any] | None:
    for module in CURRICULUM:
        for lesson in module["lessons"]:
            if lesson["id"] == lesson_id:
                return {
                    **lesson,
                    "module_id": module["id"],
                    "module_title": module["title"],
                    "module_stage": module.get("stage"),
                    "module_color": module.get("color"),
                }
    return None


def get_roadmap() -> dict[str, Any]:
    return {
        "title": "BACKEND DEVELOPMENT FROM ZERO TO HERO",
        "stages": [
            {
                "id": m["id"],
                "order": m["order"],
                "stage": m.get("stage"),
                "title": m["title"],
                "subtitle": m["subtitle"],
                "color": m.get("color"),
                "lesson_ids": [les["id"] for les in m["lessons"]],
            }
            for m in CURRICULUM
        ],
    }
