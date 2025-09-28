#!/usr/bin/env python3
"""
🎯 MATRIX QA LEARNING TERMINAL - LAUNCHER
========================================

Professional QA Portfolio Demonstration
Created for showcasing QA expertise to potential employers

Launch Command: python launch_matrix_qa.py
"""

import sys
import os
import subprocess
import platform

def check_python_version():
    """Ensure Python 3.7+ is available"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"📍 Current version: {sys.version}")
        print("💡 Please upgrade Python and try again")
        return False
    return True

def check_dependencies():
    """Check if required modules are available"""
    try:
        import curses
        return True
    except ImportError:
        print("❌ Error: curses module not available")
        if platform.system() == "Windows":
            print("💡 Installing windows-curses...")
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", "windows-curses"])
                print("✅ windows-curses installed successfully")
                return True
            except:
                print("❌ Failed to install windows-curses")
                print("💡 Please install manually: pip install windows-curses")
                return False
        return False

def display_welcome():
    """Display professional welcome message"""
    print("\n" + "="*70)
    print("🎯 MATRIX QA LEARNING TERMINAL")
    print("="*70)
    print("📋 Professional QA Portfolio Demonstration")
    print("🎓 Interactive Learning Platform for End-to-End QA Testing")
    print("💼 Designed for Employer Showcase & Skill Demonstration")
    print("="*70)
    print()
    print("🚀 System Check:")

def main():
    """Main launcher function"""
    display_welcome()
    
    # Check Python version
    print("  📍 Checking Python version...", end=" ")
    if not check_python_version():
        return False
    print("✅ OK")
    
    # Check dependencies
    print("  📍 Checking dependencies...", end=" ")
    if not check_dependencies():
        return False
    print("✅ OK")
    
    # Check if REAL_DEAL.py exists
    print("  📍 Checking QA terminal...", end=" ")
    if not os.path.exists("REAL_DEAL.py"):
        print("❌ REAL_DEAL.py not found")
        print("💡 Please ensure you're in the correct directory")
        return False
    print("✅ OK")
    
    print("\n🎯 Launching Matrix QA Learning Terminal...")
    print("💡 Use CTRL+C to exit if needed\n")
    
    try:
        # Launch the Matrix QA Learning Terminal
        subprocess.run([sys.executable, "REAL_DEAL.py"])
    except KeyboardInterrupt:
        print("\n\n👋 Thank you for exploring the Matrix QA Learning Terminal!")
        print("💼 For employment opportunities or questions, please contact the developer")
    except Exception as e:
        print(f"\n❌ Error launching terminal: {e}")
        print("💡 Please check the error message and try again")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n💡 Launch failed. Please check requirements and try again.")
        input("Press Enter to exit...")
