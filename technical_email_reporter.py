"""
Technical Email Reporter - Data-Focused Results
Clean, professional reporting for technical teams
"""

import smtplib
import base64
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.base import MIMEBase
from email import encoders
from datetime import datetime
from pathlib import Path

class TechnicalEmailReporter:
    def __init__(self):
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        
    def generate_technical_report(self, results, failure_screenshots, failure_details):
        """Generate clean technical report"""
        
        # Calculate metrics
        total_tests = len(results)
        passed_tests = len([r for r in results if r['status'] == 'PASS'])
        failed_tests = total_tests - passed_tests
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        # Identify failed tests
        failed_test_data = [r for r in results if r['status'] == 'FAIL']
        
        # Create clean HTML report
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; color: #333; }}
        table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
        .fail {{ color: #d32f2f; }}
        .pass {{ color: #388e3c; }}
        .metrics {{ background: #f5f5f5; padding: 15px; margin: 20px 0; }}
        .screenshot {{ max-width: 100%; border: 1px solid #ccc; margin: 10px 0; }}
        .improvement {{ background: #fff3cd; border-left: 4px solid #ffc107; padding: 10px; margin: 10px 0; }}
    </style>
</head>
<body>
    <h2>QA Test Results - {datetime.now().strftime('%Y-%m-%d %H:%M')}</h2>
    
    <div class="metrics">
        <table>
            <tr><td><strong>Total Tests</strong></td><td>{total_tests}</td></tr>
            <tr><td><strong>Passed</strong></td><td class="pass">{passed_tests}</td></tr>
            <tr><td><strong>Failed</strong></td><td class="fail">{failed_tests}</td></tr>
            <tr><td><strong>Success Rate</strong></td><td>{success_rate:.1f}%</td></tr>
        </table>
    </div>
    
    <h3>Test Results</h3>
    <table>
        <tr><th>Test</th><th>Status</th><th>Execution Time</th><th>Details</th></tr>
"""
        
        for result in results:
            status_class = "pass" if result['status'] == 'PASS' else "fail"
            exec_time = result.get('execution_time', 0)
            html_content += f"""
        <tr>
            <td>{result['test_name']}</td>
            <td class="{status_class}">{result['status']}</td>
            <td>{exec_time:.2f}s</td>
            <td>{result['details']}</td>
        </tr>"""
        
        html_content += """
    </table>
"""
        
        # Add failure analysis if any failures
        if failed_test_data:
            html_content += """
    <h3>Failure Analysis</h3>
"""
            for test in failed_test_data:
                html_content += f"""
    <div class="improvement">
        <h4>{test['test_name']}</h4>
        <p><strong>Error:</strong> {test['details']}</p>
        <p><strong>Recommended Action:</strong> {self.get_improvement_suggestion(test)}</p>
    </div>
"""
        
        # Add screenshots if available
        screenshot_data = {}
        for screenshot in failure_screenshots:
            if os.path.exists(screenshot['screenshot_path']):
                try:
                    with open(screenshot['screenshot_path'], 'rb') as f:
                        screenshot_data[screenshot['test_name']] = base64.b64encode(f.read()).decode('utf-8')
                except:
                    pass
        
        if screenshot_data:
            html_content += """
    <h3>Failure Screenshots</h3>
"""
            for test_name, img_data in screenshot_data.items():
                html_content += f"""
    <h4>{test_name}</h4>
    <img src="data:image/png;base64,{img_data}" class="screenshot" alt="Failure screenshot for {test_name}">
"""
        
        html_content += """
</body>
</html>
"""
        
        return html_content
    
    def get_improvement_suggestion(self, test_result):
        """Get specific improvement suggestions based on test failure"""
        test_name = test_result['test_name'].lower()
        details = test_result['details'].lower()
        
        if 'selenium' in test_name and 'search' in test_name:
            return "Check for CAPTCHA challenges. Consider implementing CAPTCHA detection and retry logic."
        elif 'cypress' in test_name and 'not found' in details:
            return "Install Cypress: npm install cypress --save-dev"
        elif 'security' in test_name and 'headers' in details:
            return "Add missing security headers: X-Frame-Options, X-Content-Type-Options, X-XSS-Protection, HSTS"
        elif 'api' in test_name and 'timeout' in details:
            return "Increase API timeout values or investigate server performance"
        elif 'connection' in details:
            return "Check network connectivity and firewall settings"
        elif 'authentication' in details:
            return "Verify credentials and authentication configuration"
        else:
            return "Review logs and stack trace for specific error resolution"
    
    def send_technical_report(self, email, password, to_emails, results, failure_screenshots, failure_details):
        """Send clean technical email report"""
        
        # Generate HTML report
        html_content = self.generate_technical_report(results, failure_screenshots, failure_details)
        
        # Calculate summary metrics
        total_tests = len(results)
        passed_tests = len([r for r in results if r['status'] == 'PASS'])
        failed_tests = total_tests - passed_tests
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        # Create email
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f"QA Results: {passed_tests}/{total_tests} passed ({success_rate:.1f}%)"
        msg['From'] = email
        msg['To'] = ', '.join(to_emails)
        
        # Plain text version for email clients that don't support HTML
        text_content = f"""QA Test Results - {datetime.now().strftime('%Y-%m-%d %H:%M')}

SUMMARY:
Total Tests: {total_tests}
Passed: {passed_tests}
Failed: {failed_tests}
Success Rate: {success_rate:.1f}%

FAILED TESTS:
"""
        
        failed_tests_data = [r for r in results if r['status'] == 'FAIL']
        for test in failed_tests_data:
            text_content += f"- {test['test_name']}: {test['details']}\n"
            text_content += f"  Action: {self.get_improvement_suggestion(test)}\n\n"
        
        if len(failure_screenshots) > 0:
            text_content += f"\nFailure screenshots attached: {len(failure_screenshots)}\n"
        
        # Attach both text and HTML versions
        text_part = MIMEText(text_content, 'plain')
        html_part = MIMEText(html_content, 'html')
        
        msg.attach(text_part)
        msg.attach(html_part)
        
        # Attach failure screenshots
        for screenshot in failure_screenshots:
            if os.path.exists(screenshot['screenshot_path']):
                try:
                    with open(screenshot['screenshot_path'], 'rb') as f:
                        img = MIMEImage(f.read())
                        img.add_header('Content-Disposition', 
                                     f'attachment; filename={screenshot["test_name"]}.png')
                        msg.attach(img)
                except Exception as e:
                    print(f"Failed to attach {screenshot['screenshot_path']}: {e}")
        
        # Send email
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(email, password)
            text = msg.as_string()
            server.sendmail(email, to_emails, text)
            server.quit()
            
            return True
            
        except Exception as e:
            print(f"Failed to send email: {str(e)}")
            return False

# Usage example
if __name__ == "__main__":
    print("Technical Email Reporter - Clean, data-focused results")
    reporter = TechnicalEmailReporter()
    print("Ready for professional technical reporting.")
