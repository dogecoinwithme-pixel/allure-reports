#!/usr/bin/env python3
"""
📋 MANUAL TEST CASE MANAGEMENT
Interactive manual testing interface with guided execution
"""

import json
import pandas as pd
from datetime import datetime
import os
from typing import List, Dict, Any

class ManualTestManager:
    def __init__(self):
        self.test_cases = []
        self.test_suites = []
        self.execution_sessions = []
        self.defects = []
        
        # Create manual testing directories
        os.makedirs('manual_testing', exist_ok=True)
        os.makedirs('manual_testing/test_cases', exist_ok=True)
        os.makedirs('manual_testing/test_suites', exist_ok=True)
        os.makedirs('manual_testing/execution_sessions', exist_ok=True)
        os.makedirs('manual_testing/evidence', exist_ok=True)
    
    def create_manual_test_case(self, title, objective, pre_conditions, test_steps, expected_results, post_conditions=None):
        """Create detailed manual test case"""
        test_case = {
            'test_case_id': f'MTC-{len(self.test_cases) + 1:03d}',
            'title': title,
            'objective': objective,
            'pre_conditions': pre_conditions,
            'test_steps': test_steps,
            'expected_results': expected_results,
            'post_conditions': post_conditions or [],
            'priority': 'Medium',
            'category': 'Functional',
            'estimated_time': 15,  # minutes
            'complexity': 'Medium',
            'author': 'Test Engineer',
            'created_date': datetime.now().isoformat(),
            'last_modified': datetime.now().isoformat(),
            'version': '1.0',
            'status': 'Active',
            'execution_history': [],
            'linked_requirements': [],
            'tags': []
        }
        
        self.test_cases.append(test_case)
        self.save_test_cases()
        return test_case
    
    def create_test_suite(self, name, description, test_case_ids, execution_order='sequential'):
        """Create test suite with multiple test cases"""
        test_suite = {
            'suite_id': f'MTS-{len(self.test_suites) + 1:03d}',
            'name': name,
            'description': description,
            'test_case_ids': test_case_ids,
            'execution_order': execution_order,
            'estimated_duration': sum([15 for _ in test_case_ids]),  # Default 15 min per test
            'prerequisites': [],
            'environment_requirements': [],
            'created_date': datetime.now().isoformat(),
            'created_by': 'Test Engineer',
            'status': 'Active',
            'execution_sessions': []
        }
        
        self.test_suites.append(test_suite)
        self.save_test_suites()
        return test_suite
    
    def start_execution_session(self, suite_id, tester_name, environment, notes=''):
        """Start manual test execution session"""
        suite = next((s for s in self.test_suites if s['suite_id'] == suite_id), None)
        if not suite:
            return None
        
        session = {
            'session_id': f'EXE-{len(self.execution_sessions) + 1:03d}',
            'suite_id': suite_id,
            'tester_name': tester_name,
            'environment': environment,
            'start_time': datetime.now().isoformat(),
            'end_time': None,
            'status': 'In Progress',
            'notes': notes,
            'test_results': [],
            'overall_result': None,
            'defects_found': [],
            'evidence_files': []
        }
        
        self.execution_sessions.append(session)
        return session
    
    def execute_test_case_guided(self, session_id, test_case_id):
        """Execute test case with guided interface"""
        session = next((s for s in self.execution_sessions if s['session_id'] == session_id), None)
        test_case = next((tc for tc in self.test_cases if tc['test_case_id'] == test_case_id), None)
        
        if not session or not test_case:
            return None
        
        print(f"🧪 EXECUTING TEST CASE: {test_case['test_case_id']}")
        print(f"📋 Title: {test_case['title']}")
        print(f"🎯 Objective: {test_case['objective']}")
        print("=" * 60)
        
        # Pre-conditions check
        print("✅ PRE-CONDITIONS:")
        for i, condition in enumerate(test_case['pre_conditions'], 1):
            print(f"   {i}. {condition}")
        
        pre_check = input("\nAre all pre-conditions met? (y/n): ").lower()
        if pre_check != 'y':
            return self.record_test_result(session_id, test_case_id, 'Blocked', 'Pre-conditions not met')
        
        # Execute test steps
        print("\n🔄 TEST STEPS:")
        step_results = []
        
        for i, (step, expected) in enumerate(zip(test_case['test_steps'], test_case['expected_results']), 1):
            print(f"\n--- Step {i} ---")
            print(f"Action: {step}")
            print(f"Expected: {expected}")
            
            input("Press Enter when step is completed...")
            
            actual_result = input("Actual result: ")
            step_status = input("Status (Pass/Fail/Skip): ").capitalize()
            
            step_result = {
                'step_number': i,
                'step_description': step,
                'expected_result': expected,
                'actual_result': actual_result,
                'status': step_status,
                'timestamp': datetime.now().isoformat()
            }
            
            step_results.append(step_result)
            
            if step_status == 'Fail':
                defect_needed = input("Create defect for this failure? (y/n): ").lower()
                if defect_needed == 'y':
                    self.create_defect_from_failure(test_case_id, step_result, session_id)
        
        # Overall test result
        failed_steps = len([s for s in step_results if s['status'] == 'Fail'])
        if failed_steps > 0:
            overall_status = 'Failed'
        elif any(s['status'] == 'Skip' for s in step_results):
            overall_status = 'Partial'
        else:
            overall_status = 'Passed'
        
        # Additional notes
        additional_notes = input("\nAdditional notes (optional): ")
        
        return self.record_test_result(session_id, test_case_id, overall_status, additional_notes, step_results)
    
    def record_test_result(self, session_id, test_case_id, status, notes='', step_results=None):
        """Record test execution result"""
        session = next((s for s in self.execution_sessions if s['session_id'] == session_id), None)
        if not session:
            return None
        
        result = {
            'test_case_id': test_case_id,
            'status': status,
            'execution_time': datetime.now().isoformat(),
            'notes': notes,
            'step_results': step_results or [],
            'evidence_attached': False
        }
        
        session['test_results'].append(result)
        
        # Update test case execution history
        test_case = next((tc for tc in self.test_cases if tc['test_case_id'] == test_case_id), None)
        if test_case:
            execution_record = {
                'session_id': session_id,
                'execution_date': datetime.now().isoformat(),
                'status': status,
                'tester': session['tester_name'],
                'environment': session['environment']
            }
            test_case['execution_history'].append(execution_record)
        
        self.save_execution_sessions()
        self.save_test_cases()
        return result
    
    def create_defect_from_failure(self, test_case_id, step_result, session_id):
        """Create defect from test failure"""
        defect = {
            'defect_id': f'DEF-{len(self.defects) + 1:03d}',
            'test_case_id': test_case_id,
            'session_id': session_id,
            'title': f"Failure in {test_case_id} - Step {step_result['step_number']}",
            'description': f"Expected: {step_result['expected_result']}\nActual: {step_result['actual_result']}",
            'severity': 'Medium',
            'priority': 'Medium',
            'status': 'Open',
            'found_date': datetime.now().isoformat(),
            'found_by': 'Manual Tester',
            'environment': '',
            'steps_to_reproduce': [step_result['step_description']],
            'attachments': [],
            'assigned_to': None,
            'resolution': None
        }
        
        # Get additional defect details
        print(f"\n🐛 CREATING DEFECT: {defect['defect_id']}")
        severity = input("Severity (Critical/High/Medium/Low): ").capitalize()
        priority = input("Priority (Critical/High/Medium/Low): ").capitalize()
        additional_details = input("Additional details: ")
        
        defect['severity'] = severity if severity in ['Critical', 'High', 'Medium', 'Low'] else 'Medium'
        defect['priority'] = priority if priority in ['Critical', 'High', 'Medium', 'Low'] else 'Medium'
        defect['description'] += f"\n\nAdditional Details: {additional_details}"
        
        self.defects.append(defect)
        self.save_defects()
        
        print(f"✅ Defect {defect['defect_id']} created")
        return defect
    
    def complete_execution_session(self, session_id):
        """Complete test execution session"""
        session = next((s for s in self.execution_sessions if s['session_id'] == session_id), None)
        if not session:
            return None
        
        session['end_time'] = datetime.now().isoformat()
        session['status'] = 'Completed'
        
        # Calculate overall session result
        results = session['test_results']
        if not results:
            session['overall_result'] = 'No Tests Executed'
        else:
            passed = len([r for r in results if r['status'] == 'Passed'])
            failed = len([r for r in results if r['status'] == 'Failed'])
            blocked = len([r for r in results if r['status'] == 'Blocked'])
            
            if failed > 0 or blocked > 0:
                session['overall_result'] = 'Failed'
            else:
                session['overall_result'] = 'Passed'
        
        self.save_execution_sessions()
        return session
    
    def generate_test_execution_report(self, session_id):
        """Generate detailed execution report"""
        session = next((s for s in self.execution_sessions if s['session_id'] == session_id), None)
        if not session:
            return None
        
        suite = next((s for s in self.test_suites if s['suite_id'] == session['suite_id']), None)
        
        report = {
            'session_info': {
                'session_id': session['session_id'],
                'suite_name': suite['name'] if suite else 'Unknown',
                'tester': session['tester_name'],
                'environment': session['environment'],
                'start_time': session['start_time'],
                'end_time': session['end_time'],
                'duration': self.calculate_duration(session['start_time'], session['end_time'])
            },
            'execution_summary': {
                'total_tests': len(session['test_results']),
                'passed': len([r for r in session['test_results'] if r['status'] == 'Passed']),
                'failed': len([r for r in session['test_results'] if r['status'] == 'Failed']),
                'blocked': len([r for r in session['test_results'] if r['status'] == 'Blocked']),
                'skipped': len([r for r in session['test_results'] if r['status'] == 'Skip']),
                'pass_rate': 0
            },
            'test_details': session['test_results'],
            'defects_found': len(session.get('defects_found', [])),
            'evidence_files': session.get('evidence_files', []),
            'notes': session.get('notes', '')
        }
        
        # Calculate pass rate
        if report['execution_summary']['total_tests'] > 0:
            report['execution_summary']['pass_rate'] = round(
                (report['execution_summary']['passed'] / report['execution_summary']['total_tests']) * 100, 2
            )
        
        # Save report
        report_path = f'manual_testing/execution_sessions/report_{session_id}_{datetime.now().strftime("%Y%m%d")}.json'
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        return report
    
    def create_exploratory_testing_session(self, application_area, testing_charter, time_budget_minutes=120):
        """Create exploratory testing session"""
        session = {
            'session_id': f'EXP-{len(self.execution_sessions) + 1:03d}',
            'type': 'Exploratory',
            'application_area': application_area,
            'testing_charter': testing_charter,
            'time_budget': time_budget_minutes,
            'start_time': datetime.now().isoformat(),
            'end_time': None,
            'tester': 'Exploratory Tester',
            'observations': [],
            'issues_found': [],
            'test_ideas': [],
            'coverage_notes': '',
            'session_notes': ''
        }
        
        print(f"🔍 EXPLORATORY TESTING SESSION: {session['session_id']}")
        print(f"📍 Area: {application_area}")
        print(f"🎯 Charter: {testing_charter}")
        print(f"⏱️ Time Budget: {time_budget_minutes} minutes")
        print("=" * 60)
        
        return session
    
    def calculate_duration(self, start_time, end_time):
        """Calculate duration between start and end times"""
        if not end_time:
            return 'In Progress'
        
        try:
            start = datetime.fromisoformat(start_time.replace('Z', '+00:00'))
            end = datetime.fromisoformat(end_time.replace('Z', '+00:00'))
            duration = end - start
            
            hours = duration.seconds // 3600
            minutes = (duration.seconds % 3600) // 60
            
            if hours > 0:
                return f"{hours}h {minutes}m"
            else:
                return f"{minutes}m"
        except:
            return 'Unknown'
    
    def save_test_cases(self):
        """Save test cases to file"""
        with open('manual_testing/test_cases/manual_test_cases.json', 'w') as f:
            json.dump(self.test_cases, f, indent=2)
    
    def save_test_suites(self):
        """Save test suites to file"""
        with open('manual_testing/test_suites/test_suites.json', 'w') as f:
            json.dump(self.test_suites, f, indent=2)
    
    def save_execution_sessions(self):
        """Save execution sessions to file"""
        with open('manual_testing/execution_sessions/execution_sessions.json', 'w') as f:
            json.dump(self.execution_sessions, f, indent=2)
    
    def save_defects(self):
        """Save defects to file"""
        with open('manual_testing/defects.json', 'w') as f:
            json.dump(self.defects, f, indent=2)

