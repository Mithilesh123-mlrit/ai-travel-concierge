# ✈️ TravelAI — AI Travel Concierge

An AI-powered travel assistant built with **React, FastAPI, LangGraph, LangChain, Claude, Google Gemini, RAG**, and real-world travel data integrations.

> **Plan smarter. Travel better. Explore with AI.**

---

## 🌐 Live Demo

| Resource | Link |
|---|---|
| 🚀 Live Application | [TravelAI](https://ai-travel-concierge-iota.vercel.app) |
| 📚 API Documentation | [FastAPI Swagger Docs](https://travelai-backend-wmq4.onrender.com/docs) |
| ❤️ Backend Health | [Health Check](https://travelai-backend-wmq4.onrender.com/health) |
| 💻 GitHub Repository | [AI Travel Concierge](https://github.com/Mithilesh123-mlrit/ai-travel-concierge) |

---

## 📌 Overview

TravelAI is an intelligent AI-powered travel concierge that helps users plan and explore trips through conversational interactions, AI agents, and travel-related tools.

Developed as an 8-week Agentic AI project, the application evolved from a basic chatbot into an advanced Track B architecture featuring a React frontend, FastAPI backend, LangGraph agent workflow, Claude-powered conversational intelligence, and Gemini-powered Retrieval-Augmented Generation (RAG).

The application integrates travel search tools, weather information, currency conversion, hotel discovery, itinerary generation, and PDF-based question answering.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🤖 **AI Travel Concierge** | Claude-powered conversational travel assistant using LangGraph and LangChain |
| 🌦️ **Weather** | Retrieves current weather information for travel destinations |
| 🔎 **Web Search** | Finds tourist attractions, destinations, and travel information |
| 🏨 **Hotel Search** | Discovers hotel listings through DuckDuckGo web search |
| 💱 **Currency Conversion** | Retrieves exchange rates using the Frankfurter API |
| 🗺️ **Itinerary Generator** | Generates day-by-day travel plans based on destination, duration, and interests |
| 📄 **RAG Document Q&A** | Uploads PDF documents and answers questions using retrieved document context |
| 📜 **Search History** | Stores previous searches using SQLite and displays them in the frontend |

**Example queries**

- What is the weather in Hyderabad?
- Find hotels in Goa for my travel dates.
- Convert 100 USD to INR.
- What are the best places to visit in Paris?
- Create a 3-day itinerary for Kerala.

**Hotel search note:** Hotel results are general web listings, not guaranteed live availability or verified prices for specific dates. Users should confirm details with the booking provider.

---

## 🏗️ System Architecture

```text
                  React + Vite Frontend
                           |
                        REST API
                           |
                    FastAPI Backend
                           |
          +----------------+----------------+
          |                |                |
      LangGraph         Itinerary         RAG Service
     Travel Agent        Service        PDF Processing
          |                                  |
     Claude via                          Gemini LLM
      OmniRoute                         Gemini Embeddings
          |                                  |
    +-----+------+                    FAISS Vector Store
    |     |      |
 Weather Web   Hotel       Currency
 Tool   Search Search       Tool
          |
     DuckDuckGo

              SQLite Database
               Search History
```

### 📄 RAG Pipeline

```text
Upload PDF
    |
Extract Text
    |
Split into Chunks
    |
Gemini Embeddings
    |
FAISS Vector Store
    |
Retrieve Relevant Context
    |
Gemini LLM
    |
Generate Document-Based Answer
```

### 🤖 AI Model Integration

| Component | Model / Technology | Purpose |
|---|---|---|
| Travel Agent | Claude via OmniRoute | Conversational travel planning and agent reasoning |
| Agent Framework | LangGraph + LangChain | Agent workflow and tool integration |
| RAG Language Model | Google Gemini | Answers questions using uploaded PDF context |
| Embeddings | Gemini Embedding | Converts document chunks into vector embeddings |
| Vector Database | FAISS | Stores and retrieves relevant document chunks |

---

## 🛠️ Tech Stack

| Area | Technologies |
|---|---|
| **Frontend** | React, Vite, JavaScript, Axios, Lucide React, CSS |
| **Backend** | Python, FastAPI, Uvicorn, Pydantic |
| **AI Models** | Claude via OmniRoute, Google Gemini |
| **AI Frameworks** | LangChain, LangGraph |
| **RAG** | Gemini Embeddings, PyPDF, FAISS, Recursive Character Text Splitter |
| **Database** | SQLite |
| **Travel Integrations** | Weather API, DuckDuckGo Search, Frankfurter Currency API |
| **Deployment** | Vercel, Render |
| **Testing** | Python, Requests, CSV-based evaluation |
| **Version Control** | Git, GitHub |

---

## 📂 Project Structure

```text
ai-travel-concierge/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   └── travel_agent.py
│   │   ├── database/
│   │   ├── rag/
│   │   │   └── rag.py
│   │   ├── services/
│   │   │   └── itinerary.py
│   │   ├── tools/
│   │   │   ├── travel_tools.py
│   │   │   └── currency.py
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── api.js
│   │   └── main.jsx
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── test/
│   ├── ai_accuracy_test.py
│   ├── performance_test.py
│   ├── rag_evaluation.py
│   └── results/
│       ├── accuracy_report.md
│       └── performance_report.md
│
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

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

### 3. Configure Environment Variables

Create a `backend/.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
ANTHROPIC_API_KEY=your_omniroute_api_key
OMNIROUTE_BASE_URL=http://localhost:20128/v1
```

The `ANTHROPIC_API_KEY` environment variable in this project is used to hold the OmniRoute API key. The application connects to Claude through the OmniRoute OpenAI-compatible endpoint.

Make sure the OmniRoute gateway is running and the configured Claude model is available.

**Security:** Never commit `.env` files, API keys, or private credentials to GitHub.

### 4. Start the Backend

From the project root:

```bash
uvicorn backend.app.main:app --reload
```

Backend URLs:

| Service | URL |
|---|---|
| Backend | http://127.0.0.1:8000 |
| Swagger Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

### 5. Frontend Setup

Open a separate terminal:

```bash
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend:

```text
http://localhost:5173
```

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

**Example travel request**

```json
{
  "question": "What is the weather in Hyderabad?"
}
```

**Example itinerary request**

```json
{
  "destination": "Goa",
  "days": 3,
  "interests": "beaches, food and sightseeing"
}
```

---

## 🧪 Testing and Evaluation

TravelAI includes separate testing scripts for AI response evaluation, RAG evaluation, and API performance measurement.

### Automated Testing

| Test File | Purpose |
|---|---|
| `test/ai_accuracy_test.py` | Evaluates AI responses against expected keywords |
| `test/performance_test.py` | Measures API response times and request success rate |
| `test/rag_evaluation.py` | Evaluates document retrieval and RAG responses |

### 📊 AI Accuracy Evaluation

The Claude-powered TravelAI assistant was evaluated using a 10-question automated test suite.

| Metric | Result |
|---|---:|
| Total questions | 10 |
| Correct keyword matches | 9 |
| Incorrect/failed matches | 1 |
| Keyword-match accuracy | **90%** |

**Evaluation method:**

- Submitted general knowledge and travel-related questions.
- Compared generated responses against predefined expected keywords.
- Calculated the percentage of matching responses.

**Note:** The 90% result represents keyword-match accuracy, not independently verified factual accuracy.

### ⚡ API Performance Evaluation

The deployed TravelAI backend was tested using 20 sequential API requests.

| Metric | Result |
|---|---:|
| Total requests | 20 |
| Successful requests | 20 |
| Failed requests | 0 |
| API success rate | **100%** |
| Average response time | **15.72 seconds** |
| Median response time | 16.44 seconds |
| P95 response time | 20.60 seconds |
| Minimum response time | 9.54 seconds |
| Maximum response time | 20.89 seconds |

**Testing methodology:**

- Sent 20 sequential requests to the deployed API.
- Measured end-to-end API response time.
- Recorded successful and failed requests.
- Calculated average, median, and P95 response-time metrics.

**Note:** This was a sequential performance test, not a concurrent load or stress test.

### 📁 Test Reports

Detailed evaluation reports are available in:

```text
test/results/
├── accuracy_report.md
└── performance_report.md
```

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

Configure the required environment variables in Render, including:

- `GEMINI_API_KEY`
- `ANTHROPIC_API_KEY`
- `OMNIROUTE_BASE_URL`

The OmniRoute endpoint must be reachable from the deployed backend. The gateway must remain available for Claude-powered requests.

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

- API keys are stored in environment variables.
- `.env` files are excluded from Git.
- Sensitive credentials are not included in frontend source code.
- API credentials should never be committed to public repositories.

---

## 📈 Development Journey

| Weeks | Milestones |
|---|---|
| **1–2** | Created the repository and Python environment, learned LangChain, built the initial chatbot, implemented document upload and basic RAG, and completed the first deployment. |
| **3–4** | Integrated web search and weather tools, implemented tool calling, error handling, and agent workflow testing. |
| **5–6** | Added hotel discovery, SQLite search history, itinerary generation, input validation, and frontend improvements. |
| **7–8 — Track B** | Migrated to FastAPI, introduced LangGraph, integrated Claude through OmniRoute, developed the React + Vite frontend, maintained Gemini-powered RAG, integrated currency conversion, deployed to Render and Vercel, and implemented automated testing and evaluation. |

---

## 🎯 Project Goals

Demonstrate practical implementation of:

- Generative AI and Agentic AI
- LangChain and LangGraph agent workflows
- Claude and Gemini model integration
- Retrieval-Augmented Generation
- Vector databases and semantic retrieval
- REST API development using FastAPI
- Frontend development using React
- Third-party API integration
- Cloud deployment and production debugging
- Automated testing and performance evaluation

---

## 📚 Key Learning Outcomes

- Building AI agents and integrating tools.
- Implementing LangChain and LangGraph workflows.
- Integrating multiple LLM providers.
- Building document-based RAG applications.
- Developing REST APIs with FastAPI.
- Creating interactive interfaces using React and Vite.
- Integrating SQLite and external APIs.
- Managing environment variables and application configuration.
- Deploying and debugging cloud applications.
- Evaluating AI responses and measuring API performance.

---

## 🔮 Future Improvements

- ✈️ Flight search integration
- 🏨 Advanced hotel filtering and verified availability
- 🗺️ Interactive maps and route planning
- 📍 Location-based recommendations
- 👤 User authentication
- 💾 Cloud database integration
- 🧠 Long-term conversational memory
- 📊 User analytics and dashboards
- 🔔 Travel alerts
- 🗓️ Calendar integration
- 🌍 Multi-language support

---

## 📜 License

This project is intended for educational and portfolio purposes.

---

**TravelAI — AI Travel Concierge**

[GitHub Repository](https://github.com/Mithilesh123-mlrit/ai-travel-concierge) · [Live Application](https://ai-travel-concierge-iota.vercel.app)
