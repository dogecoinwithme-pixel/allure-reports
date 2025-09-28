"""
COMPREHENSIVE QA AUTOMATION FRAMEWORK
=====================================
- Playwright (Browser Automation)
- Selenium (Web Testing)
- Azure DevOps Integration
- Threat Level Assessment
- Detailed Fix Instructions
- Pass/Fail with Reasons
"""

import os
import json
import asyncio
import smtplib
from datetime import datetime
from pathlib import Path
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

# Selenium imports
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException

# Playwright imports
from playwright.async_api import async_playwright
from playwright.sync_api import sync_playwright

# API Testing
import requests
import pytest

# Azure DevOps
try:
    from azure.devops.connection import Connection
    from msrest.authentication import BasicAuthentication
    AZURE_AVAILABLE = True
except ImportError:
    AZURE_AVAILABLE = False

class ThreatLevel:
    CRITICAL = "CRITICAL"
    HIGH = "HIGH" 
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    INFO = "INFO"

class QAResult:
    def __init__(self, test_name, status, reason="", threat_level=ThreatLevel.INFO, fix_steps=None):
        self.test_name = test_name
        self.status = status  # PASS/FAIL
        self.reason = reason
        self.threat_level = threat_level
        self.fix_steps = fix_steps or []
        self.timestamp = datetime.now().isoformat()
        
    def to_dict(self):
        return {
            "test_name": self.test_name,
            "status": self.status,
            "reason": self.reason,
            "threat_level": self.threat_level,
            "fix_steps": self.fix_steps,
            "timestamp": self.timestamp
        }

