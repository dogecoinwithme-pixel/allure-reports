#!/usr/bin/env python3
"""
👥 TEAM COLLABORATION MODULE
Jira/Azure DevOps integration, shared repositories, team dashboards
"""

import requests
import json
import pandas as pd
from datetime import datetime
import os
import base64

class TeamCollaborationManager:
    def __init__(self):
        self.team_members = []
        self.shared_test_cases = []
        self.work_items = []
        self.team_metrics = {}
        
        # Create collaboration directories
        os.makedirs('team_collaboration', exist_ok=True)
        os.makedirs('team_collaboration/shared_tests', exist_ok=True)
        os.makedirs('team_collaboration/team_dashboards', exist_ok=True)
        os.makedirs('team_collaboration/work_items', exist_ok=True)
        
        # Configuration for integrations
        self.jira_config = {
            'server': 'https://your-company.atlassian.net',
            'username': 'your-email@company.com',
            'api_token': 'your-jira-api-token',
            'project_key': 'QA'
        }
        
        self.azure_config = {
            'organization': 'your-organization',
            'project': 'your-project',
            'personal_access_token': 'your-pat-token'
        }
    
    def add_team_member(self, name, email, role, specialties):
        """Add team member to collaboration system"""
        member = {
            'id': f'TM-{len(self.team_members) + 1:03d}',
            'name': name,
            'email': email,
            'role': role,
            'specialties': specialties,
            'join_date': datetime.now().isoformat(),
            'active_tests': [],
            'completed_tests': 0,
            'status': 'Active'
        }
        
        self.team_members.append(member)
        self.save_team_data()
        return member
    
    def create_shared_test_case(self, title, description, assigned_to, priority='Medium'):
        """Create shared test case in team repository"""
        test_case = {
            'test_id': f'STC-{len(self.shared_test_cases) + 1:03d}',
            'title': title,
            'description': description,
            'assigned_to': assigned_to,
            'priority': priority,
            'status': 'Draft',
            'created_by': 'System',
            'created_date': datetime.now().isoformat(),
            'last_modified': datetime.now().isoformat(),
            'comments': [],
            'attachments': [],
            'execution_history': []
        }
        
        self.shared_test_cases.append(test_case)
        self.save_shared_tests()
        return test_case
    
    def assign_test_to_member(self, test_id, member_email):
        """Assign test case to team member"""
        for test in self.shared_test_cases:
            if test['test_id'] == test_id:
                test['assigned_to'] = member_email
                test['status'] = 'Assigned'
                test['last_modified'] = datetime.now().isoformat()
                
                # Update team member's active tests
                for member in self.team_members:
                    if member['email'] == member_email:
                        member['active_tests'].append(test_id)
                        break
                
                self.save_shared_tests()
                self.save_team_data()
                return True
        return False
    
    def add_test_comment(self, test_id, author, comment):
        """Add comment to shared test case"""
        for test in self.shared_test_cases:
            if test['test_id'] == test_id:
                test['comments'].append({
                    'author': author,
                    'comment': comment,
                    'timestamp': datetime.now().isoformat()
                })
                test['last_modified'] = datetime.now().isoformat()
                self.save_shared_tests()
                return True
        return False
    
    def create_jira_integration(self):
        """Create Jira work items for test failures"""
        def create_jira_issue(summary, description, issue_type='Bug'):
            try:
                url = f"{self.jira_config['server']}/rest/api/3/issue"
                
                auth = base64.b64encode(
                    f"{self.jira_config['username']}:{self.jira_config['api_token']}".encode()
                ).decode()
                
                headers = {
                    'Authorization': f'Basic {auth}',
                    'Content-Type': 'application/json'
                }
                
                issue_data = {
                    'fields': {
                        'project': {'key': self.jira_config['project_key']},
                        'summary': summary,
                        'description': {
                            'type': 'doc',
                            'version': 1,
                            'content': [{
                                'type': 'paragraph',
                                'content': [{'type': 'text', 'text': description}]
                            }]
                        },
                        'issuetype': {'name': issue_type}
                    }
                }
                
                # Simulated response for demo (replace with actual API call)
                simulated_response = {
                    'key': f'QA-{len(self.work_items) + 1:03d}',
                    'id': str(len(self.work_items) + 1),
                    'self': f"{self.jira_config['server']}/rest/api/3/issue/{len(self.work_items) + 1}"
                }
                
                work_item = {
                    'id': simulated_response['key'],
                    'type': issue_type,
                    'summary': summary,
                    'description': description,
                    'status': 'Open',
                    'created_date': datetime.now().isoformat(),
                    'platform': 'Jira',
                    'url': simulated_response['self']
                }
                
                self.work_items.append(work_item)
                return work_item
                
            except Exception as e:
                print(f"Jira integration error (simulated): {e}")
                return None
        
        return create_jira_issue
    
    def create_azure_integration(self):
        """Create Azure DevOps work items integration"""
        def create_azure_work_item(title, description, work_item_type='Bug'):
            try:
                # Simulated Azure DevOps work item creation
                work_item = {
                    'id': f'ADO-{len(self.work_items) + 1:03d}',
                    'type': work_item_type,
                    'summary': title,
                    'description': description,
                    'status': 'New',
                    'created_date': datetime.now().isoformat(),
                    'platform': 'Azure DevOps',
                    'url': f"https://dev.azure.com/{self.azure_config['organization']}/{self.azure_config['project']}/_workitems/edit/{len(self.work_items) + 1}"
                }
                
                self.work_items.append(work_item)
                return work_item
                
            except Exception as e:
                print(f"Azure DevOps integration error (simulated): {e}")
                return None
        
        return create_azure_work_item
    
    def generate_team_dashboard(self):
        """Generate team collaboration dashboard"""
        dashboard_data = {
            'team_overview': {
                'total_members': len(self.team_members),
                'active_members': len([m for m in self.team_members if m['status'] == 'Active']),
                'total_shared_tests': len(self.shared_test_cases),
                'assigned_tests': len([t for t in self.shared_test_cases if t['status'] == 'Assigned']),
                'completed_tests': len([t for t in self.shared_test_cases if t['status'] == 'Completed']),
                'work_items_created': len(self.work_items)
            },
            'member_performance': [],
            'test_distribution': {},
            'work_item_summary': {},
            'recent_activity': []
        }
        
        # Calculate member performance
        for member in self.team_members:
            performance = {
                'name': member['name'],
                'email': member['email'],
                'role': member['role'],
                'active_tests': len(member['active_tests']),
                'completed_tests': member['completed_tests'],
                'specialties': member['specialties']
            }
            dashboard_data['member_performance'].append(performance)
        
        # Test distribution by status
        status_counts = {}
        for test in self.shared_test_cases:
            status = test['status']
            status_counts[status] = status_counts.get(status, 0) + 1
        dashboard_data['test_distribution'] = status_counts
        
        # Work item summary by platform
        platform_counts = {}
        for item in self.work_items:
            platform = item['platform']
            platform_counts[platform] = platform_counts.get(platform, 0) + 1
        dashboard_data['work_item_summary'] = platform_counts
        
        # Recent activity (last 10 actions)
        recent_actions = []
        for test in sorted(self.shared_test_cases, key=lambda x: x['last_modified'], reverse=True)[:5]:
            recent_actions.append({
                'type': 'Test Case',
                'action': f"Test {test['test_id']} - {test['status']}",
                'timestamp': test['last_modified']
            })
        
        for item in sorted(self.work_items, key=lambda x: x['created_date'], reverse=True)[:5]:
            recent_actions.append({
                'type': 'Work Item',
                'action': f"{item['platform']} item {item['id']} created",
                'timestamp': item['created_date']
            })
        
        dashboard_data['recent_activity'] = sorted(recent_actions, key=lambda x: x['timestamp'], reverse=True)[:10]
        
        # Save dashboard
        dashboard_path = f'team_collaboration/team_dashboards/team_dashboard_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        with open(dashboard_path, 'w') as f:
            json.dump(dashboard_data, f, indent=2)
        
        return dashboard_data
    
    def create_test_planning_workflow(self):
        """Create collaborative test planning workflow"""
        workflow = {
            'phases': [
                {
                    'name': 'Planning',
                    'activities': [
                        'Requirements review',
                        'Test strategy definition',
                        'Resource allocation',
                        'Timeline estimation'
                    ],
                    'deliverables': ['Test plan', 'Resource matrix'],
                    'responsible_roles': ['Test Lead', 'QA Manager']
                },
                {
                    'name': 'Design',
                    'activities': [
                        'Test case creation',
                        'Test data preparation',
                        'Environment setup',
                        'Automation script development'
                    ],
                    'deliverables': ['Test cases', 'Test data', 'Automation scripts'],
                    'responsible_roles': ['Test Engineer', 'Automation Engineer']
                },
                {
                    'name': 'Execution',
                    'activities': [
                        'Test execution',
                        'Defect reporting',
                        'Results documentation',
                        'Progress tracking'
                    ],
                    'deliverables': ['Test results', 'Defect reports'],
                    'responsible_roles': ['Test Engineer', 'QA Analyst']
                },
                {
                    'name': 'Reporting',
                    'activities': [
                        'Results analysis',
                        'Report generation',
                        'Stakeholder communication',
                        'Lessons learned'
                    ],
                    'deliverables': ['Test report', 'Metrics dashboard'],
                    'responsible_roles': ['Test Lead', 'QA Manager']
                }
            ],
            'approval_gates': [
                'Test plan approval',
                'Test case review',
                'Execution readiness',
                'Release approval'
            ],
            'communication_plan': {
                'daily_standups': 'Team coordination',
                'weekly_reports': 'Progress updates',
                'milestone_reviews': 'Stakeholder updates',
                'retrospectives': 'Process improvement'
            }
        }
        
        # Save workflow
        with open('team_collaboration/test_planning_workflow.json', 'w') as f:
            json.dump(workflow, f, indent=2)
        
        return workflow
    
    def save_team_data(self):
        """Save team member data"""
        with open('team_collaboration/team_members.json', 'w') as f:
            json.dump(self.team_members, f, indent=2)
    
    def save_shared_tests(self):
        """Save shared test cases"""
        with open('team_collaboration/shared_tests/shared_test_cases.json', 'w') as f:
            json.dump(self.shared_test_cases, f, indent=2)
    
    def save_work_items(self):
        """Save work items"""
        with open('team_collaboration/work_items/work_items.json', 'w') as f:
            json.dump(self.work_items, f, indent=2)

