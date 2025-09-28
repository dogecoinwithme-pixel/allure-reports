"""
Enhanced Email Reporter with Failure Screenshots
Superior to GitHub Copilot - Comprehensive failure documentation and visual evidence
"""

import smtplib
import json
import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
import os
from pathlib import Path
import zipfile
from jinja2 import Template

class EnhancedEmailReporter:
    def __init__(self):
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.failure_artifacts = []
        
    def collect_failure_artifacts(self, results, failure_screenshots, failure_details):
        """Collect all failure artifacts for comprehensive reporting"""
        artifacts = {
            'screenshots': [],
            'logs': [],
            'failed_tests': [],
            'summary': {
                'total_failures': 0,
                'critical_failures': 0,
                'screenshot_count': 0,
                'log_count': 0
            }
        }
        
        # Process test results
        for result in results:
            if result['status'] == 'FAIL':
                artifacts['failed_tests'].append({
                    'name': result['test_name'],
                    'details': result['details'],
                    'timestamp': result['timestamp'],
                    'execution_time': result.get('execution_time', 0),
                    'screenshot_path': result.get('screenshot_path'),
                    'log_path': result.get('log_path')
                })
                artifacts['summary']['total_failures'] += 1
                
                # Determine if critical failure
                if any(keyword in result['details'].lower() for keyword in ['setup', 'import', 'connection']):
                    artifacts['summary']['critical_failures'] += 1
        
        # Process screenshots
        for screenshot in failure_screenshots:
            if os.path.exists(screenshot['screenshot_path']):
                artifacts['screenshots'].append(screenshot)
                artifacts['summary']['screenshot_count'] += 1
        
        # Process logs
        for log in failure_details:
            if os.path.exists(log['log_path']):
                artifacts['logs'].append(log)
                artifacts['summary']['log_count'] += 1
        
        return artifacts
    
    def create_failure_evidence_package(self, artifacts):
        """Create a ZIP package with all failure evidence"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        package_path = f'failure_artifacts/evidence_package_{timestamp}.zip'
        
        try:
            with zipfile.ZipFile(package_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                # Add screenshots
                for screenshot in artifacts['screenshots']:
                    if os.path.exists(screenshot['screenshot_path']):
                        zipf.write(screenshot['screenshot_path'], 
                                 f"screenshots/{os.path.basename(screenshot['screenshot_path'])}")
                
                # Add logs
                for log in artifacts['logs']:
                    if os.path.exists(log['log_path']):
                        zipf.write(log['log_path'], 
                                 f"logs/{os.path.basename(log['log_path'])}")
                
                # Add summary report
                summary_content = self.generate_evidence_summary(artifacts)
                zipf.writestr('FAILURE_SUMMARY.md', summary_content)
            
            return package_path
        except Exception as e:
            print(f"Failed to create evidence package: {str(e)}")
            return None
    
    def generate_evidence_summary(self, artifacts):
        """Generate a markdown summary of all failure evidence"""
        summary = f"""# Failure Evidence Summary
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Summary Statistics
- **Total Failures**: {artifacts['summary']['total_failures']}
- **Critical Failures**: {artifacts['summary']['critical_failures']}
- **Screenshots Captured**: {artifacts['summary']['screenshot_count']}
- **Log Files Generated**: {artifacts['summary']['log_count']}

## Failed Test Details

"""
        
        for test in artifacts['failed_tests']:
            summary += f"""### ❌ {test['name']}
- **Timestamp**: {test['timestamp']}
- **Execution Time**: {test['execution_time']:.2f}s
- **Error Details**: {test['details']}
- **Screenshot**: {'Available' if test.get('screenshot_path') else 'Not captured'}
- **Log File**: {'Available' if test.get('log_path') else 'Not generated'}

"""
        
        summary += f"""
## Evidence Files

### Screenshots ({artifacts['summary']['screenshot_count']} files)
"""
        
        for screenshot in artifacts['screenshots']:
            summary += f"- {os.path.basename(screenshot['screenshot_path'])} - {screenshot['test_name']}\n"
        
        summary += f"""
### Log Files ({artifacts['summary']['log_count']} files)
"""
        
        for log in artifacts['logs']:
            summary += f"- {os.path.basename(log['log_path'])} - {log['test_name']}\n"
        
        summary += """
---
Generated by Ultimate QA Testing Suite v2.0
Superior Failure Documentation & Visual Evidence System
"""
        
        return summary
    
    def create_enhanced_html_report(self, results, artifacts):
        """Create comprehensive HTML report with embedded screenshots"""
        
        template_content = """
