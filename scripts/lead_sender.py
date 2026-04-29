import os
from dotenv import load_dotenv
import requests

load_dotenv()

WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")

leads = [
    {
        "name": "Oleg Smirnoff", 
        "company": "Global Logistics Solutions", 
        "message": "We are looking to automate our customer support for 10 international offices. Budget is around $50k. Can we schedule a demo this week?"
    },
    {
        "name": "Saddam Hussein", 
        "company": "Cyberdyne Systems", 
        "message": "I am a freelance developer. Do you have an affiliate program or a referral fee for bringing new clients to your platform?"
    },
    {
        "name": "John America",
        "company": "Lockheed Martin", 
        "message": "Hello! I am a Junior Python Developer. I saw your platform and I really like it. Are you hiring any interns or junior developers at the moment? I can send my CV."
    },
    {
        "name": "Olexandr Konstyantynisvkiy", 
        "company": "Fast-Food Chain 'MacAs'", 
        "message": "We have 15 points of sale and we want to integrate your API with our CRM to track orders. Is it possible to get a discount for a yearly subscription?"
    },
    {
        "name": "Artem Volkov", 
        "company": "Eco-Friendly Toys Co.", 
        "message": "Hello! We want to implement an AI chatbot to handle basic customer support queries on our website and WhatsApp. We have about 200 inquiries a day. Can you tell us about your pricing and integration options?"
    }
]

def send_leads():
    if not WEBHOOK_URL:
        print("Error: N8N_WEBHOOK_URL not found in .env")
        return

    for lead in leads:
        try:
            res = requests.post(WEBHOOK_URL, json=lead, timeout=10)
            print(f"Sent {lead['name']}, Status: {res.status_code}, Response: {res.text}")
        except requests.exceptions.RequestException as e:
            print(f"Failed to send {lead['name']}: {e}")

if __name__ == "__main__":
    send_leads()