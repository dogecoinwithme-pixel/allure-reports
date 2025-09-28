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

# Dashboard V2 data with more advanced metrics
dashboard_data = {
    'test_results': [],
    'current_framework': 'Starting...',
    'progress': 0,
    'advanced_metrics': {
        'response_times': [],
        'error_rates': [],
        'throughput': [],
        'security_scores': [],
        'performance_index': 100
    },
    'heatmap_data': [],
    'network_topology': {
        'endpoints_tested': 0,
        'vulnerabilities_found': 0,
        'ssl_certificates': 0
    },
    'real_time_alerts': [],
    'framework_health': {
        'Selenium': {'health': 100, 'last_update': datetime.now()},
        'Playwright': {'health': 100, 'last_update': datetime.now()},
        'Cypress': {'health': 100, 'last_update': datetime.now()},
        'API': {'health': 100, 'last_update': datetime.now()},
        'Azure': {'health': 100, 'last_update': datetime.now()}
    }
}

def advanced_metrics_collector():
    """Collect advanced performance and security metrics"""
    while True:
        try:
            timestamp = datetime.now().strftime('%H:%M:%S')
            
            # Simulate advanced metrics
            response_time = random.uniform(50, 500)
            error_rate = random.uniform(0, 10)
            throughput = random.uniform(100, 1000)
            security_score = random.uniform(70, 100)
            
            dashboard_data['advanced_metrics']['response_times'].append({
                'time': timestamp,
                'value': response_time
            })
            
            dashboard_data['advanced_metrics']['error_rates'].append({
                'time': timestamp,
                'value': error_rate
            })
            
            dashboard_data['advanced_metrics']['throughput'].append({
                'time': timestamp,
                'value': throughput
            })
            
            dashboard_data['advanced_metrics']['security_scores'].append({
                'time': timestamp,
                'value': security_score
            })
            
            # Generate heatmap data
            dashboard_data['heatmap_data'] = [
                {'x': i, 'y': j, 'value': random.randint(1, 100)}
                for i in range(10) for j in range(10)
            ]
            
            # Keep only last 30 data points
            for metric in ['response_times', 'error_rates', 'throughput', 'security_scores']:
                if len(dashboard_data['advanced_metrics'][metric]) > 30:
                    dashboard_data['advanced_metrics'][metric] = dashboard_data['advanced_metrics'][metric][-30:]
            
            # Update framework health
            for framework in dashboard_data['framework_health']:
                dashboard_data['framework_health'][framework]['health'] = random.uniform(85, 100)
                dashboard_data['framework_health'][framework]['last_update'] = datetime.now()
            
            # Generate alerts
            if error_rate > 8:
                dashboard_data['real_time_alerts'].append({
                    'time': timestamp,
                    'level': 'HIGH',
                    'message': f'High error rate detected: {error_rate:.1f}%'
                })
            
            if response_time > 400:
                dashboard_data['real_time_alerts'].append({
                    'time': timestamp,
                    'level': 'MEDIUM',
                    'message': f'Slow response time: {response_time:.0f}ms'
                })
            
            # Keep only last 5 alerts
            dashboard_data['real_time_alerts'] = dashboard_data['real_time_alerts'][-5:]
            
        except Exception as e:
            print(f"Advanced metrics error: {e}")
        
        time.sleep(3)

@app.route('/')
def dashboard_v2():
    return render_template('dashboard_v2.html')

@app.route('/api/v2_data')
def get_v2_data():
    return jsonify(dashboard_data)

@app.route('/api/add_result', methods=['POST'])
def add_result():
    result = request.json
    dashboard_data['test_results'].append(result)
    
    # Update network topology
    dashboard_data['network_topology']['endpoints_tested'] += 1
    if result.get('status') == 'FAIL':
        dashboard_data['network_topology']['vulnerabilities_found'] += 1
    
    return jsonify({'status': 'success'})

@app.route('/api/update_current', methods=['POST'])
def update_current():
    data = request.json
    dashboard_data['current_framework'] = data.get('framework', 'Unknown')
    dashboard_data['progress'] = data.get('progress', 0)
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    metrics_thread = threading.Thread(target=advanced_metrics_collector, daemon=True)
    metrics_thread.start()
    
    print("🔥 Dashboard V2 Server Starting...")
    print("📊 Advanced metrics & heatmaps enabled")
    print("🌐 Dashboard URL: http://localhost:5004")
    
    app.run(host='0.0.0.0', port=5004, debug=False)
