#!/usr/bin/env python3
"""
🧹 QA FRAMEWORK CLEANUP UTILITY
===============================

Removes all temporary files, backups, and generated content
while preserving essential QA tools and extensions

KEEPS:
- Core QA tools (Selenium, Playwright configs)
- Package management files (package.json, requirements.txt)
- Test directories and essential scripts
- Extensions and configurations

REMOVES:
- Backup folders and ZIP files
- Generated reports and HTML files
- Temporary Python files and cache
- Email test files and logs
- Dashboard files and screenshots
"""

import os
import shutil
import glob
from datetime import datetime

def get_files_to_keep():
    """Define essential QA tools and files to preserve"""
    return {
        # Core QA Framework files
        'qa_framework_gui.py',
        
        # Package management
        'package.json',
        'package-lock.json', 
        'requirements.txt',
        
        # Playwright configuration
        'playwright.config.ts',
        '.eslintrc.json',
        '.prettierrc',
        
        # Essential directories to keep
        'tests/',
        'pages/',
        'cypress/',
        'node_modules/',
        '.venv/',
        
        # Core testing scripts (keep main ones)
        'ultimate_testing_suite.py',
        'comprehensive_qa_framework.py',
        
        # Configuration files
        'config.json',
        
        # Essential documentation
        'README.md',
        'SETUP_GUIDE.md',
    }

def get_patterns_to_remove():
    """Define file patterns and directories to remove"""
    return [
        # Backup files and folders
        '*backup*/',
        '*_backup_*/',
        '*.zip',
        'BACKUP/',
        
        # Generated reports and dashboards
        '*.html',
        'dashboard*.py',
        'live_*.py',
        'enhanced_*.py',
        
        # Email and result files
        'email_*.py',
        'email_*.txt',
        '*_results_*.json',
        'send_*.py',
        'clean_*.py',
        'simple_*.py',
        'technical_*.py',
        
        # Temporary and generated files
        '__pycache__/',
        '*.pyc',
        'temp_*.py',
        'test_*.py',
        
        # Screenshots and artifacts
        'screenshots/',
        'failure_artifacts/',
        'reports/',
        'qa_reports/',
        
        # PowerShell scripts (temporary)
        '*.ps1',
        
        # Specific temporary directories
        'portfolio_demo/',
        'matrix_qa_framework_*/',
        'qa_framework_backup_*/',
        'QuickTest/',
        'SecureQA*/',
        'Selenium*/',
        'manual_testing/',
        'usability_testing/',
        'team_collaboration/',
        'runner/',
        'reporter/',
        'templates/',
        'utils/',
        'requirements_management/',
        'qa_assessments/',
        'test-results/',
        
        # Generated documentation and summaries
        '*_SUMMARY.md',
        '*_README.md',
        'PROJECT_*.md',
        'MATRIX_*.md',
        'COPILOT_*.md',
        'ENHANCED_*.md',
        'QUICK_*.md',
        'COMPLETE_*.md',
        'FINAL_*.md',
        'LATEST_*.txt',
        'TOOLS_*.txt',
        
        # Specific files to remove
        'matrix_qa_web.py',
        'REAL_DEAL.py',
        'save_*.py',
        'setup_*.py',
        'launch_*.py',
        'copilot_*.py',
        'business_*.py',
        'captcha_*.py',
        'client_*.py',
        'complete_*.py',
        'comprehensive_*.py',
        'data_*.py',
        'failure_*.py',
        'manual_*.py',
        'professional_*.py',
        'testing_*.py',
        'visual_*.py',
        'usability_*.py',
        'ultimate_qa_*.py',
        
        # Results and logs
        'usability_results_*.json',
        'professional_qa_summary_*.json',
        'copilot_comparison_report_*.md',
        'actual_*.html',
        'current_*.html',
        'live_*.html',
        'matrix_*.html',
        'report.html',
    ]

def cleanup_workspace():
    """Perform the cleanup operation"""
    print("🧹 QA FRAMEWORK CLEANUP UTILITY")
    print("=" * 50)
    print("🎯 Preserving essential QA tools and extensions")
    print("🗑️  Removing temporary files, backups, and generated content")
    print()
    
    workspace_path = os.getcwd()
    files_to_keep = get_files_to_keep()
    patterns_to_remove = get_patterns_to_remove()
    
    removed_count = 0
    kept_count = 0
    
    # Get all items in workspace
    all_items = []
    for item in os.listdir(workspace_path):
        all_items.append(item)
    
    print("📋 ANALYSIS:")
    print(f"   Total items found: {len(all_items)}")
    
    # Check each item
    for item in all_items:
        item_path = os.path.join(workspace_path, item)
        should_keep = False
        
        # Check if it's in the keep list
        if item in files_to_keep or f"{item}/" in files_to_keep:
            should_keep = True
            kept_count += 1
            print(f"✅ KEEPING: {item}")
            continue
        
        # Check against removal patterns
        for pattern in patterns_to_remove:
            if pattern.endswith('/'):
                # Directory pattern
                if os.path.isdir(item_path) and (item == pattern[:-1] or item.startswith(pattern[:-1])):
                    should_keep = False
                    break
            else:
                # File pattern
                if item == pattern or glob.fnmatch.fnmatch(item, pattern):
                    should_keep = False
                    break
        
        if not should_keep:
            try:
                if os.path.isdir(item_path):
                    shutil.rmtree(item_path)
                    print(f"🗑️  REMOVED: {item}/ (directory)")
                else:
                    os.remove(item_path)
                    print(f"🗑️  REMOVED: {item}")
                removed_count += 1
            except Exception as e:
                print(f"⚠️  Could not remove {item}: {e}")
        else:
            kept_count += 1
            print(f"✅ KEEPING: {item}")
    
    print("\n" + "=" * 50)
    print("🎉 CLEANUP COMPLETE!")
    print(f"📊 SUMMARY:")
    print(f"   ✅ Files/folders kept: {kept_count}")
    print(f"   🗑️  Items removed: {removed_count}")
    print(f"   💾 Essential QA tools preserved")
    print("\n🚀 Your QA workspace is now clean and ready!")
    print("🛠️  Essential tools available:")
    print("   • Selenium & Playwright configurations")
    print("   • Package management (npm/pip)")
    print("   • Core testing framework")
    print("   • Test directories and scripts")

if __name__ == "__main__":
    try:
        cleanup_workspace()
    except KeyboardInterrupt:
        print("\n\n❌ Cleanup cancelled by user")
    except Exception as e:
        print(f"\n❌ Error during cleanup: {e}")
        print("💡 Please check permissions and try again")
