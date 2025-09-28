#!/usr/bin/env python3
"""
📧 EMAIL SENDER FOR QA RESULTS
Send the QA framework results to edslawn93@gmail.com
"""

import smtplib
import ssl
from email.mime.text import MimeText
from email.mime.multipart import MimeMultipart
from email.mime.base import MimeBase
from email import encoders
from datetime import datetime
import os
import json

def send_qa_results_email():
    """Send QA results email"""
    
    # Email configuration
    smtp_server = "smtp.gmail.com"
    port = 587
    sender_email = "dogecoinwithme@gmail.com"
    password = "lvoz gyjh zuab dsya"
    receiver_email = "edslawn93@gmail.com"
    
    # Load latest results
    json_files = [f for f in os.listdir('.') if f.startswith('qa_results_') and f.endswith('.json')]
    if json_files:
        latest_json = sorted(json_files)[-1]
        with open(latest_json, 'r', encoding='utf-8') as f:
            results = json.load(f)
    else:
        results = {'error': 'No results found'}
    
    # Load email content
    email_files = [f for f in os.listdir('.') if f.startswith('email_results_') and f.endswith('.txt')]
    if email_files:
        latest_email = sorted(email_files)[-1]
        with open(latest_email, 'r', encoding='utf-8') as f:
            email_body = f.read()
    else:
        email_body = "QA Framework results attached"
    
    # Create message
    message = MimeMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = f"🔴 LIVE QA Framework Results - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    
    # Add body to email
    message.attach(MimeText(email_body, "plain"))
    
    # Attach HTML dashboard if exists
    if os.path.exists('live_qa_dashboard.html'):
        with open('live_qa_dashboard.html', 'rb') as attachment:
            part = MimeBase('application', 'octet-stream')
            part.set_payload(attachment.read())
        
        encoders.encode_base64(part)
        part.add_header(
            'Content-Disposition',
            f'attachment; filename= live_qa_dashboard.html',
        )
        message.attach(part)
    
    # Attach JSON results if exists
    if json_files:
        with open(latest_json, 'rb') as attachment:
            part = MimeBase('application', 'octet-stream')
            part.set_payload(attachment.read())
        
        encoders.encode_base64(part)
        part.add_header(
            'Content-Disposition',
            f'attachment; filename= {latest_json}',
        )
        message.attach(part)
    
    try:
        # Create SMTP session
        server = smtplib.SMTP(smtp_server, port)
        server.starttls()  # Enable security
        server.login(sender_email, password)
        
        # Send email
        text = message.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()
        
        print(f"📧 SUCCESS: Email sent to {receiver_email}")
        print(f"📊 Dashboard attached: live_qa_dashboard.html")
        print(f"📁 Results attached: {latest_json if json_files else 'None'}")
        return True
        
    except Exception as e:
        print(f"❌ Email sending failed: {e}")
        return False

if __name__ == "__main__":
    print("📧 SENDING QA RESULTS EMAIL...")
    print("=" * 40)
    success = send_qa_results_email()
    if success:
        print("✅ MISSION ACCOMPLISHED - EMAIL SENT!")
    else:
        print("❌ EMAIL SENDING FAILED")
