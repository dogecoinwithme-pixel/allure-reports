#!/usr/bin/env python3
"""
🎯 MATRIX QA FRAMEWORK - PORTFOLIO SETUP
========================================

Complete QA Portfolio Package Setup Script
For GitHub showcase and employer demonstrations

This script sets up the complete Matrix QA Learning environment
"""

import os
import sys
import subprocess
import shutil
from datetime import datetime

def create_portfolio_structure():
    """Create organized portfolio directory structure"""
    dirs = [
        "portfolio_demo",
        "portfolio_demo/screenshots",
        "portfolio_demo/sample_reports",
        "portfolio_demo/documentation",
        "portfolio_demo/quick_start"
    ]
    
    for directory in dirs:
        os.makedirs(directory, exist_ok=True)
    
    print("✅ Portfolio directory structure created")

def copy_key_files():
    """Copy important files to portfolio demo folder"""
    files_to_copy = {
        "REAL_DEAL.py": "portfolio_demo/quick_start/",
        "launch_matrix_qa.py": "portfolio_demo/quick_start/",
        "README_MATRIX_QA_TERMINAL.md": "portfolio_demo/documentation/",
        "qa_framework_gui.py": "portfolio_demo/quick_start/"
    }
    
    for source, dest_dir in files_to_copy.items():
        if os.path.exists(source):
            os.makedirs(dest_dir, exist_ok=True)
            shutil.copy2(source, dest_dir)
            print(f"✅ Copied {source} to {dest_dir}")

def create_employer_guide():
    """Create a quick guide for employers"""
    guide_content = """# 🎯 QUICK START FOR EMPLOYERS

## 30-Second Demo Launch

1. **Open Terminal/Command Prompt**
2. **Navigate to quick_start folder**
3. **Run: `python launch_matrix_qa.py`**
4. **Experience the Matrix QA Learning Terminal**

## What You'll See

- **Matrix-themed QA Learning Platform**: Professional terminal interface
- **Interactive Learning Modules**: Comprehensive QA curriculum
- **Progress Tracking**: Gamified learning with achievements
- **Professional Documentation**: Clean, well-documented codebase

## Technical Demonstration

This portfolio showcases:
- ✅ **Python Programming**: Clean, professional code
- ✅ **QA Expertise**: Comprehensive testing knowledge
- ✅ **User Experience**: Intuitive, engaging interface
- ✅ **Documentation**: Professional-grade documentation
- ✅ **Project Management**: Well-organized, complete project

## Full QA Framework

For the complete demonstration:
- **GUI Application**: `python qa_framework_gui.py`
- **Learning Terminal**: `python REAL_DEAL.py`
- **Documentation**: See `/documentation` folder

## Contact

Ready to discuss how this QA expertise can benefit your team!

---
**Built by a QA Professional | Ready for Your Next QA Challenge** 🚀
"""
    
    with open("portfolio_demo/EMPLOYER_QUICK_START.md", "w", encoding='utf-8') as f:
        f.write(guide_content)
    
    print("✅ Created employer quick start guide")

def create_demo_launcher():
    """Create simple demo launcher for employers"""
    launcher_content = '''@echo off
echo ====================================
echo MATRIX QA PORTFOLIO DEMONSTRATION
echo ====================================
echo.
echo Launching QA Learning Terminal...
echo Professional QA Expertise Demo
echo.
cd quick_start
python launch_matrix_qa.py
pause
'''
    
    with open("portfolio_demo/DEMO_LAUNCH.bat", "w", encoding='utf-8') as f:
        f.write(launcher_content)
    
    print("✅ Created Windows demo launcher")

def generate_portfolio_summary():
    """Generate a summary of the portfolio package"""
    summary = f"""
🎯 MATRIX QA PORTFOLIO PACKAGE
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📦 PACKAGE CONTENTS:
├── EMPLOYER_QUICK_START.md     # 30-second demo instructions
├── DEMO_LAUNCH.bat            # One-click Windows launcher
├── quick_start/               # Ready-to-run demonstrations
│   ├── launch_matrix_qa.py    # Professional launcher
│   ├── REAL_DEAL.py          # Matrix QA Learning Terminal
│   └── qa_framework_gui.py    # Complete QA Framework GUI
├── documentation/             # Professional documentation
│   └── README_MATRIX_QA_TERMINAL.md
├── screenshots/               # Visual demonstrations (to be added)
└── sample_reports/           # Sample QA reports (to be added)

🎯 FOR EMPLOYERS:
1. Run DEMO_LAUNCH.bat for instant demonstration
2. Experience the Matrix QA Learning Terminal
3. See comprehensive QA expertise in action

💼 DEMONSTRATES:
✅ Professional Python development
✅ Comprehensive QA knowledge
✅ Educational content creation
✅ User experience design
✅ Project documentation
✅ Portfolio presentation skills

🚀 READY FOR PRODUCTION USE
This isn't just a demo - it's a functional QA education platform
that demonstrates real-world development and QA capabilities.

---
MATRIX QA PORTFOLIO - Where QA Expertise Meets Professional Excellence
"""
    
    with open("portfolio_demo/PORTFOLIO_SUMMARY.txt", "w", encoding='utf-8') as f:
        f.write(summary)
    
    print("✅ Generated portfolio summary")

def main():
    """Main setup function"""
    print("🎯 MATRIX QA PORTFOLIO SETUP")
    print("="*50)
    print("📦 Creating complete portfolio package...")
    print()
    
    try:
        create_portfolio_structure()
        copy_key_files()
        create_employer_guide()
        create_demo_launcher()
        generate_portfolio_summary()
        
        print("\n🎉 PORTFOLIO SETUP COMPLETE!")
        print("="*50)
        print("📂 Portfolio package created in: portfolio_demo/")
        print("🚀 Employer demo: Run DEMO_LAUNCH.bat")
        print("📋 Quick start: See EMPLOYER_QUICK_START.md")
        print("💼 Ready for GitHub upload and employer showcase!")
        
    except Exception as e:
        print(f"❌ Error during setup: {e}")
        print("💡 Please check permissions and try again")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
