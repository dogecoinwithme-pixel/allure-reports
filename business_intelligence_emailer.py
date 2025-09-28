#!/usr/bin/env python3
"""
Professional Business Intelligence Email System
Comprehensive reporting for executives and technical stakeholders
"""

import smtplib
import pandas as pd
from datetime import datetime, timedelta
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import json
import os
import matplotlib.pyplot as plt
import seaborn as sns
from jinja2 import Template
import io
import base64

class BusinessIntelligenceEmailer:
    def __init__(self):
        self.email_config = {
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'sender_email': 'eddiegaines759@gmail.com',
            'sender_password': 'your_app_password_here',
            'recipients': {
                'executive': ['eddiegaines759@gmail.com'],
                'technical': ['eddiegaines759@gmail.com'],
                'operations': ['eddiegaines759@gmail.com']
            }
        }
    
    def generate_executive_summary_email(self, test_results, business_metrics):
        """Generate executive-level email with business focus"""
        
        total_tests = len(test_results)
        failed_tests = len([t for t in test_results if t.get('status') == 'FAIL'])
        success_rate = ((total_tests - failed_tests) / total_tests * 100) if total_tests > 0 else 100
        
        # Calculate business impact
        total_failure_cost = sum([t.get('failure_cost', 0) for t in test_results if t.get('status') == 'FAIL'])
        critical_issues = len([t for t in test_results if t.get('status') == 'FAIL' and 'critical' in t.get('test_name', '').lower()])
        security_issues = len([t for t in test_results if t.get('status') == 'FAIL' and 'security' in t.get('test_name', '').lower()])
        
        # Risk assessment
        if success_rate > 95:
            risk_level = "LOW"
            risk_color = "#27ae60"
        elif success_rate > 85:
            risk_level = "MEDIUM" 
            risk_color = "#f39c12"
        elif success_rate > 70:
            risk_level = "HIGH"
            risk_color = "#e67e22"
        else:
            risk_level = "CRITICAL"
            risk_color = "#e74c3c"
        
        template = Template("""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .header { background: #2c3e50; color: white; padding: 20px; text-align: center; }
                .executive-summary { background: #ecf0f1; padding: 20px; margin: 20px 0; border-radius: 8px; }
                .metrics-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin: 20px 0; }
                .metric-card { background: white; padding: 15px; border-radius: 8px; border-left: 4px solid #3498db; }
                .metric-value { font-size: 2em; font-weight: bold; color: #2c3e50; }
                .metric-label { font-size: 0.9em; color: #7f8c8d; text-transform: uppercase; }
                .risk-{{ risk_level.lower() }} { border-left-color: {{ risk_color }}; }
                .critical-section { background: #fdf2f2; border: 1px solid #e74c3c; padding: 20px; border-radius: 8px; margin: 20px 0; }
                .recommendation { background: #f8f9fa; border-left: 4px solid #e74c3c; padding: 15px; margin: 10px 0; }
                table { width: 100%; border-collapse: collapse; margin: 20px 0; }
                th { background: #34495e; color: white; padding: 12px; text-align: left; }
                td { padding: 10px; border-bottom: 1px solid #ecf0f1; }
                .status-fail { color: #e74c3c; font-weight: bold; }
                .status-pass { color: #27ae60; font-weight: bold; }
                .footer { background: #95a5a6; color: white; padding: 20px; text-align: center; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🏢 Executive QA Intelligence Report</h1>
                <p>{{ report_date }}</p>
            </div>
            
            <div class="executive-summary">
                <h2>📊 Executive Summary</h2>
                <p><strong>Overall Assessment:</strong> 
                   {% if success_rate > 95 %}
                       Systems are operating at optimal performance levels with minimal business risk.
                   {% elif success_rate > 85 %}
                       Systems are performing well with some areas requiring attention.
                   {% elif success_rate > 70 %}
                       Performance issues detected that may impact business operations.
                   {% else %}
                       Critical performance issues requiring immediate executive attention.
                   {% endif %}
                </p>
                
                <div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-value">{{ "%.1f"|format(success_rate) }}%</div>
                        <div class="metric-label">System Reliability</div>
                    </div>
                    <div class="metric-card risk-{{ risk_level.lower() }}">
                        <div class="metric-value" style="color: {{ risk_color }}">{{ risk_level }}</div>
                        <div class="metric-label">Business Risk Level</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">${{ "{:,}".format(total_failure_cost) }}</div>
                        <div class="metric-label">Potential Impact Cost</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">{{ critical_issues }}</div>
                        <div class="metric-label">Critical Issues</div>
                    </div>
                </div>
            </div>
            
            {% if critical_issues > 0 or security_issues > 0 %}
            <div class="critical-section">
                <h2>🚨 Critical Business Issues Requiring Immediate Attention</h2>
                
                {% if security_issues > 0 %}
                <div class="recommendation">
                    <h3>🔒 Security Vulnerabilities Detected</h3>
                    <p><strong>{{ security_issues }}</strong> security-related failures identified that pose potential data breach risks.</p>
                    <p><strong>Recommended Action:</strong> Immediate security review and remediation within 24 hours.</p>
                    <p><strong>Business Impact:</strong> Potential regulatory compliance violations and reputational damage.</p>
                </div>
                {% endif %}
                
                {% if critical_issues > 0 %}
                <div class="recommendation">
                    <h3>⚠️ Critical System Failures</h3>
                    <p><strong>{{ critical_issues }}</strong> critical system components are failing.</p>
                    <p><strong>Recommended Action:</strong> Deploy emergency response team and implement contingency plans.</p>
                    <p><strong>Business Impact:</strong> Service disruption and customer experience degradation.</p>
                </div>
                {% endif %}
            </div>
            {% endif %}
            
            <h2>📋 Detailed Analysis</h2>
            <table>
                <thead>
                    <tr>
                        <th>Component</th>
                        <th>Status</th>
                        <th>Business Impact</th>
                        <th>Financial Risk</th>
                        <th>Compliance Impact</th>
                        <th>Remediation Priority</th>
                    </tr>
                </thead>
                <tbody>
                    {% for test in test_results %}
                    <tr>
                        <td>{{ test.test_name }}</td>
                        <td class="status-{{ 'fail' if test.status == 'FAIL' else 'pass' }}">{{ test.status }}</td>
                        <td>{{ test.get('business_impact', 'MEDIUM') }}</td>
                        <td>${{ "{:,}".format(test.get('failure_cost', 0)) }}</td>
                        <td>{{ test.get('compliance_relevance', 'NO') }}</td>
                        <td>{{ test.get('remediation_priority', 'P3') }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            
            <h2>📈 Performance Metrics</h2>
            <div class="metrics-grid">
                <div class="metric-card">
                    <div class="metric-value">{{ total_tests }}</div>
                    <div class="metric-label">Total Components Tested</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{{ total_tests - failed_tests }}</div>
                    <div class="metric-label">Healthy Components</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{{ failed_tests }}</div>
                    <div class="metric-label">Components Requiring Attention</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{{ "%.1f"|format(business_metrics.get('uptime_percentage', 99.9)) }}%</div>
                    <div class="metric-label">SLA Compliance</div>
                </div>
            </div>
            
            <h2>🎯 Strategic Recommendations</h2>
            <div class="recommendation">
                <h3>Immediate Actions (Next 24 Hours)</h3>
                <ul>
                    {% if failed_tests > 0 %}
                    <li>Deploy incident response team for {{ failed_tests }} failing components</li>
                    <li>Implement emergency monitoring for critical business functions</li>
                    <li>Prepare customer communication regarding potential service impacts</li>
                    {% else %}
                    <li>Continue current monitoring protocols</li>
                    <li>Schedule routine maintenance windows for optimization</li>
                    {% endif %}
                </ul>
            </div>
            
            <div class="recommendation">
                <h3>Strategic Actions (Next 30 Days)</h3>
                <ul>
                    <li>Conduct comprehensive architecture review</li>
                    <li>Implement enhanced monitoring and alerting systems</li>
                    <li>Review and update disaster recovery procedures</li>
                    <li>Schedule security audit and penetration testing</li>
                </ul>
            </div>
            
            <div class="footer">
                <p>This report was automatically generated by the QA Business Intelligence System</p>
                <p>For technical details, see the accompanying technical report</p>
                <p>Report generated at: {{ datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC') }}</p>
            </div>
        </body>
        </html>
        """)
        
        return template.render(
            test_results=test_results,
            business_metrics=business_metrics,
            report_date=datetime.now().strftime('%B %d, %Y'),
            success_rate=success_rate,
            risk_level=risk_level,
            risk_color=risk_color,
            total_failure_cost=total_failure_cost,
            critical_issues=critical_issues,
            security_issues=security_issues,
            total_tests=total_tests,
            failed_tests=failed_tests,
            datetime=datetime
        )
    
    def generate_technical_report_email(self, test_results, technical_metrics):
        """Generate detailed technical report for engineering teams"""
        
        template = Template("""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body { font-family: 'Courier New', monospace; line-height: 1.6; color: #333; }
                .header { background: #34495e; color: white; padding: 20px; text-align: center; }
                .technical-section { background: #f8f9fa; padding: 20px; margin: 20px 0; border-radius: 8px; }
                .code-block { background: #2c3e50; color: #ecf0f1; padding: 15px; border-radius: 5px; font-family: monospace; overflow-x: auto; }
                .error-details { background: #fdf2f2; border: 1px solid #e74c3c; padding: 15px; border-radius: 5px; margin: 10px 0; }
                .performance-metrics { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 15px; }
                .metric-box { background: white; padding: 15px; border: 1px solid #bdc3c7; border-radius: 5px; }
                table { width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 0.9em; }
                th { background: #2c3e50; color: white; padding: 10px; text-align: left; }
                td { padding: 8px; border-bottom: 1px solid #ecf0f1; }
                .pass { color: #27ae60; }
                .fail { color: #e74c3c; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🔧 Technical QA Analysis Report</h1>
                <p>Detailed Technical Assessment - {{ datetime.now().strftime('%Y-%m-%d %H:%M:%S') }}</p>
            </div>
            
            <div class="technical-section">
                <h2>📊 Performance Metrics Analysis</h2>
                <div class="performance-metrics">
                    <div class="metric-box">
                        <h3>Response Time Analysis</h3>
                        <p><strong>Average:</strong> {{ "%.2f"|format(technical_metrics.get('avg_response_time', 0)) }}ms</p>
                        <p><strong>95th Percentile:</strong> {{ "%.2f"|format(technical_metrics.get('p95_response_time', 0)) }}ms</p>
                        <p><strong>99th Percentile:</strong> {{ "%.2f"|format(technical_metrics.get('p99_response_time', 0)) }}ms</p>
                    </div>
                    <div class="metric-box">
                        <h3>Error Rate Breakdown</h3>
                        <p><strong>Overall Error Rate:</strong> {{ "%.2f"|format(technical_metrics.get('error_rate', 0)) }}%</p>
                        <p><strong>Critical Errors:</strong> {{ technical_metrics.get('critical_errors', 0) }}</p>
                        <p><strong>Warnings:</strong> {{ technical_metrics.get('warnings', 0) }}</p>
                    </div>
                    <div class="metric-box">
                        <h3>Resource Utilization</h3>
                        <p><strong>CPU Usage:</strong> {{ "%.1f"|format(technical_metrics.get('cpu_usage', 0)) }}%</p>
                        <p><strong>Memory Usage:</strong> {{ "%.1f"|format(technical_metrics.get('memory_usage', 0)) }}%</p>
                        <p><strong>Disk I/O:</strong> {{ "%.1f"|format(technical_metrics.get('disk_io', 0)) }}%</p>
                    </div>
                </div>
            </div>
            
            <div class="technical-section">
                <h2>🔍 Test Execution Details</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Test Case</th>
                            <th>Status</th>
                            <th>Execution Time</th>
                            <th>Framework</th>
                            <th>Error Details</th>
                            <th>Retry Count</th>
                            <th>Timestamp</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for test in test_results %}
                        <tr>
                            <td>{{ test.test_name }}</td>
                            <td class="{{ 'pass' if test.status == 'PASS' else 'fail' }}">{{ test.status }}</td>
                            <td>{{ "%.3f"|format(test.get('execution_time', 0)) }}s</td>
                            <td>{{ test.get('framework', 'Unknown') }}</td>
                            <td>{{ test.get('details', 'N/A')[:100] }}{% if test.get('details', '')|length > 100 %}...{% endif %}</td>
                            <td>{{ test.get('retry_count', 0) }}</td>
                            <td>{{ test.get('timestamp', 'Unknown') }}</td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
            
            {% for test in test_results %}
            {% if test.status == 'FAIL' %}
            <div class="error-details">
                <h3>❌ Failure Analysis: {{ test.test_name }}</h3>
                <p><strong>Framework:</strong> {{ test.get('framework', 'Unknown') }}</p>
                <p><strong>Execution Time:</strong> {{ "%.3f"|format(test.get('execution_time', 0)) }}s</p>
                <p><strong>Error Message:</strong></p>
                <div class="code-block">{{ test.get('details', 'No error details available') }}</div>
                
                <h4>Debugging Information:</h4>
                <ul>
                    <li><strong>Test Category:</strong> {{ test.get('category', 'Functional') }}</li>
                    <li><strong>Dependencies:</strong> {{ test.get('dependencies', 'None') }}</li>
                    <li><strong>Environment:</strong> {{ test.get('environment', 'Production') }}</li>
                    <li><strong>Browser/Client:</strong> {{ test.get('client', 'Chrome') }}</li>
                </ul>
                
                <h4>Recommended Actions:</h4>
                <ul>
                    <li>Review logs for {{ test.test_name }} around {{ test.get('timestamp', 'execution time') }}</li>
                    <li>Check infrastructure status and resource availability</li>
                    <li>Verify configuration settings and environment variables</li>
                    <li>Consider implementing retry logic or fallback mechanisms</li>
                </ul>
            </div>
            {% endif %}
            {% endfor %}
            
            <div class="technical-section">
                <h2>🔧 System Diagnostics</h2>
                <div class="code-block">
# System Status Report
# Generated: {{ datetime.now().strftime('%Y-%m-%d %H:%M:%S') }}

Total Tests Executed: {{ test_results|length }}
Test Success Rate: {{ "%.2f"|format(((test_results|selectattr('status', 'equalto', 'PASS')|list|length) / test_results|length * 100) if test_results|length > 0 else 100) }}%
Average Execution Time: {{ "%.3f"|format((test_results|sum(attribute='execution_time', start=0) / test_results|length) if test_results|length > 0 else 0) }}s

Framework Distribution:
{% for framework in ['Selenium', 'Playwright', 'Cypress', 'API', 'Azure'] %}
- {{ framework }}: {{ test_results|selectattr('test_name', 'search', framework)|list|length }} tests
{% endfor %}

Performance Thresholds:
- Response Time Target: < 200ms (Current: {{ "%.2f"|format(technical_metrics.get('avg_response_time', 0)) }}ms)
- Error Rate Target: < 1% (Current: {{ "%.2f"|format(technical_metrics.get('error_rate', 0)) }}%)
- Uptime Target: > 99.9% (Current: {{ "%.3f"|format(technical_metrics.get('uptime', 99.9)) }}%)
                </div>
            </div>
            
            <div class="technical-section">
                <h2>📈 Trending Analysis</h2>
                <p>Performance trends over the last 24 hours:</p>
                <ul>
                    <li>Response time trend: {{ 'Improving' if technical_metrics.get('response_trend', 0) > 0 else 'Degrading' if technical_metrics.get('response_trend', 0) < 0 else 'Stable' }}</li>
                    <li>Error rate trend: {{ 'Increasing' if technical_metrics.get('error_trend', 0) > 0 else 'Decreasing' if technical_metrics.get('error_trend', 0) < 0 else 'Stable' }}</li>
                    <li>Throughput trend: {{ 'Increasing' if technical_metrics.get('throughput_trend', 0) > 0 else 'Decreasing' if technical_metrics.get('throughput_trend', 0) < 0 else 'Stable' }}</li>
                </ul>
            </div>
        </body>
        </html>
        """)
        
        return template.render(
            test_results=test_results,
            technical_metrics=technical_metrics,
            datetime=datetime
        )
    
    def send_comprehensive_reports(self, test_results, business_metrics, technical_metrics):
        """Send both executive and technical reports"""
        
        try:
            # Generate reports
            executive_html = self.generate_executive_summary_email(test_results, business_metrics)
            technical_html = self.generate_technical_report_email(test_results, technical_metrics)
            
            # Send executive report
            self.send_email(
                recipients=self.email_config['recipients']['executive'],
                subject=f"🏢 Executive QA Report - {datetime.now().strftime('%Y-%m-%d')}",
                html_content=executive_html,
                report_type="Executive"
            )
            
            # Send technical report
            self.send_email(
                recipients=self.email_config['recipients']['technical'],
                subject=f"🔧 Technical QA Analysis - {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                html_content=technical_html,
                report_type="Technical"
            )
            
            print("✅ Comprehensive business intelligence reports sent successfully!")
            
        except Exception as e:
            print(f"❌ Email sending failed: {str(e)}")
    
    def send_email(self, recipients, subject, html_content, report_type):
        """Send email with professional formatting"""
        
        msg = MIMEMultipart('alternative')
        msg['From'] = self.email_config['sender_email']
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        
        # Attach HTML content
        html_part = MIMEText(html_content, 'html')
        msg.attach(html_part)
        
        # Send email
        server = smtplib.SMTP(self.email_config['smtp_server'], self.email_config['smtp_port'])
        server.starttls()
        server.login(self.email_config['sender_email'], self.email_config['sender_password'])
        server.send_message(msg)
        server.quit()
        
        print(f"📧 {report_type} report sent to {len(recipients)} recipients")

