#!/usr/bin/env python3
"""
🚀 COMPREHENSIVE QA DASHBOARD
Real-time test results viewer and management system
"""

from flask import Flask, render_template_string, request, jsonify
import os
import json
import glob
from datetime import datetime
import threading
import webbrowser

app = Flask(__name__)

DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🚀 Comprehensive QA Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .dashboard { 
            max-width: 1400px; 
            margin: 0 auto; 
            background: rgba(255,255,255,0.95); 
            border-radius: 15px; 
            padding: 30px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        .header { 
            text-align: center; 
            margin-bottom: 40px; 
            color: #333;
        }
        .header h1 { 
            font-size: 3em; 
            margin-bottom: 10px;
            background: linear-gradient(45deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .controls { 
            display: flex; 
            justify-content: space-between; 
            align-items: center; 
            margin-bottom: 30px;
            flex-wrap: wrap;
            gap: 15px;
        }
        .btn { 
            padding: 12px 24px; 
            border: none; 
            border-radius: 8px; 
            cursor: pointer; 
            font-weight: bold;
            transition: all 0.3s ease;
            text-decoration: none;
            display: inline-block;
        }
        .btn-primary { 
            background: linear-gradient(45deg, #667eea, #764ba2); 
            color: white; 
        }
        .btn-success { 
            background: linear-gradient(45deg, #56ab2f, #a8e6cf); 
            color: white; 
        }
        .btn:hover { 
            transform: translateY(-2px); 
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        }
        .stats-grid { 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); 
            gap: 20px; 
            margin-bottom: 40px;
        }
        .stat-card { 
            background: white; 
            padding: 25px; 
            border-radius: 12px; 
            text-align: center;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            border-left: 4px solid;
        }
        .stat-card.total { border-color: #007bff; }
        .stat-card.passed { border-color: #28a745; }
        .stat-card.failed { border-color: #dc3545; }
        .stat-card.threats { border-color: #6f42c1; }
        .stat-number { 
            font-size: 2.5em; 
            font-weight: bold; 
            margin-bottom: 10px;
            color: #333;
        }
        .stat-label { 
            color: #666; 
            text-transform: uppercase; 
            font-size: 0.9em; 
            letter-spacing: 1px;
        }
        .reports-section { 
            background: white; 
            border-radius: 12px; 
            padding: 30px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        .reports-grid { 
            display: grid; 
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); 
            gap: 20px;
        }
        .report-card { 
            border: 1px solid #ddd; 
            border-radius: 8px; 
            padding: 20px;
            background: #f8f9fa;
            transition: all 0.3s ease;
        }
        .report-card:hover { 
            transform: translateY(-3px); 
            box-shadow: 0 6px 20px rgba(0,0,0,0.1);
        }
        .report-title { 
            font-weight: bold; 
            margin-bottom: 10px; 
            color: #333;
            font-size: 1.1em;
        }
        .report-meta { 
            color: #666; 
            font-size: 0.9em; 
            margin-bottom: 15px;
        }
        .status { 
            padding: 6px 12px; 
            border-radius: 20px; 
            font-size: 0.8em; 
            font-weight: bold;
            display: inline-block;
            margin-bottom: 10px;
        }
        .status.success { 
            background: #d4edda; 
            color: #155724; 
            border: 1px solid #c3e6cb;
        }
        .status.danger { 
            background: #f8d7da; 
            color: #721c24; 
            border: 1px solid #f5c6cb;
        }
        .auto-refresh { 
            color: #666; 
            font-size: 0.9em;
            margin-top: 20px;
            text-align: center;
        }
        .live-indicator { 
            display: inline-block; 
            width: 8px; 
            height: 8px; 
            background: #28a745; 
            border-radius: 50%; 
            margin-right: 8px;
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.5; }
            100% { opacity: 1; }
        }
    </style>
    <script>
        function runTests() {
            document.getElementById('runBtn').disabled = true;
            document.getElementById('runBtn').textContent = 'Running Tests...';
            
            fetch('/run-tests', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    alert(data.message);
                    location.reload();
                })
                .catch(error => {
                    alert('Error: ' + error);
                    document.getElementById('runBtn').disabled = false;
                    document.getElementById('runBtn').textContent = '🚀 Run New Tests';
                });
        }
        
        // Auto-refresh every 30 seconds
        setInterval(() => {
            location.reload();
        }, 30000);
    </script>
</head>
<body>
    <div class="dashboard">
        <div class="header">
            <h1>🚀 Comprehensive QA Dashboard</h1>
            <p>Real-time Multi-Tool Testing Suite Management</p>
        </div>
        
        <div class="controls">
            <div>
                <button class="btn btn-primary" id="runBtn" onclick="runTests()">🚀 Run New Tests</button>
                <a href="/latest-report" class="btn btn-success" target="_blank">📊 View Latest Report</a>
            </div>
            <div class="auto-refresh">
                <span class="live-indicator"></span>
                Auto-refreshing every 30 seconds
            </div>
        </div>
        
        <div class="stats-grid">
            <div class="stat-card total">
                <div class="stat-number">{{ stats.total_reports }}</div>
                <div class="stat-label">Total Reports</div>
            </div>
            <div class="stat-card passed">
                <div class="stat-number">{{ stats.latest_passed }}</div>
                <div class="stat-label">Latest Passed</div>
            </div>
            <div class="stat-card failed">
                <div class="stat-number">{{ stats.latest_failed }}</div>
                <div class="stat-label">Latest Failed</div>
            </div>
            <div class="stat-card threats">
                <div class="stat-number">{{ stats.total_threats }}</div>
                <div class="stat-label">Active Threats</div>
            </div>
        </div>
        
        <div class="reports-section">
            <h2 style="margin-bottom: 20px; color: #333;">📈 Recent Test Reports</h2>
            <div class="reports-grid">
                {% for report in reports %}
                <div class="report-card">
                    <div class="report-title">{{ report.name }}</div>
                    <div class="report-meta">{{ report.timestamp }}</div>
                    {% if report.success_rate >= 80 %}
                    <span class="status success">✅ {{ report.passed }}/{{ report.total }} PASSED</span>
                    {% else %}
                    <span class="status danger">❌ {{ report.failed }}/{{ report.total }} FAILED</span>
                    {% endif %}
                    <div style="margin-top: 10px;">
                        <a href="{{ report.path }}" target="_blank" class="btn btn-primary" style="font-size: 0.9em; padding: 8px 16px;">View Report</a>
                    </div>
                </div>
                {% endfor %}
            </div>
        </div>
    </div>
</body>
</html>
"""

def get_report_stats():
    """Get statistics from all reports"""
    reports_dir = os.path.join(os.getcwd(), 'qa_reports')
    
    if not os.path.exists(reports_dir):
        return {
            'total_reports': 0,
            'latest_passed': 0,
            'latest_failed': 0,
            'total_threats': 0
        }
    
    reports = []
    for file in glob.glob(os.path.join(reports_dir, '*.html')):
        try:
            with open(file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Extract basic stats from HTML content
            passed = content.count('PASS')
            failed = content.count('FAIL')
            total = passed + failed
            
            timestamp = os.path.getmtime(file)
            
            reports.append({
                'name': os.path.basename(file),
                'path': f'/report/{os.path.basename(file)}',
                'timestamp': datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S'),
                'passed': passed,
                'failed': failed,
                'total': total,
                'success_rate': (passed / total * 100) if total > 0 else 0
            })
        except Exception as e:
            print(f"Error processing {file}: {e}")
    
    # Sort by timestamp (newest first)
    reports.sort(key=lambda x: x['timestamp'], reverse=True)
    
    latest = reports[0] if reports else {'passed': 0, 'failed': 0}
    
    return {
        'total_reports': len(reports),
        'latest_passed': latest['passed'],
        'latest_failed': latest['failed'],
        'total_threats': sum(r['failed'] for r in reports[:5])  # Threats from last 5 reports
    }, reports[:10]  # Return last 10 reports

@app.route('/')
def dashboard():
    """Main dashboard page"""
    stats, reports = get_report_stats()
    return render_template_string(DASHBOARD_TEMPLATE, stats=stats, reports=reports)

@app.route('/run-tests', methods=['POST'])
def run_tests():
    """Trigger new test run"""
    try:
        import subprocess
        result = subprocess.run(['python', 'comprehensive_qa_framework.py'], 
                              capture_output=True, text=True, cwd=os.getcwd())
        return jsonify({'message': 'Tests completed successfully!', 'output': result.stdout})
    except Exception as e:
        return jsonify({'message': f'Error running tests: {str(e)}'})

@app.route('/latest-report')
def latest_report():
    """Redirect to latest report"""
    reports_dir = os.path.join(os.getcwd(), 'qa_reports')
    
    if not os.path.exists(reports_dir):
        return "No reports found"
    
    files = glob.glob(os.path.join(reports_dir, '*.html'))
    if not files:
        return "No HTML reports found"
    
    latest_file = max(files, key=os.path.getmtime)
    
    with open(latest_file, 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/report/<filename>')
def view_report(filename):
    """View specific report"""
    reports_dir = os.path.join(os.getcwd(), 'qa_reports')
    file_path = os.path.join(reports_dir, filename)
    
    if not os.path.exists(file_path):
        return "Report not found", 404
    
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def open_browser():
    """Open browser after a short delay"""
    import time
    time.sleep(1.5)
    webbrowser.open('http://localhost:5001')

if __name__ == '__main__':
    print("🚀 Starting Comprehensive QA Dashboard...")
    print("📊 Dashboard will be available at: http://localhost:5001")
    
    # Open browser in a separate thread
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Start Flask app
    app.run(host='0.0.0.0', port=5001, debug=False)
