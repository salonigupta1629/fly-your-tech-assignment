import json

class KnowledgeBaseTool:
    def __init__(self):
        self.data = {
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
    
    def get_info(self, query: str = ""):
        """Get company information based on query"""
        if not query:
            return json.dumps(self.data, indent=2)
        
        query_lower = query.lower()
        
        if "address" in query_lower or "location" in query_lower:
            return f"Address: {self.data['address']}"
        elif "phone" in query_lower or "contact" in query_lower or "number" in query_lower:
            return f"Phone: {self.data['phone']}"
        elif "email" in query_lower:
            return f"Email: {self.data['email']}"
        elif "service" in query_lower or "offer" in query_lower:
            services = "\n".join([f"- {service}" for service in self.data['services']])
            return f"Services offered:\n{services}"
        elif "price" in query_lower or "cost" in query_lower:
            prices = "\n".join([f"- {service}: {price}" for service, price in self.data['starting_price'].items()])
            return f"Starting prices:\n{prices}"
        elif "about" in query_lower or "company" in query_lower:
            return f"{self.data['about']}"
        else:
            return json.dumps(self.data, indent=2)

knowledge_tool = KnowledgeBaseTool()
