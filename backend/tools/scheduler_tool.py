import json
from datetime import datetime

class EmailSchedulerTool:
    def __init__(self):
        self.scheduled_emails = []
    
    def schedule_email(self, to_email: str, subject: str, body: str):
        """Schedule an email"""
        email_id = len(self.scheduled_emails) + 1
        scheduled_email = {
            "id": email_id,
            "to": to_email,
            "subject": subject,
            "body": body,
            "status": "Scheduled",
            "scheduled_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.scheduled_emails.append(scheduled_email)
        
        return json.dumps({
            "success": True,
            "message": f"Email scheduled successfully (ID: {email_id})",
            "details": scheduled_email
        }, indent=2)
    
    def get_scheduled_emails(self):
        """Get all scheduled emails"""
        return json.dumps(self.scheduled_emails, indent=2)

scheduler_tool = EmailSchedulerTool()
