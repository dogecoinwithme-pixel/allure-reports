#!/usr/bin/env python3
"""
🔧 ENHANCED QA FRAMEWORK SETUP
Installs all dependencies for captcha detection and comprehensive API testing
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a Python package"""
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
        print(f"✅ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Failed to install {package}")
        return False

def main():
    print("🚀 Setting up Enhanced QA Framework with CAPTCHA Detection...")
    print("=" * 60)
    
    # Required packages for enhanced functionality
    packages = [
        'requests',
        'pandas',
        'colorama',
        'rich',
        'selenium',
        'playwright',
        'Pillow',
        'opencv-python',  # For image analysis
        'numpy',          # For numerical operations
        'beautifulsoup4', # For HTML parsing
        'lxml',           # XML/HTML parser
        'openpyxl',       # Excel file handling
        'psutil',         # System monitoring
    ]
    
    failed_packages = []
    
    for package in packages:
        print(f"Installing {package}...")
        if not install_package(package):
            failed_packages.append(package)
    
    print("\n" + "=" * 60)
    
    if failed_packages:
        print(f"❌ Failed to install: {', '.join(failed_packages)}")
        print("Please install these packages manually.")
    else:
        print("✅ All packages installed successfully!")
    
    # Create necessary directories
    directories = [
        'failure_artifacts/screenshots',
        'failure_artifacts/logs',
        'failure_artifacts/api_responses',
        'failure_artifacts/captcha_evidence',
        'reports',
        'test-results'
    ]
    
    print("\n📁 Creating directories...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created: {directory}")
    
    print("\n🎯 ENHANCED QA FRAMEWORK READY!")
    print("Features available:")
    print("• CAPTCHA Detection & Evidence Collection")
    print("• Comprehensive API Security Testing")
    print("• Bot Protection Detection")
    print("• SQL Injection Testing")
    print("• XSS Protection Testing")
    print("• CORS Configuration Testing")
    print("• Rate Limiting Detection")
    print("• Enhanced Failure Capture")
    print("• Professional Email Reporting")
    
    print("\n🚀 Run: python ultimate_testing_suite.py")

if __name__ == "__main__":
    main()
