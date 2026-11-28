# ✈️ TravelAI — AI Travel Concierge

An AI-powered travel assistant built with **React, FastAPI, LangGraph, LangChain, Gemini, RAG**, and real-world travel APIs.

> **Plan smarter. Travel better. Explore with AI.**

---

## 🌐 Live Demo

| | Link |
|---|---|
| 🚀 Live Application | [https://ai-travel-concierge-2j9wi1e9h-ai-travel4.vercel.app](https://ai-travel-concierge-iota.vercel.app) |
| 📚 API Documentation | https://travelai-backend-wmq4.onrender.com/docs |

---

## 📌 Overview

TravelAI is an intelligent travel concierge that helps users plan and explore trips using AI-powered tools and real-world data. It was built as an 8-week Agentic AI project and upgraded from a Track A to the advanced **Track B** architecture.

## 🚀 Features

| Feature | Description |
|---|---|
| 🤖 **AI Travel Concierge** | Conversational interface; a LangGraph agent automatically picks the right tool for each request |
| 🌦️ **Weather** | Current weather for any destination via a weather API |
| 🔎 **Web Search** | Tourist attractions, places to visit, and destination information |
| 🏨 **Hotel Search** | Accommodation options via StayingAPI |
| 💱 **Currency Conversion** | Live exchange rates via the Frankfurter API |
| 🗺️ **Itinerary Generator** | Day-by-day plans based on destination, number of days, and interests |
| 📄 **RAG Document Q&A** | Upload a PDF and ask questions about it |
| 📜 **Search History** | Previous searches stored in SQLite and shown in the UI |

**Example queries**

- What is the weather in Hyderabad?
- Find hotels in Goa.
- Convert 100 USD to INR.
- What are the best places to visit in Paris?

---

## 🏗️ Architecture

```
                         ┌──────────────────────┐
                         │ React + Vite Frontend│
                         └──────────┬───────────┘
                                    │ REST API
                                    ▼
                         ┌──────────────────────┐
                         │   FastAPI Backend    │
                         └──────────┬───────────┘
                                    │
          ┌─────────────────────────┼─────────────────────────┐
          ▼                         ▼                         ▼
  ┌───────────────┐        ┌────────────────┐        ┌────────────────┐
  │   LangGraph   │        │   Itinerary    │        │  RAG Service   │
  │ Travel Agent  │        │    Service     │        │ (PDF → FAISS)  │
  └───────┬───────┘        └────────────────┘        └────────────────┘
          │
  ┌───────┼─────────┬──────────────┐
  ▼       ▼         ▼              ▼
Weather  Web      Hotel        Currency
 Tool   Search     Tool          Tool
                                         
        All LLM calls → Google Gemini        SQLite → Search History
```

### 📄 RAG Pipeline

```
Upload PDF → Extract Text → Chunk Text → Gemini Embeddings → Store in FAISS
                                                                  │
          Answer ← Gemini LLM ← Retrieve Relevant Context ← Ask Question
```

---

## 🛠️ Tech Stack

| Area | Technologies |
|---|---|
| **Frontend** | React, Vite, JavaScript, Axios, Lucide React, CSS |
| **Backend** | Python, FastAPI, Uvicorn, Pydantic |
| **AI** | Google Gemini, LangChain, LangGraph, RAG, Gemini Embeddings, PyPDF, FAISS, Recursive Character Text Splitter |
| **Database** | SQLite |
| **APIs** | Weather API, Web Search, StayingAPI, Frankfurter Currency API |
| **Deployment** | Vercel (frontend), Render (backend) |
| **Version Control** | Git, GitHub |

---

## 📂 Project Structure

```
ai-travel-concierge/
├── backend/
│   ├── app/
│   │   ├── agents/       └── travel_agent.py
│   │   ├── api/
│   │   ├── database/     └── database.py
│   │   ├── rag/          └── rag.py
│   │   ├── services/     ├── itinerary.py
│   │   │                 └── hotel_api.py
│   │   ├── tools/        ├── travel_tools.py
│   │   │                 └── currency.py
│   │   └── main.py
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/              App.jsx, App.css, api.js, main.jsx
│   ├── public/
│   ├── package.json
│   └── vite.config.js
├── .gitignore
├── README.md
└── LICENSE
```

---

## ⚙️ Local Development Setup

### 1. Clone the repository

```bash
git clone https://github.com/Mithilesh123-mlrit/ai-travel-concierge.git
cd ai-travel-concierge
```

### 2. Backend

```bash
# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Windows PowerShell
# source .venv/bin/activate         # macOS / Linux

# Install dependencies
pip install -r backend/requirements.txt
```

Create `backend/.env`:

```env
GEMINI_API_KEY=your_gemini_api_key
STAYING_API_KEY=your_staying_api_key
```

> ⚠️ Never commit `.env` files or API keys to GitHub.

Run the server:

```bash
uvicorn backend.app.main:app --reload
```

| | URL |
|---|---|
| Backend | http://127.0.0.1:8000 |
| Swagger Docs | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

### 3. Frontend

In a new terminal:

```bash
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Run the app:

```bash
npm run dev
```

Frontend: http://localhost:5173

---

## 🔌 API Endpoints

| Feature | Method | Endpoint |
|---|---|---|
| Travel Agent | POST | `/api/travel` |
| Search History | GET | `/api/history` |
| Itinerary | POST | `/api/itinerary` |
| RAG Upload | POST | `/api/rag/upload` |
| RAG Question | POST | `/api/rag/query` |
| Health Check | GET | `/health` |

**Travel request**

```json
{
  "question": "What is the weather in Hyderabad?"
}
```

**Itinerary request**

```json
{
  "destination": "Goa",
  "days": 3,
  "interests": "beaches, food and sightseeing"
}
```

---

## 🧪 Testing

Backend tests live in `backend/tests/`.

```bash
pytest
```

**Manual checks**

| Feature | Example |
|---|---|
| 🌦️ Weather | What is the weather in Hyderabad? |
| 🔎 Web Search | What are the best places to visit in Paris? |
| 🏨 Hotels | Find hotels in Goa. |
| 💱 Currency | Convert 100 USD to INR. |
| 🗺️ Itinerary | Generate a multi-day itinerary. |
| 📄 RAG | Upload a PDF and ask a question about it. |
| 📜 History | Run a few searches and verify *Recent Searches*. |

---

## ☁️ Deployment

### Backend — Render

| Setting | Value |
|---|---|
| Repository | `Mithilesh123-mlrit/ai-travel-concierge` |
| Branch | `main` |
| Root Directory | `.` |
| Build Command | `pip install -r backend/requirements.txt` |
| Start Command | `uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT` |
| Health Check | `/health` |
| Environment Variables | `GEMINI_API_KEY`, `STAYING_API_KEY` |

### Frontend — Vercel

| Setting | Value |
|---|---|
| Repository | `Mithilesh123-mlrit/ai-travel-concierge` |
| Root Directory | `frontend` |
| Framework | Vite |
| Build Command | `npm run build` |
| Output Directory | `dist` |
| Environment Variable | `VITE_API_URL=https://travelai-backend-wmq4.onrender.com` |

---

## 🔐 Security

- API keys are stored in environment variables only.
- `.env` files are excluded from Git via `.gitignore`.
- Never commit keys to source code, the frontend, README files, screenshots, or public repositories.

---

## 📈 Development Journey

| Weeks | Milestones |
|---|---|
| **1–2** | Created repo and Python environment, learned LangChain, built initial chatbot, added document upload and basic RAG, first deployment |
| **3–4** | Added web search and weather tools, implemented tool calling, error handling, and agent workflow testing |
| **5–6** | Added hotel search, SQLite search history, itinerary generation, input validation, and UI improvements |
| **7–8 (Track B)** | Migrated to FastAPI, introduced LangGraph, modular backend, currency conversion, React + Vite frontend, RAG and history interfaces, dark UI, API docs, deployed to Render and Vercel, tested production communication |

---

## 🎯 Project Goals

Demonstrates practical work with Generative AI, Agentic AI, LangChain, LangGraph, RAG, API integration, FastAPI, React, SQLite, cloud deployment, environment management, Git/GitHub workflow, and production frontend/backend architecture.

## 📚 Key Learning Outcomes

- Building AI agents and tool calling
- LangChain and LangGraph
- Retrieval-Augmented Generation and vector databases
- FastAPI and REST APIs
- React and Vite
- SQLite and API integration
- Environment variables, Git, and GitHub
- Cloud deployment and production debugging

## 🔮 Future Improvements

- ✈️ Flight search integration
- 🏨 Advanced hotel filtering
- 🗺️ Interactive maps
- 📍 Location-based recommendations
- 👤 User authentication
- 💾 Cloud database
- 🧠 Long-term conversational memory
- 📊 User analytics
- 🔔 Travel alerts
- 🗓️ Calendar integration
- 🌍 Multi-language support

---

## 📜 License

This project is intended for educational and portfolio purposes.

---

**TravelAI — AI Travel Concierge** · [GitHub](https://github.com/Mithilesh123-mlrit/ai-travel-concierge)
