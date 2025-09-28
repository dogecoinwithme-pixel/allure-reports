#!/usr/bin/env python3
"""
Email Connection Test for QA Framework
"""

import smtplib
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

def test_email_connection():
    """Test email connection and credentials"""
    
    # Load config
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
    except FileNotFoundError:
        print("❌ config.json not found")
        return False
    
    email_config = config.get('email', {})
    
    print("🔧 Testing Email Configuration...")
    print(f"📧 SMTP Server: {email_config['smtp_server']}")
    print(f"🔌 Port: {email_config['smtp_port']}")
    print(f"👤 Sender: {email_config['sender_email']}")
    print(f"📮 Recipients: {email_config['recipients']}")
    print()
    
    try:
        # Test SMTP connection
        print("🔗 Testing SMTP connection...")
        with smtplib.SMTP(email_config['smtp_server'], email_config['smtp_port']) as server:
            server.starttls()
            print("✅ SMTP connection established")
            
            # Test authentication
            print("🔐 Testing authentication...")
            server.login(email_config['sender_email'], email_config['sender_password'])
            print("✅ Authentication successful")
            
            # Send test email
            print("📧 Sending test email...")
            
            test_msg = MIMEMultipart()
            test_msg['Subject'] = f"🧪 QA Framework Email Test - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            test_msg['From'] = email_config['sender_email']
            
            test_content = f"""
            <html>
            <body>
            <h2>🧪 QA Framework Email Test</h2>
            <p>This is a test email from your Ultimate 5-Tool QA Framework.</p>
            <p><strong>Test Time:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p><strong>Status:</strong> ✅ Email system is working correctly!</p>
            <hr>
            <p>Your QA framework is ready to send test reports.</p>
            </body>
            </html>
            """
            
            html_part = MIMEText(test_content, 'html')
            test_msg.attach(html_part)
            
            # Send to each recipient
            for recipient in email_config['recipients']:
                test_msg['To'] = recipient
                server.sendmail(email_config['sender_email'], [recipient], test_msg.as_string())
                print(f"✅ Test email sent to: {recipient}")
                del test_msg['To']  # Remove To header for next iteration
            
            print("\n🎉 Email test completed successfully!")
            print("📬 Check your inbox for the test email.")
            return True
            
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ Authentication failed: {str(e)}")
        print("💡 Tips:")
        print("   1. Check if sender email and password are correct")
        print("   2. Enable 'Less secure app access' or use App Password")
        print("   3. For Gmail, use App Password instead of regular password")
        return False
        
    except smtplib.SMTPException as e:
        print(f"❌ SMTP error: {str(e)}")
        return False
        
    except Exception as e:
        print(f"❌ Email test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🚀 QA FRAMEWORK EMAIL TEST")
    print("=" * 30)
    
    success = test_email_connection()
    
    if success:
        print("\n✅ EMAIL SYSTEM READY!")
        print("Your QA framework will now send reports successfully.")
    else:
        print("\n❌ EMAIL SYSTEM NEEDS CONFIGURATION")
        print("Please check your email settings in config.json")
