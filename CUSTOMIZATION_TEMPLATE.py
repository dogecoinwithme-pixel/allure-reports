"""
📋 CUSTOMIZATION TEMPLATE
Copy and modify these sections for your specific testing needs
"""

# =============================================================================
# URL CONFIGURATION - REPLACE WITH YOUR APPLICATIONS
# =============================================================================

# WEB APPLICATION TESTING
WEB_URLS = {
    'main_app': 'https://your-application.com',
    'login_page': 'https://your-application.com/login',
    'dashboard': 'https://your-application.com/dashboard',
    'admin_panel': 'https://your-application.com/admin'
}

# API ENDPOINTS  
API_ENDPOINTS = {
    'base_url': 'https://api.your-company.com',
    'health_check': 'https://api.your-company.com/health',
    'authentication': 'https://api.your-company.com/auth',
    'user_data': 'https://api.your-company.com/users',
    'orders': 'https://api.your-company.com/orders'
}

# =============================================================================
# EMAIL CONFIGURATION - UPDATE FOR YOUR TEAM
# =============================================================================

EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'sender_email': 'your-qa-email@gmail.com',
    'sender_password': 'your-app-password',
    'recipient_emails': [
        'dev-team@your-company.com',
        'qa-team@your-company.com', 
        'project-manager@your-company.com'
    ]
}

# =============================================================================
# TEST SCENARIOS - CUSTOMIZE FOR YOUR WORKFLOWS
# =============================================================================

# User Login Test
def test_user_login():
    """Test user authentication flow"""
    driver.get(WEB_URLS['login_page'])
    username_field = driver.find_element(By.ID, "username")  # YOUR USERNAME FIELD
    password_field = driver.find_element(By.ID, "password")  # YOUR PASSWORD FIELD
    username_field.send_keys("test_user")
    password_field.send_keys("test_password")
    login_button = driver.find_element(By.ID, "login-btn")   # YOUR LOGIN BUTTON
    login_button.click()

# API Authentication Test
def test_api_auth():
    """Test API authentication"""
    auth_data = {
        'username': 'api_test_user',
        'password': 'api_test_password'
    }
    response = requests.post(API_ENDPOINTS['authentication'], json=auth_data)
    return response.status_code == 200

# =============================================================================
# FORM TESTING - UPDATE SELECTORS FOR YOUR FORMS
# =============================================================================

FORM_SELECTORS = {
    'contact_form': {
        'name_field': '#contact-name',           # YOUR NAME FIELD SELECTOR
        'email_field': '#contact-email',         # YOUR EMAIL FIELD SELECTOR
        'message_field': '#contact-message',     # YOUR MESSAGE FIELD SELECTOR
        'submit_button': '#contact-submit'       # YOUR SUBMIT BUTTON SELECTOR
    },
    'registration_form': {
        'username': '#reg-username',             # YOUR USERNAME FIELD
        'email': '#reg-email',                   # YOUR EMAIL FIELD
        'password': '#reg-password',             # YOUR PASSWORD FIELD
        'confirm_password': '#reg-confirm',      # YOUR CONFIRM PASSWORD FIELD
        'submit': '#reg-submit'                  # YOUR SUBMIT BUTTON
    }
}

# =============================================================================
# EXPECTED RESULTS - DEFINE YOUR SUCCESS CRITERIA
# =============================================================================

EXPECTED_RESULTS = {
    'login_success_url': 'https://your-application.com/dashboard',
    'login_success_text': 'Welcome to Dashboard',
    'api_success_codes': [200, 201, 202],
    'performance_threshold': 3000,  # milliseconds
    'required_security_headers': [
        'X-Frame-Options',
        'X-Content-Type-Options', 
        'X-XSS-Protection',
        'Strict-Transport-Security'
    ]
}

# =============================================================================
# ENVIRONMENT CONFIGURATIONS
# =============================================================================

ENVIRONMENTS = {
    'development': {
        'base_url': 'https://dev.your-application.com',
        'api_url': 'https://dev-api.your-application.com',
        'database': 'dev_database'
    },
    'staging': {
        'base_url': 'https://staging.your-application.com',
        'api_url': 'https://staging-api.your-application.com', 
        'database': 'staging_database'
    },
    'production': {
        'base_url': 'https://your-application.com',
        'api_url': 'https://api.your-application.com',
        'database': 'production_database'
    }
}

# =============================================================================
# AZURE DEVOPS CONFIGURATION (OPTIONAL)
# =============================================================================

AZURE_CONFIG = {
    'organization': 'https://dev.azure.com/your-organization',
    'project': 'your-project-name',
    'personal_access_token': 'your-pat-token',
    'work_item_type': 'Bug',
    'area_path': 'your-area-path',
    'iteration_path': 'your-iteration-path'
}

# =============================================================================
# NOTIFICATION SETTINGS
# =============================================================================

NOTIFICATION_CONFIG = {
    'email_on_failure': True,
    'email_on_success': False,
    'include_screenshots': True,
    'include_logs': True,
    'attach_evidence_package': True,
    'send_summary_only': False  # Set to True for executive summaries only
}

# =============================================================================
# USAGE INSTRUCTIONS
# =============================================================================

"""
TO CUSTOMIZE FOR YOUR ENVIRONMENT:

1. UPDATE URLS:
   - Replace WEB_URLS with your application URLs
   - Replace API_ENDPOINTS with your API endpoints

2. UPDATE EMAIL:
   - Set your Gmail account and app password
   - Add your team's email addresses

3. UPDATE SELECTORS:
   - Inspect your web forms to get correct CSS selectors
   - Update FORM_SELECTORS with your actual field IDs/classes

4. UPDATE EXPECTED RESULTS:
   - Set your success criteria
   - Define performance thresholds
   - Specify required security headers

5. SAVE AND RUN:
   - Copy these settings into ultimate_testing_suite.py
   - Run: python ultimate_testing_suite.py
   - Get customized test results for your application

READY-TO-USE EXAMPLE:
Replace the example URLs in ultimate_testing_suite.py:
- Line 245: driver.get(WEB_URLS['main_app'])
- Line 275: driver.get(WEB_URLS['login_page'])
- Line 620: requests.get(API_ENDPOINTS['health_check'])
"""