if __name__ == "__main__":
    # Example usage
    emailer = BusinessIntelligenceEmailer()
    
    # Sample test results
    test_results = [
        {
            'test_name': 'Critical_Payment_Processing',
            'status': 'FAIL',
            'execution_time': 2.5,
            'framework': 'API',
            'business_impact': 'HIGH',
            'failure_cost': 50000,
            'compliance_relevance': 'YES',
            'remediation_priority': 'P1',
            'details': 'Connection timeout to payment gateway',
            'timestamp': datetime.now().isoformat()
        },
        {
            'test_name': 'Security_Authentication',
            'status': 'PASS',
            'execution_time': 1.2,
            'framework': 'Selenium',
            'business_impact': 'HIGH',
            'failure_cost': 0,
            'compliance_relevance': 'YES',
            'remediation_priority': 'P3',
            'details': 'Authentication working correctly',
            'timestamp': datetime.now().isoformat()
        }
    ]
    
    business_metrics = {
        'uptime_percentage': 99.95,
        'revenue_impact': 950000,
        'user_satisfaction_score': 87.5
    }
    
    technical_metrics = {
        'avg_response_time': 150.5,
        'p95_response_time': 300.2,
        'p99_response_time': 500.8,
        'error_rate': 2.3,
        'critical_errors': 3,
        'warnings': 7,
        'cpu_usage': 45.2,
        'memory_usage': 67.8,
        'disk_io': 23.1
    }
    
    emailer.send_comprehensive_reports(test_results, business_metrics, technical_metrics)