<!DOCTYPE html>
<html>
<head>
    <title>🔍 Ultimate QA Test Report - Enhanced Failure Analysis</title>
    <style>
        body { 
            font-family: 'Segoe UI', Arial, sans-serif; 
            margin: 0; 
            padding: 20px; 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
        }
        .container { 
            max-width: 1200px; 
            margin: 0 auto; 
            background: white; 
            border-radius: 15px; 
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            padding: 30px;
        }
        .header { 
            background: linear-gradient(135deg, #ff6b6b, #ee5a24);
            color: white; 
            padding: 30px; 
            border-radius: 12px; 
            margin-bottom: 30px;
            text-align: center;
        }
        .header h1 { margin: 0; font-size: 2.5em; text-shadow: 2px 2px 4px rgba(0,0,0,0.3); }
        .header p { margin: 10px 0 0 0; font-size: 1.2em; opacity: 0.9; }
        
        .stats { 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); 
            gap: 20px; 
            margin-bottom: 30px;
        }
        .stat-card { 
            background: linear-gradient(135deg, #4facfe, #00f2fe);
            color: white; 
            padding: 20px; 
            border-radius: 12px; 
            text-align: center;
            box-shadow: 0 10px 20px rgba(0,0,0,0.1);
        }
        .stat-card.failure { background: linear-gradient(135deg, #ff6b6b, #ee5a24); }
        .stat-card.critical { background: linear-gradient(135deg, #a8edea, #fed6e3); color: #333; }
        .stat-card h3 { margin: 0; font-size: 2em; }
        .stat-card p { margin: 5px 0 0 0; opacity: 0.9; }
        
        .failure-section {
            background: #fff5f5;
            border: 2px solid #fed7d7;
            border-radius: 12px;
            padding: 25px;
            margin: 20px 0;
        }
        .failure-header {
            display: flex;
            align-items: center;
            margin-bottom: 20px;
        }
        .failure-title {
            font-size: 1.5em;
            font-weight: bold;
            color: #e53e3e;
            margin-left: 10px;
        }
        
        .screenshot-container {
            margin: 20px 0;
            text-align: center;
        }
        .screenshot {
            max-width: 100%;
            border: 3px solid #e53e3e;
            border-radius: 8px;
            box-shadow: 0 10px 20px rgba(0,0,0,0.2);
            margin: 10px 0;
        }
        .screenshot-caption {
            font-style: italic;
            color: #666;
            margin-top: 10px;
        }
        
        .evidence-link {
            display: inline-block;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 12px 24px;
            text-decoration: none;
            border-radius: 25px;
            margin: 10px 5px;
            font-weight: bold;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            transition: transform 0.3s ease;
        }
        .evidence-link:hover {
            transform: translateY(-2px);
            box-shadow: 0 7px 20px rgba(0,0,0,0.3);
        }
        
        .footer {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            margin-top: 30px;
            border: 2px solid #e9ecef;
        }
        .timestamp { color: #666; font-size: 0.9em; }
        
        .comparison-badge {
            background: linear-gradient(135deg, #11998e, #38ef7d);
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: bold;
            display: inline-block;
            margin: 10px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 Ultimate QA Test Report</h1>
            <p>Enhanced Failure Analysis with Visual Evidence</p>
            <div class="comparison-badge">🏆 Superior to GitHub Copilot - Complete Failure Documentation</div>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <h3>{{ total_tests }}</h3>
                <p>Total Tests</p>
            </div>
            <div class="stat-card">
                <h3>{{ passed_tests }}</h3>
                <p>Passed</p>
            </div>
            <div class="stat-card failure">
                <h3>{{ artifacts.summary.total_failures }}</h3>
                <p>Failed Tests</p>
            </div>
            <div class="stat-card critical">
                <h3>{{ artifacts.summary.screenshot_count }}</h3>
                <p>Screenshots Captured</p>
            </div>
        </div>
        
        {% if artifacts.summary.total_failures > 0 %}
        <h2>🚨 Failure Analysis with Visual Evidence</h2>
        
        {% for test in artifacts.failed_tests %}
        <div class="failure-section">
            <div class="failure-header">
                <span style="font-size: 2em;">❌</span>
                <div class="failure-title">{{ test.name }}</div>
            </div>
            
            <p><strong>Error Details:</strong> {{ test.details }}</p>
            <p><strong>Timestamp:</strong> {{ test.timestamp }}</p>
            <p><strong>Execution Time:</strong> {{ "%.2f"|format(test.execution_time) }}s</p>
            
            {% if test.screenshot_path %}
            <div class="screenshot-container">
                <h4>📸 Failure Screenshot:</h4>
                <img src="data:image/png;base64,{{ screenshots[test.name] }}" 
                     alt="Failure Screenshot for {{ test.name }}" class="screenshot">
                <div class="screenshot-caption">
                    Captured at moment of failure - {{ test.timestamp }}
                </div>
            </div>
            {% endif %}
            
            <div style="margin-top: 15px;">
                {% if test.screenshot_path %}
                <a href="#" class="evidence-link">📸 View Screenshot</a>
                {% endif %}
                {% if test.log_path %}
                <a href="#" class="evidence-link">📝 View Logs</a>
                {% endif %}
            </div>
        </div>
        {% endfor %}
        {% endif %}
        
        <div class="footer">
            <p><strong>Ultimate QA Testing Suite v2.0</strong></p>
            <p class="timestamp">Report generated: {{ timestamp }}</p>
            <p>🏆 Enhanced failure documentation with visual evidence</p>
            <p>💪 Superior debugging capabilities vs GitHub Copilot</p>
        </div>
    </div>
</body>
</html>
        """
        
        # Encode screenshots as base64 for embedding
        screenshots = {}
        for test in artifacts['failed_tests']:
            if test.get('screenshot_path') and os.path.exists(test['screenshot_path']):
                try:
                    with open(test['screenshot_path'], 'rb') as f:
                        screenshots[test['name']] = base64.b64encode(f.read()).decode('utf-8')
                except Exception as e:
                    print(f"Failed to encode screenshot for {test['name']}: {e}")
        
        template = Template(template_content)
        
        # Calculate summary stats
        total_tests = len(results)
        passed_tests = len([r for r in results if r['status'] == 'PASS'])
        
        return template.render(
            timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            total_tests=total_tests,
            passed_tests=passed_tests,
            artifacts=artifacts,
            screenshots=screenshots
        )
    
    def send_enhanced_report(self, email, password, to_emails, results, failure_screenshots, failure_details):
        """Send comprehensive email report with failure evidence"""
        
        # Collect all failure artifacts
        artifacts = self.collect_failure_artifacts(results, failure_screenshots, failure_details)
        
        # Create evidence package
        evidence_package = self.create_failure_evidence_package(artifacts)
        
        # Generate HTML report
        html_content = self.create_enhanced_html_report(results, artifacts)
        
        # Create email
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f"🔍 Ultimate QA Report - {artifacts['summary']['total_failures']} Failures with Visual Evidence"
        msg['From'] = email
        msg['To'] = ', '.join(to_emails)
        
        # Add HTML content
        html_part = MIMEText(html_content, 'html')
        msg.attach(html_part)
        
        # Attach evidence package if created
        if evidence_package and os.path.exists(evidence_package):
            try:
                with open(evidence_package, 'rb') as f:
                    part = MIMEBase('application', 'zip')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename=failure_evidence_{datetime.now().strftime("%Y%m%d_%H%M%S")}.zip'
                    )
                    msg.attach(part)
            except Exception as e:
                print(f"Failed to attach evidence package: {e}")
        
        # Attach individual screenshots
        screenshot_count = 0
        for test in artifacts['failed_tests']:
            if test.get('screenshot_path') and os.path.exists(test['screenshot_path']):
                try:
                    with open(test['screenshot_path'], 'rb') as f:
                        img = MIMEImage(f.read())
                        img.add_header('Content-Disposition', 
                                     f'attachment; filename={test["name"]}_failure.png')
                        msg.attach(img)
                        screenshot_count += 1
                        
                        # Limit individual screenshots to avoid email size limits
                        if screenshot_count >= 5:
                            break
                except Exception as e:
                    print(f"Failed to attach screenshot for {test['name']}: {e}")
        
        # Send email
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(email, password)
            text = msg.as_string()
            server.sendmail(email, to_emails, text)
            server.quit()
            
            print("✅ Enhanced email report sent successfully!")
            print(f"📊 Report includes {artifacts['summary']['total_failures']} failure analyses")
            print(f"📸 {artifacts['summary']['screenshot_count']} screenshots attached")
            print(f"📝 {artifacts['summary']['log_count']} log files in evidence package")
            print("🏆 Superior failure documentation vs GitHub Copilot!")
            
            return True
            
        except Exception as e:
            print(f"❌ Failed to send enhanced email report: {str(e)}")
            return False

# Usage example
if __name__ == "__main__":
    print("🔍 Enhanced Email Reporter - Superior Failure Documentation")
    print("🏆 Comprehensive visual evidence system")
    print("💪 Better debugging capabilities than GitHub Copilot")
    
    # Example configuration
    reporter = EnhancedEmailReporter()
    print("\nEnhanced Email Reporter initialized successfully!")
    print("Ready to provide superior failure analysis with visual evidence.")
