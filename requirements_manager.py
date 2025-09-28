#!/usr/bin/env python3
"""
📋 REQUIREMENTS MANAGEMENT MODULE
Complete requirements analysis, traceability, and test case generation
"""

import json
import pandas as pd
from datetime import datetime
import os
import re

class RequirementsManager:
    def __init__(self):
        self.requirements = []
        self.test_cases = []
        self.traceability_matrix = {}
        self.requirement_changes = []
        
        # Create requirements directory
        os.makedirs('requirements_management', exist_ok=True)
        os.makedirs('requirements_management/requirements', exist_ok=True)
        os.makedirs('requirements_management/test_cases', exist_ok=True)
        os.makedirs('requirements_management/traceability', exist_ok=True)
        
    def parse_requirements_document(self, file_path):
        """Parse requirements from various document formats"""
        requirements = []
        
        try:
            if file_path.endswith('.txt'):
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                # Extract requirements using patterns
                req_patterns = [
                    r'REQ-\d+:?\s*(.+)',
                    r'Requirement\s+\d+:?\s*(.+)',
                    r'R\d+:?\s*(.+)',
                    r'^\d+\.\s*(.+)',
                    r'•\s*(.+)',
                    r'-\s*(.+)'
                ]
                
                for pattern in req_patterns:
                    matches = re.findall(pattern, content, re.MULTILINE | re.IGNORECASE)
                    for match in matches:
                        if len(match.strip()) > 10:  # Valid requirement length
                            requirements.append({
                                'id': f'REQ-{len(requirements) + 1:03d}',
                                'description': match.strip(),
                                'priority': 'Medium',
                                'type': 'Functional',
                                'status': 'Active',
                                'source': file_path,
                                'created_date': datetime.now().isoformat()
                            })
            
            self.requirements.extend(requirements)
            self.save_requirements()
            return requirements
            
        except Exception as e:
            print(f"Error parsing requirements: {e}")
            return []
    
    def create_requirement(self, description, priority='Medium', req_type='Functional'):
        """Create a new requirement manually"""
        requirement = {
            'id': f'REQ-{len(self.requirements) + 1:03d}',
            'description': description,
            'priority': priority,
            'type': req_type,
            'status': 'Active',
            'source': 'Manual Entry',
            'created_date': datetime.now().isoformat()
        }
        
        self.requirements.append(requirement)
        self.save_requirements()
        return requirement
    
    def generate_test_cases_from_requirements(self):
        """Automatically generate test cases from requirements"""
        test_cases = []
        
        for req in self.requirements:
            # Generate positive test cases
            positive_test = {
                'test_id': f'TC-{len(test_cases) + 1:03d}',
                'requirement_id': req['id'],
                'title': f"Verify {req['description'][:50]}...",
                'description': f"Test that the system correctly implements: {req['description']}",
                'test_type': 'Positive',
                'priority': req['priority'],
                'steps': [
                    "1. Navigate to the relevant system area",
                    "2. Execute the required functionality",
                    "3. Verify expected behavior occurs",
                    "4. Confirm no errors are displayed"
                ],
                'expected_result': f"System implements {req['description']} correctly",
                'status': 'Not Executed',
                'created_date': datetime.now().isoformat()
            }
            test_cases.append(positive_test)
            
            # Generate negative test cases for critical requirements
            if req['priority'] in ['High', 'Critical']:
                negative_test = {
                    'test_id': f'TC-{len(test_cases) + 1:03d}',
                    'requirement_id': req['id'],
                    'title': f"Verify error handling for {req['description'][:40]}...",
                    'description': f"Test error handling when {req['description']} fails",
                    'test_type': 'Negative',
                    'priority': req['priority'],
                    'steps': [
                        "1. Navigate to the relevant system area",
                        "2. Attempt invalid/boundary conditions",
                        "3. Verify appropriate error handling",
                        "4. Confirm system remains stable"
                    ],
                    'expected_result': "System handles errors gracefully with appropriate messages",
                    'status': 'Not Executed',
                    'created_date': datetime.now().isoformat()
                }
                test_cases.append(negative_test)
        
        self.test_cases.extend(test_cases)
        self.save_test_cases()
        return test_cases
    
    def create_traceability_matrix(self):
        """Create requirement-to-test traceability matrix"""
        matrix = {}
        
        for req in self.requirements:
            req_id = req['id']
            matrix[req_id] = {
                'requirement': req['description'],
                'priority': req['priority'],
                'test_cases': [],
                'coverage_status': 'Not Covered'
            }
            
            # Find associated test cases
            for test in self.test_cases:
                if test['requirement_id'] == req_id:
                    matrix[req_id]['test_cases'].append({
                        'test_id': test['test_id'],
                        'title': test['title'],
                        'status': test['status']
                    })
            
            # Update coverage status
            if matrix[req_id]['test_cases']:
                executed_tests = [t for t in matrix[req_id]['test_cases'] if t['status'] == 'Passed']
                if executed_tests:
                    matrix[req_id]['coverage_status'] = 'Covered'
                else:
                    matrix[req_id]['coverage_status'] = 'Test Cases Created'
        
        self.traceability_matrix = matrix
        self.save_traceability_matrix()
        return matrix
    
    def track_requirement_change(self, req_id, old_description, new_description, reason):
        """Track changes to requirements"""
        change = {
            'change_id': f'CHG-{len(self.requirement_changes) + 1:03d}',
            'requirement_id': req_id,
            'old_description': old_description,
            'new_description': new_description,
            'reason': reason,
            'change_date': datetime.now().isoformat(),
            'impact_analysis': self.analyze_change_impact(req_id)
        }
        
        self.requirement_changes.append(change)
        self.save_requirement_changes()
        return change
    
    def analyze_change_impact(self, req_id):
        """Analyze impact of requirement changes on test cases"""
        impacted_tests = []
        
        for test in self.test_cases:
            if test['requirement_id'] == req_id:
                impacted_tests.append({
                    'test_id': test['test_id'],
                    'title': test['title'],
                    'impact': 'Requires Review'
                })
        
        return {
            'impacted_test_count': len(impacted_tests),
            'impacted_tests': impacted_tests,
            'recommended_action': 'Review and update test cases' if impacted_tests else 'No test impact'
        }
    
    def save_requirements(self):
        """Save requirements to file"""
        with open('requirements_management/requirements/requirements.json', 'w') as f:
            json.dump(self.requirements, f, indent=2)
    
    def save_test_cases(self):
        """Save test cases to file"""
        with open('requirements_management/test_cases/test_cases.json', 'w') as f:
            json.dump(self.test_cases, f, indent=2)
    
    def save_traceability_matrix(self):
        """Save traceability matrix to file"""
        with open('requirements_management/traceability/traceability_matrix.json', 'w') as f:
            json.dump(self.traceability_matrix, f, indent=2)
    
    def save_requirement_changes(self):
        """Save requirement changes to file"""
        with open('requirements_management/requirements/requirement_changes.json', 'w') as f:
            json.dump(self.requirement_changes, f, indent=2)
    
    def generate_requirements_report(self):
        """Generate comprehensive requirements report"""
        report = {
            'summary': {
                'total_requirements': len(self.requirements),
                'total_test_cases': len(self.test_cases),
                'requirements_covered': len([r for r in self.traceability_matrix.values() if r['coverage_status'] == 'Covered']),
                'requirements_with_tests': len([r for r in self.traceability_matrix.values() if r['test_cases']]),
                'coverage_percentage': 0
            },
            'requirements_by_priority': {},
            'requirements_by_type': {},
            'coverage_analysis': self.traceability_matrix,
            'recent_changes': self.requirement_changes[-10:] if self.requirement_changes else []
        }
        
        # Calculate coverage percentage
        if self.traceability_matrix:
            covered = len([r for r in self.traceability_matrix.values() if r['coverage_status'] == 'Covered'])
            report['summary']['coverage_percentage'] = (covered / len(self.traceability_matrix)) * 100
        
        # Group by priority
        for req in self.requirements:
            priority = req['priority']
            if priority not in report['requirements_by_priority']:
                report['requirements_by_priority'][priority] = 0
            report['requirements_by_priority'][priority] += 1
        
        # Group by type
        for req in self.requirements:
            req_type = req['type']
            if req_type not in report['requirements_by_type']:
                report['requirements_by_type'][req_type] = 0
            report['requirements_by_type'][req_type] += 1
        
        # Save report
        report_path = f'requirements_management/requirements_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        return report

