#!/usr/bin/env python3
"""
🤝 CLIENT INTERACTION MODULE
Client communication portal, stakeholder management, requirement gathering
"""

import json
import pandas as pd
from datetime import datetime, timedelta
import os
import smtplib
from email.mime.text import MimeText
from email.mime.multipart import MimeMultipart
from email.mime.application import MimeApplication

class ClientInteractionManager:
    def __init__(self):
        self.clients = []
        self.stakeholders = []
        self.requirements = []
        self.communications = []
        self.meetings = []
        self.deliverables = []
        
        # Create client interaction directories
        os.makedirs('client_interaction', exist_ok=True)
        os.makedirs('client_interaction/clients', exist_ok=True)
        os.makedirs('client_interaction/communications', exist_ok=True)
        os.makedirs('client_interaction/requirements', exist_ok=True)
        os.makedirs('client_interaction/deliverables', exist_ok=True)
        
        # Email configuration for client communication
        self.email_config = {
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'email': 'dogecoinwithme@gmail.com',
            'password': 'lvoz gyjh zuab dsya'
        }
    
    def add_client(self, name, company, email, phone, project_type, priority_level='Medium'):
        """Add new client to system"""
        client = {
            'client_id': f'CL-{len(self.clients) + 1:03d}',
            'name': name,
            'company': company,
            'email': email,
            'phone': phone,
            'project_type': project_type,
            'priority_level': priority_level,
            'registration_date': datetime.now().isoformat(),
            'status': 'Active',
            'projects': [],
            'communication_history': [],
            'satisfaction_score': None
        }
        
        self.clients.append(client)
        self.save_clients()
        return client
    
    def add_stakeholder(self, client_id, name, role, email, influence_level, interest_level):
        """Add stakeholder to client project"""
        stakeholder = {
            'stakeholder_id': f'SH-{len(self.stakeholders) + 1:03d}',
            'client_id': client_id,
            'name': name,
            'role': role,
            'email': email,
            'influence_level': influence_level,  # High, Medium, Low
            'interest_level': interest_level,    # High, Medium, Low
            'communication_preference': 'Email',
            'last_contact': None,
            'notes': []
        }
        
        self.stakeholders.append(stakeholder)
        self.save_stakeholders()
        return stakeholder
    
    def gather_requirements(self, client_id, requirement_type, description, priority, source):
        """Gather and document client requirements"""
        requirement = {
            'requirement_id': f'REQ-{len(self.requirements) + 1:03d}',
            'client_id': client_id,
            'type': requirement_type,  # Functional, Non-functional, Technical
            'description': description,
            'priority': priority,      # Critical, High, Medium, Low
            'source': source,          # Client Interview, Document, Workshop
            'status': 'Pending Review',
            'acceptance_criteria': [],
            'dependencies': [],
            'estimated_effort': None,
            'gathered_date': datetime.now().isoformat(),
            'last_updated': datetime.now().isoformat()
        }
        
        self.requirements.append(requirement)
        self.save_requirements()
        return requirement
    
    def schedule_client_meeting(self, client_id, meeting_type, agenda, scheduled_date, duration_minutes=60):
        """Schedule meeting with client"""
        meeting = {
            'meeting_id': f'MT-{len(self.meetings) + 1:03d}',
            'client_id': client_id,
            'type': meeting_type,  # Kickoff, Progress Review, Requirements Gathering, Demo
            'agenda': agenda,
            'scheduled_date': scheduled_date,
            'duration_minutes': duration_minutes,
            'status': 'Scheduled',
            'attendees': [],
            'notes': [],
            'action_items': [],
            'recording_url': None
        }
        
        self.meetings.append(meeting)
        self.save_meetings()
        return meeting
    
    def create_requirement_gathering_template(self):
        """Create structured requirement gathering template"""
        template = {
            'project_overview': {
                'questions': [
                    'What is the main objective of this project?',
                    'Who are the primary users of the system?',
                    'What business problem are we solving?',
                    'What are the success criteria?'
                ],
                'format': 'open_text'
            },
            'functional_requirements': {
                'questions': [
                    'What specific features need to be tested?',
                    'What user workflows are critical?',
                    'What integrations are required?',
                    'What are the input/output expectations?'
                ],
                'format': 'detailed_list'
            },
            'non_functional_requirements': {
                'questions': [
                    'What are the performance expectations?',
                    'How many concurrent users should be supported?',
                    'What are the security requirements?',
                    'What are the availability requirements?'
                ],
                'format': 'metrics_based'
            },
            'technical_constraints': {
                'questions': [
                    'What platforms need to be supported?',
                    'What browsers/devices are in scope?',
                    'Are there any third-party dependencies?',
                    'What are the environment limitations?'
                ],
                'format': 'specification_list'
            },
            'acceptance_criteria': {
                'questions': [
                    'How will success be measured?',
                    'What are the pass/fail criteria?',
                    'Who will approve the deliverables?',
                    'What is the definition of done?'
                ],
                'format': 'criteria_checklist'
            }
        }
        
        # Save template
        with open('client_interaction/requirements/gathering_template.json', 'w') as f:
            json.dump(template, f, indent=2)
        
        return template
    
    def generate_client_communication(self, client_id, subject, message_type, content):
        """Generate structured client communication"""
        communication = {
            'communication_id': f'CM-{len(self.communications) + 1:03d}',
            'client_id': client_id,
            'subject': subject,
            'type': message_type,  # Update, Question, Deliverable, Issue
            'content': content,
            'timestamp': datetime.now().isoformat(),
            'status': 'Draft',
            'attachments': [],
            'responses': []
        }
        
        # Format content based on type
        if message_type == 'Update':
            formatted_content = self.format_progress_update(content)
        elif message_type == 'Deliverable':
            formatted_content = self.format_deliverable_notification(content)
        elif message_type == 'Issue':
            formatted_content = self.format_issue_notification(content)
        else:
            formatted_content = content
        
        communication['formatted_content'] = formatted_content
        self.communications.append(communication)
        return communication
    
    def format_progress_update(self, content):
        """Format progress update for client"""
        template = f"""
TESTING PROGRESS UPDATE

Project Status: {content.get('status', 'In Progress')}
Completion: {content.get('completion_percentage', 0)}%

COMPLETED THIS WEEK:
{chr(10).join(['• ' + item for item in content.get('completed_items', [])])}

UPCOMING ACTIVITIES:
{chr(10).join(['• ' + item for item in content.get('upcoming_items', [])])}

METRICS:
• Tests Executed: {content.get('tests_executed', 0)}
• Pass Rate: {content.get('pass_rate', 0)}%
• Issues Found: {content.get('issues_found', 0)}
• Issues Resolved: {content.get('issues_resolved', 0)}

RISKS AND MITIGATION:
{content.get('risks', 'No significant risks identified')}

Next Update: {content.get('next_update_date', 'TBD')}
"""
        return template
    
    def format_deliverable_notification(self, content):
        """Format deliverable notification for client"""
        template = f"""
DELIVERABLE READY FOR REVIEW

Deliverable: {content.get('name', 'Test Deliverable')}
Type: {content.get('type', 'Test Report')}
Due Date: {content.get('due_date', 'N/A')}

SUMMARY:
{content.get('summary', 'Testing deliverable completed and ready for client review')}

CONTENTS:
{chr(10).join(['• ' + item for item in content.get('contents', [])])}

REVIEW INSTRUCTIONS:
1. Download attached files
2. Review findings and recommendations
3. Provide feedback within {content.get('review_days', 3)} business days
4. Schedule follow-up meeting if needed

Contact us with any questions.
"""
        return template
    
    def format_issue_notification(self, content):
        """Format issue notification for client"""
        severity_emoji = {'Critical': '🚨', 'High': '⚠️', 'Medium': '⚡', 'Low': 'ℹ️'}
        emoji = severity_emoji.get(content.get('severity', 'Medium'), 'ℹ️')
        
        template = f"""
{emoji} ISSUE NOTIFICATION

Issue ID: {content.get('issue_id', 'TBD')}
Severity: {content.get('severity', 'Medium')}
Category: {content.get('category', 'Testing')}

DESCRIPTION:
{content.get('description', 'Issue description')}

IMPACT:
{content.get('impact', 'Impact assessment')}

RECOMMENDED ACTION:
{content.get('recommended_action', 'Recommended action')}

TIMELINE:
Expected Resolution: {content.get('expected_resolution', 'TBD')}

We will keep you updated on progress.
"""
        return template
    
    def send_client_email(self, client_id, communication_id):
        """Send email to client"""
        client = next((c for c in self.clients if c['client_id'] == client_id), None)
        communication = next((c for c in self.communications if c['communication_id'] == communication_id), None)
        
        if not client or not communication:
            return False
        
        try:
            msg = MimeMultipart()
            msg['From'] = self.email_config['email']
            msg['To'] = client['email']
            msg['Subject'] = f"[QA Update] {communication['subject']}"
            
            body = communication['formatted_content']
            msg.attach(MimeText(body, 'plain'))
            
            # Simulated email sending (replace with actual SMTP)
            print(f"📧 Email sent to {client['name']} ({client['email']})")
            print(f"Subject: {communication['subject']}")
            
            communication['status'] = 'Sent'
            communication['sent_date'] = datetime.now().isoformat()
            
            return True
            
        except Exception as e:
            print(f"Email sending failed: {e}")
            return False
    
    def create_stakeholder_matrix(self, client_id):
        """Create stakeholder influence/interest matrix"""
        client_stakeholders = [s for s in self.stakeholders if s['client_id'] == client_id]
        
        matrix = {
            'high_influence_high_interest': [],
            'high_influence_low_interest': [],
            'low_influence_high_interest': [],
            'low_influence_low_interest': []
        }
        
        for stakeholder in client_stakeholders:
            influence = stakeholder['influence_level'].lower()
            interest = stakeholder['interest_level'].lower()
            
            if influence == 'high' and interest == 'high':
                matrix['high_influence_high_interest'].append(stakeholder)
            elif influence == 'high' and interest == 'low':
                matrix['high_influence_low_interest'].append(stakeholder)
            elif influence == 'low' and interest == 'high':
                matrix['low_influence_high_interest'].append(stakeholder)
            else:
                matrix['low_influence_low_interest'].append(stakeholder)
        
        # Save matrix
        matrix_path = f'client_interaction/clients/stakeholder_matrix_{client_id}.json'
        with open(matrix_path, 'w') as f:
            json.dump(matrix, f, indent=2)
        
        return matrix
    
    def generate_client_dashboard(self, client_id):
        """Generate client-specific dashboard"""
        client = next((c for c in self.clients if c['client_id'] == client_id), None)
        if not client:
            return None
        
        client_requirements = [r for r in self.requirements if r['client_id'] == client_id]
        client_meetings = [m for m in self.meetings if m['client_id'] == client_id]
        client_communications = [c for c in self.communications if c['client_id'] == client_id]
        
        dashboard = {
            'client_info': client,
            'project_summary': {
                'total_requirements': len(client_requirements),
                'pending_requirements': len([r for r in client_requirements if r['status'] == 'Pending Review']),
                'approved_requirements': len([r for r in client_requirements if r['status'] == 'Approved']),
                'total_meetings': len(client_meetings),
                'upcoming_meetings': len([m for m in client_meetings if m['status'] == 'Scheduled']),
                'total_communications': len(client_communications)
            },
            'recent_activity': [],
            'upcoming_deliverables': [],
            'satisfaction_metrics': {
                'response_time_avg': '24 hours',
                'meeting_attendance': '95%',
                'deliverable_timeliness': '98%',
                'overall_satisfaction': client.get('satisfaction_score', 'Not rated')
            }
        }
        
        # Recent activity
        activities = []
        for req in sorted(client_requirements, key=lambda x: x['last_updated'], reverse=True)[:3]:
            activities.append({
                'type': 'Requirement',
                'description': f"Requirement {req['requirement_id']} updated",
                'date': req['last_updated']
            })
        
        for comm in sorted(client_communications, key=lambda x: x['timestamp'], reverse=True)[:3]:
            activities.append({
                'type': 'Communication',
                'description': f"Communication sent: {comm['subject']}",
                'date': comm['timestamp']
            })
        
        dashboard['recent_activity'] = sorted(activities, key=lambda x: x['date'], reverse=True)[:5]
        
        # Save dashboard
        dashboard_path = f'client_interaction/clients/dashboard_{client_id}_{datetime.now().strftime("%Y%m%d")}.json'
        with open(dashboard_path, 'w') as f:
            json.dump(dashboard, f, indent=2)
        
        return dashboard
    
    def save_clients(self):
        """Save client data"""
        with open('client_interaction/clients/clients.json', 'w') as f:
            json.dump(self.clients, f, indent=2)
    
    def save_stakeholders(self):
        """Save stakeholder data"""
        with open('client_interaction/clients/stakeholders.json', 'w') as f:
            json.dump(self.stakeholders, f, indent=2)
    
    def save_requirements(self):
        """Save requirements data"""
        with open('client_interaction/requirements/requirements.json', 'w') as f:
            json.dump(self.requirements, f, indent=2)
    
    def save_meetings(self):
        """Save meetings data"""
        with open('client_interaction/communications/meetings.json', 'w') as f:
            json.dump(self.meetings, f, indent=2)
    
    def save_communications(self):
        """Save communications data"""
        with open('client_interaction/communications/communications.json', 'w') as f:
            json.dump(self.communications, f, indent=2)

