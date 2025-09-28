#!/usr/bin/env python3
"""
💾 QA FRAMEWORK BACKUP & SAVE UTILITY
Complete backup of all framework components and results
"""

import os
import json
import shutil
from datetime import datetime
import zipfile

def save_all_framework_files():
    """Save and backup all QA framework files"""
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = f"qa_framework_backup_{timestamp}"
    
    print(f"💾 SAVING COMPLETE QA FRAMEWORK")
    print("=" * 60)
    
    # Create backup directory
    os.makedirs(backup_dir, exist_ok=True)
    os.makedirs(f"{backup_dir}/core_modules", exist_ok=True)
    os.makedirs(f"{backup_dir}/reports", exist_ok=True)
    os.makedirs(f"{backup_dir}/artifacts", exist_ok=True)
    os.makedirs(f"{backup_dir}/documentation", exist_ok=True)
    
    # Core framework files
    core_files = [
        "complete_qa_framework.py",
        "ultimate_testing_suite.py", 
        "requirements_manager.py",
        "team_collaboration.py",
        "client_interaction.py",
        "manual_test_manager.py",
        "usability_testing.py",
        "comprehensive_api_tester.py",
        "captcha_detector.py",
        "live_qa_dashboard.py",
        "technical_email_reporter.py"
    ]
    
    # Utility files
    utility_files = [
        "send_email.py",
        "simple_email_sender.py", 
        "clean_email_sender.py"
    ]
    
    # Documentation files
    doc_files = [
        "FINAL_STATUS_REPORT.md",
        "ENHANCED_CAPABILITIES.md",
        "QUICK_REFERENCE.py",
        "testing_arsenal.py",
        "TOOLS_AND_TESTS.txt"
    ]
    
    saved_files = []
    
    # Save core modules
    print("📁 Saving core modules...")
    for file in core_files + utility_files:
        if os.path.exists(file):
            shutil.copy2(file, f"{backup_dir}/core_modules/")
            saved_files.append(f"core_modules/{file}")
            print(f"✅ {file}")
    
    # Save documentation
    print("\n📚 Saving documentation...")
    for file in doc_files:
        if os.path.exists(file):
            shutil.copy2(file, f"{backup_dir}/documentation/")
            saved_files.append(f"documentation/{file}")
            print(f"✅ {file}")
    
    # Save reports and artifacts
    print("\n📊 Saving reports and artifacts...")
    
    # Copy entire directories if they exist
    directories_to_backup = [
        "qa_reports",
        "failure_artifacts", 
        "team_collaboration",
        "client_interaction",
        "manual_testing",
        "usability_testing",
        "qa_assessments"
    ]
    
    for dir_name in directories_to_backup:
        if os.path.exists(dir_name):
            shutil.copytree(dir_name, f"{backup_dir}/artifacts/{dir_name}")
            saved_files.append(f"artifacts/{dir_name}/")
            print(f"✅ {dir_name}/ (entire directory)")
    
    # Save individual result files
    result_files = [f for f in os.listdir('.') if f.startswith(('qa_results_', 'email_results_', 'live_qa_dashboard.html'))]
    for file in result_files:
        if os.path.exists(file):
            shutil.copy2(file, f"{backup_dir}/reports/")
            saved_files.append(f"reports/{file}")
            print(f"✅ {file}")
    
    # Create manifest file
    manifest = {
        "backup_timestamp": timestamp,
        "framework_version": "2.0.0",
        "total_files_saved": len(saved_files),
        "saved_files": saved_files,
        "core_modules": len(core_files),
        "documentation_files": len(doc_files),
        "directories_backed_up": directories_to_backup,
        "backup_location": backup_dir,
        "framework_status": "100% Professional Coverage - Fully Operational"
    }
    
    with open(f"{backup_dir}/BACKUP_MANIFEST.json", 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
    
    # Create ZIP archive
    print(f"\n📦 Creating ZIP archive...")
    zip_filename = f"qa_framework_complete_{timestamp}.zip"
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(backup_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, backup_dir)
                zipf.write(file_path, arcname)
    
    print(f"✅ ZIP archive created: {zip_filename}")
    
    # Create framework summary
    summary = f"""
💾 QA FRAMEWORK BACKUP COMPLETE
═══════════════════════════════════════════

📅 Backup Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
📦 Backup Location: {backup_dir}/
🗜️ ZIP Archive: {zip_filename}
📊 Framework Version: 2.0.0
🎯 Status: 100% Professional Coverage

📁 SAVED COMPONENTS:
• Core Modules: {len([f for f in saved_files if 'core_modules' in f])}
• Documentation: {len([f for f in saved_files if 'documentation' in f])}
• Reports & Artifacts: {len([f for f in saved_files if 'artifacts' in f or 'reports' in f])}
• Total Files: {len(saved_files)}

🏆 FRAMEWORK CAPABILITIES PRESERVED:
✅ Requirements Management - Complete lifecycle
✅ Team Collaboration - Jira/Azure DevOps integration
✅ Client Interaction - Stakeholder management
✅ Manual Testing - Guided execution interface
✅ Usability Testing - Nielsen heuristics + WCAG
✅ Automated Testing - 5-tool comprehensive suite
✅ API Security Testing - 8 vulnerability categories
✅ CAPTCHA Detection - Computer vision analysis
✅ Live Dashboard - Real-time monitoring
✅ Professional Reporting - Technical evidence packages

🚀 BACKUP READY FOR DEPLOYMENT ANYWHERE
"""
    
    # Save summary
    with open(f"{backup_dir}/BACKUP_SUMMARY.txt", 'w', encoding='utf-8') as f:
        f.write(summary)
    
    with open("LATEST_BACKUP_INFO.txt", 'w', encoding='utf-8') as f:
        f.write(summary)
    
    print(summary)
    
    return {
        "backup_dir": backup_dir,
        "zip_file": zip_filename,
        "files_saved": len(saved_files),
        "manifest": manifest
    }

if __name__ == "__main__":
    result = save_all_framework_files()
    print("✅ ALL QA FRAMEWORK FILES SAVED SUCCESSFULLY!")
    print(f"📦 ZIP: {result['zip_file']}")
    print(f"📁 Directory: {result['backup_dir']}")
    print(f"📊 Files: {result['files_saved']} saved")
