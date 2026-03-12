# Research AI Agent

A GenAI-powered research agent that automatically searches the web for the latest information on any topic and drafts a professional email report — all via a single API call.

---

## What It Does

You send a topic (e.g., *"Latest updates in React.js"*), and the agent:
1. Searches the web for recent news/developments (last 6 months)
2. Feeds that research into an LLM
3. Returns a fully formatted, professional email draft — with zero hallucinations (strictly grounded in retrieved data)

---

## Tech Stack

| Layer | Tool/Library |
|---|---|
| API Server | FastAPI |
| Agent Orchestration | LangGraph |
| Web Search | Tavily API |
| LLM | Google Gemini 2.5 Flash (via LangChain) |
| Schema Validation | Pydantic |
| Env Management | python-dotenv |

---

## Project Structure

```
Research-AI Agent/
├── requirements.txt              # All Python dependencies
├── ai_agent/
│   ├── main.py                   # FastAPI server — entry point
│   └── agent_logic/
│       ├── __init__.py
│       ├── search_tool.py        # Tavily web search tool
│       ├── drafter.py            # Gemini LLM email drafter
│       └── llm_chain.py          # LangGraph agent graph (orchestrator)
├── backend/                      # (Planned — Node.js/other backend)
└── frontend/                     # (Planned — UI)
```

---

## How It All Connects

```
User Request (POST /api/research)
        │
        ▼
   main.py  ──── FastAPI receives { "topic": "..." }
        │
        ▼
  llm_chain.py ── build_agent_graph() creates a LangGraph pipeline
        │
        ├──▶ [Node 1: researcher]
        │         └── search_tool.py → search_web(topic)
        │                   └── Tavily API → fetches last 6 months of web results
        │                   └── Returns formatted context string
        │
        └──▶ [Node 2: email_writer]
                  └── drafter.py → draft_email(topic, research_context)
                            └── Gemini 2.5 Flash → generates professional email
                            └── Returns email string

        ▼
   main.py returns JSON response:
   {
     "status": "success",
     "topic": "...",
     "data": "<full email draft>"
   }
```

---

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create a `.env` file in the root
```env
GOOGLE_API_KEY=your_google_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

### 3. Start the server
```bash
cd ai_agent
uvicorn main:app --reload
```

### 4. Test the API
```bash
curl -X POST http://localhost:8000/api/research \
  -H "Content-Type: application/json" \
  -d '{"topic": "Latest AI models 2025"}'
```

Or visit `http://localhost:8000/docs` for the interactive Swagger UI.

---

## API Reference

### `POST /api/research`
| Field | Type | Description |
|---|---|---|
| `topic` | string | The research topic to investigate |

**Response:**
```json
{
  "status": "success",
  "topic": "Latest AI models 2025",
  "data": "Subject: Research Report on ...\n\nDear ..."
}
```

### `GET /`
Health check — returns `{ "status": "Agent is running smoothly!" }`

---

## Agent Flow (LangGraph)

```
START → [researcher] → [email_writer] → END
```

- **State** (`AgentState`): A shared dictionary (`topic`, `research_data`, `final_email`) that travels through all nodes
- Each node reads from state, does its work, and writes back only its output key
- LangGraph ensures nodes run in the defined order

---

## Files Explained

| File | Responsibility |
|---|---|
| `main.py` | Boots FastAPI, defines `/api/research` route, calls `build_agent_graph()` |
| `llm_chain.py` | Defines `AgentState`, two nodes, and wires them into a LangGraph pipeline |
| `search_tool.py` | Calls Tavily API with a date-bounded query, returns a context string |
| `drafter.py` | Uses a strict prompt template + Gemini LLM to generate a grounded email draft |
