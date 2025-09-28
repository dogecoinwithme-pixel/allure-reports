#!/usr/bin/env python3
"""
🎯 MATRIX QA LEARNING TERMINAL
Interactive End-to-End QA Testing Education Platform
Created for GitHub Portfolio & Job Interview Showcase

Author: QA Professional
Purpose: Demonstrate QA expertise and programming skills to potential employers
Features: Complete QA curriculum from beginner to advanced levels
"""

import curses
import time
import random
import sys
import os
from datetime import datetime

class MatrixQALearning:
    def __init__(self):
        self.current_level = "BEGINNER"
        self.completed_modules = set()
        self.score = 0
        self.user_name = "QA_LEARNER"
        
        # QA Learning Curriculum - End-to-End Coverage
        self.curriculum = {
            "BEGINNER": {
                "title": "QA FUNDAMENTALS",
                "modules": [
                    "What is Quality Assurance?",
                    "SDLC & Testing Life Cycle", 
                    "Types of Testing Overview",
                    "Bug Life Cycle",
                    "Test Case Design Basics",
                    "Manual Testing Fundamentals"
                ]
            },
            "INTERMEDIATE": {
                "title": "PRACTICAL QA SKILLS", 
                "modules": [
                    "Test Planning & Strategy",
                    "API Testing with Postman",
                    "Database Testing SQL",
                    "Web UI Testing Techniques",
                    "Mobile Testing Approaches",
                    "Performance Testing Basics"
                ]
            },
            "ADVANCED": {
                "title": "AUTOMATION & LEADERSHIP",
                "modules": [
                    "Selenium WebDriver Mastery",
                    "API Automation Framework",
                    "CI/CD Pipeline Integration", 
                    "Test Data Management",
                    "QA Team Leadership",
                    "DevOps for QA Engineers"
                ]
            },
            "EXPERT": {
                "title": "ENTERPRISE QA MASTERY",
                "modules": [
                    "Security Testing & OWASP",
                    "Microservices Testing",
                    "Cloud Testing Strategies",
                    "AI/ML Testing Approaches",
                    "QA Metrics & Analytics",
                    "Enterprise QA Architecture"
                ]
            }
        }
        
        # Detailed content for each module
        self.module_content = self.load_module_content()
        
    def load_module_content(self):
        """Load detailed content for each learning module"""
        return {
            "What is Quality Assurance?": {
                "theory": [
                    "Quality Assurance is a systematic process of ensuring software meets requirements",
                    "QA vs QC: QA prevents defects, QC detects defects",
                    "QA involves the entire SDLC, not just testing phase",
                    "Key QA principles: Prevention, Process-oriented, Continuous improvement"
                ],
                "practical": [
                    "Create quality gates in development process",
                    "Establish coding standards and review processes", 
                    "Implement defect prevention strategies",
                    "Design quality metrics and KPIs"
                ],
                "interview_questions": [
                    "Q: Difference between QA and QC?",
                    "Q: How do you ensure quality in agile development?",
                    "Q: What are the key QA activities in SDLC?"
                ]
            },
            
            "SDLC & Testing Life Cycle": {
                "theory": [
                    "SDLC phases: Requirements → Design → Development → Testing → Deployment",
                    "STLC phases: Planning → Design → Execution → Closure",
                    "Early testing principle: Test activities start early in SDLC",
                    "Shift-left testing: Move testing activities earlier in development"
                ],
                "practical": [
                    "Create test plans during requirements phase",
                    "Design test cases from functional specifications",
                    "Execute tests in multiple environments",
                    "Generate test closure reports with metrics"
                ],
                "interview_questions": [
                    "Q: Explain STLC phases in detail",
                    "Q: How do you implement shift-left testing?",
                    "Q: What deliverables are produced in each STLC phase?"
                ]
            },
            
            "API Testing with Postman": {
                "theory": [
                    "APIs are interfaces between software components",
                    "REST principles: Stateless, Resource-based, HTTP methods",
                    "API testing verifies data exchange, functionality, reliability",
                    "Test types: Functional, Load, Security, Contract testing"
                ],
                "practical": [
                    "Create Postman collections for API endpoints",
                    "Write automated API tests with assertions",
                    "Implement data-driven API testing",
                    "Integrate API tests into CI/CD pipeline"
                ],
                "tools": ["Postman", "Newman", "REST Assured", "Swagger"],
                "interview_questions": [
                    "Q: How do you test RESTful APIs?",
                    "Q: What HTTP status codes indicate success/failure?",
                    "Q: How do you handle API authentication in tests?"
                ]
            },
            
            "Selenium WebDriver Mastery": {
                "theory": [
                    "WebDriver automates browser interactions programmatically",
                    "Page Object Model organizes test code efficiently",
                    "Explicit waits handle dynamic content loading",
                    "Cross-browser testing ensures compatibility"
                ],
                "practical": [
                    "Set up WebDriver with different browsers",
                    "Implement Page Object Model pattern",
                    "Create data-driven test frameworks",
                    "Integrate with TestNG/JUnit for reporting"
                ],
                "tools": ["Selenium WebDriver", "TestNG", "Maven", "Jenkins"],
                "interview_questions": [
                    "Q: Explain Page Object Model benefits",
                    "Q: How do you handle dynamic elements?",
                    "Q: What's the difference between implicit and explicit waits?"
                ]
            },
            
            "Security Testing & OWASP": {
                "theory": [
                    "OWASP Top 10 vulnerabilities every QA should know",
                    "Security testing verifies data protection and access control",
                    "Authentication vs Authorization testing approaches",
                    "SQL injection, XSS, CSRF attack prevention"
                ],
                "practical": [
                    "Perform security scans with OWASP ZAP",
                    "Test authentication and session management",
                    "Validate input sanitization and output encoding",
                    "Conduct penetration testing basics"
                ],
                "tools": ["OWASP ZAP", "Burp Suite", "Nessus", "Wireshark"],
                "interview_questions": [
                    "Q: What are OWASP Top 10 vulnerabilities?",
                    "Q: How do you test for SQL injection?",
                    "Q: Explain different types of XSS attacks"
                ]
            }
        }

    def matrix_effect(self, stdscr):
        """Create Matrix digital rain effect"""
        h, w = stdscr.getmaxyx()
        for _ in range(20):
            for i in range(10):
                x = random.randint(0, w-1)
                y = random.randint(0, h-1)
                char = chr(random.randint(33, 126))
                try:
                    stdscr.addstr(y, x, char, curses.color_pair(1))
                except:
                    pass
            stdscr.refresh()
            time.sleep(0.1)

    def display_header(self, stdscr, title):
        """Display Matrix-styled header"""
        h, w = stdscr.getmaxyx()
        
        # Matrix-style title
        title_art = f"""
╔══════════════════════════════════════════════════════════════════════╗
║                    🎯 MATRIX QA LEARNING TERMINAL                    ║
║                     {title.center(48)}                     ║
║                                                                      ║
║  📊 Level: {self.current_level:<10} | 🏆 Score: {self.score:<5} | 📚 Modules: {len(self.completed_modules):<3}  ║
╚══════════════════════════════════════════════════════════════════════╝
        """
        
        lines = title_art.strip().split('\n')
        start_y = 1
        for i, line in enumerate(lines):
            x = max(0, (w - len(line)) // 2)
            try:
                stdscr.addstr(start_y + i, x, line, curses.color_pair(1))
            except:
                pass

    def display_menu(self, stdscr, items, current_selection, start_y=10):
        """Display Matrix-styled menu"""
        h, w = stdscr.getmaxyx()
        
        for idx, item in enumerate(items):
            y = start_y + idx * 2
            if y >= h - 2:
                break
                
            if idx == current_selection:
                # Highlighted selection
                menu_text = f">>> {item} <<<"
                x = (w - len(menu_text)) // 2
                stdscr.addstr(y, x, menu_text, curses.color_pair(3))
                
                # Add selection indicators
                stdscr.addstr(y, x - 3, "►", curses.color_pair(2))
                stdscr.addstr(y, x + len(menu_text) + 1, "◄", curses.color_pair(2))
            else:
                # Normal menu item
                menu_text = f"    {item}    "
                x = (w - len(menu_text)) // 2
                stdscr.addstr(y, x, menu_text, curses.color_pair(1))

    def display_learning_content(self, stdscr, module_name):
        """Display detailed learning content for a module"""
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        
        content = self.module_content.get(module_name, {})
        
        # Header
        stdscr.addstr(1, 2, f"📚 LEARNING MODULE: {module_name}", curses.color_pair(2))
        stdscr.addstr(2, 2, "=" * (w - 4), curses.color_pair(1))
        
        y_pos = 4
        
        # Theory section
        if 'theory' in content:
            stdscr.addstr(y_pos, 2, "🔬 THEORY:", curses.color_pair(3))
            y_pos += 1
            for point in content['theory']:
                if y_pos >= h - 10:
                    break
                wrapped_text = self.wrap_text(point, w - 6)
                for line in wrapped_text:
                    stdscr.addstr(y_pos, 4, f"• {line}", curses.color_pair(1))
                    y_pos += 1
            y_pos += 1
        
        # Practical section
        if 'practical' in content:
            stdscr.addstr(y_pos, 2, "⚡ PRACTICAL SKILLS:", curses.color_pair(3))
            y_pos += 1
            for point in content['practical']:
                if y_pos >= h - 8:
                    break
                wrapped_text = self.wrap_text(point, w - 6)
                for line in wrapped_text:
                    stdscr.addstr(y_pos, 4, f"• {line}", curses.color_pair(1))
                    y_pos += 1
            y_pos += 1
        
        # Tools section
        if 'tools' in content:
            stdscr.addstr(y_pos, 2, "🛠️  TOOLS:", curses.color_pair(3))
            tools_text = " | ".join(content['tools'])
            stdscr.addstr(y_pos, 12, tools_text, curses.color_pair(2))
            y_pos += 2
        
        # Interview questions
        if 'interview_questions' in content:
            stdscr.addstr(y_pos, 2, "💼 INTERVIEW PREP:", curses.color_pair(3))
            y_pos += 1
            for question in content['interview_questions']:
                if y_pos >= h - 3:
                    break
                wrapped_text = self.wrap_text(question, w - 6)
                for line in wrapped_text:
                    stdscr.addstr(y_pos, 4, line, curses.color_pair(4))
                    y_pos += 1
        
        # Navigation help
        stdscr.addstr(h - 2, 2, "Press 'q' to return to menu | 'c' to mark complete | SPACE for quiz", curses.color_pair(2))
        stdscr.refresh()

    def wrap_text(self, text, width):
        """Wrap text to fit terminal width"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line + " " + word) <= width:
                current_line += " " + word if current_line else word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines

    def quiz_module(self, stdscr, module_name):
        """Interactive quiz for the module"""
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        
        # Sample quiz questions based on module
        quiz_data = {
            "What is Quality Assurance?": [
                {
                    "question": "What is the main difference between QA and QC?",
                    "options": ["A) QA finds bugs, QC prevents them", "B) QA prevents defects, QC detects them", "C) No difference", "D) QC is part of QA"],
                    "correct": 1,
                    "explanation": "QA is proactive (prevention), QC is reactive (detection)"
                }
            ],
            "API Testing with Postman": [
                {
                    "question": "Which HTTP method is used to create a new resource?",
                    "options": ["A) GET", "B) PUT", "C) POST", "D) DELETE"],
                    "correct": 2,
                    "explanation": "POST method is used to create new resources in REST APIs"
                }
            ]
        }
        
        questions = quiz_data.get(module_name, [])
        if not questions:
            stdscr.addstr(h//2, w//2 - 15, "Quiz not available for this module", curses.color_pair(4))
            stdscr.addstr(h//2 + 2, w//2 - 10, "Press any key to continue", curses.color_pair(1))
            stdscr.getch()
            return
        
        score = 0
        for i, q in enumerate(questions):
            stdscr.clear()
            stdscr.addstr(2, 2, f"🧠 QUIZ - Question {i+1}/{len(questions)}", curses.color_pair(2))
            stdscr.addstr(4, 2, q["question"], curses.color_pair(1))
            
            for j, option in enumerate(q["options"]):
                stdscr.addstr(6 + j, 4, option, curses.color_pair(1))
            
            stdscr.addstr(12, 2, "Select your answer (A/B/C/D): ", curses.color_pair(3))
            stdscr.refresh()
            
            # Get user input
            while True:
                key = stdscr.getch()
                if key in [ord('a'), ord('A')]:
                    answer = 0
                    break
                elif key in [ord('b'), ord('B')]:
                    answer = 1
                    break
                elif key in [ord('c'), ord('C')]:
                    answer = 2
                    break
                elif key in [ord('d'), ord('D')]:
                    answer = 3
                    break
            
            # Show result
            if answer == q["correct"]:
                stdscr.addstr(14, 2, "✅ Correct!", curses.color_pair(2))
                score += 1
            else:
                stdscr.addstr(14, 2, "❌ Incorrect!", curses.color_pair(4))
            
            stdscr.addstr(15, 2, f"Explanation: {q['explanation']}", curses.color_pair(1))
            stdscr.addstr(17, 2, "Press any key to continue...", curses.color_pair(3))
            stdscr.getch()
        
        # Final score
        stdscr.clear()
        stdscr.addstr(h//2 - 2, w//2 - 10, f"📊 Quiz Complete!", curses.color_pair(2))
        stdscr.addstr(h//2, w//2 - 10, f"Score: {score}/{len(questions)}", curses.color_pair(1))
        
        if score == len(questions):
            stdscr.addstr(h//2 + 2, w//2 - 15, "🎉 Perfect! Module mastered!", curses.color_pair(2))
            self.score += 10
        elif score >= len(questions) * 0.7:
            stdscr.addstr(h//2 + 2, w//2 - 10, "👍 Good job! Well done!", curses.color_pair(3))
            self.score += 5
        else:
            stdscr.addstr(h//2 + 2, w//2 - 15, "📚 Keep studying and try again!", curses.color_pair(4))
        
        stdscr.addstr(h//2 + 4, w//2 - 10, "Press any key to continue", curses.color_pair(1))
        stdscr.getch()

    def main_menu(self, stdscr):
        """Main menu navigation"""
        menu_items = [
            "🎓 Start Learning Journey",
            "📚 Browse Curriculum", 
            "🏆 Progress & Achievements",
            "💼 Interview Preparation",
            "🔧 QA Tools Reference",
            "🌟 GitHub Portfolio Info",
            "🚪 Exit Terminal"
        ]
        
        current_selection = 0
        
        while True:
            stdscr.clear()
            self.display_header(stdscr, "MAIN MENU")
            self.display_menu(stdscr, menu_items, current_selection, 12)
            
            # Add some Matrix flavor and instructions
            h, w = stdscr.getmaxyx()
            stdscr.addstr(h - 5, 2, "💡 Tip: This terminal demonstrates QA expertise for potential employers", curses.color_pair(4))
            stdscr.addstr(h - 4, 2, "🎯 Goal: Master end-to-end QA testing from fundamentals to advanced", curses.color_pair(1))
            stdscr.addstr(h - 3, 2, f"⏰ Session Time: {datetime.now().strftime('%H:%M:%S')}", curses.color_pair(2))
            stdscr.addstr(h - 2, 2, "Use ↑/↓ arrows to navigate, ENTER to select, ESC or Q to exit", curses.color_pair(3))
            
            stdscr.refresh()
            
            key = stdscr.getch()
            
            if key == curses.KEY_UP and current_selection > 0:
                current_selection -= 1
            elif key == curses.KEY_DOWN and current_selection < len(menu_items) - 1:
                current_selection += 1
            elif key == curses.KEY_ENTER or key in [10, 13]:
                if current_selection == 0:
                    self.learning_journey(stdscr)
                elif current_selection == 1:
                    self.browse_curriculum(stdscr)
                elif current_selection == 2:
                    self.show_progress(stdscr)
                elif current_selection == 3:
                    self.interview_prep(stdscr)
                elif current_selection == 4:
                    self.tools_reference(stdscr)
                elif current_selection == 5:
                    self.github_info(stdscr)
                elif current_selection == 6:
                    break
            elif key == 27:  # ESC key
                break
            elif key == ord('q') or key == ord('Q'):  # Q to quit
                break

    def learning_journey(self, stdscr):
        """Guided learning journey through QA curriculum"""
        current_level = self.current_level
        modules = self.curriculum[current_level]["modules"]
        current_module = 0
        current_selection = 0
        
        while True:
            stdscr.clear()
            h, w = stdscr.getmaxyx()
            
            level_title = f"{current_level}: {self.curriculum[current_level]['title']}"
            self.display_header(stdscr, level_title)
            
            # Show current module
            stdscr.addstr(10, 2, f"📖 Current Module ({current_module + 1}/{len(modules)}):", curses.color_pair(2))
            stdscr.addstr(11, 2, f"    {modules[current_module]}", curses.color_pair(1))
            
            # Show options
            options = [
                "📚 Study This Module",
                "🧠 Take Quiz", 
                "⏭️  Next Module",
                "⏮️  Previous Module",
                "📊 Level Up",
                "🔙 Back to Main Menu"
            ]
            
            self.display_menu(stdscr, options, current_selection, 15)
            
            # Instructions
            stdscr.addstr(h - 3, 2, "Use ↑/↓ arrows to navigate, ENTER to select, ESC to go back", curses.color_pair(3))
            stdscr.addstr(h - 2, 2, "Complete modules to unlock next level!", curses.color_pair(4))
            
            stdscr.refresh()
            
            key = stdscr.getch()
            
            if key == curses.KEY_UP and current_selection > 0:
                current_selection -= 1
            elif key == curses.KEY_DOWN and current_selection < len(options) - 1:
                current_selection += 1
            elif key == curses.KEY_ENTER or key in [10, 13]:
                if current_selection == 0:  # Study Module
                    self.display_learning_content(stdscr, modules[current_module])
                    stdscr.getch()
                elif current_selection == 1:  # Take Quiz
                    self.quiz_module(stdscr, modules[current_module])
                elif current_selection == 2 and current_module < len(modules) - 1:  # Next Module
                    current_module += 1
                    current_selection = 0
                elif current_selection == 3 and current_module > 0:  # Previous Module
                    current_module -= 1
                    current_selection = 0
                elif current_selection == 4:  # Level Up
                    self.level_up_menu(stdscr)
                elif current_selection == 5:  # Back to Main Menu
                    break
            elif key == 27:  # ESC key
                break

    def browse_curriculum(self, stdscr):
        """Browse complete QA curriculum"""
        level_names = list(self.curriculum.keys())
        current_level_idx = 0
        
        while True:
            stdscr.clear()
            h, w = stdscr.getmaxyx()
            
            self.display_header(stdscr, "QA CURRICULUM BROWSER")
            
            current_level = level_names[current_level_idx]
            level_info = self.curriculum[current_level]
            
            # Display level info
            stdscr.addstr(10, 2, f"📊 LEVEL: {current_level}", curses.color_pair(2))
            stdscr.addstr(11, 2, f"🎯 FOCUS: {level_info['title']}", curses.color_pair(3))
            stdscr.addstr(13, 2, "📚 MODULES:", curses.color_pair(1))
            
            for i, module in enumerate(level_info['modules']):
                status = "✅" if module in self.completed_modules else "⏳"
                stdscr.addstr(14 + i, 4, f"{status} {module}", curses.color_pair(1))
            
            # Navigation
            stdscr.addstr(h - 4, 2, "← → arrows: Change level | ↑ ↓: Select module | ENTER: Study | 'q': Back", curses.color_pair(3))
            
            stdscr.refresh()
            
            key = stdscr.getch()
            
            if key == curses.KEY_LEFT and current_level_idx > 0:
                current_level_idx -= 1
            elif key == curses.KEY_RIGHT and current_level_idx < len(level_names) - 1:
                current_level_idx += 1
            elif key == ord('q'):
                break

    def show_progress(self, stdscr):
        """Display learning progress and achievements"""
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        
        self.display_header(stdscr, "PROGRESS & ACHIEVEMENTS")
        
        # Progress stats
        total_modules = sum(len(level['modules']) for level in self.curriculum.values())
        completion_rate = (len(self.completed_modules) / total_modules) * 100
        
        stdscr.addstr(10, 2, "📊 LEARNING STATISTICS:", curses.color_pair(2))
        stdscr.addstr(12, 4, f"🎯 Current Level: {self.current_level}", curses.color_pair(1))
        stdscr.addstr(13, 4, f"📚 Modules Completed: {len(self.completed_modules)}/{total_modules}", curses.color_pair(1))
        stdscr.addstr(14, 4, f"🏆 Overall Score: {self.score} points", curses.color_pair(1))
        stdscr.addstr(15, 4, f"📈 Completion Rate: {completion_rate:.1f}%", curses.color_pair(1))
        
        # Progress bar
        bar_width = 40
        filled = int((completion_rate / 100) * bar_width)
        progress_bar = "█" * filled + "░" * (bar_width - filled)
        stdscr.addstr(17, 4, f"Progress: [{progress_bar}] {completion_rate:.1f}%", curses.color_pair(2))
        
        # Achievements
        stdscr.addstr(19, 2, "🏆 ACHIEVEMENTS UNLOCKED:", curses.color_pair(2))
        achievements = []
        if len(self.completed_modules) >= 1:
            achievements.append("🌟 First Steps - Completed first module")
        if len(self.completed_modules) >= 5:
            achievements.append("📚 Knowledge Seeker - Completed 5 modules")
        if self.score >= 50:
            achievements.append("🎯 High Achiever - Earned 50+ points")
        
        for i, achievement in enumerate(achievements):
            stdscr.addstr(21 + i, 4, achievement, curses.color_pair(3))
        
        stdscr.addstr(h - 2, 2, "Press any key to return to main menu", curses.color_pair(4))
        stdscr.getch()

    def interview_prep(self, stdscr):
        """Interview preparation module"""
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        
        self.display_header(stdscr, "INTERVIEW PREPARATION")
        
        prep_sections = [
            "🎯 Common QA Interview Questions",
            "💼 Technical Skills Assessment", 
            "🗣️  Behavioral Questions Practice",
            "📋 Portfolio Project Discussion",
            "🔧 Tools & Technology Questions"
        ]
        
        stdscr.addstr(10, 2, "💼 INTERVIEW PREPARATION SECTIONS:", curses.color_pair(2))
        
        for i, section in enumerate(prep_sections):
            stdscr.addstr(12 + i, 4, section, curses.color_pair(1))
        
        # Sample questions
        stdscr.addstr(18, 2, "🔥 SAMPLE QUESTIONS:", curses.color_pair(3))
        sample_questions = [
            "• Tell me about your QA testing approach",
            "• How do you prioritize test cases?", 
            "• Describe a challenging bug you found",
            "• What automation tools have you used?"
        ]
        
        for i, question in enumerate(sample_questions):
            stdscr.addstr(20 + i, 4, question, curses.color_pair(1))
        
        stdscr.addstr(h - 2, 2, "Press any key to return to main menu", curses.color_pair(4))
        stdscr.getch()

    def tools_reference(self, stdscr):
        """QA tools reference guide"""
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        
        self.display_header(stdscr, "QA TOOLS REFERENCE")
        
        tools_categories = {
            "🔧 Test Management": ["TestRail", "Zephyr", "qTest", "Azure DevOps"],
            "🌐 API Testing": ["Postman", "REST Assured", "SoapUI", "Insomnia"],
            "🖥️  UI Automation": ["Selenium", "Playwright", "Cypress", "TestCafe"],
            "📱 Mobile Testing": ["Appium", "Espresso", "XCUITest", "Detox"],
            "⚡ Performance": ["JMeter", "LoadRunner", "K6", "Gatling"],
            "🔒 Security": ["OWASP ZAP", "Burp Suite", "Nessus", "Veracode"]
        }
        
        y_pos = 10
        for category, tools in tools_categories.items():
            stdscr.addstr(y_pos, 2, category, curses.color_pair(2))
            tools_text = " | ".join(tools)
            stdscr.addstr(y_pos + 1, 4, tools_text, curses.color_pair(1))
            y_pos += 3
        
        stdscr.addstr(h - 2, 2, "Press any key to return to main menu", curses.color_pair(4))
        stdscr.getch()

    def github_info(self, stdscr):
        """GitHub portfolio information"""
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        
        self.display_header(stdscr, "GITHUB PORTFOLIO SHOWCASE")
        
        info_text = [
            "🎯 PROJECT PURPOSE:",
            "This Matrix QA Learning Terminal demonstrates:",
            "• Advanced Python programming skills",
            "• Comprehensive QA/Testing knowledge", 
            "• Creative technical implementation",
            "• Professional software development practices",
            "",
            "💼 FOR POTENTIAL EMPLOYERS:",
            "• Shows depth of QA expertise across all testing types",
            "• Demonstrates ability to create educational tools",
            "• Exhibits clean, well-documented code structure",
            "• Proves capacity for innovative technical solutions",
            "",
            "🌟 TECHNICAL HIGHLIGHTS:",
            "• Interactive terminal UI with curses library",
            "• Comprehensive QA curriculum implementation", 
            "• Modular, extensible code architecture",
            "• Professional Matrix-themed design",
            "",
            "📧 CONTACT: Available for QA Engineer positions"
        ]
        
        for i, line in enumerate(info_text):
            if i + 10 >= h - 2:
                break
            color = curses.color_pair(2) if line.startswith(("🎯", "💼", "🌟")) else curses.color_pair(1)
            stdscr.addstr(10 + i, 2, line, color)
        
        stdscr.addstr(h - 2, 2, "Press any key to return to main menu", curses.color_pair(4))
        stdscr.getch()

    def level_up_menu(self, stdscr):
        """Level progression system"""
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        
        self.display_header(stdscr, "LEVEL PROGRESSION")
        
        levels = list(self.curriculum.keys())
        current_idx = levels.index(self.current_level)
        
        # Check if can level up
        current_modules = self.curriculum[self.current_level]["modules"]
        completed_current = sum(1 for module in current_modules if module in self.completed_modules)
        
        stdscr.addstr(10, 2, f"📊 CURRENT LEVEL: {self.current_level}", curses.color_pair(2))
        stdscr.addstr(11, 2, f"📚 Progress: {completed_current}/{len(current_modules)} modules", curses.color_pair(1))
        
        if completed_current >= len(current_modules) * 0.8:  # 80% completion required
            stdscr.addstr(13, 2, "🎉 Congratulations! You can advance to next level!", curses.color_pair(2))
            if current_idx < len(levels) - 1:
                next_level = levels[current_idx + 1]
                stdscr.addstr(14, 2, f"🚀 Next Level: {next_level}", curses.color_pair(3))
                stdscr.addstr(16, 2, "Press 'y' to level up, any other key to cancel", curses.color_pair(1))
                
                key = stdscr.getch()
                if key == ord('y'):
                    self.current_level = next_level
                    stdscr.addstr(18, 2, f"✅ Level up successful! Welcome to {next_level}!", curses.color_pair(2))
                    stdscr.getch()
        else:
            stdscr.addstr(13, 2, f"📝 Complete {len(current_modules) - completed_current} more modules to level up", curses.color_pair(4))
            stdscr.addstr(15, 2, "Press any key to continue learning", curses.color_pair(1))
            stdscr.getch()

def main(stdscr):
    """Main application entry point"""
    # Initialize curses colors
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)    # Matrix green
    curses.init_pair(2, curses.COLOR_CYAN, curses.COLOR_BLACK)     # Bright cyan
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)   # Highlight yellow
    curses.init_pair(4, curses.COLOR_RED, curses.COLOR_BLACK)      # Error/warning red
    
    # Hide cursor
    curses.curs_set(0)
    
    # Initialize learning system
    qa_learning = MatrixQALearning()
    
    # Welcome screen with Matrix effect
    stdscr.clear()
    h, w = stdscr.getmaxyx()
    
    welcome_text = [
        "🎯 MATRIX QA LEARNING TERMINAL",
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        "",
        "Welcome to the ultimate QA education platform!",
        "Master end-to-end testing from beginner to expert.",
        "",
        "Created for GitHub portfolio & employer showcase",
        "Demonstrates comprehensive QA expertise",
        "",
        "Press ENTER to begin your QA journey..."
    ]
    
    start_y = (h - len(welcome_text)) // 2
    for i, line in enumerate(welcome_text):
        x = (w - len(line)) // 2
        color = curses.color_pair(2) if i == 0 else curses.color_pair(1)
        stdscr.addstr(start_y + i, x, line, color)
    
    stdscr.refresh()
    
    # Brief Matrix effect
    qa_learning.matrix_effect(stdscr)
    
    # Wait for user input
    stdscr.getch()
    
    # Start main application
    qa_learning.main_menu(stdscr)
    
    # Exit message
    stdscr.clear()
    exit_text = [
        "🎯 Thank you for using Matrix QA Learning Terminal!",
        "",
        "💼 This project showcases QA expertise for employers",
        "🌟 GitHub: Professional QA Engineer Portfolio",
        "📧 Available for QA Engineer positions",
        "",
        "Keep testing, keep learning! 🚀"
    ]
    
    start_y = (h - len(exit_text)) // 2
    for i, line in enumerate(exit_text):
        x = (w - len(line)) // 2
        stdscr.addstr(start_y + i, x, line, curses.color_pair(2))
    
    stdscr.addstr(h - 2, w//2 - 15, "Press any key to exit...", curses.color_pair(1))
    stdscr.refresh()
    stdscr.getch()

if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        print("\n🎯 Matrix QA Learning Terminal - Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("🔧 Please ensure your terminal supports curses library")
        sys.exit(1)
