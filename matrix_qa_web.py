#!/usr/bin/env python3
"""
🎯 MATRIX QA LEARNING PLATFORM - WEB VERSION
===========================================

Professional QA Education Platform for Browser
Created for GitHub portfolio and employer showcase
"""

import webbrowser
import http.server
import socketserver
import os
import threading
import time
from datetime import datetime

def create_main_html():
    """Create the main QA learning platform HTML"""
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🎯 Matrix QA Learning Platform</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&display=swap');
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Courier Prime', monospace;
            background: #000;
            color: #00ff00;
            overflow-x: hidden;
            min-height: 100vh;
        }
        
        /* Matrix Rain Effect */
        .matrix-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            opacity: 0.1;
        }
        
        .matrix-rain {
            position: absolute;
            color: #00ff00;
            font-size: 14px;
            animation: fall linear infinite;
        }
        
        @keyframes fall {
            0% { transform: translateY(-100vh); opacity: 1; }
            100% { transform: translateY(100vh); opacity: 0; }
        }
        
        /* Main Layout */
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            position: relative;
            z-index: 1;
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
            padding: 30px;
            border: 2px solid #00ff00;
            background: rgba(0, 0, 0, 0.9);
            box-shadow: 0 0 20px #00ff00;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 0 0 10px #00ff00;
        }
        
        .header p {
            font-size: 1.2em;
            margin-bottom: 5px;
        }
        
        .stats-bar {
            display: flex;
            justify-content: center;
            gap: 30px;
            margin-top: 20px;
            padding: 15px;
            background: rgba(0, 255, 0, 0.1);
            border-radius: 5px;
        }
        
        .stat {
            text-align: center;
        }
        
        .stat-value {
            font-size: 1.5em;
            font-weight: bold;
            color: #ffffff;
        }
        
        /* Learning Modules Grid */
        .modules-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        
        .module {
            border: 1px solid #00ff00;
            padding: 25px;
            background: rgba(0, 0, 0, 0.9);
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
        }
        
        .module:hover {
            box-shadow: 0 0 15px #00ff00;
            border-color: #ffffff;
            transform: translateY(-2px);
        }
        
        .module h3 {
            color: #ffffff;
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        
        .module-content {
            margin-bottom: 15px;
        }
        
        .module-progress {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: 15px;
            padding-top: 15px;
            border-top: 1px solid #00ff00;
        }
        
        .progress-bar {
            width: 70%;
            height: 8px;
            background: rgba(0, 255, 0, 0.2);
            border: 1px solid #00ff00;
        }
        
        .progress-fill {
            height: 100%;
            background: #00ff00;
            transition: width 0.3s ease;
        }
        
        .module-badge {
            position: absolute;
            top: 10px;
            right: 10px;
            background: #00ff00;
            color: #000;
            padding: 5px 10px;
            font-size: 0.8em;
            font-weight: bold;
        }
        
        /* Buttons */
        .btn {
            background: transparent;
            border: 2px solid #00ff00;
            color: #00ff00;
            padding: 12px 25px;
            font-family: 'Courier Prime', monospace;
            font-size: 1em;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
        }
        
        .btn:hover {
            background: #00ff00;
            color: #000;
            box-shadow: 0 0 10px #00ff00;
        }
        
        .btn-primary {
            background: #00ff00;
            color: #000;
        }
        
        .btn-primary:hover {
            background: transparent;
            color: #00ff00;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            padding: 30px;
            border-top: 1px solid #00ff00;
            margin-top: 40px;
        }
        
        /* Modal */
        .modal {
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0, 0, 0, 0.9);
        }
        
        .modal-content {
            position: relative;
            margin: 5% auto;
            padding: 30px;
            width: 90%;
            max-width: 800px;
            background: #000;
            border: 2px solid #00ff00;
            box-shadow: 0 0 30px #00ff00;
            max-height: 80vh;
            overflow-y: auto;
        }
        
        .close {
            position: absolute;
            right: 15px;
            top: 15px;
            font-size: 28px;
            font-weight: bold;
            cursor: pointer;
        }
        
        .close:hover {
            color: #ffffff;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .header h1 { font-size: 2em; }
            .stats-bar { flex-direction: column; gap: 10px; }
            .modules-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="matrix-bg" id="matrixBg"></div>
    
    <div class="container">
        <header class="header">
            <h1>🎯 MATRIX QA LEARNING PLATFORM</h1>
            <p>💼 Professional Quality Assurance Education</p>
            <p>🚀 Portfolio Showcase for Potential Employers</p>
            <p>🎓 Master End-to-End QA Testing</p>
            
            <div class="stats-bar">
                <div class="stat">
                    <div class="stat-value" id="currentLevel">BEGINNER</div>
                    <div>Current Level</div>
                </div>
                <div class="stat">
                    <div class="stat-value" id="totalScore">0</div>
                    <div>Total Score</div>
                </div>
                <div class="stat">
                    <div class="stat-value" id="completedModules">0/7</div>
                    <div>Modules Completed</div>
                </div>
                <div class="stat">
                    <div class="stat-value" id="timeSpent">0h 0m</div>
                    <div>Time Learning</div>
                </div>
            </div>
        </header>
        
        <main>
            <div class="modules-grid">
                <!-- Module 1: QA Fundamentals -->
                <div class="module" onclick="openModule('qa-fundamentals')">
                    <div class="module-badge">CORE</div>
                    <h3>🏗️ QA Fundamentals</h3>
                    <div class="module-content">
                        <p><strong>Master the Foundation of Quality Assurance</strong></p>
                        <ul style="margin-left: 20px; margin-top: 10px;">
                            <li>Software Testing Life Cycle (STLC)</li>
                            <li>Testing Types and Methodologies</li>
                            <li>Test Planning and Documentation</li>
                            <li>Bug Life Cycle Management</li>
                            <li>Quality Standards and Metrics</li>
                        </ul>
                    </div>
                    <div class="module-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 0%"></div>
                        </div>
                        <span>0% Complete</span>
                    </div>
                </div>
                
                <!-- Module 2: Manual Testing -->
                <div class="module" onclick="openModule('manual-testing')">
                    <div class="module-badge">ESSENTIAL</div>
                    <h3>🔍 Manual Testing Mastery</h3>
                    <div class="module-content">
                        <p><strong>Advanced Manual Testing Techniques</strong></p>
                        <ul style="margin-left: 20px; margin-top: 10px;">
                            <li>Exploratory Testing Strategies</li>
                            <li>Test Case Design Methods</li>
                            <li>Boundary Value Analysis</li>
                            <li>Equivalence Partitioning</li>
                            <li>User Experience Testing</li>
                        </ul>
                    </div>
                    <div class="module-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 0%"></div>
                        </div>
                        <span>0% Complete</span>
                    </div>
                </div>
                
                <!-- Module 3: Test Automation -->
                <div class="module" onclick="openModule('automation')">
                    <div class="module-badge">ADVANCED</div>
                    <h3>🤖 Test Automation Excellence</h3>
                    <div class="module-content">
                        <p><strong>Modern Automation Frameworks</strong></p>
                        <ul style="margin-left: 20px; margin-top: 10px;">
                            <li>Selenium WebDriver Mastery</li>
                            <li>Playwright for Modern Web Apps</li>
                            <li>API Testing with Python</li>
                            <li>Data-Driven Testing</li>
                            <li>CI/CD Integration</li>
                        </ul>
                    </div>
                    <div class="module-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 0%"></div>
                        </div>
                        <span>0% Complete</span>
                    </div>
                </div>
                
                <!-- Module 4: API Testing -->
                <div class="module" onclick="openModule('api-testing')">
                    <div class="module-badge">TECHNICAL</div>
                    <h3>🔌 API Testing & Validation</h3>
                    <div class="module-content">
                        <p><strong>RESTful Services & API Mastery</strong></p>
                        <ul style="margin-left: 20px; margin-top: 10px;">
                            <li>REST API Fundamentals</li>
                            <li>HTTP Methods and Status Codes</li>
                            <li>Postman Advanced Techniques</li>
                            <li>API Security Testing</li>
                            <li>Performance API Testing</li>
                        </ul>
                    </div>
                    <div class="module-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 0%"></div>
                        </div>
                        <span>0% Complete</span>
                    </div>
                </div>
                
                <!-- Module 5: Performance Testing -->
                <div class="module" onclick="openModule('performance')">
                    <div class="module-badge">EXPERT</div>
                    <h3>⚡ Performance & Load Testing</h3>
                    <div class="module-content">
                        <p><strong>Scalability and Performance Optimization</strong></p>
                        <ul style="margin-left: 20px; margin-top: 10px;">
                            <li>Load Testing with Locust</li>
                            <li>Stress Testing Strategies</li>
                            <li>Performance Metrics Analysis</li>
                            <li>Bottleneck Identification</li>
                            <li>Scalability Planning</li>
                        </ul>
                    </div>
                    <div class="module-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 0%"></div>
                        </div>
                        <span>0% Complete</span>
                    </div>
                </div>
                
                <!-- Module 6: Security Testing -->
                <div class="module" onclick="openModule('security')">
                    <div class="module-badge">SECURITY</div>
                    <h3>🛡️ Security Testing Basics</h3>
                    <div class="module-content">
                        <p><strong>Web Application Security Fundamentals</strong></p>
                        <ul style="margin-left: 20px; margin-top: 10px;">
                            <li>OWASP Top 10 Vulnerabilities</li>
                            <li>SQL Injection Testing</li>
                            <li>XSS and CSRF Prevention</li>
                            <li>Authentication Testing</li>
                            <li>Security Best Practices</li>
                        </ul>
                    </div>
                    <div class="module-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 0%"></div>
                        </div>
                        <span>0% Complete</span>
                    </div>
                </div>
                
                <!-- Module 7: Professional Skills -->
                <div class="module" onclick="openModule('professional')">
                    <div class="module-badge">CAREER</div>
                    <h3>💼 Professional QA Skills</h3>
                    <div class="module-content">
                        <p><strong>Career Development & Communication</strong></p>
                        <ul style="margin-left: 20px; margin-top: 10px;">
                            <li>Test Reporting and Metrics</li>
                            <li>Stakeholder Communication</li>
                            <li>QA Team Leadership</li>
                            <li>Career Growth Strategies</li>
                            <li>Interview Preparation</li>
                        </ul>
                    </div>
                    <div class="module-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 0%"></div>
                        </div>
                        <span>0% Complete</span>
                    </div>
                </div>
            </div>
            
            <div style="text-align: center; margin: 40px 0;">
                <button class="btn btn-primary" onclick="startLearningPath()">🚀 START YOUR QA JOURNEY</button>
                <button class="btn" onclick="openModule('portfolio')" style="margin-left: 20px;">📋 PORTFOLIO SHOWCASE</button>
            </div>
        </main>
        
        <footer class="footer">
            <p>🎯 <strong>Matrix QA Learning Platform</strong></p>
            <p>💼 Created for GitHub Portfolio & Employer Showcase</p>
            <p>🚀 Demonstrating Professional QA Expertise</p>
            <p style="margin-top: 15px; opacity: 0.7;">
                Session Started: <span id="sessionTime"></span> | 
                Platform Version: 2.0.0 | 
                Ready for Production Use
            </p>
        </footer>
    </div>
    
    <!-- Module Modal -->
    <div id="moduleModal" class="modal">
        <div class="modal-content">
            <span class="close" onclick="closeModal()">&times;</span>
            <div id="modalContent">
                <!-- Dynamic content loaded here -->
            </div>
        </div>
    </div>
    
    <script>
        // Matrix rain effect
        function createMatrixRain() {
            const matrixBg = document.getElementById('matrixBg');
            const chars = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!@#$%^&*()';
            
            for (let i = 0; i < 50; i++) {
                const rain = document.createElement('div');
                rain.className = 'matrix-rain';
                rain.style.left = Math.random() * 100 + '%';
                rain.style.animationDuration = (Math.random() * 3 + 2) + 's';
                rain.style.animationDelay = Math.random() * 2 + 's';
                rain.textContent = chars[Math.floor(Math.random() * chars.length)];
                matrixBg.appendChild(rain);
            }
        }
        
        // Initialize session time
        function initSessionTime() {
            const now = new Date();
            document.getElementById('sessionTime').textContent = now.toLocaleTimeString();
        }
        
        // Open module modal
        function openModule(moduleId) {
            const modal = document.getElementById('moduleModal');
            const content = document.getElementById('modalContent');
            
            // Module content templates
            const moduleContent = {
                'qa-fundamentals': `
                    <h2>🏗️ QA Fundamentals</h2>
                    <p><strong>Welcome to the Foundation of Quality Assurance!</strong></p>
                    
                    <h3>📚 What You'll Learn:</h3>
                    <ul>
                        <li><strong>Software Testing Life Cycle (STLC)</strong>: Complete testing workflow</li>
                        <li><strong>Testing Types</strong>: Functional, Non-functional, Manual, Automated</li>
                        <li><strong>Test Planning</strong>: Strategy, scope, and resource planning</li>
                        <li><strong>Bug Life Cycle</strong>: From discovery to resolution</li>
                        <li><strong>Quality Metrics</strong>: Measuring and improving quality</li>
                    </ul>
                    
                    <h3>🎯 Learning Objectives:</h3>
                    <p>By completing this module, you'll understand the complete testing process and be able to plan and execute professional QA projects.</p>
                    
                    <h3>💼 Real-World Application:</h3>
                    <p>These fundamentals are essential for any QA role, from junior tester to QA manager. You'll use these concepts daily in professional environments.</p>
                    
                    <div style="margin-top: 30px;">
                        <button class="btn btn-primary" onclick="startModule('qa-fundamentals')">🚀 START MODULE</button>
                        <button class="btn" onclick="closeModal()">📖 BACK TO MODULES</button>
                    </div>
                `,
                'portfolio': `
                    <h2>📋 Portfolio Showcase</h2>
                    <p><strong>Professional QA Expertise Demonstration</strong></p>
                    
                    <h3>🎯 About This Platform:</h3>
                    <p>This Matrix QA Learning Platform serves as both a functional educational tool and a portfolio showcase, demonstrating:</p>
                    
                    <ul>
                        <li><strong>Technical Skills</strong>: Python, HTML/CSS/JavaScript, Web Development</li>
                        <li><strong>QA Expertise</strong>: Comprehensive testing knowledge across all domains</li>
                        <li><strong>Educational Design</strong>: Curriculum development and learning platform creation</li>
                        <li><strong>User Experience</strong>: Intuitive, engaging interface design</li>
                        <li><strong>Professional Polish</strong>: Production-ready code and documentation</li>
                    </ul>
                    
                    <h3>💼 For Employers:</h3>
                    <p>This platform demonstrates my ability to:</p>
                    <ul>
                        <li>Create comprehensive training materials</li>
                        <li>Develop technical solutions to business problems</li>
                        <li>Lead QA education and mentoring initiatives</li>
                        <li>Innovate in the QA space</li>
                        <li>Deliver professional, polished results</li>
                    </ul>
                    
                    <h3>🚀 Technologies Used:</h3>
                    <p><strong>Backend:</strong> Python, HTTP Server<br>
                    <strong>Frontend:</strong> HTML5, CSS3, JavaScript<br>
                    <strong>Testing Tools:</strong> Selenium, Playwright, Postman<br>
                    <strong>Documentation:</strong> Professional README, setup guides</p>
                    
                    <div style="margin-top: 30px;">
                        <button class="btn" onclick="closeModal()">📖 BACK TO LEARNING</button>
                    </div>
                `
            };
            
            content.innerHTML = moduleContent[moduleId] || `
                <h2>🚀 ${moduleId.replace('-', ' ').toUpperCase()}</h2>
                <p>This module is under development and will provide comprehensive training on ${moduleId.replace('-', ' ')}.</p>
                <p><strong>Coming Soon:</strong> Interactive lessons, practical exercises, and real-world examples.</p>
                <div style="margin-top: 30px;">
                    <button class="btn" onclick="closeModal()">📖 BACK TO MODULES</button>
                </div>
            `;
            
            modal.style.display = 'block';
        }
        
        // Close modal
        function closeModal() {
            document.getElementById('moduleModal').style.display = 'none';
        }
        
        // Start learning path
        function startLearningPath() {
            alert('🎓 Welcome to your QA Learning Journey!\\n\\nThis would typically launch the first module with interactive lessons, but for portfolio demonstration purposes, click on individual modules to explore the curriculum.\\n\\n💼 This platform showcases comprehensive QA expertise for potential employers!');
        }
        
        // Start specific module
        function startModule(moduleId) {
            alert('🚀 Module: ' + moduleId.replace('-', ' ').toUpperCase() + '\\n\\nIn a full implementation, this would launch interactive lessons with:\\n\\n• Video tutorials\\n• Hands-on exercises\\n• Knowledge checks\\n• Practical projects\\n\\n💼 Portfolio Note: This demonstrates curriculum development and educational platform creation skills!');
        }
        
        // Close modal when clicking outside
        window.onclick = function(event) {
            const modal = document.getElementById('moduleModal');
            if (event.target == modal) {
                closeModal();
            }
        }
        
        // Initialize on load
        window.onload = function() {
            createMatrixRain();
            initSessionTime();
            
            // Show welcome message for employers
            setTimeout(() => {
                if (confirm('🎯 Welcome to the Matrix QA Learning Platform!\\n\\n💼 FOR EMPLOYERS: This is a portfolio demonstration showcasing comprehensive QA expertise and technical skills.\\n\\n🚀 Would you like a quick tour of the platform features?')) {
                    openModule('portfolio');
                }
            }, 1000);
        }
    </script>
</body>
</html>"""
    
    with open("matrix_qa_platform.html", "w", encoding="utf-8") as f:
        f.write(html_content)

def start_server():
    """Start local web server"""
    PORT = 8000
    
    try:
        with socketserver.TCPServer(("", PORT), http.server.SimpleHTTPRequestHandler) as httpd:
            print(f"✅ Matrix QA Platform server running at http://localhost:{PORT}")
            print("🎯 Opening browser...")
            
            # Open browser after short delay
            threading.Timer(1.0, lambda: webbrowser.open(f"http://localhost:{PORT}/matrix_qa_platform.html")).start()
            
            print("📚 QA Learning Platform loaded successfully!")
            print("💼 Portfolio demonstration ready for employers")
            print("\n🔥 Press Ctrl+C to stop the server")
            
            httpd.serve_forever()
            
    except OSError as e:
        if "Address already in use" in str(e):
            print("⚠️  Port 8000 is already in use. Trying port 8001...")
            try:
                with socketserver.TCPServer(("", 8001), http.server.SimpleHTTPRequestHandler) as httpd:
                    print(f"✅ Matrix QA Platform server running at http://localhost:8001")
                    webbrowser.open("http://localhost:8001/matrix_qa_platform.html")
                    httpd.serve_forever()
            except Exception as e2:
                print(f"❌ Error starting server: {e2}")
        else:
            print(f"❌ Error starting server: {e}")

def main():
    """Main function"""
    print("🎯 MATRIX QA LEARNING PLATFORM")
    print("="*50)
    print("🚀 Creating web-based QA education platform...")
    print("💼 Portfolio showcase for potential employers")
    print()
    
    # Create the HTML file
    create_main_html()
    print("✅ Matrix QA Platform HTML created")
    
    # Start web server and open browser
    try:
        start_server()
    except KeyboardInterrupt:
        print("\n\n👋 Matrix QA Platform server stopped")
        print("💼 Thank you for exploring the QA learning platform!")
        print("🎯 Ready to demonstrate QA expertise to employers!")

if __name__ == "__main__":
    main()