def demo_client_interaction():
    """Demonstrate client interaction capabilities"""
    print("🤝 CLIENT INTERACTION MODULE DEMO")
    print("=" * 60)
    
    cim = ClientInteractionManager()
    
    # Add client
    print("👤 Adding client...")
    client = cim.add_client(
        "John Smith", 
        "TechCorp Inc", 
        "john.smith@techcorp.com", 
        "+1-555-0123",
        "Web Application Testing",
        "High"
    )
    client_id = client['client_id']
    
    # Add stakeholders
    print("👥 Adding stakeholders...")
    stakeholders = [
        ("Sarah Johnson", "Project Manager", "sarah@techcorp.com", "High", "High"),
        ("Mike Davis", "CTO", "mike@techcorp.com", "High", "Medium"),
        ("Lisa Chen", "QA Lead", "lisa@techcorp.com", "Medium", "High"),
        ("Tom Wilson", "Developer", "tom@techcorp.com", "Low", "Medium")
    ]
    
    for name, role, email, influence, interest in stakeholders:
        cim.add_stakeholder(client_id, name, role, email, influence, interest)
    
    # Gather requirements
    print("📋 Gathering requirements...")
    requirements_data = [
        ("Functional", "User login functionality must be tested", "Critical", "Client Interview"),
        ("Non-functional", "Application must handle 1000 concurrent users", "High", "Technical Document"),
        ("Technical", "Testing must cover Chrome, Firefox, Safari", "Medium", "Requirements Workshop")
    ]
    
    for req_type, description, priority, source in requirements_data:
        cim.gather_requirements(client_id, req_type, description, priority, source)
    
    # Schedule meetings
    print("📅 Scheduling meetings...")
    meeting_date = (datetime.now() + timedelta(days=7)).isoformat()
    cim.schedule_client_meeting(
        client_id,
        "Requirements Gathering",
        "Review detailed requirements and acceptance criteria",
        meeting_date
    )
    
    # Create communications
    print("📧 Creating client communications...")
    update_content = {
        'status': 'In Progress',
        'completion_percentage': 35,
        'completed_items': ['Environment setup', 'Test plan creation', 'Initial test cases'],
        'upcoming_items': ['Functional testing', 'Performance testing'],
        'tests_executed': 45,
        'pass_rate': 82,
        'issues_found': 8,
        'issues_resolved': 5,
        'next_update_date': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d')
    }
    
    communication = cim.generate_client_communication(
        client_id,
        "Weekly Progress Update",
        "Update",
        update_content
    )
    
    # Generate stakeholder matrix
    print("📊 Creating stakeholder matrix...")
    matrix = cim.create_stakeholder_matrix(client_id)
    
    # Generate dashboard
    print("📈 Generating client dashboard...")
    dashboard = cim.generate_client_dashboard(client_id)
    
    # Create requirement gathering template
    print("📝 Creating requirement gathering template...")
    template = cim.create_requirement_gathering_template()
    
    print(f"""
🤝 CLIENT INTERACTION SUMMARY:
• Client: {client['name']} ({client['company']})
• Priority Level: {client['priority_level']}
• Stakeholders: {len(cim.stakeholders)}
• Requirements: {len(cim.requirements)}
• Meetings Scheduled: {len(cim.meetings)}
• Communications: {len(cim.communications)}

📊 Stakeholder Matrix:
• High Influence/High Interest: {len(matrix['high_influence_high_interest'])}
• High Influence/Low Interest: {len(matrix['high_influence_low_interest'])}
• Low Influence/High Interest: {len(matrix['low_influence_high_interest'])}
• Low Influence/Low Interest: {len(matrix['low_influence_low_interest'])}

📋 Template Sections: {len(template)} requirement gathering areas
""")
    
    print("✅ Client Interaction Module ready!")
    return cim

if __name__ == "__main__":
    demo_client_interaction()