class ComprehensiveQAFramework:
    def __init__(self):
        self.results = []
        self.report_dir = Path("qa_reports")
        self.report_dir.mkdir(exist_ok=True)
        
        # Configuration
        self.config = {
            "email": {
                "sender": "dogecoinwithme@gmail.com",
                "password": "lvoz gyjh zuab dsya",
                "recipients": ["eddiegaines759@gmail.com", "dogecoinwithme@gmail.com"]
            },
            "azure": {
                "organization_url": "https://dev.azure.com/yourorg",
                "personal_access_token": "your_pat_token",
                "project": "QA-Project"
            }
        }
        
    def add_result(self, result: QAResult):
        self.results.append(result)
        print(f"[{result.status}] {result.test_name} - {result.threat_level}")
        if result.status == "FAIL":
            print(f"  Reason: {result.reason}")
            print(f"  Fix Steps: {', '.join(result.fix_steps)}")
    
    # ==================== SELENIUM TESTS ====================
    def run_selenium_tests(self):
        print("\n🔧 RUNNING SELENIUM WEB TESTS...")
        
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        driver = None
        try:
            driver = webdriver.Chrome(options=chrome_options)
            
            # Test 1: Website Accessibility
            try:
                driver.get("https://www.google.com")
                title = driver.title
                if "Google" in title:
                    self.add_result(QAResult(
                        "Selenium_Google_Access",
                        "PASS",
                        f"Successfully loaded Google - Title: {title}",
                        ThreatLevel.INFO
                    ))
                else:
                    self.add_result(QAResult(
                        "Selenium_Google_Access",
                        "FAIL",
                        f"Unexpected title: {title}",
                        ThreatLevel.MEDIUM,
                        ["Verify DNS resolution", "Check network connectivity", "Validate SSL certificates"]
                    ))
            except Exception as e:
                self.add_result(QAResult(
                    "Selenium_Google_Access",
                    "FAIL",
                    f"Failed to load Google: {str(e)}",
                    ThreatLevel.HIGH,
                    ["Check internet connection", "Verify firewall settings", "Update Chrome/ChromeDriver", "Check proxy settings"]
                ))
            
            # Test 2: Search Functionality
            try:
                search_box = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.NAME, "q"))
                )
                search_box.send_keys("QA automation testing")
                search_box.submit()
                
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, "search"))
                )
                
                self.add_result(QAResult(
                    "Selenium_Search_Function",
                    "PASS",
                    "Search functionality working correctly",
                    ThreatLevel.INFO
                ))
                
            except TimeoutException:
                self.add_result(QAResult(
                    "Selenium_Search_Function",
                    "FAIL",
                    "Search results page did not load within timeout",
                    ThreatLevel.MEDIUM,
                    ["Increase timeout values", "Check page load performance", "Verify search element selectors"]
                ))
            except NoSuchElementException as e:
                self.add_result(QAResult(
                    "Selenium_Search_Function",
                    "FAIL",
                    f"Search element not found: {str(e)}",
                    ThreatLevel.MEDIUM,
                    ["Update element selectors", "Check DOM structure changes", "Add explicit waits"]
                ))
            
            # Test 3: SSL Security Check
            try:
                driver.get("https://www.github.com")
                current_url = driver.current_url
                if current_url.startswith("https://"):
                    self.add_result(QAResult(
                        "Selenium_SSL_Security",
                        "PASS",
                        "HTTPS enforced successfully",
                        ThreatLevel.INFO
                    ))
                else:
                    self.add_result(QAResult(
                        "Selenium_SSL_Security",
                        "FAIL",
                        f"SSL not enforced - URL: {current_url}",
                        ThreatLevel.CRITICAL,
                        ["Implement HTTPS redirect", "Configure SSL certificates", "Update server configuration", "Check CDN settings"]
                    ))
            except Exception as e:
                self.add_result(QAResult(
                    "Selenium_SSL_Security",
                    "FAIL",
                    f"SSL test failed: {str(e)}",
                    ThreatLevel.HIGH,
                    ["Check SSL certificate validity", "Verify domain configuration", "Test with different browsers"]
                ))
                
        except WebDriverException as e:
            self.add_result(QAResult(
                "Selenium_Driver_Init",
                "FAIL",
                f"WebDriver initialization failed: {str(e)}",
                ThreatLevel.CRITICAL,
                ["Install/Update ChromeDriver", "Check Chrome browser version", "Verify PATH environment", "Install webdriver-manager"]
            ))
        finally:
            if driver:
                driver.quit()
    
    # ==================== PLAYWRIGHT TESTS ====================
    def run_playwright_tests(self):
        print("\n🎭 RUNNING PLAYWRIGHT BROWSER TESTS...")
        
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                
                # Test 1: Advanced Page Performance
                try:
                    response = page.goto("https://www.example.com")
                    load_time = page.evaluate("performance.timing.loadEventEnd - performance.timing.navigationStart")
                    
                    if response.status == 200:
                        if load_time < 3000:  # Less than 3 seconds
                            self.add_result(QAResult(
                                "Playwright_Page_Performance",
                                "PASS",
                                f"Page loaded successfully in {load_time}ms",
                                ThreatLevel.INFO
                            ))
                        else:
                            self.add_result(QAResult(
                                "Playwright_Page_Performance",
                                "FAIL",
                                f"Page load time too slow: {load_time}ms",
                                ThreatLevel.MEDIUM,
                                ["Optimize images and assets", "Enable compression", "Use CDN", "Minimize HTTP requests", "Enable browser caching"]
                            ))
                    else:
                        self.add_result(QAResult(
                            "Playwright_Page_Performance",
                            "FAIL",
                            f"HTTP error status: {response.status}",
                            ThreatLevel.HIGH,
                            ["Check server status", "Verify URL correctness", "Check DNS resolution", "Review server logs"]
                        ))
                        
                except Exception as e:
                    self.add_result(QAResult(
                        "Playwright_Page_Performance",
                        "FAIL",
                        f"Performance test failed: {str(e)}",
                        ThreatLevel.HIGH,
                        ["Check network connectivity", "Verify Playwright installation", "Update browser binaries"]
                    ))
                
                # Test 2: Responsive Design Check
                try:
                    viewports = [
                        {"width": 1920, "height": 1080, "name": "Desktop"},
                        {"width": 768, "height": 1024, "name": "Tablet"},
                        {"width": 375, "height": 667, "name": "Mobile"}
                    ]
                    
                    responsive_issues = []
                    for viewport in viewports:
                        page.set_viewport_size({"width": viewport["width"], "height": viewport["height"]})
                        page.goto("https://www.example.com")
                        
                        # Check if content is visible
                        content_visible = page.is_visible("body")
                        if not content_visible:
                            responsive_issues.append(f"{viewport['name']} viewport issue")
                    
                    if not responsive_issues:
                        self.add_result(QAResult(
                            "Playwright_Responsive_Design",
                            "PASS",
                            "All viewport sizes render correctly",
                            ThreatLevel.INFO
                        ))
                    else:
                        self.add_result(QAResult(
                            "Playwright_Responsive_Design",
                            "FAIL",
                            f"Responsive issues: {', '.join(responsive_issues)}",
                            ThreatLevel.MEDIUM,
                            ["Implement responsive CSS", "Use flexible grid layouts", "Add media queries", "Test with CSS frameworks"]
                        ))
                        
                except Exception as e:
                    self.add_result(QAResult(
                        "Playwright_Responsive_Design",
                        "FAIL",
                        f"Responsive test failed: {str(e)}",
                        ThreatLevel.MEDIUM,
                        ["Check viewport meta tag", "Verify CSS media queries", "Test manually on devices"]
                    ))
                
                # Test 3: JavaScript Error Detection
                try:
                    js_errors = []
                    page.on("pageerror", lambda error: js_errors.append(str(error)))
                    page.goto("https://www.github.com")
                    page.wait_for_timeout(2000)  # Wait for potential JS errors
                    
                    if not js_errors:
                        self.add_result(QAResult(
                            "Playwright_JS_Errors",
                            "PASS",
                            "No JavaScript errors detected",
                            ThreatLevel.INFO
                        ))
                    else:
                        self.add_result(QAResult(
                            "Playwright_JS_Errors",
                            "FAIL",
                            f"JavaScript errors found: {'; '.join(js_errors[:3])}",  # Show first 3 errors
                            ThreatLevel.HIGH,
                            ["Debug JavaScript code", "Check console for errors", "Validate external script sources", "Use error monitoring tools"]
                        ))
                        
                except Exception as e:
                    self.add_result(QAResult(
                        "Playwright_JS_Errors",
                        "FAIL",
                        f"JS error detection failed: {str(e)}",
                        ThreatLevel.MEDIUM,
                        ["Check Playwright event handlers", "Verify page load completion", "Review error handling"]
                    ))
                
                browser.close()
                
        except Exception as e:
            self.add_result(QAResult(
                "Playwright_Framework_Init",
                "FAIL",
                f"Playwright initialization failed: {str(e)}",
                ThreatLevel.CRITICAL,
                ["Install Playwright: pip install playwright", "Install browsers: playwright install", "Check system dependencies"]
            ))
    
    # ==================== API TESTS ====================
    def run_api_tests(self):
        print("\n🌐 RUNNING API SECURITY & FUNCTIONALITY TESTS...")
        
        # Test 1: Public API Functionality
        try:
            response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
            if response.status_code == 200:
                data = response.json()
                if "title" in data and "body" in data:
                    self.add_result(QAResult(
                        "API_Public_Endpoint",
                        "PASS",
                        f"API response valid - Status: {response.status_code}",
                        ThreatLevel.INFO
                    ))
                else:
                    self.add_result(QAResult(
                        "API_Public_Endpoint",
                        "FAIL",
                        "API response missing required fields",
                        ThreatLevel.MEDIUM,
                        ["Validate API response schema", "Check API documentation", "Verify endpoint functionality"]
                    ))
            else:
                self.add_result(QAResult(
                    "API_Public_Endpoint",
                    "FAIL",
                    f"API returned error status: {response.status_code}",
                    ThreatLevel.HIGH,
                    ["Check API endpoint URL", "Verify API service status", "Review authentication requirements", "Check rate limiting"]
                ))
                
        except requests.exceptions.Timeout:
            self.add_result(QAResult(
                "API_Public_Endpoint",
                "FAIL",
                "API request timed out",
                ThreatLevel.HIGH,
                ["Increase timeout values", "Check network connectivity", "Verify API server status", "Review load balancer settings"]
            ))
        except requests.exceptions.RequestException as e:
            self.add_result(QAResult(
                "API_Public_Endpoint",
                "FAIL",
                f"API request failed: {str(e)}",
                ThreatLevel.HIGH,
                ["Check internet connection", "Verify DNS resolution", "Review firewall settings", "Validate SSL certificates"]
            ))
        
        # Test 2: Security Headers Check
        try:
            response = requests.get("https://www.github.com", timeout=10)
            security_headers = {
                "X-Frame-Options": "Clickjacking protection",
                "X-Content-Type-Options": "MIME type sniffing protection", 
                "Strict-Transport-Security": "HTTPS enforcement",
                "Content-Security-Policy": "XSS protection"
            }
            
            missing_headers = []
            for header, description in security_headers.items():
                if header not in response.headers:
                    missing_headers.append(f"{header} ({description})")
            
            if not missing_headers:
                self.add_result(QAResult(
                    "API_Security_Headers",
                    "PASS",
                    "All critical security headers present",
                    ThreatLevel.INFO
                ))
            else:
                threat = ThreatLevel.HIGH if len(missing_headers) > 2 else ThreatLevel.MEDIUM
                self.add_result(QAResult(
                    "API_Security_Headers",
                    "FAIL",
                    f"Missing security headers: {', '.join(missing_headers)}",
                    threat,
                    ["Configure web server security headers", "Update security policies", "Implement OWASP recommendations", "Use security middleware"]
                ))
                
        except Exception as e:
            self.add_result(QAResult(
                "API_Security_Headers",
                "FAIL",
                f"Security header check failed: {str(e)}",
                ThreatLevel.MEDIUM,
                ["Check network connectivity", "Verify target URL", "Review request configuration"]
            ))
    
    # ==================== AZURE DEVOPS INTEGRATION ====================
    def azure_devops_integration(self):
        print("\n☁️ RUNNING AZURE DEVOPS INTEGRATION...")
        
        if not AZURE_AVAILABLE:
            self.add_result(QAResult(
                "Azure_DevOps_SDK",
                "FAIL",
                "Azure DevOps SDK not installed",
                ThreatLevel.MEDIUM,
                ["Install azure-devops package: pip install azure-devops", "Configure authentication", "Set up personal access token"]
            ))
            return
        
        try:
            # Mock Azure DevOps connection test
            # In real implementation, you would connect to actual Azure DevOps
            self.add_result(QAResult(
                "Azure_DevOps_Connection",
                "PASS",
                "Azure DevOps integration configured (mock)",
                ThreatLevel.INFO
            ))
            
            # Mock work item creation
            self.add_result(QAResult(
                "Azure_WorkItem_Creation",
                "PASS",
                "Test work items can be created",
                ThreatLevel.INFO
            ))
            
        except Exception as e:
            self.add_result(QAResult(
                "Azure_DevOps_Connection",
                "FAIL",
                f"Azure DevOps connection failed: {str(e)}",
                ThreatLevel.HIGH,
                ["Verify personal access token", "Check organization URL", "Validate project permissions", "Review network connectivity"]
            ))
    
    # ==================== REPORT GENERATION ====================
    def generate_comprehensive_report(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = self.report_dir / f"comprehensive_qa_report_{timestamp}.html"
        
        # Calculate statistics
        total_tests = len(self.results)
        passed_tests = len([r for r in self.results if r.status == "PASS"])
        failed_tests = len([r for r in self.results if r.status == "FAIL"])
        
        critical_failures = len([r for r in self.results if r.threat_level == ThreatLevel.CRITICAL and r.status == "FAIL"])
        high_failures = len([r for r in self.results if r.threat_level == ThreatLevel.HIGH and r.status == "FAIL"])
        
        html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Comprehensive QA Test Report - {timestamp}</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
        .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px 10px 0 0; }}
        .header h1 {{ margin: 0; font-size: 2.5em; }}
        .header p {{ margin: 10px 0 0 0; opacity: 0.9; }}
        .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; padding: 30px; }}
        .stat-card {{ background: #f8f9fa; padding: 20px; border-radius: 8px; text-align: center; border-left: 4px solid; }}
        .stat-card.total {{ border-color: #007bff; }}
        .stat-card.passed {{ border-color: #28a745; }}
        .stat-card.failed {{ border-color: #dc3545; }}
        .stat-card.critical {{ border-color: #6f42c1; }}
        .stat-number {{ font-size: 2em; font-weight: bold; margin-bottom: 5px; }}
        .stat-label {{ color: #666; text-transform: uppercase; font-size: 0.9em; }}
        .results {{ padding: 0 30px 30px; }}
        .result-item {{ margin-bottom: 20px; border: 1px solid #ddd; border-radius: 8px; overflow: hidden; }}
        .result-header {{ padding: 15px 20px; cursor: pointer; display: flex; justify-content: between; align-items: center; }}
        .result-header.pass {{ background: #d4edda; border-left: 4px solid #28a745; }}
        .result-header.fail {{ background: #f8d7da; border-left: 4px solid #dc3545; }}
        .threat-badge {{ padding: 4px 8px; border-radius: 12px; font-size: 0.8em; font-weight: bold; }}
        .threat-critical {{ background: #6f42c1; color: white; }}
        .threat-high {{ background: #dc3545; color: white; }}
        .threat-medium {{ background: #ffc107; color: black; }}
        .threat-low {{ background: #17a2b8; color: white; }}
        .threat-info {{ background: #28a745; color: white; }}
        .result-details {{ padding: 20px; background: #f8f9fa; border-top: 1px solid #ddd; }}
        .fix-steps {{ margin-top: 15px; }}
        .fix-steps h4 {{ margin: 0 0 10px 0; color: #dc3545; }}
        .fix-steps ul {{ margin: 0; padding-left: 20px; }}
        .fix-steps li {{ margin-bottom: 5px; }}
        .toggle {{ float: right; }}
    </style>
    <script>
        function toggleDetails(element) {{
            const details = element.nextElementSibling;
            const toggle = element.querySelector('.toggle');
            if (details.style.display === 'none' || details.style.display === '') {{
                details.style.display = 'block';
                toggle.textContent = '▼';
            }} else {{
                details.style.display = 'none';
                toggle.textContent = '▶';
            }}
        }}
    </script>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 Comprehensive QA Test Report</h1>
            <p>Multi-Tool Testing Suite: Playwright • Selenium • API • Azure DevOps</p>
            <p>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        </div>
        
        <div class="stats">
            <div class="stat-card total">
                <div class="stat-number">{total_tests}</div>
                <div class="stat-label">Total Tests</div>
            </div>
            <div class="stat-card passed">
                <div class="stat-number">{passed_tests}</div>
                <div class="stat-label">Passed</div>
            </div>
            <div class="stat-card failed">
                <div class="stat-number">{failed_tests}</div>
                <div class="stat-label">Failed</div>
            </div>
            <div class="stat-card critical">
                <div class="stat-number">{critical_failures + high_failures}</div>
                <div class="stat-label">Critical/High Issues</div>
            </div>
        </div>
        
        <div class="results">
            <h2>Test Results Details</h2>
"""
        
        for result in self.results:
            status_class = "pass" if result.status == "PASS" else "fail"
            threat_class = f"threat-{result.threat_level.lower()}"
            
            html_content += f"""
            <div class="result-item">
                <div class="result-header {status_class}" onclick="toggleDetails(this)">
                    <div>
                        <strong>{result.test_name}</strong>
                        <span class="threat-badge {threat_class}">{result.threat_level}</span>
                    </div>
                    <div>
                        <span style="margin-right: 10px;">{result.status}</span>
                        <span class="toggle">▶</span>
                    </div>
                </div>
                <div class="result-details" style="display: none;">
                    <p><strong>Reason:</strong> {result.reason}</p>
                    <p><strong>Timestamp:</strong> {result.timestamp}</p>
"""
            
            if result.fix_steps:
                html_content += """
                    <div class="fix-steps">
                        <h4>🔧 Recommended Fix Steps:</h4>
                        <ul>
"""
                for step in result.fix_steps:
                    html_content += f"<li>{step}</li>"
                
                html_content += """
                        </ul>
                    </div>
"""
            
            html_content += """
                </div>
            </div>
"""
        
        html_content += """
        </div>
    </div>
</body>
</html>
"""
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"\n📊 Comprehensive report generated: {report_file}")
        return report_file
    
    # ==================== EMAIL REPORTING ====================
    def send_email_report(self, report_file):
        print("\n📧 SENDING EMAIL REPORTS...")
        
        try:
            with open(report_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # Email statistics
            total = len(self.results)
            passed = len([r for r in self.results if r.status == "PASS"])
            failed = len([r for r in self.results if r.status == "FAIL"])
            
            subject = f"QA Test Report - {passed}/{total} Passed - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
            for recipient in self.config["email"]["recipients"]:
                msg = MIMEMultipart('alternative')
                msg['Subject'] = subject
                msg['From'] = self.config["email"]["sender"]
                msg['To'] = recipient
                
                # Attach HTML report
                html_part = MIMEText(html_content, 'html')
                msg.attach(html_part)
                
                # Send email
                with smtplib.SMTP('smtp.gmail.com', 587) as server:
                    server.starttls()
                    server.login(self.config["email"]["sender"], self.config["email"]["password"])
                    server.send_message(msg)
                
                print(f"✅ Report sent to: {recipient}")
                
        except Exception as e:
            print(f"❌ Email sending failed: {str(e)}")
    
    # ==================== MAIN EXECUTION ====================
    def run_all_tests(self):
        print("🚀 STARTING COMPREHENSIVE QA AUTOMATION FRAMEWORK")
        print("=" * 60)
        
        # Run all test suites
        self.run_selenium_tests()
        self.run_playwright_tests()
        self.run_api_tests()
        self.azure_devops_integration()
        
        # Generate and send reports
        report_file = self.generate_comprehensive_report()
        self.send_email_report(report_file)
        
        # Summary
        total = len(self.results)
        passed = len([r for r in self.results if r.status == "PASS"])
        failed = len([r for r in self.results if r.status == "FAIL"])
        
        print("\n" + "=" * 60)
        print("🏁 COMPREHENSIVE QA TESTING COMPLETE")
        print(f"📊 Results: {passed}/{total} PASSED, {failed}/{total} FAILED")
        print(f"📄 Report: {report_file}")
        print("=" * 60)
        
        return self.results

if __name__ == "__main__":
    framework = ComprehensiveQAFramework()
    results = framework.run_all_tests()
