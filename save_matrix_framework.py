#!/usr/bin/env python3
"""
MATRIX QA FRAMEWORK - SPECIAL BACKUP
Complete Matrix-styled QA Framework with GUI and Dashboard
September 9, 2025
"""

import os
import shutil
import json
from datetime import datetime
from pathlib import Path

def save_matrix_framework():
    """Save the complete Matrix-styled QA Framework setup"""
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = f"matrix_qa_framework_backup_{timestamp}"
    
    print("🔋 SAVING MATRIX QA FRAMEWORK SETUP")
    print("=" * 60)
    
    # Create backup directory
    os.makedirs(backup_dir, exist_ok=True)
    
    # Files to backup - Matrix QA Framework specific
    files_to_backup = [
        # Core Matrix GUI
        "qa_framework_gui.py",
        
        # Testing modules
        "ultimate_testing_suite.py",
        "usability_testing.py", 
        "data_usability_testing.py",
        "comprehensive_api_tester.py",
        "captcha_detector.py",
        
        # Dashboard and reporting
        "live_dashboard.py",
        "technical_email_reporter.py",
        "send_email.py",
        
        # Framework utilities
        "complete_qa_framework.py",
        "save_framework.py",
        
        # Configuration
        "config.json",
        "package.json",
        "playwright.config.ts",
        
        # Sample data and results
        "sample_detailed_results_20250909.json",
        "qa_results_20250909_012556.json",
        "professional_qa_summary_20250909.json",
        "usability_results_20250909_020301.json",
    ]
    
    # Copy individual files
    print("📁 Copying core files...")
    for file in files_to_backup:
        if os.path.exists(file):
            shutil.copy2(file, backup_dir)
            print(f"  ✅ {file}")
        else:
            print(f"  ⚠️ {file} (not found)")
    
    # Copy directories
    directories_to_backup = [
        "reports",
        "templates", 
        "allure-results",
        "test-results",
        "__pycache__"
    ]
    
    print("\n📂 Copying directories...")
    for directory in directories_to_backup:
        if os.path.exists(directory):
            dest_dir = os.path.join(backup_dir, directory)
            if os.path.isdir(directory):
                shutil.copytree(directory, dest_dir, dirs_exist_ok=True)
                print(f"  ✅ {directory}/ (entire directory)")
    
    # Create manifest file
    manifest = {
        "backup_type": "Matrix QA Framework Complete Setup",
        "timestamp": datetime.now().isoformat(),
        "version": "2.0.0 - Matrix Edition",
        "features": [
            "Matrix-styled GUI with dark green/black theme",
            "Real-time dashboard with failure remedies",
            "Comprehensive testing suite (Selenium, Playwright, Cypress, API)",
            "Professional reporting with technical details",
            "Live data visualization",
            "Complete usability testing framework",
            "API security testing with 8 vulnerability categories",
            "CAPTCHA detection and handling",
            "Email notification system",
            "Backup and restore functionality"
        ],
        "gui_features": [
            "Professional Matrix color scheme (#000000 background, #00FF00 text)",
            "Courier New monospace fonts for authentic Matrix feel", 
            "Real subprocess execution for actual testing",
            "Live progress tracking and status updates",
            "Multiple testing modes and configurations",
            "Professional tabbed interface",
            "Real-time result display with success/failure indicators"
        ],
        "dashboard_features": [
            "Real-time data loading from actual test result files",
            "Failure analysis with specific remedies",
            "Auto-refresh functionality",
            "Matrix-styled visual design",
            "Professional technical solutions for common security issues"
        ],
        "files_count": len([f for f in files_to_backup if os.path.exists(f)]),
        "backup_location": backup_dir
    }
    
    with open(os.path.join(backup_dir, "MATRIX_FRAMEWORK_MANIFEST.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    
    # Create setup instructions
    setup_instructions = """
# MATRIX QA FRAMEWORK - SETUP INSTRUCTIONS
=========================================

## Quick Start:
1. Extract backup files to desired directory
2. Install dependencies: pip install -r requirements.txt
3. Run Matrix GUI: python qa_framework_gui.py
4. Access all testing capabilities through the professional interface

## GUI Features:
- Matrix color scheme (black/green) with Courier New fonts
- Real testing execution via subprocess calls
- Live dashboard with failure analysis and remedies
- Professional reporting with technical details
- Complete testing suite integration

## Testing Capabilities:
- Ultimate Testing Suite (Selenium + Playwright + Cypress + API)
- Usability Testing (Nielsen heuristics + WCAG compliance)
- API Security Testing (8 vulnerability categories)
- Custom URL testing for any website
- Professional reporting and analytics

## Dashboard Access:
- Click "> Reports" tab in GUI
- Click "> View Live Dashboard" for real-time analysis
- Dashboard shows actual test failures with specific remedies
- Auto-refreshes every 30 seconds

## File Structure:
- qa_framework_gui.py: Main Matrix-styled GUI application
- ultimate_testing_suite.py: Core testing engine
- live_dashboard.py: Real-time dashboard generator
- sample_detailed_results_*.json: Example test results with remedies

## Professional Features:
[X] Real test execution with actual results
[X] Technical failure analysis with specific solutions
[X] Professional Matrix-styled interface
[X] Complete testing framework integration
[X] Live monitoring and reporting capabilities

Last Updated: September 9, 2025
Framework Version: 2.0.0 - Matrix Edition
    """
    
    with open(os.path.join(backup_dir, "SETUP_INSTRUCTIONS.txt"), "w", encoding='utf-8') as f:
        f.write(setup_instructions)
    
    # Create ZIP archive
    print(f"\n📦 Creating ZIP archive...")
    zip_name = f"matrix_qa_framework_complete_{timestamp}"
    shutil.make_archive(zip_name, 'zip', backup_dir)
    
    print(f"\n🎯 MATRIX QA FRAMEWORK BACKUP COMPLETE!")
    print("=" * 60)
    print(f"📅 Backup Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📁 Backup Directory: {backup_dir}/")
    print(f"🗜️ ZIP Archive: {zip_name}.zip")
    print(f"📊 Framework Version: 2.0.0 - Matrix Edition")
    print(f"🎨 Theme: Matrix (Black/Green)")
    print(f"📋 Files Saved: {len([f for f in files_to_backup if os.path.exists(f)])}")
    
    print(f"\n🏆 MATRIX FEATURES PRESERVED:")
    print("[X] Matrix-styled GUI with professional dark green/black theme")
    print("[X] Real-time dashboard with failure analysis and technical remedies")
    print("[X] Complete testing suite with actual test execution")
    print("[X] Professional reporting with live data visualization")
    print("[X] Comprehensive security testing and usability analysis")
    
    print(f"\n🚀 READY FOR DEPLOYMENT!")
    print(f"📦 Extract {zip_name}.zip anywhere and run 'python qa_framework_gui.py'")
    
    return backup_dir, zip_name

if __name__ == "__main__":
    save_matrix_framework()