def demo_team_collaboration():
    """Demonstrate team collaboration capabilities"""
    print("👥 TEAM COLLABORATION MODULE DEMO")
    print("=" * 60)
    
    tcm = TeamCollaborationManager()
    
    # Add team members
    print("👤 Adding team members...")
    members = [
        ("Alice Johnson", "alice@company.com", "Test Lead", ["API Testing", "Security Testing"]),
        ("Bob Smith", "bob@company.com", "QA Engineer", ["UI Testing", "Mobile Testing"]),
        ("Carol Davis", "carol@company.com", "Automation Engineer", ["Selenium", "Playwright"]),
        ("David Wilson", "david@company.com", "QA Analyst", ["Manual Testing", "Usability"])
    ]
    
    for name, email, role, specialties in members:
        tcm.add_team_member(name, email, role, specialties)
    
    print(f"✅ Added {len(tcm.team_members)} team members")
    
    # Create shared test cases
    print("\n📋 Creating shared test cases...")
    test_cases = [
        ("Login Functionality Test", "Verify user can login with valid credentials", "alice@company.com"),
        ("Mobile Responsive Test", "Test application responsiveness on mobile devices", "bob@company.com"),
        ("API Security Test", "Validate API security measures", "alice@company.com"),
        ("Automation Script Update", "Update existing automation scripts", "carol@company.com")
    ]
    
    for title, description, assigned_to in test_cases:
        tcm.create_shared_test_case(title, description, assigned_to)
    
    print(f"✅ Created {len(tcm.shared_test_cases)} shared test cases")
    
    # Create work items
    print("\n🎫 Creating work items...")
    jira_creator = tcm.create_jira_integration()
    azure_creator = tcm.create_azure_integration()
    
    jira_creator("Login button not responding", "The login button becomes unresponsive after multiple clicks")
    azure_creator("Performance degradation", "Page load times exceed 5 seconds")
    
    print(f"✅ Created {len(tcm.work_items)} work items")
    
    # Generate team dashboard
    print("\n📊 Generating team dashboard...")
    dashboard = tcm.generate_team_dashboard()
    
    print(f"""
📈 TEAM COLLABORATION SUMMARY:
• Team Members: {dashboard['team_overview']['total_members']}
• Active Members: {dashboard['team_overview']['active_members']}
• Shared Test Cases: {dashboard['team_overview']['total_shared_tests']}
• Assigned Tests: {dashboard['team_overview']['assigned_tests']}
• Work Items Created: {dashboard['team_overview']['work_items_created']}

👥 Team Distribution: {dashboard['test_distribution']}
🎫 Work Items: {dashboard['work_item_summary']}
""")
    
    # Create test planning workflow
    print("\n📋 Creating test planning workflow...")
    workflow = tcm.create_test_planning_workflow()
    print(f"✅ Created {len(workflow['phases'])}-phase test planning workflow")
    
    print("✅ Team Collaboration Module ready!")
    return tcm

if __name__ == "__main__":
    demo_team_collaboration()
