from typing import TypedDict, Annotated, List
import operator
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, END
import json
import os
from dotenv import load_dotenv

load_dotenv()


@tool
def get_company_info(query: str = ""):
    """
    Get information about Fly Your Tech company.
    Use for: services, pricing, contact details, company info.
    """
    company_data = {
        "company_name": "Fly Your Tech",
        "address": "123 Tech Street, Bangalore, India",
        "phone": "+91 9876543210",
        "email": "contact@flyyourtech.com",
        "services": [
            "Web Development",
            "Mobile App Development", 
            "AI/ML Solutions",
            "Cloud Consulting",
            "UI/UX Design"
        ],
        "starting_price": {
            "Web Development": "₹50,000",
            "Mobile App Development": "₹80,000",
            "AI/ML Solutions": "₹1,00,000",
            "Cloud Consulting": "₹30,000/month",
            "UI/UX Design": "₹25,000"
        },
        "about": "Fly Your Tech is a technology solutions provider specializing in modern web, mobile, and AI applications."
    }
    
    if not query:
        return json.dumps(company_data, indent=2)
    
    query_lower = query.lower()
    response = ""
    
    if "address" in query_lower or "location" in query_lower:
        response = f"Address: {company_data['address']}"
    elif "phone" in query_lower or "contact" in query_lower:
        response = f"Phone: {company_data['phone']}"
    elif "email" in query_lower:
        response = f"Email: {company_data['email']}"
    elif "service" in query_lower or "offer" in query_lower:
        services = "\n".join([f"- {service}" for service in company_data['services']])
        response = f"Services offered:\n{services}"
    elif "price" in query_lower or "cost" in query_lower:
        prices = "\n".join([f"- {service}: {price}" for service, price in company_data['starting_price'].items()])
        response = f"Starting prices:\n{prices}"
    elif "about" in query_lower or "company" in query_lower or "who" in query_lower:
        response = company_data['about']
    else:
        response = json.dumps(company_data, indent=2)
    
    return response

@tool
def get_leads(status: str = ""):
    """
    Get customer leads information.
    Use for: checking leads, customer inquiries, lead status.
    """
    leads = [
        {
            "id": 1,
            "name": "John Doe",
            "email": "john@example.com",
            "service": "Web Development",
            "status": "New",
            "date": "2024-01-15"
        },
        {
            "id": 2,
            "name": "Jane Smith",
            "email": "jane@example.com",
            "service": "AI/ML Solutions",
            "status": "Contacted",
            "date": "2024-01-10"
        },
        {
            "id": 3,
            "name": "Robert Johnson",
            "email": "robert@techcorp.com",
            "service": "Cloud Consulting",
            "status": "In Progress",
            "date": "2024-01-05"
        }
    ]
    
    if status:
        filtered = [lead for lead in leads if lead["status"].lower() == status.lower()]
        if filtered:
            return json.dumps(filtered, indent=2)
        return f"No leads found with status: {status}"
    
    return json.dumps(leads, indent=2)

@tool
def schedule_email(to_email: str, subject: str, body: str):
    """
    Schedule an email to be sent.
    Use for: scheduling meetings, sending follow-ups, email communication.
    """
    # Simulate email scheduling
    return f" Email scheduled successfully!\n\nTo: {to_email}\nSubject: {subject}\n\nBody: {body[:100]}..."


class AgentState(TypedDict):
    """State for the chatbot"""
    messages: Annotated[List, operator.add]
    next: str


def create_chatbot_graph():
    """Create a simple LangGraph workflow"""
    
    # Initialize LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-pro",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.3
    )
    
    # Create system prompt
    system_prompt = """You are an AI assistant for 'Fly Your Tech' company.
    You have access to tools but will route manually.
    Always be helpful and professional."""
    
    def router(state: AgentState):
        """Route messages to appropriate handler"""
        last_message = state["messages"][-1]
        user_input = last_message.content.lower()
        
        # Check what tool to use
        if any(word in user_input for word in ["service", "price", "contact", "address", "email", "phone", "company", "about"]):
            # Use company info tool
            result = get_company_info.invoke({"query": user_input})
            return {"messages": [HumanMessage(content=result)], "next": "respond"}
        
        elif any(word in user_input for word in ["lead", "customer", "client", "inquiry"]):
            # Use leads tool
            status = ""
            if "new" in user_input:
                status = "New"
            elif "contacted" in user_input:
                status = "Contacted"
            elif "progress" in user_input:
                status = "In Progress"
            
            result = get_leads.invoke({"status": status})
            return {"messages": [HumanMessage(content=result)], "next": "respond"}
        
        elif any(word in user_input for word in ["schedule", "email", "meeting", "appointment", "send"]):
            # Use schedule tool
            # Extract info from user input (simplified)
            to_email = "contact@example.com"
            subject = "Follow up from Fly Your Tech"
            body = "Thank you for your inquiry!"
            
            if "@" in user_input:
                # Simple email extraction
                import re
                emails = re.findall(r'[\w\.-]+@[\w\.-]+', user_input)
                if emails:
                    to_email = emails[0]
            
            result = schedule_email.invoke({
                "to_email": to_email,
                "subject": subject,
                "body": body
            })
            return {"messages": [HumanMessage(content=result)], "next": "respond"}
        
        else:
            # General conversation - use LLM
            response = llm.invoke([
                SystemMessage(content=system_prompt),
                last_message
            ])
            return {"messages": [response], "next": "end"}
    
    def respond(state: AgentState):
        """Format the response"""
        tool_result = state["messages"][-1].content
        return {"messages": [HumanMessage(content=f"Assistant: {tool_result}")], "next": "end"}
    
    # Build graph
    workflow = StateGraph(AgentState)
    
    workflow.add_node("router", router)
    workflow.add_node("respond", respond)
    
    workflow.set_entry_point("router")
    workflow.add_edge("router", "respond")
    workflow.add_edge("respond", END)
    
    return workflow.compile()


# Initialize graph
try:
    chatbot_graph = create_chatbot_graph()
    GRAPH_AVAILABLE = True
except Exception as e:
    print(f"Failed to create graph: {e}")
    GRAPH_AVAILABLE = False

def process_message(user_input: str):
    """Process user input through chatbot"""
    
    # If graph is not available, use fallback
    if not GRAPH_AVAILABLE or not os.getenv("GOOGLE_API_KEY"):
        return fallback_response(user_input)
    
    try:
        initial_state = {
            "messages": [HumanMessage(content=user_input)],
            "next": ""
        }
        
        result = chatbot_graph.invoke(initial_state)
        
        # Extract response
        if result["messages"]:
            last_msg = result["messages"][-1]
            if hasattr(last_msg, 'content'):
                return last_msg.content
            return str(last_msg)
        
        return "I received your message."
        
    except Exception as e:
        print(f"Graph error: {e}")
        return fallback_response(user_input)

def fallback_response(user_input: str):
    """Fallback response without LangGraph"""
    user_input = user_input.lower()
    
    if any(word in user_input for word in ["service", "price", "contact"]):
        return get_company_info.invoke({"query": user_input})
    elif any(word in user_input for word in ["lead", "customer"]):
        return get_leads.invoke({})
    elif any(word in user_input for word in ["schedule", "email", "meeting"]):
        return schedule_email.invoke({
            "to_email": "user@example.com",
            "subject": "Follow up",
            "body": "Thank you for contacting Fly Your Tech!"
        })
    else:
        return "I can help with: company info, customer leads, or scheduling emails. What would you like to know?"

# Export
__all__ = ['process_message', 'get_company_info', 'get_leads', 'schedule_email']
