"""
Test Clean Technical Email System
Data-focused reporting without fluff
"""

from technical_email_reporter import TechnicalEmailReporter
from datetime import datetime
from rich.console import Console

console = Console()

def test_clean_email():
    """Test the clean technical email system"""
    
    console.print("📧 [bold blue]TESTING CLEAN TECHNICAL EMAIL[/bold blue]")
    
    # Mock test results (similar to actual results)
    mock_results = [
        {'test_name': 'Selenium_Google_Access', 'status': 'PASS', 'details': 'Successfully loaded Google', 'execution_time': 0.70},
        {'test_name': 'Selenium_Search_Function', 'status': 'FAIL', 'details': 'Search failed: CAPTCHA challenge', 'execution_time': 12.14},
        {'test_name': 'Selenium_SSL_Security', 'status': 'PASS', 'details': 'HTTPS enforced successfully', 'execution_time': 0.76},
        {'test_name': 'Playwright_Page_Performance', 'status': 'PASS', 'details': 'Page loaded in 3324ms', 'execution_time': 3.32},
        {'test_name': 'Playwright_Responsive_Design', 'status': 'PASS', 'details': 'Responsive design working', 'execution_time': 3.81},
        {'test_name': 'Playwright_JS_Errors', 'status': 'PASS', 'details': 'No JavaScript errors detected', 'execution_time': 2.40},
        {'test_name': 'Cypress_Installation', 'status': 'FAIL', 'details': 'Cypress not found. Run: npm install cypress', 'execution_time': 0.00},
        {'test_name': 'API_Public_Endpoint', 'status': 'PASS', 'details': 'JSONPlaceholder API accessible', 'execution_time': 0.91},
        {'test_name': 'API_Security_Headers', 'status': 'FAIL', 'details': 'Missing security headers: X-Frame-Options, X-Content-Type-Options', 'execution_time': 0.88},
        {'test_name': 'Azure_DevOps_Connection', 'status': 'PASS', 'details': 'Azure DevOps API accessible', 'execution_time': 1.65},
        {'test_name': 'Azure_WorkItem_Creation', 'status': 'PASS', 'details': 'Test work item created successfully', 'execution_time': 1.00}
    ]
    
    # Mock failure screenshots (use actual if available)
    import os
    failure_screenshots = []
    screenshots_dir = "failure_artifacts/screenshots"
    if os.path.exists(screenshots_dir):
        for file in os.listdir(screenshots_dir):
            if file.endswith('.png'):
                failure_screenshots.append({
                    'test_name': file.replace('.png', ''),
                    'screenshot_path': os.path.join(screenshots_dir, file),
                    'timestamp': datetime.now().strftime('%Y%m%d_%H%M%S'),
                    'error_details': 'Screenshot captured'
                })
    
    # Mock failure details
    failure_details = []
    
    # Email configuration
    email_config = {
        'sender_email': 'dogecoinwithme@gmail.com',
        'sender_password': 'lvoz gyjh zuab dsya',
        'recipient_email': 'edslawn93@gmail.com'
    }
    
    # Send clean technical report
    reporter = TechnicalEmailReporter()
    
    try:
        success = reporter.send_technical_report(
            email=email_config['sender_email'],
            password=email_config['sender_password'],
            to_emails=[email_config['recipient_email']],
            results=mock_results,
            failure_screenshots=failure_screenshots,
            failure_details=failure_details
        )
        
        if success:
            console.print("✅ [bold green]Clean technical email sent successfully![/bold green]")
            console.print(f"📧 To: {email_config['recipient_email']}")
            
            # Summary of what was sent
            total_tests = len(mock_results)
            passed_tests = len([r for r in mock_results if r['status'] == 'PASS'])
            failed_tests = total_tests - passed_tests
            success_rate = (passed_tests / total_tests * 100)
            
            console.print(f"📊 Summary: {passed_tests}/{total_tests} passed ({success_rate:.1f}%)")
            console.print(f"📸 Screenshots: {len(failure_screenshots)}")
            console.print("\n✅ [bold green]CLEAN EMAIL FEATURES:[/bold green]")
            console.print("• No emojis or fluff")
            console.print("• Data-focused results table")
            console.print("• Specific improvement recommendations")
            console.print("• Failure screenshots attached")
            console.print("• Clean HTML formatting")
            
        else:
            console.print("❌ [bold red]Failed to send clean technical email[/bold red]")
            
    except Exception as e:
        console.print(f"❌ [bold red]Email test failed:[/bold red] {str(e)}")

if __name__ == "__main__":
    test_clean_email()
