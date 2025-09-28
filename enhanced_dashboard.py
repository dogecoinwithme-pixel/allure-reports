import flask
from flask import Flask, render_template, jsonify, request
import json
import time
import threading
import psutil
import random
from datetime import datetime, timedelta
import os

app = Flask(__name__)

# Enhanced dashboard data storage
dashboard_data = {
    'test_results': [],
    'current_framework': 'Starting...',
    'progress': 0,
    'performance_history': [],
    'cpu_usage': [],
    'memory_usage': [],
    'network_latency': [],
    'test_execution_times': [],
    'real_time_stats': {
        'tests_passed': 0,
        'tests_failed': 0,
        'avg_response_time': 0,
        'current_cpu': 0,
        'current_memory': 0,
        'threat_level': 'LOW'
    },
    'framework_breakdown': {
        'Selenium': {'passed': 0, 'failed': 0, 'time': 0},
        'Playwright': {'passed': 0, 'failed': 0, 'time': 0},
        'Cypress': {'passed': 0, 'failed': 0, 'time': 0},
        'API': {'passed': 0, 'failed': 0, 'time': 0},
        'Azure': {'passed': 0, 'failed': 0, 'time': 0}
    }
}

def collect_system_metrics():
    """Continuously collect system performance metrics"""
    while True:
        try:
            # CPU and Memory
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            
            # Network simulation (in real scenario, measure actual latency)
            network_latency = random.uniform(10, 100)
            
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            # Store metrics
            dashboard_data['cpu_usage'].append({
                'time': timestamp,
                'value': cpu_percent
            })
            
            dashboard_data['memory_usage'].append({
                'time': timestamp,
                'value': memory.percent
            })
            
            dashboard_data['network_latency'].append({
                'time': timestamp,
                'value': network_latency
            })
            
            # Keep only last 50 data points
            for metric in ['cpu_usage', 'memory_usage', 'network_latency']:
                if len(dashboard_data[metric]) > 50:
                    dashboard_data[metric] = dashboard_data[metric][-50:]
            
            # Update real-time stats
            dashboard_data['real_time_stats']['current_cpu'] = cpu_percent
            dashboard_data['real_time_stats']['current_memory'] = memory.percent
            
        except Exception as e:
            print(f"Metrics collection error: {e}")
        
        time.sleep(2)

@app.route('/')
def enhanced_dashboard():
    return render_template('enhanced_dashboard.html')

@app.route('/api/enhanced_data')
def get_enhanced_data():
    return jsonify(dashboard_data)

@app.route('/api/add_result', methods=['POST'])
def add_result():
    result = request.json
    dashboard_data['test_results'].append(result)
    
    # Update framework breakdown
    framework = result.get('framework', 'Unknown')
    if framework in dashboard_data['framework_breakdown']:
        if result.get('status') == 'PASS':
            dashboard_data['framework_breakdown'][framework]['passed'] += 1
            dashboard_data['real_time_stats']['tests_passed'] += 1
        else:
            dashboard_data['framework_breakdown'][framework]['failed'] += 1
            dashboard_data['real_time_stats']['tests_failed'] += 1
    
    # Add execution time data
    exec_time = result.get('execution_time', random.uniform(1, 5))
    dashboard_data['test_execution_times'].append({
        'test': result.get('test_name', 'Unknown'),
        'time': exec_time,
        'framework': framework
    })
    
    return jsonify({'status': 'success'})

@app.route('/api/update_current', methods=['POST'])
def update_current():
    data = request.json
    dashboard_data['current_framework'] = data.get('framework', 'Unknown')
    dashboard_data['progress'] = data.get('progress', 0)
    return jsonify({'status': 'success'})

@app.route('/api/performance_snapshot')
def performance_snapshot():
    """Get current performance snapshot"""
    total_tests = dashboard_data['real_time_stats']['tests_passed'] + dashboard_data['real_time_stats']['tests_failed']
    success_rate = (dashboard_data['real_time_stats']['tests_passed'] / total_tests * 100) if total_tests > 0 else 0
    
    return jsonify({
        'success_rate': round(success_rate, 1),
        'total_tests': total_tests,
        'avg_cpu': round(sum([m['value'] for m in dashboard_data['cpu_usage'][-10:]]) / 10, 1) if dashboard_data['cpu_usage'] else 0,
        'avg_memory': round(sum([m['value'] for m in dashboard_data['memory_usage'][-10:]]) / 10, 1) if dashboard_data['memory_usage'] else 0,
        'avg_latency': round(sum([m['value'] for m in dashboard_data['network_latency'][-10:]]) / 10, 1) if dashboard_data['network_latency'] else 0
    })

if __name__ == '__main__':
    # Start metrics collection in background
    metrics_thread = threading.Thread(target=collect_system_metrics, daemon=True)
    metrics_thread.start()
    
    print("🚀 Enhanced Dashboard Server Starting...")
    print("📊 Real-time metrics collection enabled")
    print("🌐 Dashboard URL: http://localhost:5003")
    
    app.run(host='0.0.0.0', port=5003, debug=False)