def demo_manual_testing():
    """Demonstrate manual testing capabilities"""
    print("📋 MANUAL TEST CASE MANAGEMENT DEMO")
    print("=" * 60)
    
    mtm = ManualTestManager()
    
    # Create sample test cases
    print("📝 Creating manual test cases...")
    
    test_case_1 = mtm.create_manual_test_case(
        title="User Login Functionality",
        objective="Verify that users can successfully log into the application",
        pre_conditions=["Application is running", "Valid user credentials available"],
        test_steps=[
            "Navigate to login page",
            "Enter valid username",
            "Enter valid password",
            "Click Login button"
        ],
        expected_results=[
            "Login page displays",
            "Username field accepts input",
            "Password field accepts input",
            "User is logged in successfully"
        ],
        post_conditions=["User session is active", "Dashboard is displayed"]
    )
    
    test_case_2 = mtm.create_manual_test_case(
        title="Navigation Menu Test",
        objective="Verify navigation menu functionality",
        pre_conditions=["User is logged in"],
        test_steps=[
            "Click on Menu button",
            "Select 'Profile' from menu",
            "Verify profile page loads"
        ],
        expected_results=[
            "Menu opens",
            "Profile option is clickable",
            "Profile page displays correctly"
        ]
    )
    
    print(f"✅ Created {len(mtm.test_cases)} test cases")
    
    # Create test suite
    print("\n📦 Creating test suite...")
    test_suite = mtm.create_test_suite(
        name="User Authentication Suite",
        description="Test suite covering user authentication and basic navigation",
        test_case_ids=[test_case_1['test_case_id'], test_case_2['test_case_id']]
    )
    
    print(f"✅ Created test suite: {test_suite['name']}")
    
    # Create exploratory session
    print("\n🔍 Creating exploratory testing session...")
    exploratory_session = mtm.create_exploratory_testing_session(
        application_area="User Interface",
        testing_charter="Explore UI responsiveness and usability",
        time_budget_minutes=60
    )
    
    print(f"✅ Created exploratory session: {exploratory_session['session_id']}")
    
    # Simulated execution session
    print("\n🧪 Simulating test execution...")
    execution_session = mtm.start_execution_session(
        test_suite['suite_id'],
        "Alice Johnson",
        "Chrome Browser - Windows 10",
        "Initial test run"
    )
    
    # Record simulated results
    mtm.record_test_result(
        execution_session['session_id'],
        test_case_1['test_case_id'],
        'Passed',
        'Login functionality working as expected'
    )
    
    mtm.record_test_result(
        execution_session['session_id'],
        test_case_2['test_case_id'],
        'Failed',
        'Menu does not respond on first click'
    )
    
    # Complete session
    mtm.complete_execution_session(execution_session['session_id'])
    
    # Generate report
    print("\n📊 Generating execution report...")
    report = mtm.generate_test_execution_report(execution_session['session_id'])
    
    print(f"""
📋 MANUAL TESTING SUMMARY:
• Test Cases Created: {len(mtm.test_cases)}
• Test Suites: {len(mtm.test_suites)}
• Execution Sessions: {len(mtm.execution_sessions)}
• Defects Found: {len(mtm.defects)}

📊 Execution Results:
• Total Tests: {report['execution_summary']['total_tests']}
• Passed: {report['execution_summary']['passed']}
• Failed: {report['execution_summary']['failed']}
• Pass Rate: {report['execution_summary']['pass_rate']}%

🔍 Exploratory Sessions: 1 (UI Usability Charter)
""")
    
    print("✅ Manual Test Management ready!")
    return mtm

if __name__ == "__main__":
    demo_manual_testing()
