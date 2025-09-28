#!/usr/bin/env python3
"""
🎨 USABILITY TESTING MODULE
User experience testing, accessibility analysis, design evaluation
"""

import json
import pandas as pd
from datetime import datetime
import os
import statistics
from typing import List, Dict, Any

class UsabilityTestingManager:
    def __init__(self):
        self.usability_tests = []
        self.user_sessions = []
        self.accessibility_checks = []
        self.heuristic_evaluations = []
        self.user_feedback = []
        
        # Create usability testing directories
        os.makedirs('usability_testing', exist_ok=True)
        os.makedirs('usability_testing/user_sessions', exist_ok=True)
        os.makedirs('usability_testing/accessibility_reports', exist_ok=True)
        os.makedirs('usability_testing/heuristic_evaluations', exist_ok=True)
        os.makedirs('usability_testing/recordings', exist_ok=True)
        
        # Nielsen's 10 Usability Heuristics
        self.nielsen_heuristics = [
            "Visibility of system status",
            "Match between system and real world",
            "User control and freedom",
            "Consistency and standards",
            "Error prevention",
            "Recognition rather than recall",
            "Flexibility and efficiency of use",
            "Aesthetic and minimalist design",
            "Help users recognize, diagnose, and recover from errors",
            "Help and documentation"
        ]
        
        # WCAG 2.1 Accessibility Guidelines
        self.wcag_guidelines = {
            'Perceivable': [
                'Text alternatives for images',
                'Captions for videos',
                'Sufficient color contrast',
                'Resizable text'
            ],
            'Operable': [
                'Keyboard accessible',
                'No seizure-inducing content',
                'Sufficient time limits',
                'Navigation assistance'
            ],
            'Understandable': [
                'Readable text',
                'Predictable functionality',
                'Input assistance',
                'Error identification'
            ],
            'Robust': [
                'Compatible with assistive technologies',
                'Valid code'
            ]
        }
    
    def create_usability_test(self, name, objective, target_users, tasks, success_criteria):
        """Create usability test plan"""
        test = {
            'test_id': f'UXT-{len(self.usability_tests) + 1:03d}',
            'name': name,
            'objective': objective,
            'target_users': target_users,
            'tasks': tasks,
            'success_criteria': success_criteria,
            'methodology': 'Task-based user testing',
            'duration_minutes': 60,
            'participants_needed': 5,
            'created_date': datetime.now().isoformat(),
            'status': 'Planning',
            'sessions_completed': 0,
            'metrics_to_collect': [
                'Task completion rate',
                'Time on task',
                'Error rate',
                'User satisfaction',
                'Navigation efficiency'
            ]
        }
        
        self.usability_tests.append(test)
        self.save_usability_tests()
        return test
    
    def conduct_user_session(self, test_id, participant_id, participant_profile):
        """Conduct individual user testing session"""
        test = next((t for t in self.usability_tests if t['test_id'] == test_id), None)
        if not test:
            return None
        
        session = {
            'session_id': f'UXS-{len(self.user_sessions) + 1:03d}',
            'test_id': test_id,
            'participant_id': participant_id,
            'participant_profile': participant_profile,
            'start_time': datetime.now().isoformat(),
            'end_time': None,
            'status': 'In Progress',
            'task_results': [],
            'observations': [],
            'quotes': [],
            'satisfaction_score': None,
            'post_session_interview': {},
            'recording_file': None
        }
        
        print(f"🧪 USABILITY SESSION: {session['session_id']}")
        print(f"👤 Participant: {participant_id}")
        print(f"🎯 Test: {test['name']}")
        print("=" * 60)
        
        # Execute each task
        for i, task in enumerate(test['tasks'], 1):
            print(f"\n--- Task {i}: {task['name']} ---")
            print(f"Description: {task['description']}")
            print(f"Success criteria: {task['success_criteria']}")
            
            # Collect task metrics
            task_result = self.execute_task_with_metrics(task, i)
            session['task_results'].append(task_result)
        
        self.user_sessions.append(session)
        return session
    
    def execute_task_with_metrics(self, task, task_number):
        """Execute task and collect usability metrics"""
        print(f"\n⏱️ Starting Task {task_number}...")
        
        # Simulated task execution with user input
        start_time = datetime.now()
        
        # In real implementation, this would track actual user interaction
        completion_status = input("Task completed successfully? (y/n): ").lower() == 'y'
        
        if completion_status:
            time_taken = float(input("Time taken (seconds): ") or "30")
            errors_made = int(input("Number of errors: ") or "0")
            assistance_needed = input("Assistance needed? (y/n): ").lower() == 'y'
        else:
            time_taken = float(input("Time attempted (seconds): ") or "60")
            errors_made = int(input("Number of errors: ") or "3")
            assistance_needed = True
        
        difficulty_rating = int(input("Difficulty rating (1-5, 5=very difficult): ") or "3")
        user_comments = input("User comments: ")
        
        task_result = {
            'task_number': task_number,
            'task_name': task['name'],
            'completed': completion_status,
            'time_taken_seconds': time_taken,
            'errors_made': errors_made,
            'assistance_needed': assistance_needed,
            'difficulty_rating': difficulty_rating,
            'user_comments': user_comments,
            'success_criteria_met': completion_status and errors_made <= 1,
            'timestamp': datetime.now().isoformat()
        }
        
        return task_result
    
    def complete_user_session(self, session_id):
        """Complete user session with post-test interview"""
        session = next((s for s in self.user_sessions if s['session_id'] == session_id), None)
        if not session:
            return None
        
        session['end_time'] = datetime.now().isoformat()
        session['status'] = 'Completed'
        
        # Post-session interview
        print("\n🎤 POST-SESSION INTERVIEW")
        print("=" * 30)
        
        satisfaction_score = int(input("Overall satisfaction (1-10): ") or "7")
        session['satisfaction_score'] = satisfaction_score
        
        interview_questions = [
            "What did you like most about the interface?",
            "What was most frustrating?",
            "What would you change?",
            "How does this compare to similar applications?",
            "Would you recommend this to others?"
        ]
        
        interview_responses = {}
        for question in interview_questions:
            response = input(f"{question}: ")
            interview_responses[question] = response
        
        session['post_session_interview'] = interview_responses
        
        self.save_user_sessions()
        return session
    
    def perform_heuristic_evaluation(self, application_url, evaluator_name):
        """Perform Nielsen heuristic evaluation"""
        evaluation = {
            'evaluation_id': f'HEU-{len(self.heuristic_evaluations) + 1:03d}',
            'application_url': application_url,
            'evaluator_name': evaluator_name,
            'evaluation_date': datetime.now().isoformat(),
            'heuristic_scores': {},
            'issues_found': [],
            'overall_score': 0,
            'recommendations': []
        }
        
        print(f"🔍 HEURISTIC EVALUATION: {evaluation['evaluation_id']}")
        print(f"🌐 Application: {application_url}")
        print(f"👤 Evaluator: {evaluator_name}")
        print("=" * 60)
        
        total_score = 0
        for i, heuristic in enumerate(self.nielsen_heuristics, 1):
            print(f"\n{i}. {heuristic}")
            score = int(input(f"Score (1-5, 5=excellent): ") or "3")
            issues = input("Issues found (optional): ")
            
            evaluation['heuristic_scores'][heuristic] = {
                'score': score,
                'issues': issues,
                'weight': 1.0
            }
            
            total_score += score
            
            if score <= 2 and issues:
                evaluation['issues_found'].append({
                    'heuristic': heuristic,
                    'severity': 'High' if score == 1 else 'Medium',
                    'description': issues,
                    'recommendation': self.get_heuristic_recommendation(heuristic)
                })
        
        evaluation['overall_score'] = round(total_score / len(self.nielsen_heuristics), 2)
        
        # Generate recommendations
        if evaluation['overall_score'] < 3.0:
            evaluation['recommendations'].append("Significant usability improvements needed")
        elif evaluation['overall_score'] < 4.0:
            evaluation['recommendations'].append("Good usability with room for enhancement")
        else:
            evaluation['recommendations'].append("Excellent usability standards")
        
        self.heuristic_evaluations.append(evaluation)
        self.save_heuristic_evaluations()
        return evaluation
    
    def perform_accessibility_audit(self, application_url, audit_level='AA'):
        """Perform WCAG accessibility audit"""
        audit = {
            'audit_id': f'A11Y-{len(self.accessibility_checks) + 1:03d}',
            'application_url': application_url,
            'wcag_level': audit_level,
            'audit_date': datetime.now().isoformat(),
            'guideline_scores': {},
            'violations_found': [],
            'compliance_percentage': 0,
            'priority_fixes': []
        }
        
        print(f"♿ ACCESSIBILITY AUDIT: {audit['audit_id']}")
        print(f"🌐 Application: {application_url}")
        print(f"📋 WCAG Level: {audit_level}")
        print("=" * 60)
        
        total_checks = 0
        passed_checks = 0
        
        for principle, guidelines in self.wcag_guidelines.items():
            print(f"\n🔍 {principle.upper()}")
            principle_scores = {}
            
            for guideline in guidelines:
                compliant = input(f"{guideline} - Compliant? (y/n): ").lower() == 'y'
                principle_scores[guideline] = compliant
                total_checks += 1
                
                if compliant:
                    passed_checks += 1
                else:
                    severity = input("Severity (Critical/High/Medium/Low): ").capitalize()
                    description = input("Issue description: ")
                    
                    audit['violations_found'].append({
                        'principle': principle,
                        'guideline': guideline,
                        'severity': severity,
                        'description': description,
                        'remediation': self.get_accessibility_remediation(guideline)
                    })
            
            audit['guideline_scores'][principle] = principle_scores
        
        # Calculate compliance percentage
        audit['compliance_percentage'] = round((passed_checks / total_checks) * 100, 2) if total_checks > 0 else 0
        
        # Identify priority fixes
        critical_issues = [v for v in audit['violations_found'] if v['severity'] == 'Critical']
        high_issues = [v for v in audit['violations_found'] if v['severity'] == 'High']
        
        audit['priority_fixes'] = critical_issues + high_issues[:3]  # Top 3 high priority
        
        self.accessibility_checks.append(audit)
        self.save_accessibility_checks()
        return audit
    
    def analyze_user_testing_results(self, test_id):
        """Analyze results from user testing sessions"""
        test = next((t for t in self.usability_tests if t['test_id'] == test_id), None)
        if not test:
            return None
        
        test_sessions = [s for s in self.user_sessions if s['test_id'] == test_id and s['status'] == 'Completed']
        
        if not test_sessions:
            return {'error': 'No completed sessions found'}
        
        analysis = {
            'test_info': {
                'test_id': test_id,
                'test_name': test['name'],
                'sessions_analyzed': len(test_sessions),
                'analysis_date': datetime.now().isoformat()
            },
            'task_analysis': {},
            'overall_metrics': {},
            'user_satisfaction': {},
            'key_findings': [],
            'recommendations': []
        }
        
        # Analyze each task
        for task in test['tasks']:
            task_name = task['name']
            task_results = []
            
            for session in test_sessions:
                task_result = next((tr for tr in session['task_results'] if tr['task_name'] == task_name), None)
                if task_result:
                    task_results.append(task_result)
            
            if task_results:
                completion_rate = (len([tr for tr in task_results if tr['completed']]) / len(task_results)) * 100
                avg_time = statistics.mean([tr['time_taken_seconds'] for tr in task_results])
                avg_errors = statistics.mean([tr['errors_made'] for tr in task_results])
                avg_difficulty = statistics.mean([tr['difficulty_rating'] for tr in task_results])
                
                analysis['task_analysis'][task_name] = {
                    'completion_rate': round(completion_rate, 2),
                    'average_time_seconds': round(avg_time, 2),
                    'average_errors': round(avg_errors, 2),
                    'average_difficulty': round(avg_difficulty, 2),
                    'success_rate': round((len([tr for tr in task_results if tr['success_criteria_met']]) / len(task_results)) * 100, 2)
                }
        
        # Overall metrics
        all_satisfaction_scores = [s['satisfaction_score'] for s in test_sessions if s['satisfaction_score']]
        
        analysis['overall_metrics'] = {
            'average_satisfaction': round(statistics.mean(all_satisfaction_scores), 2) if all_satisfaction_scores else 0,
            'completion_rate_overall': round(statistics.mean([
                (len([tr for tr in s['task_results'] if tr['completed']]) / len(s['task_results'])) * 100
                for s in test_sessions if s['task_results']
            ]), 2),
            'average_session_duration': self.calculate_average_session_duration(test_sessions)
        }
        
        # Generate findings and recommendations
        analysis['key_findings'] = self.generate_key_findings(analysis)
        analysis['recommendations'] = self.generate_usability_recommendations(analysis)
        
        # Save analysis
        analysis_path = f'usability_testing/analysis_{test_id}_{datetime.now().strftime("%Y%m%d")}.json'
        with open(analysis_path, 'w') as f:
            json.dump(analysis, f, indent=2)
        
        return analysis
    
    def generate_key_findings(self, analysis):
        """Generate key findings from usability analysis"""
        findings = []
        
        # Check overall satisfaction
        satisfaction = analysis['overall_metrics']['average_satisfaction']
        if satisfaction >= 8:
            findings.append("High user satisfaction - users are very pleased with the interface")
        elif satisfaction >= 6:
            findings.append("Moderate user satisfaction - room for improvement")
        else:
            findings.append("Low user satisfaction - significant usability issues identified")
        
        # Check completion rates
        completion_rate = analysis['overall_metrics']['completion_rate_overall']
        if completion_rate >= 90:
            findings.append("Excellent task completion rates - users can accomplish goals effectively")
        elif completion_rate >= 70:
            findings.append("Good task completion rates with some areas for improvement")
        else:
            findings.append("Poor task completion rates - major usability barriers exist")
        
        # Identify problematic tasks
        problematic_tasks = []
        for task_name, metrics in analysis['task_analysis'].items():
            if metrics['completion_rate'] < 70 or metrics['average_difficulty'] > 4:
                problematic_tasks.append(task_name)
        
        if problematic_tasks:
            findings.append(f"Challenging tasks identified: {', '.join(problematic_tasks)}")
        
        return findings
    
    def generate_usability_recommendations(self, analysis):
        """Generate usability improvement recommendations"""
        recommendations = []
        
        # Task-specific recommendations
        for task_name, metrics in analysis['task_analysis'].items():
            if metrics['completion_rate'] < 80:
                recommendations.append(f"Improve task flow for '{task_name}' - only {metrics['completion_rate']}% completion rate")
            
            if metrics['average_errors'] > 2:
                recommendations.append(f"Reduce error opportunities in '{task_name}' - users making {metrics['average_errors']} errors on average")
            
            if metrics['average_difficulty'] > 4:
                recommendations.append(f"Simplify '{task_name}' - users rating difficulty as {metrics['average_difficulty']}/5")
        
        # Overall recommendations
        if analysis['overall_metrics']['average_satisfaction'] < 7:
            recommendations.append("Conduct follow-up interviews to understand satisfaction issues")
        
        if analysis['overall_metrics']['completion_rate_overall'] < 85:
            recommendations.append("Review navigation design and information architecture")
        
        return recommendations
    
    def calculate_average_session_duration(self, sessions):
        """Calculate average session duration"""
        durations = []
        for session in sessions:
            if session['start_time'] and session['end_time']:
                try:
                    start = datetime.fromisoformat(session['start_time'].replace('Z', '+00:00'))
                    end = datetime.fromisoformat(session['end_time'].replace('Z', '+00:00'))
                    duration = (end - start).total_seconds() / 60  # minutes
                    durations.append(duration)
                except:
                    continue
        
        return round(statistics.mean(durations), 2) if durations else 0
    
    def get_heuristic_recommendation(self, heuristic):
        """Get recommendation for heuristic violation"""
        recommendations = {
            "Visibility of system status": "Provide clear feedback about system state and user actions",
            "Match between system and real world": "Use familiar language and concepts from user's domain",
            "User control and freedom": "Provide undo/redo functionality and clear exit options",
            "Consistency and standards": "Follow platform conventions and maintain internal consistency",
            "Error prevention": "Design to prevent errors before they occur",
            "Recognition rather than recall": "Make objects and actions visible, reduce memory load",
            "Flexibility and efficiency of use": "Provide shortcuts for experienced users",
            "Aesthetic and minimalist design": "Remove unnecessary elements, focus on essential content",
            "Help users recognize, diagnose, and recover from errors": "Provide clear error messages with solutions",
            "Help and documentation": "Provide searchable, task-oriented help content"
        }
        return recommendations.get(heuristic, "Review and improve this usability aspect")
    
    def get_accessibility_remediation(self, guideline):
        """Get remediation steps for accessibility issues"""
        remediations = {
            'Text alternatives for images': "Add alt attributes to all images describing their content or function",
            'Captions for videos': "Provide closed captions for all video content",
            'Sufficient color contrast': "Ensure 4.5:1 contrast ratio for normal text, 3:1 for large text",
            'Resizable text': "Ensure text can be resized up to 200% without assistive technology",
            'Keyboard accessible': "Ensure all functionality is available via keyboard navigation",
            'No seizure-inducing content': "Avoid content that flashes more than 3 times per second",
            'Sufficient time limits': "Provide options to extend or disable time limits",
            'Navigation assistance': "Provide multiple ways to navigate and locate content",
            'Readable text': "Use clear language and provide definitions for jargon",
            'Predictable functionality': "Ensure consistent navigation and functionality",
            'Input assistance': "Provide labels and instructions for form inputs",
            'Error identification': "Clearly identify and describe input errors",
            'Compatible with assistive technologies': "Use semantic HTML and ARIA labels appropriately",
            'Valid code': "Ensure HTML/CSS validates and follows standards"
        }
        return remediations.get(guideline, "Review accessibility guidelines for this requirement")
    
    def save_usability_tests(self):
        """Save usability tests to file"""
        with open('usability_testing/usability_tests.json', 'w') as f:
            json.dump(self.usability_tests, f, indent=2)
    
    def save_user_sessions(self):
        """Save user sessions to file"""
        with open('usability_testing/user_sessions/user_sessions.json', 'w') as f:
            json.dump(self.user_sessions, f, indent=2)
    
    def save_accessibility_checks(self):
        """Save accessibility checks to file"""
        with open('usability_testing/accessibility_reports/accessibility_audits.json', 'w') as f:
            json.dump(self.accessibility_checks, f, indent=2)
    
    def save_heuristic_evaluations(self):
        """Save heuristic evaluations to file"""
        with open('usability_testing/heuristic_evaluations/heuristic_evaluations.json', 'w') as f:
            json.dump(self.heuristic_evaluations, f, indent=2)

