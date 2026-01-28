#  Fly Your Tech - AI Chatbot Assignment

##  Assignment Overview
A full-stack AI-powered chatbot with tool calling for "Fly Your Tech" company. Demonstrates Gen AI integration using LangChain and LangGraph for automatic tool selection based on user intent.

##  Features Implemented
-  **AI Chatbot** with LangChain/LangGraph tool calling
-  **3 Tools**: Knowledge Base, Lead Management, Email Scheduling
-  **Automatic Tool Selection** based on user queries
-  **Backend**: Python + FastAPI + Gemini API
-  **Frontend**: React.js with modern chat interface
-  **Real-time Communication** between frontend and backend

##  Tech Stack
- **Backend**: Python 3.12, FastAPI, LangChain, LangGraph
- **Frontend**: React.js, Axios, Vite
- **AI**: Google Gemini API (gemini-pro model)
- **Tools**: Custom implementations with JSON data

##  Demo Video
Watch the complete working demonstration on Loom:
[![Loom Demo](https://img.shields.io/badge/LOOM-DEMO-665df5)](https://www.loom.com/share/b8f72400c41b427aba641f5b02b819f2)

The demo shows:
1. Project structure and setup
2. All 3 tools in action
3. LangGraph tool calling
4. Frontend-backend integration
5. Complete workflow demonstration

## GitHub Repository
Find the complete source code on GitHub:
[![GitHub](https://img.shields.io/badge/GITHUB-REPO-24292e)](https://github.com/salonigupta1629/fly-your-tech-assignment.git)


##  Project Structure

fly-your-tech-assignment/
├── backend/
│ ├── app.py # FastAPI application
│ ├── requirements.txt # Python dependencies
│ ├── .env # Environment variables (API keys)
│ ├── .gitignore # Git ignore file
│ ├── chatbot/
│ │ └── graph.py # LangGraph workflow implementation
│ └── tools/ # All 3 tools
│ ├── knowledge_tool.py # Company info tool
│ ├── lead_tool.py # Lead management tool
│ └── scheduler_tool.py # Email scheduling tool
└── frontend/
├── src/
│ ├── App.jsx # Main React component
│ ├── App.css # Styling
│ ├── main.jsx # Entry point
│ └── components/
│ └── ChatInterface.jsx # Chat component
├── package.json # Frontend dependencies
└── vite.config.js # Vite configuration


## Quick Start

### 1. Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Add your Gemini API key
echo "GOOGLE_API_KEY=your_key_here" > .env

# Start backend server
python3 -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload

```
### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev


## Submission Details
- **Submitted via**: Google Form - Fly Your Tech Assignment
- **Submitted by**: Saloni Gupta
- **Evaluation Criteria**: All requirements successfully implemented

```
### Author
Saloni Gupta
- **Submission Links**: 
  - Loom Video: https://www.loom.com/share/b8f72400c41b427aba641f5b02b819f2
  - GitHub Repo: https://github.com/salonigupta1629/fly-your-tech-assignment.git