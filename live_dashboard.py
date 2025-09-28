#!/usr/bin/env python3
"""
🔴 LIVE QA TESTING DASHBOARD
Real-time data visualization during test execution
"""

import json
import time
import threading
from flask import Flask, render_template, jsonify, request
from datetime import datetime
import os

app = Flask(__name__)

class LiveDashboard:
    def __init__(self):
        self.test_data = {
            'current_test': 'Initializing...',
            'progress': 0,
            'total_tests': 0,
            'passed': 0,
            'failed': 0,
            'current_framework': 'Setup',
            'test_history': [],
            'framework_status': {
                'Selenium': {'status': 'pending', 'tests': 0, 'passed': 0},
                'Playwright': {'status': 'pending', 'tests': 0, 'passed': 0},
                'Cypress': {'status': 'pending', 'tests': 0, 'passed': 0},
                'API': {'status': 'pending', 'tests': 0, 'passed': 0},
                'Azure': {'status': 'pending', 'tests': 0, 'passed': 0}
            },
            'start_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'elapsed_time': '00:00:00'
        }
        
    def update_progress(self, current_test, framework, status='running'):
        """Update current test progress"""
        self.test_data['current_test'] = current_test
        self.test_data['current_framework'] = framework
        
        # Update framework status
        if framework in self.test_data['framework_status']:
            self.test_data['framework_status'][framework]['status'] = status
            
        # Calculate elapsed time
        start_time = datetime.strptime(self.test_data['start_time'], '%Y-%m-%d %H:%M:%S')
        elapsed = datetime.now() - start_time
        self.test_data['elapsed_time'] = str(elapsed).split('.')[0]
        
    def add_test_result(self, test_name, framework, status, threat_level, reason=''):
        """Add a completed test result"""
        result = {
            'test_name': test_name,
            'framework': framework,
            'status': status,
            'threat_level': threat_level,
            'reason': reason,
            'timestamp': datetime.now().strftime('%H:%M:%S')
        }
        
        self.test_data['test_history'].append(result)
        
        # Update counters
        if status == 'PASS':
            self.test_data['passed'] += 1
        else:
            self.test_data['failed'] += 1
            
        self.test_data['total_tests'] = self.test_data['passed'] + self.test_data['failed']
        
        # Update framework statistics
        if framework in self.test_data['framework_status']:
            self.test_data['framework_status'][framework]['tests'] += 1
            if status == 'PASS':
                self.test_data['framework_status'][framework]['passed'] += 1
                self.test_data['framework_status'][framework]['status'] = 'passed'
            else:
                self.test_data['framework_status'][framework]['status'] = 'failed'
                
        # Update progress percentage
        expected_total = 11  # Based on our framework
        self.test_data['progress'] = min(100, (self.test_data['total_tests'] / expected_total) * 100)
        
        # Store performance metrics for charts
        if 'performance_history' not in self.test_data:
            self.test_data['performance_history'] = []
            
        # Extract performance data from test reasons
        performance_data = {
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'test_count': self.test_data['total_tests'],
            'success_rate': (self.test_data['passed'] / self.test_data['total_tests'] * 100) if self.test_data['total_tests'] > 0 else 0,
            'response_time': 0,
            'load_time': 0
        }
        
        # Extract metrics from reason text
        if 'ms' in reason:
            import re
            matches = re.findall(r'(\d+)ms', reason)
            if matches:
                if 'load' in reason.lower() or 'performance' in test_name.lower():
                    performance_data['load_time'] = int(matches[0])
                elif 'api' in test_name.lower() or 'response' in reason.lower():
                    performance_data['response_time'] = int(matches[0])
        
        self.test_data['performance_history'].append(performance_data)
        
        # Keep only last 20 data points for performance
        if len(self.test_data['performance_history']) > 20:
            self.test_data['performance_history'] = self.test_data['performance_history'][-20:]

# Global dashboard instance
dashboard = LiveDashboard()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('live_dashboard.html')

@app.route('/api/data')
def get_data():
    """API endpoint for real-time data"""
    return jsonify(dashboard.test_data)

@app.route('/api/update_current', methods=['POST'])
def update_current():
    """Update current test status"""
    try:
        from flask import request
        data = request.get_json()
        dashboard.update_progress(data.get('current_test', ''), data.get('framework', ''))
        return jsonify({'status': 'updated'})
    except:
        return jsonify({'status': 'error'})

@app.route('/api/add_result', methods=['POST'])
def add_result():
    """Add a completed test result"""
    try:
        from flask import request
        data = request.get_json()
        dashboard.add_test_result(
            data.get('test_name', ''),
            data.get('framework', ''),
            data.get('status', ''),
            data.get('threat_level', 'INFO'),
            data.get('reason', '')
        )
        return jsonify({'status': 'added'})
    except:
        return jsonify({'status': 'error'})

def start_dashboard_server():
    """Start the Flask dashboard server"""
    print("🔴 Starting Live Dashboard Server...")
    print("🌐 Dashboard URL: http://localhost:5002")
    app.run(host='localhost', port=5002, debug=False, use_reloader=False)

if __name__ == '__main__':
    start_dashboard_server()
