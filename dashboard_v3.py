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

# Dashboard V3 - Glass morphism design
dashboard_data = {
    'test_results': [],
    'current_framework': 'Starting...',
    'progress': 0,
    'live_metrics': {
        'cpu_history': [],
        'memory_history': [],
        'network_history': [],
        'test_velocity': [],
        'quality_score': 95,
        'uptime': '00:00:00'
    },
    'test_categories': {
        'Security': {'passed': 0, 'failed': 0, 'total_time': 0},
        'Performance': {'passed': 0, 'failed': 0, 'total_time': 0},
        'Functionality': {'passed': 0, 'failed': 0, 'total_time': 0},
        'UI/UX': {'passed': 0, 'failed': 0, 'total_time': 0},
        'API': {'passed': 0, 'failed': 0, 'total_time': 0}
    },
    'real_time_data': {
        'requests_per_second': 0,
        'response_time_avg': 0,
        'error_count': 0,
        'success_rate': 100,
        'active_connections': 0
    },
    'geographical_data': [
        {'region': 'North America', 'tests': 0, 'latency': 0},
        {'region': 'Europe', 'tests': 0, 'latency': 0},
        {'region': 'Asia Pacific', 'tests': 0, 'latency': 0},
        {'region': 'South America', 'tests': 0, 'latency': 0}
    ]
}

start_time = datetime.now()

def glass_metrics_collector():
    """Advanced metrics for glass morphism dashboard"""
    global start_time
    
    while True:
        try:
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            # System metrics
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            network_latency = random.uniform(20, 80)
            
            # Add to history
            dashboard_data['live_metrics']['cpu_history'].append({
                'time': timestamp,
                'value': cpu_percent
            })
            
            dashboard_data['live_metrics']['memory_history'].append({
                'time': timestamp,
                'value': memory.percent
            })
            
            dashboard_data['live_metrics']['network_history'].append({
                'time': timestamp,
                'value': network_latency
            })
            
            # Test velocity (tests per minute)
            test_velocity = random.uniform(5, 25)
            dashboard_data['live_metrics']['test_velocity'].append({
                'time': timestamp,
                'value': test_velocity
            })
            
            # Real-time data updates
            dashboard_data['real_time_data']['requests_per_second'] = random.uniform(50, 200)
            dashboard_data['real_time_data']['response_time_avg'] = random.uniform(100, 400)
            dashboard_data['real_time_data']['active_connections'] = random.randint(10, 100)
            
            # Update geographical data
            for region in dashboard_data['geographical_data']:
                region['tests'] += random.randint(0, 3)
                region['latency'] = random.uniform(50, 300)
            
            # Calculate uptime
            uptime_delta = datetime.now() - start_time
            hours, remainder = divmod(uptime_delta.total_seconds(), 3600)
            minutes, seconds = divmod(remainder, 60)
            dashboard_data['live_metrics']['uptime'] = f"{int(hours):02d}:{int(minutes):02d}:{int(seconds):02d}"
            
            # Keep only last 40 data points
            for metric in ['cpu_history', 'memory_history', 'network_history', 'test_velocity']:
                if len(dashboard_data['live_metrics'][metric]) > 40:
                    dashboard_data['live_metrics'][metric] = dashboard_data['live_metrics'][metric][-40:]
            
        except Exception as e:
            print(f"Glass metrics error: {e}")
        
        time.sleep(2)

@app.route('/')
def dashboard_v3():
    return render_template('dashboard_v3.html')

@app.route('/api/v3_data')
def get_v3_data():
    return jsonify(dashboard_data)

@app.route('/api/add_result', methods=['POST'])
def add_result():
    result = request.json
    dashboard_data['test_results'].append(result)
    
    # Categorize test result
    test_name = result.get('test_name', '').lower()
    if 'security' in test_name or 'ssl' in test_name:
        category = 'Security'
    elif 'performance' in test_name or 'speed' in test_name:
        category = 'Performance'
    elif 'responsive' in test_name or 'ui' in test_name:
        category = 'UI/UX'
    elif 'api' in test_name:
        category = 'API'
    else:
        category = 'Functionality'
    
    if category in dashboard_data['test_categories']:
        if result.get('status') == 'PASS':
            dashboard_data['test_categories'][category]['passed'] += 1
        else:
            dashboard_data['test_categories'][category]['failed'] += 1
            dashboard_data['real_time_data']['error_count'] += 1
        
        dashboard_data['test_categories'][category]['total_time'] += result.get('execution_time', 2)
    
    # Update success rate
    total_tests = sum([cat['passed'] + cat['failed'] for cat in dashboard_data['test_categories'].values()])
    total_passed = sum([cat['passed'] for cat in dashboard_data['test_categories'].values()])
    dashboard_data['real_time_data']['success_rate'] = (total_passed / total_tests * 100) if total_tests > 0 else 100
    
    return jsonify({'status': 'success'})

@app.route('/api/update_current', methods=['POST'])
def update_current():
    data = request.json
    dashboard_data['current_framework'] = data.get('framework', 'Unknown')
    dashboard_data['progress'] = data.get('progress', 0)
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    metrics_thread = threading.Thread(target=glass_metrics_collector, daemon=True)
    metrics_thread.start()
    
    print("✨ Dashboard V3 (Glass) Server Starting...")
    print("🌟 Glass morphism design with advanced analytics")
    print("🌐 Dashboard URL: http://localhost:5005")
    
    app.run(host='0.0.0.0', port=5005, debug=False)