def demo_requirements_management():
    """Demonstrate requirements management capabilities"""
    print("🚀 REQUIREMENTS MANAGEMENT MODULE DEMO")
    print("=" * 60)
    
    rm = RequirementsManager()
    
    # Create sample requirements
    sample_requirements = [
        "User must be able to login with valid credentials",
        "System must validate user input for SQL injection attempts",
        "Application must load within 3 seconds",
        "User interface must be responsive on mobile devices",
        "System must encrypt sensitive data in transit",
        "Users must be able to reset their password via email",
        "System must log all security-related events",
        "Application must be compatible with modern browsers"
    ]
    
    print("📋 Creating sample requirements...")
    for req_desc in sample_requirements:
        priority = 'High' if 'security' in req_desc.lower() or 'encrypt' in req_desc.lower() else 'Medium'
        req_type = 'Security' if 'security' in req_desc.lower() or 'encrypt' in req_desc.lower() else 'Functional'
        rm.create_requirement(req_desc, priority, req_type)
    
    print(f"✅ Created {len(rm.requirements)} requirements")
    
    print("\n🧪 Generating test cases from requirements...")
    test_cases = rm.generate_test_cases_from_requirements()
    print(f"✅ Generated {len(test_cases)} test cases")
    
    print("\n🔗 Creating traceability matrix...")
    matrix = rm.create_traceability_matrix()
    print(f"✅ Created traceability for {len(matrix)} requirements")
    
    print("\n📊 Generating requirements report...")
    report = rm.generate_requirements_report()
    
    print(f"""
📈 REQUIREMENTS SUMMARY:
• Total Requirements: {report['summary']['total_requirements']}
• Total Test Cases: {report['summary']['total_test_cases']}
• Requirements with Tests: {report['summary']['requirements_with_tests']}
• Coverage Percentage: {report['summary']['coverage_percentage']:.1f}%

📋 By Priority: {report['requirements_by_priority']}
📋 By Type: {report['requirements_by_type']}
""")
    
    print("✅ Requirements Management Module ready!")
    return rm

if __name__ == "__main__":
    demo_requirements_management()
