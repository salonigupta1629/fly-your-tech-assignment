import json

class LeadManagementTool:
    def __init__(self):
        self.leads = [
            {
                "id": 1,
                "name": "John Doe",
                "email": "john@example.com",
                "service": "Web Development",
                "status": "New",
                "date": "2024-01-15",
                "budget": "₹75,000"
            },
            {
                "id": 2,
                "name": "Jane Smith",
                "email": "jane@example.com",
                "service": "AI/ML Solutions",
                "status": "Contacted",
                "date": "2024-01-10",
                "budget": "₹1,50,000"
            },
            {
                "id": 3,
                "name": "Robert Johnson",
                "email": "robert@techcorp.com",
                "service": "Cloud Consulting",
                "status": "In Progress",
                "date": "2024-01-05",
                "budget": "₹40,000/month"
            },
            {
                "id": 4,
                "name": "Sarah Williams",
                "email": "sarah@startup.io",
                "service": "Mobile App Development",
                "status": "Closed",
                "date": "2023-12-20",
                "budget": "₹95,000"
            }
        ]
    
    def get_all_leads(self):
        """Get all leads"""
        return json.dumps(self.leads, indent=2)
    
    def get_lead_by_id(self, lead_id: int):
        """Get a specific lead by ID"""
        for lead in self.leads:
            if lead["id"] == lead_id:
                return json.dumps(lead, indent=2)
        return f"No lead found with ID {lead_id}"
    
    def get_leads_by_status(self, status: str):
        """Get leads by status"""
        filtered = [lead for lead in self.leads if lead["status"].lower() == status.lower()]
        return json.dumps(filtered, indent=2)

lead_tool = LeadManagementTool()
