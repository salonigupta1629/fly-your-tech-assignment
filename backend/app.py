from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

app = FastAPI(title="Fly Your Tech Chatbot API", version="1.0.0")

# Allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "message": "Fly Your Tech Backend is running!",
        "endpoints": {
            "GET /": "This info",
            "GET /health": "Health check",
            "POST /chat": "Chat endpoint",
            "GET /company-info": "Get company information",
            "GET /leads": "Get all leads",
            "GET /tools": "List available tools"
        }
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "Fly Your Tech Chatbot",
        "version": "1.0.0"
    }

@app.get("/company-info")
def get_company_info():
    """Get company information directly"""
    try:
        from tools.knowledge_tool import knowledge_tool
        info = json.loads(knowledge_tool.get_info())
        return {
            "company": info.get("company_name", "Fly Your Tech"),
            "services": info.get("services", []),
            "contact": {
                "email": info.get("email"),
                "phone": info.get("phone"),
                "address": info.get("address")
            }
        }
    except Exception as e:
        return {"error": str(e), "fallback": "Company info not available"}

@app.get("/leads")
def get_leads_endpoint():
    """Get leads directly"""
    try:
        from tools.lead_tool import lead_tool
        leads = json.loads(lead_tool.get_all_leads())
        return {"leads": leads}
    except Exception as e:
        return {"error": str(e), "fallback": "Leads not available"}

@app.get("/tools")
def list_tools():
    """List available tools"""
    return {
        "tools": [
            {
                "name": "get_company_info",
                "description": "Get company information, services, pricing, contact details",
                "trigger_keywords": ["service", "price", "contact", "address", "company"]
            },
            {
                "name": "get_leads", 
                "description": "Get customer leads information",
                "trigger_keywords": ["lead", "customer", "client", "inquiry"]
            },
            {
                "name": "schedule_email",
                "description": "Schedule emails and meetings",
                "trigger_keywords": ["schedule", "email", "meeting", "appointment"]
            }
        ]
    }

# Try to import and use LangGraph, fallback if not available
try:
    # Check API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "your_actual_key_here":
        print("=" * 60)
        print("WARNING: GOOGLE_API_KEY not set or using placeholder!")
        print("Using fallback mode without LLM.")
        print("=" * 60)
        raise ImportError("API key not configured")
    
    from chatbot.graph import process_message
    print("✓ LangGraph chatbot loaded successfully!")
    
    @app.post("/chat")
    async def chat_endpoint(request: ChatRequest):
        """Main chat endpoint with LangGraph"""
        try:
            response = process_message(request.message)
            return {"response": response}
        except Exception as e:
            print(f"Chat error: {e}")
            return {"response": f"I can help with: company info, customer leads, or scheduling emails."}
            
except ImportError as e:
    print(f"LangGraph not available: {e}")
    print("Using simple fallback mode...")
    
    @app.post("/chat")
    async def chat_endpoint(request: ChatRequest):
        """Fallback chat endpoint without LangGraph"""
        message = request.message.lower()
        
        if any(word in message for word in ["service", "price", "contact", "address", "email", "phone"]):
            response = """**Company Information:**
            - Name: Fly Your Tech
            - Services: Web Development, Mobile Apps, AI/ML, Cloud Consulting, UI/UX Design
            - Pricing: Starting from ₹50,000
            - Contact: contact@flyyourtech.com, +91 9876543210
            - Address: 123 Tech Street, Bangalore"""
            
        elif any(word in message for word in ["lead", "customer", "client"]):
            response = """**Current Leads:**
            1. John Doe - Web Development - New
            2. Jane Smith - AI/ML Solutions - Contacted  
            3. Robert Johnson - Cloud Consulting - In Progress
            4. Sarah Williams - Mobile App Development - Closed"""
            
        elif any(word in message for word in ["schedule", "email", "meeting"]):
            response = """**Email Scheduling:**
            I can schedule emails for you. Please provide:
            - Recipient email address
            - Subject line
            - Message body
            
            Example: "Schedule email to john@example.com with subject 'Follow Up' and body 'Thank you for your inquiry'"""
            
        else:
            response = """I can help you with:
            1. **Company Information** - Services, pricing, contact details
            2. **Lead Management** - View customer leads and inquiries  
            3. **Email Scheduling** - Schedule meetings and follow-ups
            
            What would you like to know about?"""
        
        return {"response": response}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
