"""
Full Professional QA Automation Framework
- Playwright UI tests
- API tests
- Security tests
- HTML reporting
- Failure diagnostics with solutions
- Email report template
- Dashboard placeholder (Flask)
"""

import os
import smtplib
import pytest
import requests
from email.mime.text import MIMEText
from playwright.sync_api import sync_playwright
from flask import Flask, render_template_string

# -------------------------------
# Diagnostics & Solutions
# -------------------------------
FAILURE_SOLUTIONS = {
    "element not found": "Check if the selector is correct or element exists on page",
    "timeout": "Increase wait time or check network/loading issues",
    "ssl error": "Ensure HTTPS is configured properly",
    "api error": "Verify endpoint, payload, and authentication"
}

def get_solution(failure_type):
    return FAILURE_SOLUTIONS.get(failure_type, "Unknown failure, investigate manually")

# -------------------------------
# UI Tests (Playwright)
# -------------------------------
def test_login_page_load():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com/login")
        assert "Login" in page.title()
        browser.close()

def test_login_functionality():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com/login")
        page.fill("#username", "testuser")
        page.fill("#password", "password")
        page.click("button[type=submit]")
        page.wait_for_url("https://example.com/dashboard")
        assert "Dashboard" in page.title()
        browser.close()

# -------------------------------
# API Tests
# -------------------------------
BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_users():
    r = requests.get(f"{BASE_URL}/users")
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)

def test_create_post():
    payload = {"title": "foo", "body": "bar", "userId": 1}
    r = requests.post(f"{BASE_URL}/posts", json=payload)
    assert r.status_code == 201
    assert r.json()["title"] == "foo"

# -------------------------------
# Security Tests
# -------------------------------
def test_https_enforced():
    r = requests.get("https://example.com")
    assert r.url.startswith("https://")

def test_hsts_header():
    r = requests.get("https://example.com")
    assert "Strict-Transport-Security" in r.headers

# -------------------------------
# Runner / Report
# -------------------------------
def run_all_tests():
    """Run pytest programmatically with HTML report"""
    pytest_args = ["--html=report.html", "--self-contained-html"]
    pytest.main(pytest_args)
    print("Tests completed. Report generated at report.html")

# -------------------------------
# Email Report
# -------------------------------
def send_email_report(html_file="report.html"):
    with open(html_file, "r") as f:
        html_content = f.read()
    
    # Send to first recipient
    msg1 = MIMEText(html_content, "html")
    msg1["Subject"] = "QA Automation Report"
    msg1["From"] = "dogecoinwithme@gmail.com"
    msg1["To"] = "eddiegaines759@gmail.com"
    
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login("dogecoinwithme@gmail.com", "lvoz gyjh zuab dsya")
        server.send_message(msg1)
    print("Email sent successfully to eddiegaines759@gmail.com")
    
    # Send to second recipient
    msg2 = MIMEText(html_content, "html")
    msg2["Subject"] = "QA Automation Report"
    msg2["From"] = "dogecoinwithme@gmail.com"
    msg2["To"] = "dogecoinwithme@gmail.com"
    
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login("dogecoinwithme@gmail.com", "lvoz gyjh zuab dsya")
        server.send_message(msg2)
    print("Email sent successfully to dogecoinwithme@gmail.com")

# -------------------------------
# Dashboard (Flask placeholder)
# -------------------------------
app = Flask(__name__)

DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>QA Dashboard</title></head>
<body>
<h1>QA Dashboard</h1>
<p>Test report: <a href="/report.html">report.html</a></p>
<h2>Solutions for common failures:</h2>
<ul>
{% for k,v in solutions.items() %}
<li><b>{{ k }}:</b> {{ v }}</li>
{% endfor %}
</ul>
</body>
</html>
"""

@app.route("/")
def dashboard():
    return render_template_string(DASHBOARD_TEMPLATE, solutions=FAILURE_SOLUTIONS)

# -------------------------------
# CLI Entry
# -------------------------------
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="QA Automation Framework")
    parser.add_argument("--run-tests", action="store_true", help="Run all tests")
    parser.add_argument("--send-email", action="store_true", help="Send HTML report via email")
    parser.add_argument("--dashboard", action="store_true", help="Run Flask dashboard")
    args = parser.parse_args()

    if args.run_tests:
        run_all_tests()
    if args.send_email:
        send_email_report()
    if args.dashboard:
        app.run(host="0.0.0.0", port=5000, debug=True)
