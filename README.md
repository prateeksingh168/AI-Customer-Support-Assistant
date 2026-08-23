# AI Customer Support Assistant

An AI-powered customer support system designed for e-commerce businesses. The application helps customers get quick answers, check order details, register complaints, and connect with human support when required.

---

## 🎯 Problem Statement

Build an AI Customer Support Assistant that can understand customer queries, retrieve business information, perform basic support tasks, and escalate unresolved issues to human staff.

---

## 🚀 Key Features

- 💬 AI-powered customer chat
- 📦 Order status checking
- 🔄 Return and refund assistance
- 📋 Complaint registration
- 👤 Human support escalation
- 📚 Knowledge-base / RAG-based FAQ responses
- 🛡️ Basic prompt-injection protection
- 🧠 Multi-turn conversation support
- 📊 Customer sentiment section
- 📈 Order tracking dashboard
- ⚙️ Admin dashboard
- 🔄 n8n automation workflows
- 🔌 Backend REST APIs
- 🌐 React-based web interface

---

## 🏗️ Project Architecture

```text
Customer
    │
    ▼
React Frontend
    │
    ├── Chat Interface
    ├── Order Tracking
    ├── Complaint
    └── Admin Dashboard
    │
    ▼
FastAPI Backend
    │
    ├── Orders API
    ├── Products API
    ├── Complaints API
    └── Escalation API
    │
    ▼
AI Support Layer
    │
    ├── Intent Detection
    ├── RAG Knowledge Retrieval
    ├── LLM Response Generation
    ├── Session Memory
    └── Guardrails
    │
    ├───────────────┐
    ▼               ▼
Database         n8n Automation
    │               │
    └───────┬───────┘
            ▼
      Human Support
📁 Project Structure
AI-Customer-Support-Assistant/
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── backend/
│   ├── routes/
│   │   ├── complaints.py
│   │   ├── escalate.py
│   │   ├── orders.py
│   │   └── products.py
│   ├── main.py
│   ├── models.py
│   └── requirements.txt
│
├── ai/
│   ├── eval/
│   │   └── test_cases.py
│   ├── knowledge/
│   │   ├── faqs.md
│   │   ├── policies.md
│   │   └── products.md
│   ├── models/
│   │   └── llm_config.py
│   ├── prompts/
│   │   ├── guardrails.py
│   │   └── system_prompts.py
│   ├── agent.py
│   ├── main.py
│   ├── rag_engine.py
│   ├── support_tools.py
│   └── requirements.txt
│
├── automation/
│   ├── get_customer.json
│   └── get_order_status.json
│
├── database/
│   └── schema.sql
│
├── docs/
├── tests/
├── .gitignore
├── README.md
└── requirements.txt
🛠️ Technology Stack
Frontend
React
Vite
JavaScript
CSS
Backend
Python
FastAPI
Uvicorn
Pydantic
AI Layer
Large Language Model (LLM)
Groq
Lightweight RAG
Rule-based intent detection
Conversation/session memory
Prompt guardrails
Database
SQL-based database schema
Backend data models and APIs
Automation
n8n
JSON-based automation workflows
Development Tools
Visual Studio Code
Git
GitHub
PowerShell
🤖 AI Capabilities

The AI assistant supports multiple customer intents including:

Greetings
Order tracking
Return/refund requests
Complaints
Frequently asked questions
Discount-related requests
Human escalation
Unknown or unsupported requests

The assistant also uses rule-based intent detection before processing the request.

📚 RAG Knowledge Base

The project contains a lightweight knowledge base for retrieving relevant business information.

Knowledge sources include:

ai/knowledge/
├── faqs.md
├── policies.md
└── products.md

The retrieved context is passed to the language model to generate a relevant customer response.

🛡️ Safety & Guardrails

The assistant includes basic protection against requests for internal system information and prompt-injection attempts.

Examples include requests such as:

System prompt disclosure
Developer instructions
Instruction override attempts
Jailbreak-style requests

The assistant responds safely instead of exposing internal instructions.

🔄 Conversation Flow
Customer Message
       ↓
Intent Detection
       ↓
Identify Request Type
       ↓
┌─────────────────────────────┐
│ Order / FAQ / Complaint /   │
│ Return / Escalation / etc.  │
└─────────────────────────────┘
       ↓
Business Tool / RAG / LLM
       ↓
Generate Response
       ↓
Customer

The system also maintains basic session state to support multi-turn conversations.

🔌 Backend API Modules

The backend provides APIs for:

Orders
Products
Complaints
Escalation
Health/status monitoring

FastAPI documentation can be accessed locally when the backend is running.

🔄 Automation

The project includes n8n workflow definitions for automation-related operations.

automation/
├── get_customer.json
└── get_order_status.json

These workflows can be extended for customer lookup, order processing, notifications, and other support automation.

🧪 Evaluation

The project includes an evaluation test suite:

ai/eval/test_cases.py

The evaluation covers:

Health check
Greeting detection
Order status
Missing order ID
Return/refund
Complaints
FAQ/RAG responses
Human escalation
Unknown orders
Discount requests
Prompt-injection protection
Multi-turn conversations
▶️ Running the Project
1. Start the AI Service
cd "C:\Users\prate\Downloads\AI-Customer-Support-Assistant\AI-Customer-Support-Assistant\ai"

Activate the virtual environment if required:

.\venv\Scripts\Activate.ps1

Start the AI service:

uvicorn main:app --reload --port 8001
2. Start the Backend

Open another terminal:

cd "C:\Users\prate\Downloads\AI-Customer-Support-Assistant\AI-Customer-Support-Assistant\backend"

Run:

uvicorn main:app --reload

Backend:

http://127.0.0.1:8000
3. Start the Frontend

Open another terminal:

cd "C:\Users\prate\Downloads\AI-Customer-Support-Assistant\AI-Customer-Support-Assistant\frontend"

Run:

npm run dev

Frontend:

http://localhost:5173
👥 Team Workflow

The project follows a Git/GitHub-based collaboration workflow.

main
 │
 ├── feature/ai
 ├── frontend-updates
 ├── backend-arin
 └── other feature branches

Recommended workflow:

Create Branch
      ↓
Develop Feature
      ↓
Commit Changes
      ↓
Push Branch
      ↓
Create Pull Request
      ↓
Code Review
      ↓
Merge into main

Direct development on the main branch should be avoided whenever possible.

🔮 Future Scope

The project can be extended with:

WhatsApp customer support
Email integration
Voice-based customer support
Advanced RAG pipelines
Vector database integration
Customer authentication
Real-time notifications
Advanced analytics
Agentic AI workflows
CRM integration
Multilingual customer support
🎯 Project Goal

The goal of this project is to build a practical AI-powered customer support solution that:

Reduces repetitive customer support work
Provides faster responses
Automates basic support operations
Retrieves accurate business information
Supports human escalation
Improves the overall customer experience
