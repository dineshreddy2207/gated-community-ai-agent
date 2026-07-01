# Gated Community AI Leasing Agent

Conversational leasing assistant for a gated community built with LangChain 1.x, FastAPI, MySQL, and ChromaDB — combines SQL tool calling and RAG over policy documents with multi-turn memory via LangGraph.

---

## Tech Stack

- **Python** + **FastAPI** — API server
- **LangChain 1.x**  — agent orchestration and memory
- **OpenAI GPT-4o-mini** — language model
- **MySQL** — structured data (apartments, pricing, amenities)
- **ChromaDB** — vector store for policy documents

---

## Features

- Search available apartments by BHK type, floor, block, and furnishing
- Query rent, security deposit, maintenance charges, and discounts
- Retrieve amenity timings and booking rules
- Answer policy questions (pet policy, community rules, maintenance SLA)
- Multi-turn conversation memory per session via LangGraph checkpointer
- Tool routing — agent picks SQL or RAG based on the question type

---

## Project Structure

```
apartment-ai-agent/
├── app/
│   ├── config.py          # env vars and settings
│   ├── db.py              # MySQL connection
│   ├── agent.py           # LangChain agent + LangGraph memory
│   ├── main.py            # FastAPI app
│   └── tools/
│       ├── sql_tool.py    # SQLDatabaseToolkit wrapper
│       └── rag_tool.py    # ChromaDB retriever tools
├── ingest/
│   └── ingest_docs.py     # One-time PDF ingestion into ChromaDB
├── data/
│   └── pdfs/              # Policy documents (5 PDFs)
├── chroma_db/             # Auto-generated vector store
├── .env
└── requirements.txt
```

---

## MySQL Tables

| Table | Description |
|---|---|
| `apartments` | Unit number, block, floor, BHK type, sq ft, furnishing, status |
| `pricing` | Rent, maintenance charge, security deposit, discounts by BHK and lease type |
| `amenities` | Name, category, timings, booking rules, booking deposit |

---

## ChromaDB Collections

| Collection | Content |
|---|---|
| `community_rules` | Noise policy, visitors, parties, garbage disposal |
| `pet_policy` | Allowed pets, breeds, deposits, restrictions |
| `amenities_info` | Gym, pool, parking, clubhouse details |
| `leasing_faq` | Lease terms, application process |
| `maintenance_policy` | What's covered, how to raise requests, SLA |

---

## Setup

**1. Clone the repo and install dependencies**

```bash
pip install -r requirements.txt
```

**2. Create a `.env` file**

```env
OPENAI_API_KEY=sk-your-key-here
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DB=apartment_db
```

**3. Ingest policy PDFs into ChromaDB** (run once)

```bash
python -m app.ingest.ingest_docs
```

**4. Start the server**

```bash
uvicorn app.main:app --reload --port 8000
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/chat` | Send a message |
| `DELETE` | `/chat/{session_id}` | Reset a session |
| `GET` | `/health` | Health check |

**Request body for `/chat`:**

```json
{
  "session_id": "user1",
  "message": "Show available 2BHK apartments"
}
```

**Response:**

```json
{
  "session_id": "user1",
  "reply": "Here are the available 2BHK apartments..."
}
```

---

## Testing

Open the interactive docs at:

```
http://localhost:8000/docs
```

Or run the test script:

```bash
python test_chat.py
```

---