def demo_usability_testing():
    """Demonstrate usability testing capabilities"""
    print("🎨 USABILITY TESTING MODULE DEMO")
    print("=" * 60)
    
    utm = UsabilityTestingManager()
    
    # Create usability test
    print("📝 Creating usability test...")
    test = utm.create_usability_test(
        name="E-commerce Checkout Process",
        objective="Evaluate ease of use for online purchase flow",
        target_users=["First-time buyers", "Regular customers", "Mobile users"],
        tasks=[
            {
                'name': 'Product Search',
                'description': 'Find a specific product using search',
                'success_criteria': 'Product found within 30 seconds'
            },
            {
                'name': 'Add to Cart',
                'description': 'Add product to shopping cart',
                'success_criteria': 'Product successfully added'
            },
            {
                'name': 'Checkout Process',
                'description': 'Complete purchase with payment',
                'success_criteria': 'Order confirmation received'
            }
        ],
        success_criteria=['80% task completion', 'Average satisfaction > 7/10']
    )
    
    print(f"✅ Created test: {test['name']}")
    
    # Simulate user sessions (demo mode - no interactive input)
    print("\n👥 Simulating user sessions...")
    participants = [
        {"id": "P001", "profile": {"age": 25, "experience": "Beginner", "device": "Desktop"}},
        {"id": "P002", "profile": {"age": 35, "experience": "Intermediate", "device": "Mobile"}},
        {"id": "P003", "profile": {"age": 45, "experience": "Advanced", "device": "Tablet"}}
    ]
    
    # Create simulated sessions without interactive input
    for participant in participants:
        session = {
            'session_id': f'UXS-{len(utm.user_sessions) + 1:03d}',
            'test_id': test['test_id'],
            'participant_id': participant['id'],
            'participant_profile': participant['profile'],
            'start_time': datetime.now().isoformat(),
            'end_time': datetime.now().isoformat(),
            'status': 'Completed',
            'task_results': [
                {
                    'task_number': 1,
                    'task_name': 'Product Search',
                    'completed': True,
                    'time_taken_seconds': 25,
                    'errors_made': 0,
                    'difficulty_rating': 2,
                    'success_criteria_met': True
                },
                {
                    'task_number': 2,
                    'task_name': 'Add to Cart',
                    'completed': True,
                    'time_taken_seconds': 15,
                    'errors_made': 1,
                    'difficulty_rating': 3,
                    'success_criteria_met': True
                },
                {
                    'task_number': 3,
                    'task_name': 'Checkout Process',
                    'completed': False,
                    'time_taken_seconds': 120,
                    'errors_made': 3,
                    'difficulty_rating': 5,
                    'success_criteria_met': False
                }
            ],
            'satisfaction_score': 7
        }
        utm.user_sessions.append(session)
    
    print(f"✅ Completed {len(participants)} user sessions")
    
    # Perform heuristic evaluation
    print("\n🔍 Performing heuristic evaluation...")
    # Note: In demo mode, we'll create evaluation but skip interactive input
    evaluation = {
        'evaluation_id': f'HEU-001',
        'application_url': 'https://demo-ecommerce.com',
        'evaluator_name': 'UX Expert',
        'evaluation_date': datetime.now().isoformat(),
        'heuristic_scores': {h: {'score': 4, 'issues': '', 'weight': 1.0} for h in utm.nielsen_heuristics},
        'issues_found': [],
        'overall_score': 4.0,
        'recommendations': ['Good usability with room for enhancement']
    }
    utm.heuristic_evaluations.append(evaluation)
    
    # Perform accessibility audit
    print("\n♿ Performing accessibility audit...")
    # Note: In demo mode, we'll create audit but skip interactive input
    audit = {
        'audit_id': 'A11Y-001',
        'application_url': 'https://demo-ecommerce.com',
        'wcag_level': 'AA',
        'audit_date': datetime.now().isoformat(),
        'guideline_scores': {principle: {g: True for g in guidelines} for principle, guidelines in utm.wcag_guidelines.items()},
        'violations_found': [],
        'compliance_percentage': 95.0,
        'priority_fixes': []
    }
    utm.accessibility_checks.append(audit)
    
    # Analyze results
    print("\n📊 Analyzing results...")
    analysis = utm.analyze_user_testing_results(test['test_id'])
    
    print(f"""
🎨 USABILITY TESTING SUMMARY:
• Usability Tests: {len(utm.usability_tests)}
• User Sessions: {len(utm.user_sessions)}
• Heuristic Evaluations: {len(utm.heuristic_evaluations)}
• Accessibility Audits: {len(utm.accessibility_checks)}

📈 Test Results:
• Overall Satisfaction: {analysis['overall_metrics']['average_satisfaction']}/10
• Task Completion: {analysis['overall_metrics']['completion_rate_overall']}%
• Session Duration: {analysis['overall_metrics']['average_session_duration']} minutes

🔍 Heuristic Score: {evaluation['overall_score']}/5
♿ Accessibility: {audit['compliance_percentage']}% WCAG compliant

💡 Key Findings: {len(analysis['key_findings'])} insights identified
🎯 Recommendations: {len(analysis['recommendations'])} improvements suggested
""")
    
    print("✅ Usability Testing Module ready!")
    return utm

if __name__ == "__main__":
    demo_usability_testing()
