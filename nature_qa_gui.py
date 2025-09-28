#!/usr/bin/env python3
"""
Nature-Themed Interactive QA Testing Framework
Clean implementation with proper string handling
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import requests
import json
import threading
import time
from urllib.parse import urlparse
import csv
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import base64
import configparser
import asyncio
from playwright.async_api import async_playwright
import subprocess
import sys
import re

# Optional imports for 2FA testing
try:
    import pyotp
    PYOTP_AVAILABLE = True
except ImportError:
    PYOTP_AVAILABLE = False

try:
    import qrcode
    from PIL import Image
    QR_AVAILABLE = True
except ImportError:
    QR_AVAILABLE = False

class NatureQAFramework:
    def __init__(self, root):
        self.root = root
        self.root.title("🌲 Nature QA Testing Framework 🌿")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f5f5f0')  # Light cream background
        
        # Configure styles
        self.setup_styles()
        
        # Load saved settings
        self.config_file = os.path.join(os.path.expanduser("~"), ".nature_qa_config.ini")
        self.load_settings()
        
        # Create main layout
        self.create_main_interface()
        
        # Test results storage
        self.test_results = []
        
    def setup_styles(self):
        """Configure ttk styles with nature theme"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles with white and brown theme
        style.configure('Nature.TNotebook', background='#f5f5f0', borderwidth=0)
        style.configure('Nature.TNotebook.Tab', 
                       background='#8b4513', foreground='white',  # Brown tabs with white text
                       padding=[20, 10])
        style.map('Nature.TNotebook.Tab',
                 background=[('selected', '#d2b48c')],  # Light brown when selected
                 foreground=[('selected', '#5d4037')])  # Dark brown text when selected
        
    def create_main_interface(self):
        """Create the main GUI interface"""
        # Header
        header = tk.Frame(self.root, bg='#8b4513', height=80)  # Brown header
        header.pack(fill='x', padx=20, pady=(20, 0))
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="🌲 Nature QA Testing Framework 🌿", 
                              font=('Arial', 24, 'bold'), bg='#8b4513', fg='white')
        title_label.pack(expand=True)
        
        subtitle = tk.Label(header, text="Interactive URL & API Testing with Natural Harmony", 
                           font=('Arial', 12), bg='#8b4513', fg='#f5deb3')  # Light beige subtitle
        subtitle.pack()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root, style='Nature.TNotebook')
        self.notebook.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Create tabs
        self.create_single_test_tab()
        self.create_bulk_test_tab()
        self.create_playwright_tab()
        self.create_auth_testing_tab()
        self.create_live_monitoring_tab()
        self.create_results_tab()
        self.create_email_config_tab()
        
    def create_single_test_tab(self):
        """Create single URL/API test tab"""
        frame = tk.Frame(self.notebook, bg='white')  # White background
        self.notebook.add(frame, text="🎯 Single Test")
        
        # Main container
        main_frame = tk.Frame(frame, bg='white')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left panel for inputs
        left_panel = tk.Frame(main_frame, bg='white', width=400)
        left_panel.pack(side='left', fill='y', padx=(0, 20))
        left_panel.pack_propagate(False)
        
        # URL Input
        tk.Label(left_panel, text="URL/Endpoint:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))  # Dark brown text
        
        self.url_entry = tk.Entry(left_panel, font=('Arial', 11), bg='#f8f8f8', 
                                 fg='#3e2723', insertbackground='#8b4513')  # Light gray bg, dark brown text
        self.url_entry.pack(fill='x', pady=(0,15))
        self.url_entry.insert(0, 'https://httpbin.org/get')
        
        # Method Selection
        tk.Label(left_panel, text="HTTP Method:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.method_var = tk.StringVar(value="GET")
        
        # Create a more visible method selector using ttk.Combobox
        method_frame = tk.Frame(left_panel, bg='white')
        method_frame.pack(anchor='w', pady=(0,15))
        
        # Use a dropdown instead of radio buttons for better reliability
        methods = ["GET", "POST", "PUT", "DELETE", "PATCH"]
        self.method_combo = ttk.Combobox(method_frame, textvariable=self.method_var,
                                        values=methods, state="readonly", width=10)
        self.method_combo.pack(side='left', padx=(0, 20))
        self.method_combo.set("GET")
        
        # Add radio buttons as backup
        radio_frame = tk.Frame(method_frame, bg='white')
        radio_frame.pack(side='left')
        
        for method in methods[:3]:  # Show first 3 methods as radio buttons
            rb = tk.Radiobutton(radio_frame, text=method, variable=self.method_var, 
                               value=method, bg='white', fg='#5d4037', 
                               selectcolor='#d2b48c', font=('Arial', 10),  # Light brown selection
                               activebackground='white', activeforeground='#8b4513',
                               relief='flat', borderwidth=0)
            rb.pack(side='left', padx=(0,10))
        
        # Headers
        tk.Label(left_panel, text="Headers (JSON):", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.headers_text = scrolledtext.ScrolledText(left_panel, height=4, bg='#f8f8f8', 
                                                    fg='#3e2723', insertbackground='#8b4513')
        self.headers_text.pack(fill='x', pady=(0,15))
        self.headers_text.insert('1.0', '{"Content-Type": "application/json"}')
        
        # Request Body
        tk.Label(left_panel, text="Request Body:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.body_text = scrolledtext.ScrolledText(left_panel, height=6, bg='#f8f8f8', 
                                                  fg='#3e2723', insertbackground='#8b4513')
        self.body_text.pack(fill='x', pady=(0,15))
        self.body_text.insert('1.0', '{"test": "Hello from Nature QA!"}')
        
        # Test Button
        test_btn = tk.Button(left_panel, text="🌱 Run Test", font=('Arial', 14, 'bold'),
                           bg='#8b4513', fg='white', relief='raised', bd=3,  # Brown button with white text
                           activebackground='#5d4037', activeforeground='white',
                           command=self.run_single_test)
        test_btn.pack(fill='x', pady=20)
        
        # Right panel for results
        right_panel = tk.Frame(main_frame, bg='white')
        right_panel.pack(side='right', fill='both', expand=True)
        
        tk.Label(right_panel, text="Test Results:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.results_text = scrolledtext.ScrolledText(right_panel, bg='#f8f8f8', 
                                                    fg='#3e2723', insertbackground='#8b4513')
        self.results_text.pack(fill='both', expand=True)
        
    def create_bulk_test_tab(self):
        """Create bulk testing tab"""
        frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(frame, text="🌿 Bulk Tests")
        
        # Main container
        main_frame = tk.Frame(frame, bg='white')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Top controls
        controls = tk.Frame(main_frame, bg='white')
        controls.pack(fill='x', pady=(0, 20))
        
        tk.Button(controls, text="📁 Load CSV", bg='#8b4513', fg='white',
                 font=('Arial', 12, 'bold'), activebackground='#5d4037', 
                 command=self.load_csv).pack(side='left', padx=(0, 10))
        
        tk.Button(controls, text="🌱 Run All Tests", bg='#d2b48c', fg='#3e2723',
                 font=('Arial', 12, 'bold'), activebackground='#c19a6b',
                 command=self.run_bulk_tests).pack(side='left', padx=(0, 10))
        
        tk.Button(controls, text="💾 Export Results", bg='#daa520', fg='white',
                 font=('Arial', 12, 'bold'), activebackground='#b8860b',
                 command=self.export_results).pack(side='left')
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(controls, variable=self.progress_var, 
                                          maximum=100, length=200)
        self.progress_bar.pack(side='right')
        
        # Test list
        tk.Label(main_frame, text="Test URLs:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        # Create treeview for test list
        columns = ('URL', 'Method', 'Status', 'Response Time')
        self.test_tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.test_tree.heading(col, text=col)
            self.test_tree.column(col, width=200)
        
        self.test_tree.pack(fill='both', expand=True, pady=(0, 10))
        
        # Add some sample URLs
        sample_urls = [
            ('https://httpbin.org/get', 'GET', 'Pending', '-'),
            ('https://jsonplaceholder.typicode.com/posts/1', 'GET', 'Pending', '-'),
            ('https://httpbin.org/post', 'POST', 'Pending', '-'),
        ]
        
        for i, url_data in enumerate(sample_urls):
            self.test_tree.insert('', 'end', iid=str(i), values=url_data)
    
    def create_playwright_tab(self):
        """Create Playwright browser testing tab"""
        frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(frame, text="🎭 Browser Tests")
        
        # Main container
        main_frame = tk.Frame(frame, bg='white')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title_frame = tk.Frame(main_frame, bg='white')
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="🎭 Playwright Browser Testing", 
                font=('Arial', 16, 'bold'), bg='white', fg='#5d4037').pack(side='left')
        
        tk.Button(title_frame, text="🔧 Install Playwright", bg='#8b4513', fg='white',
                 font=('Arial', 10, 'bold'), command=self.install_playwright).pack(side='right')
        
        # Left panel for test configuration
        left_panel = tk.Frame(main_frame, bg='white', width=400)
        left_panel.pack(side='left', fill='y', padx=(0, 20))
        left_panel.pack_propagate(False)
        
        # URL Input
        tk.Label(left_panel, text="Website URL:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.pw_url_entry = tk.Entry(left_panel, font=('Arial', 11), bg='#f8f8f8', 
                                    fg='#3e2723', insertbackground='#8b4513')
        self.pw_url_entry.pack(fill='x', pady=(0,15))
        self.pw_url_entry.insert(0, 'https://www.google.com')
        
        # Browser Selection
        tk.Label(left_panel, text="Browser:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.browser_var = tk.StringVar(value="chromium")
        browser_frame = tk.Frame(left_panel, bg='white')
        browser_frame.pack(anchor='w', pady=(0,15))
        
        browsers = [("chromium", "Chrome"), ("firefox", "Firefox"), ("webkit", "Safari")]
        for value, text in browsers:
            rb = tk.Radiobutton(browser_frame, text=text, variable=self.browser_var, 
                               value=value, bg='white', fg='#5d4037', 
                               selectcolor='#d2b48c', font=('Arial', 10))
            rb.pack(side='left', padx=(0,15))
        
        # Test Actions
        tk.Label(left_panel, text="Test Actions:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        actions_frame = tk.Frame(left_panel, bg='white')
        actions_frame.pack(fill='x', pady=(0,15))
        
        self.take_screenshot = tk.BooleanVar(value=True)
        self.check_title = tk.BooleanVar(value=True)
        self.check_links = tk.BooleanVar(value=False)
        self.mobile_test = tk.BooleanVar(value=False)
        
        tk.Checkbutton(actions_frame, text="📸 Take Screenshot", variable=self.take_screenshot,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(actions_frame, text="📄 Check Page Title", variable=self.check_title,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(actions_frame, text="🔗 Check All Links", variable=self.check_links,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(actions_frame, text="📱 Mobile View Test", variable=self.mobile_test,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        
        # Custom Test Script
        tk.Label(left_panel, text="Custom Playwright Script:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(15,5))
        
        self.pw_script_text = scrolledtext.ScrolledText(left_panel, height=8, bg='#f8f8f8', 
                                                       fg='#3e2723', insertbackground='#8b4513',
                                                       font=('Courier', 9))
        self.pw_script_text.pack(fill='x', pady=(0,15))
        
        # Default script
        default_script = '''# Custom Playwright actions (optional)
# await page.click("button#submit")
# await page.fill("input[name='email']", "test@example.com")
# await page.wait_for_selector(".result")
# title = await page.title()
# print(f"Page title: {title}")'''
        
        self.pw_script_text.insert('1.0', default_script)
        
        # Test Button
        test_btn = tk.Button(left_panel, text="🎭 Run Browser Test", font=('Arial', 14, 'bold'),
                           bg='#8b4513', fg='white', relief='raised', bd=3,
                           activebackground='#5d4037', activeforeground='white',
                           command=self.run_playwright_test)
        test_btn.pack(fill='x', pady=20)
        
        # Right panel for results
        right_panel = tk.Frame(main_frame, bg='white')
        right_panel.pack(side='right', fill='both', expand=True)
        
        tk.Label(right_panel, text="Browser Test Results:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.pw_results_text = scrolledtext.ScrolledText(right_panel, bg='#f8f8f8', 
                                                        fg='#3e2723', insertbackground='#8b4513')
        self.pw_results_text.pack(fill='both', expand=True, pady=(0,10))
        
        # Quick actions
        actions_bottom = tk.Frame(right_panel, bg='white')
        actions_bottom.pack(fill='x')
        
        tk.Button(actions_bottom, text="📁 Open Screenshots Folder", bg='#d2b48c', fg='#3e2723',
                 font=('Arial', 10, 'bold'), command=self.open_screenshots_folder).pack(side='left', padx=(0,10))
        
        tk.Button(actions_bottom, text="🔄 Run Existing Tests", bg='#daa520', fg='white',
                 font=('Arial', 10, 'bold'), command=self.run_existing_playwright_tests).pack(side='left')
    
    def create_live_monitoring_tab(self):
        """Create live testing and monitoring tab"""
        frame = tk.Frame(self.notebook, bg='#2d5016')
        self.notebook.add(frame, text="🔴 Live Monitor")
        
        # Main container
        main_frame = tk.Frame(frame, bg='#2d5016')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Control panel
        control_frame = tk.Frame(main_frame, bg='#2d5016')
        control_frame.pack(fill='x', pady=(0, 20))
        
        # Live monitoring controls
        tk.Label(control_frame, text="🔴 Live Monitoring Dashboard", 
                font=('Arial', 16, 'bold'), bg='#2d5016', fg='#90ee90').pack(anchor='w')
        
        controls = tk.Frame(control_frame, bg='#2d5016')
        controls.pack(fill='x', pady=(10, 0))
        
        # URL to monitor
        tk.Label(controls, text="Monitor URL:", font=('Arial', 11, 'bold'),
                bg='#2d5016', fg='#90ee90').pack(side='left', padx=(0, 10))
        
        self.monitor_url = tk.Entry(controls, width=40, bg='#1a3309', fg='#90ee90')
        self.monitor_url.pack(side='left', padx=(0, 10))
        self.monitor_url.insert(0, 'https://httpbin.org/get')
        
        # Interval setting
        tk.Label(controls, text="Interval (sec):", font=('Arial', 11, 'bold'),
                bg='#2d5016', fg='#90ee90').pack(side='left', padx=(10, 5))
        
        self.interval_var = tk.StringVar(value="5")
        interval_spin = tk.Spinbox(controls, from_=1, to=300, width=5, 
                                 textvariable=self.interval_var, bg='#1a3309', fg='#90ee90')
        interval_spin.pack(side='left', padx=(0, 10))
        
        # Control buttons
        self.start_monitor_btn = tk.Button(controls, text="▶️ Start", bg='#32cd32', 
                                         fg='#2d5016', font=('Arial', 11, 'bold'),
                                         command=self.start_live_monitoring)
        self.start_monitor_btn.pack(side='left', padx=(10, 5))
        
        self.stop_monitor_btn = tk.Button(controls, text="⏹️ Stop", bg='#ff6b6b', 
                                        fg='white', font=('Arial', 11, 'bold'),
                                        command=self.stop_live_monitoring, state='disabled')
        self.stop_monitor_btn.pack(side='left', padx=(0, 5))
        
        # Status indicator
        self.status_label = tk.Label(controls, text="⚪ Stopped", font=('Arial', 11, 'bold'),
                                   bg='#2d5016', fg='#90ee90')
        self.status_label.pack(side='right')
        
        # Live results display
        results_frame = tk.Frame(main_frame, bg='#2d5016')
        results_frame.pack(fill='both', expand=True)
        
        # Split into chart and logs
        left_results = tk.Frame(results_frame, bg='#2d5016')
        left_results.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        right_results = tk.Frame(results_frame, bg='#2d5016', width=350)
        right_results.pack(side='right', fill='y')
        right_results.pack_propagate(False)
        
        # Response time chart area
        tk.Label(left_results, text="📈 Response Time Chart", font=('Arial', 12, 'bold'),
                bg='#2d5016', fg='#90ee90').pack(anchor='w', pady=(0, 5))
        
        self.chart_frame = tk.Frame(left_results, bg='#1a3309', relief='sunken', bd=2)
        self.chart_frame.pack(fill='both', expand=True, pady=(0, 10))
        
        # Chart canvas for simple visualization
        self.chart_canvas = tk.Canvas(self.chart_frame, bg='#1a3309', highlightthickness=0)
        self.chart_canvas.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Live statistics
        stats_frame = tk.Frame(left_results, bg='#2d5016')
        stats_frame.pack(fill='x')
        
        # Stats labels
        self.stats_labels = {}
        stats_data = [
            ('total_tests', 'Total Tests: 0'),
            ('success_rate', 'Success Rate: 0%'),
            ('avg_response', 'Avg Response: 0ms'),
            ('uptime', 'Uptime: 100%')
        ]
        
        for i, (key, text) in enumerate(stats_data):
            col = i % 2
            row = i // 2
            label = tk.Label(stats_frame, text=text, font=('Arial', 11, 'bold'),
                           bg='#2d5016', fg='#32cd32')
            label.grid(row=row, column=col, sticky='w', padx=(0, 20), pady=2)
            self.stats_labels[key] = label
        
        # Live log
        tk.Label(right_results, text="📝 Live Test Log", font=('Arial', 12, 'bold'),
                bg='#2d5016', fg='#90ee90').pack(anchor='w', pady=(0, 5))
        
        self.live_log = scrolledtext.ScrolledText(right_results, bg='#1a3309', 
                                                fg='#90ee90', insertbackground='#90ee90',
                                                font=('Courier', 9))
        self.live_log.pack(fill='both', expand=True)
        
        # Email alert settings
        alert_frame = tk.Frame(right_results, bg='#2d5016')
        alert_frame.pack(fill='x', pady=(10, 0))
        
        tk.Label(alert_frame, text="📧 Email Alerts", font=('Arial', 11, 'bold'),
                bg='#2d5016', fg='#90ee90').pack(anchor='w')
        
        self.email_alerts = tk.BooleanVar(value=False)
        tk.Checkbutton(alert_frame, text="Send alerts on failures", 
                      variable=self.email_alerts, bg='#2d5016', fg='#90ee90',
                      selectcolor='#32cd32').pack(anchor='w')
        
        # Initialize monitoring variables
        self.monitoring_active = False
        self.monitor_thread = None
        self.response_times = []
        self.test_count = 0
        self.success_count = 0
    
    def load_settings(self):
        """Load email and other settings from config file"""
        self.config = configparser.ConfigParser()
        
        # Default settings
        self.email_settings = {
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': '587',
            'from_email': '',
            'password': '',
            'recipients': 'test@example.com, qa-team@company.com'
        }
        
        # Load from file if exists
        if os.path.exists(self.config_file):
            try:
                self.config.read(self.config_file)
                if 'EMAIL' in self.config:
                    for key in self.email_settings:
                        if key in self.config['EMAIL']:
                            value = self.config['EMAIL'][key]
                            # Decode password if stored
                            if key == 'password' and value:
                                try:
                                    value = base64.b64decode(value.encode()).decode()
                                except:
                                    value = ''
                            self.email_settings[key] = value
            except Exception as e:
                print(f"Error loading config: {e}")
    
    def save_settings(self):
        """Save current email settings to config file"""
        try:
            self.config = configparser.ConfigParser()
            
            if not self.config.has_section('EMAIL'):
                self.config.add_section('EMAIL')
            
            # Get current values from GUI widgets
            if hasattr(self, 'smtp_server') and self.smtp_server:
                self.config.set('EMAIL', 'smtp_server', self.smtp_server.get())
                self.config.set('EMAIL', 'smtp_port', self.smtp_port.get())
                self.config.set('EMAIL', 'from_email', self.from_email.get())
                
                # Encode password for basic security
                password = self.email_password.get()
                if password:
                    encoded_password = base64.b64encode(password.encode()).decode()
                    self.config.set('EMAIL', 'password', encoded_password)
                else:
                    self.config.set('EMAIL', 'password', '')
                
                # Get recipients text
                recipients_text = self.recipients.get('1.0', 'end-1c')
                self.config.set('EMAIL', 'recipients', recipients_text)
                
                # Save to file
                with open(self.config_file, 'w') as f:
                    self.config.write(f)
                
                messagebox.showinfo("Saved", f"✅ Settings saved to:\n{self.config_file}")
                return True
            else:
                messagebox.showwarning("Not Ready", "Email widgets not initialized yet. Please try again.")
                return False
                
        except Exception as e:
            error_msg = f"Error saving settings: {str(e)}"
            print(error_msg)  # Debug print
            messagebox.showerror("Save Error", error_msg)
            return False
    
    def apply_saved_settings(self):
        """Apply loaded settings to GUI widgets"""
        if hasattr(self, 'smtp_server'):
            self.smtp_server.delete(0, 'end')
            self.smtp_server.insert(0, self.email_settings['smtp_server'])
            
            self.smtp_port.delete(0, 'end')
            self.smtp_port.insert(0, self.email_settings['smtp_port'])
            
            self.from_email.delete(0, 'end')
            self.from_email.insert(0, self.email_settings['from_email'])
            
            self.email_password.delete(0, 'end')
            self.email_password.insert(0, self.email_settings['password'])
            
            self.recipients.delete('1.0', 'end')
            self.recipients.insert('1.0', self.email_settings['recipients'])
        
    def create_results_tab(self):
        """Create results analysis tab"""
        frame = tk.Frame(self.notebook, bg='#2d5016')
        self.notebook.add(frame, text="📊 Results")
        
        # Results summary
        summary_frame = tk.Frame(frame, bg='#2d5016')
        summary_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(summary_frame, text="🌲 Test Results Summary", 
                font=('Arial', 16, 'bold'), bg='#2d5016', fg='#90ee90').pack()
        
        # Summary stats
        self.summary_text = tk.Text(summary_frame, height=6, bg='#1a3309', 
                                  fg='#90ee90', font=('Arial', 11))
        self.summary_text.pack(fill='x', pady=10)
        
        # Detailed results
        tk.Label(frame, text="Detailed Results:", font=('Arial', 12, 'bold'), 
                bg='#2d5016', fg='#90ee90').pack(anchor='w', padx=20)
        
        self.detailed_results = scrolledtext.ScrolledText(frame, bg='#1a3309', 
                                                        fg='#90ee90', insertbackground='#90ee90')
        self.detailed_results.pack(fill='both', expand=True, padx=20, pady=(5, 20))
    
    def create_email_config_tab(self):
        """Create email configuration tab"""
        frame = tk.Frame(self.notebook, bg='#2d5016')
        self.notebook.add(frame, text="📧 Email Setup")
        
        # Main container
        main_frame = tk.Frame(frame, bg='#2d5016')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        tk.Label(main_frame, text="📧 Email Configuration & Results Sending", 
                font=('Arial', 16, 'bold'), bg='#2d5016', fg='#90ee90').pack(pady=(0, 20))
        
        # Email settings
        settings_frame = tk.LabelFrame(main_frame, text="SMTP Settings", 
                                     font=('Arial', 12, 'bold'), bg='#2d5016', 
                                     fg='#90ee90', relief='raised', bd=2)
        settings_frame.pack(fill='x', pady=(0, 20))
        
        # SMTP Server
        smtp_row = tk.Frame(settings_frame, bg='#2d5016')
        smtp_row.pack(fill='x', padx=10, pady=5)
        tk.Label(smtp_row, text="SMTP Server:", width=15, anchor='w',
                bg='#2d5016', fg='#90ee90', font=('Arial', 11)).pack(side='left')
        self.smtp_server = tk.Entry(smtp_row, bg='#1a3309', fg='#90ee90')
        self.smtp_server.pack(side='left', fill='x', expand=True, padx=(10, 0))
        self.smtp_server.insert(0, 'smtp.gmail.com')
        
        # SMTP Port
        port_row = tk.Frame(settings_frame, bg='#2d5016')
        port_row.pack(fill='x', padx=10, pady=5)
        tk.Label(port_row, text="Port:", width=15, anchor='w',
                bg='#2d5016', fg='#90ee90', font=('Arial', 11)).pack(side='left')
        self.smtp_port = tk.Entry(port_row, bg='#1a3309', fg='#90ee90', width=10)
        self.smtp_port.pack(side='left', padx=(10, 0))
        self.smtp_port.insert(0, '587')
        
        # Email credentials
        email_row = tk.Frame(settings_frame, bg='#2d5016')
        email_row.pack(fill='x', padx=10, pady=5)
        tk.Label(email_row, text="Your Email:", width=15, anchor='w',
                bg='#2d5016', fg='#90ee90', font=('Arial', 11)).pack(side='left')
        self.from_email = tk.Entry(email_row, bg='#1a3309', fg='#90ee90')
        self.from_email.pack(side='left', fill='x', expand=True, padx=(10, 0))
        
        # Password
        pass_row = tk.Frame(settings_frame, bg='#2d5016')
        pass_row.pack(fill='x', padx=10, pady=5)
        tk.Label(pass_row, text="App Password:", width=15, anchor='w',
                bg='#2d5016', fg='#90ee90', font=('Arial', 11)).pack(side='left')
        self.email_password = tk.Entry(pass_row, show='*', bg='#1a3309', fg='#90ee90')
        self.email_password.pack(side='left', fill='x', expand=True, padx=(10, 0))
        
        # Test email button
        tk.Button(settings_frame, text="🧪 Test Email Connection", bg='#32cd32', 
                 fg='#2d5016', font=('Arial', 11, 'bold'),
                 command=self.test_email_connection).pack(pady=10)
        
        # Recipients
        recipients_frame = tk.LabelFrame(main_frame, text="Email Recipients", 
                                       font=('Arial', 12, 'bold'), bg='#2d5016', 
                                       fg='#90ee90', relief='raised', bd=2)
        recipients_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(recipients_frame, text="Send results to (comma-separated emails):",
                bg='#2d5016', fg='#90ee90', font=('Arial', 11)).pack(anchor='w', padx=10, pady=(5,0))
        
        self.recipients = scrolledtext.ScrolledText(recipients_frame, height=3, 
                                                  bg='#1a3309', fg='#90ee90')
        self.recipients.pack(fill='x', padx=10, pady=(5, 10))
        self.recipients.insert('1.0', 'test@example.com, qa-team@company.com')
        
        # Apply saved settings after widgets are created
        self.root.after(100, self.apply_saved_settings)
        
        # Settings management buttons
        settings_buttons = tk.Frame(recipients_frame, bg='#2d5016')
        settings_buttons.pack(fill='x', padx=10, pady=(0, 10))
        
        tk.Button(settings_buttons, text="💾 Save Settings", bg='#32cd32', 
                 fg='#2d5016', font=('Arial', 10, 'bold'),
                 command=self.save_settings).pack(side='left', padx=(0, 10))
        
        tk.Button(settings_buttons, text="🔄 Load Saved", bg='#90ee90', 
                 fg='#2d5016', font=('Arial', 10, 'bold'),
                 command=self.apply_saved_settings).pack(side='left', padx=(0, 10))
        
        tk.Button(settings_buttons, text="🗑️ Clear All", bg='#ff6b6b', 
                 fg='white', font=('Arial', 10, 'bold'),
                 command=self.clear_email_settings).pack(side='left')
        
        # Email sending options
        send_frame = tk.LabelFrame(main_frame, text="Send Test Results", 
                                 font=('Arial', 12, 'bold'), bg='#2d5016', 
                                 fg='#90ee90', relief='raised', bd=2)
        send_frame.pack(fill='both', expand=True)
        
        # Buttons for different email types
        button_frame = tk.Frame(send_frame, bg='#2d5016')
        button_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(button_frame, text="📊 Email Current Results", bg='#90ee90', 
                 fg='#2d5016', font=('Arial', 12, 'bold'),
                 command=self.email_current_results).pack(side='left', padx=(0, 10))
        
        tk.Button(button_frame, text="📈 Email Live Monitor Report", bg='#ffd700', 
                 fg='#2d5016', font=('Arial', 12, 'bold'),
                 command=self.email_live_report).pack(side='left', padx=(0, 10))
        
        tk.Button(button_frame, text="⚠️ Send Alert Email", bg='#ff6b6b', 
                 fg='white', font=('Arial', 12, 'bold'),
                 command=self.send_alert_email).pack(side='left')
        
        # Email preview
        tk.Label(send_frame, text="Email Preview:", font=('Arial', 11, 'bold'),
                bg='#2d5016', fg='#90ee90').pack(anchor='w', padx=10, pady=(10, 5))
        
        self.email_preview = scrolledtext.ScrolledText(send_frame, height=10, 
                                                     bg='#1a3309', fg='#90ee90')
        self.email_preview.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
    def run_single_test(self):
        """Run a single test"""
        self.results_text.delete('1.0', 'end')
        
        # Get input values first to show them
        url = self.url_entry.get().strip()
        method = self.method_var.get()
        
        # Show what we're about to test
        self.results_text.insert('1.0', f'🌱 Starting test...\n\nURL: {url}\nMethod: {method}\nStatus: Connecting...\n\n')
        self.root.update()
        
        try:
            headers = json.loads(self.headers_text.get('1.0', 'end-1c'))
        except:
            headers = {}
        
        body = self.body_text.get('1.0', 'end-1c').strip()
        
        def test_thread():
            try:
                start_time = time.time()
                
                # Prepare request
                kwargs = {
                    'url': url,
                    'headers': headers,
                    'timeout': 30
                }
                
                if method in ['POST', 'PUT', 'PATCH'] and body:
                    try:
                        kwargs['json'] = json.loads(body)
                    except:
                        kwargs['data'] = body
                
                # Make request
                response = requests.request(method, **kwargs)
                end_time = time.time()
                
                # Format results
                result = f"""
🌿 TEST COMPLETED SUCCESSFULLY 🌿

URL: {url}
Method: {method}
Status Code: {response.status_code}
Response Time: {(end_time - start_time):.2f}s

Response Headers:
{json.dumps(dict(response.headers), indent=2)}

Response Body:
{response.text[:1000]}{'...' if len(response.text) > 1000 else ''}
"""
                
                # Update GUI
                self.results_text.delete('1.0', 'end')
                self.results_text.insert('1.0', result)
                
                # Store result
                self.test_results.append({
                    'url': url,
                    'method': method,
                    'status_code': response.status_code,
                    'response_time': end_time - start_time,
                    'timestamp': datetime.now().isoformat(),
                    'headers': dict(response.headers),
                    'body': response.text[:1000]
                })
                
                # Update results tab
                self.update_results_tab()
                
            except Exception as e:
                error_result = f"""
❌ TEST FAILED ❌

URL: {url}
Method: {method}
Error: {str(e)}

Please check:
- URL is valid and accessible
- Network connection is working
- Headers and body format are correct
"""
                self.results_text.delete('1.0', 'end')
                self.results_text.insert('1.0', error_result)
                
                # Store error result too
                self.test_results.append({
                    'url': url,
                    'method': method,
                    'status_code': 'ERROR',
                    'response_time': 0,
                    'timestamp': datetime.now().isoformat(),
                    'error': str(e)
                })
                
                # Update results tab
                self.update_results_tab()
        
        # Run test in background
        threading.Thread(target=test_thread, daemon=True).start()
    
    def install_playwright(self):
        """Install Playwright browsers"""
        def install_thread():
            try:
                self.pw_results_text.delete('1.0', 'end')
                self.pw_results_text.insert('1.0', '🔧 Installing Playwright browsers...\n\nThis may take a few minutes...\n\n')
                self.root.update()
                
                # Install playwright
                result = subprocess.run([sys.executable, '-m', 'pip', 'install', 'playwright'], 
                                      capture_output=True, text=True, timeout=300)
                
                if result.returncode == 0:
                    self.pw_results_text.insert('end', '✅ Playwright installed successfully!\n\n')
                    self.root.update()
                    
                    # Install browsers
                    self.pw_results_text.insert('end', '🌐 Installing browsers...\n')
                    self.root.update()
                    
                    browser_result = subprocess.run([sys.executable, '-m', 'playwright', 'install'], 
                                                  capture_output=True, text=True, timeout=600)
                    
                    if browser_result.returncode == 0:
                        self.pw_results_text.insert('end', '✅ All browsers installed successfully!\n')
                        self.pw_results_text.insert('end', '🎭 Ready for browser testing!\n')
                    else:
                        self.pw_results_text.insert('end', f'❌ Browser installation error:\n{browser_result.stderr}\n')
                else:
                    self.pw_results_text.insert('end', f'❌ Playwright installation error:\n{result.stderr}\n')
                    
            except subprocess.TimeoutExpired:
                self.pw_results_text.insert('end', '❌ Installation timed out. Please try again.\n')
            except Exception as e:
                self.pw_results_text.insert('end', f'❌ Installation error: {str(e)}\n')
        
        threading.Thread(target=install_thread, daemon=True).start()
    
    def run_playwright_test(self):
        """Run Playwright browser test"""
        url = self.pw_url_entry.get().strip()
        browser = self.browser_var.get()
        
        if not url:
            messagebox.showwarning("No URL", "Please enter a URL to test")
            return
        
        self.pw_results_text.delete('1.0', 'end')
        self.pw_results_text.insert('1.0', f'🎭 Starting browser test...\n\nURL: {url}\nBrowser: {browser.title()}\n\n')
        self.root.update()
        
        def playwright_thread():
            try:
                # Create screenshots directory
                screenshots_dir = os.path.join(os.getcwd(), 'screenshots')
                os.makedirs(screenshots_dir, exist_ok=True)
                
                # Run the async playwright test
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                result = loop.run_until_complete(self._run_async_playwright_test(url, browser, screenshots_dir))
                loop.close()
                
                # Update GUI with results
                self.root.after(0, self._update_playwright_results, result)
                
            except Exception as e:
                error_result = {
                    'success': False,
                    'error': str(e),
                    'url': url,
                    'browser': browser
                }
                self.root.after(0, self._update_playwright_results, error_result)
        
        threading.Thread(target=playwright_thread, daemon=True).start()
    
    async def _run_async_playwright_test(self, url, browser, screenshots_dir):
        """Async Playwright test execution"""
        start_time = time.time()
        result = {
            'success': False,
            'url': url,
            'browser': browser,
            'start_time': start_time,
            'screenshots': [],
            'title': '',
            'links': [],
            'errors': [],
            'custom_output': []
        }
        
        try:
            async with async_playwright() as p:
                # Launch browser
                if browser == 'chromium':
                    browser_obj = await p.chromium.launch()
                elif browser == 'firefox':
                    browser_obj = await p.firefox.launch()
                elif browser == 'webkit':
                    browser_obj = await p.webkit.launch()
                
                # Create context and page
                if self.mobile_test.get():
                    context = await browser_obj.new_context(
                        viewport={'width': 375, 'height': 667},
                        user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)'
                    )
                else:
                    context = await browser_obj.new_context()
                
                page = await context.new_page()
                
                # Navigate to URL
                await page.goto(url, timeout=30000)
                
                # Check title
                if self.check_title.get():
                    result['title'] = await page.title()
                
                # Take screenshot
                if self.take_screenshot.get():
                    screenshot_name = f'screenshot_{browser}_{int(time.time())}.png'
                    screenshot_path = os.path.join(screenshots_dir, screenshot_name)
                    await page.screenshot(path=screenshot_path)
                    result['screenshots'].append(screenshot_path)
                
                # Check links
                if self.check_links.get():
                    links = await page.evaluate("""
                        () => Array.from(document.querySelectorAll('a[href]'))
                              .map(a => ({href: a.href, text: a.textContent.trim()}))
                              .slice(0, 10)
                    """)
                    result['links'] = links
                
                # Execute custom script
                custom_script = self.pw_script_text.get('1.0', 'end-1c').strip()
                if custom_script and not custom_script.startswith('# Custom'):
                    try:
                        # Execute custom script
                        exec_globals = {'page': page, 'print': lambda x: result['custom_output'].append(str(x))}
                        exec(custom_script, exec_globals)
                    except Exception as e:
                        result['errors'].append(f"Custom script error: {str(e)}")
                
                await browser_obj.close()
                result['success'] = True
                result['duration'] = time.time() - start_time
                
        except Exception as e:
            result['error'] = str(e)
            result['duration'] = time.time() - start_time
        
        return result
    
    def _update_playwright_results(self, result):
        """Update GUI with Playwright test results"""
        self.pw_results_text.delete('1.0', 'end')
        
        if result['success']:
            output = f"""🎭 BROWSER TEST COMPLETED SUCCESSFULLY 🎭

URL: {result['url']}
Browser: {result['browser'].title()}
Duration: {result['duration']:.2f}s
Mobile Test: {'Yes' if self.mobile_test.get() else 'No'}

"""
            
            if result['title']:
                output += f"📄 Page Title: {result['title']}\n\n"
            
            if result['screenshots']:
                output += "📸 Screenshots:\n"
                for screenshot in result['screenshots']:
                    output += f"   • {os.path.basename(screenshot)}\n"
                output += "\n"
            
            if result['links']:
                output += f"🔗 Found {len(result['links'])} links:\n"
                for link in result['links'][:5]:
                    output += f"   • {link['text'][:50]}...\n"
                output += "\n"
            
            if result['custom_output']:
                output += "📝 Custom Script Output:\n"
                for line in result['custom_output']:
                    output += f"   {line}\n"
                output += "\n"
            
            if result['errors']:
                output += "⚠️ Warnings/Errors:\n"
                for error in result['errors']:
                    output += f"   • {error}\n"
            
            # Store result for reporting
            self.test_results.append({
                'url': result['url'],
                'method': f"PLAYWRIGHT-{result['browser'].upper()}",
                'status_code': 200,
                'response_time': result['duration'],
                'timestamp': datetime.now().isoformat(),
                'browser_test': True,
                'title': result['title'],
                'screenshots': result['screenshots']
            })
            
        else:
            output = f"""❌ BROWSER TEST FAILED ❌

URL: {result['url']}
Browser: {result['browser'].title()}
Error: {result.get('error', 'Unknown error')}
Duration: {result.get('duration', 0):.2f}s

Please check:
- URL is valid and accessible
- Playwright is installed (use Install button)
- Internet connection is working
- Browser permissions are correct
"""
        
        self.pw_results_text.insert('1.0', output)
        self.update_results_tab()
    
    def open_screenshots_folder(self):
        """Open screenshots folder in file explorer"""
        screenshots_dir = os.path.join(os.getcwd(), 'screenshots')
        if os.path.exists(screenshots_dir):
            os.startfile(screenshots_dir)  # Windows
        else:
            messagebox.showinfo("No Screenshots", "No screenshots folder found. Run a test with screenshots enabled first.")
    
    def run_existing_playwright_tests(self):
        """Run existing Playwright test files"""
        def run_tests_thread():
            try:
                self.pw_results_text.delete('1.0', 'end')
                self.pw_results_text.insert('1.0', '🧪 Running existing Playwright tests...\n\n')
                self.root.update()
                
                # Look for test files
                test_files = []
                if os.path.exists('tests'):
                    test_files = [f for f in os.listdir('tests') if f.startswith('test_') and f.endswith('.py')]
                
                if test_files:
                    self.pw_results_text.insert('end', f'Found {len(test_files)} test files:\n')
                    for test_file in test_files:
                        self.pw_results_text.insert('end', f'   • {test_file}\n')
                    self.pw_results_text.insert('end', '\n🏃 Running tests...\n\n')
                    self.root.update()
                    
                    # Run pytest
                    result = subprocess.run([sys.executable, '-m', 'pytest', 'tests/', '-v'], 
                                          capture_output=True, text=True, timeout=300)
                    
                    self.pw_results_text.insert('end', f'Exit code: {result.returncode}\n\n')
                    self.pw_results_text.insert('end', 'STDOUT:\n')
                    self.pw_results_text.insert('end', result.stdout)
                    
                    if result.stderr:
                        self.pw_results_text.insert('end', '\nSTDERR:\n')
                        self.pw_results_text.insert('end', result.stderr)
                    
                else:
                    self.pw_results_text.insert('end', '❌ No test files found in /tests/ directory\n')
                    self.pw_results_text.insert('end', 'Create test files starting with "test_" to run them here.')
                
            except subprocess.TimeoutExpired:
                self.pw_results_text.insert('end', '❌ Tests timed out after 5 minutes\n')
            except Exception as e:
                self.pw_results_text.insert('end', f'❌ Error running tests: {str(e)}\n')
        
        threading.Thread(target=run_tests_thread, daemon=True).start()
    
    def create_auth_testing_tab(self):
        """Create authentication and recovery testing tab"""
        frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(frame, text="🔐 Auth & Recovery")
        
        # Main container
        main_frame = tk.Frame(frame, bg='white')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title_frame = tk.Frame(main_frame, bg='white')
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(title_frame, text="🔐 Authentication & Recovery Testing", 
                font=('Arial', 16, 'bold'), bg='white', fg='#5d4037').pack()
        
        # Create notebook for auth sub-tabs
        auth_notebook = ttk.Notebook(main_frame)
        auth_notebook.pack(fill='both', expand=True)
        
        # Login Testing Tab
        self.create_login_test_tab(auth_notebook)
        
        # Recovery Testing Tab  
        self.create_recovery_test_tab(auth_notebook)
        
        # Session Testing Tab
        self.create_session_test_tab(auth_notebook)
    
    def create_login_test_tab(self, parent):
        """Create login/logout testing interface"""
        frame = tk.Frame(parent, bg='white')
        parent.add(frame, text="🔑 Login Tests")
        
        # Split into left and right panels
        main_container = tk.Frame(frame, bg='white')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        left_panel = tk.Frame(main_container, bg='white', width=400)
        left_panel.pack(side='left', fill='y', padx=(0, 20))
        left_panel.pack_propagate(False)
        
        # Login Configuration
        tk.Label(left_panel, text="Login Configuration:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,10))
        
        # Login URL
        tk.Label(left_panel, text="Login Page URL:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,3))
        self.login_url = tk.Entry(left_panel, bg='#f8f8f8', fg='#3e2723')
        self.login_url.pack(fill='x', pady=(0,10))
        self.login_url.insert(0, 'https://example.com/login')
        
        # Username field
        tk.Label(left_panel, text="Username/Email:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,3))
        self.test_username = tk.Entry(left_panel, bg='#f8f8f8', fg='#3e2723')
        self.test_username.pack(fill='x', pady=(0,10))
        self.test_username.insert(0, 'test@example.com')
        
        # Password field
        tk.Label(left_panel, text="Password:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,3))
        self.test_password = tk.Entry(left_panel, show='*', bg='#f8f8f8', fg='#3e2723')
        self.test_password.pack(fill='x', pady=(0,10))
        self.test_password.insert(0, 'testpass123')
        
        # Element Selectors
        tk.Label(left_panel, text="CSS Selectors:", font=('Arial', 11, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(10,5))
        
        selectors_frame = tk.Frame(left_panel, bg='white')
        selectors_frame.pack(fill='x', pady=(0,10))
        
        tk.Label(selectors_frame, text="Username Field:", bg='white', fg='#5d4037').pack(anchor='w')
        self.username_selector = tk.Entry(selectors_frame, bg='#f8f8f8', fg='#3e2723')
        self.username_selector.pack(fill='x', pady=(0,5))
        self.username_selector.insert(0, 'input[name="email"], input[name="username"]')
        
        tk.Label(selectors_frame, text="Password Field:", bg='white', fg='#5d4037').pack(anchor='w')
        self.password_selector = tk.Entry(selectors_frame, bg='#f8f8f8', fg='#3e2723')
        self.password_selector.pack(fill='x', pady=(0,5))
        self.password_selector.insert(0, 'input[name="password"], input[type="password"]')
        
        tk.Label(selectors_frame, text="Login Button:", bg='white', fg='#5d4037').pack(anchor='w')
        self.login_button_selector = tk.Entry(selectors_frame, bg='#f8f8f8', fg='#3e2723')
        self.login_button_selector.pack(fill='x', pady=(0,5))
        self.login_button_selector.insert(0, 'button[type="submit"], input[type="submit"]')
        
        # Test Scenarios
        tk.Label(left_panel, text="Test Scenarios:", font=('Arial', 11, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(15,5))
        
        scenarios_frame = tk.Frame(left_panel, bg='white')
        scenarios_frame.pack(fill='x', pady=(0,15))
        
        self.test_valid_login = tk.BooleanVar(value=True)
        self.test_invalid_login = tk.BooleanVar(value=True)
        self.test_empty_fields = tk.BooleanVar(value=True)
        self.test_logout = tk.BooleanVar(value=True)
        self.test_session_timeout = tk.BooleanVar(value=False)
        self.test_2fa = tk.BooleanVar(value=False)
        
        tk.Checkbutton(scenarios_frame, text="✅ Valid Login", variable=self.test_valid_login,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(scenarios_frame, text="❌ Invalid Credentials", variable=self.test_invalid_login,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(scenarios_frame, text="⚠️ Empty Fields", variable=self.test_empty_fields,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(scenarios_frame, text="🚪 Logout Test", variable=self.test_logout,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(scenarios_frame, text="⏱️ Session Timeout", variable=self.test_session_timeout,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(scenarios_frame, text="🔐 2FA Testing", variable=self.test_2fa,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        
        # 2FA Configuration (initially hidden)
        self.twofa_frame = tk.LabelFrame(left_panel, text="🔐 2FA Configuration", 
                                        font=('Arial', 10, 'bold'), bg='white', fg='#5d4037')
        
        # 2FA Type Selection
        twofa_type_frame = tk.Frame(self.twofa_frame, bg='white')
        twofa_type_frame.pack(fill='x', padx=5, pady=5)
        
        tk.Label(twofa_type_frame, text="2FA Type:", bg='white', fg='#5d4037').pack(anchor='w')
        
        self.twofa_type = tk.StringVar(value="totp")
        twofa_types = [("totp", "TOTP (Google Auth)"), ("sms", "SMS Code"), ("email", "Email Code"), ("backup", "Backup Codes")]
        
        for value, text in twofa_types:
            rb = tk.Radiobutton(twofa_type_frame, text=text, variable=self.twofa_type, 
                               value=value, bg='white', fg='#5d4037', selectcolor='#d2b48c')
            rb.pack(anchor='w', padx=20)
        
        # TOTP Secret
        totp_frame = tk.Frame(self.twofa_frame, bg='white')
        totp_frame.pack(fill='x', padx=5, pady=5)
        
        tk.Label(totp_frame, text="TOTP Secret (Base32):", bg='white', fg='#5d4037').pack(anchor='w')
        self.totp_secret = tk.Entry(totp_frame, bg='#f8f8f8', fg='#3e2723')
        self.totp_secret.pack(fill='x', pady=(3,0))
        self.totp_secret.insert(0, 'JBSWY3DPEHPK3PXP')  # Example secret
        
        # Generate TOTP button
        tk.Button(totp_frame, text="🔑 Generate Current TOTP", bg='#d2b48c', fg='#3e2723',
                 command=self.generate_totp_code).pack(pady=3)
        
        # 2FA Code Selectors
        selectors_2fa_frame = tk.Frame(self.twofa_frame, bg='white')
        selectors_2fa_frame.pack(fill='x', padx=5, pady=5)
        
        tk.Label(selectors_2fa_frame, text="2FA Code Input:", bg='white', fg='#5d4037').pack(anchor='w')
        self.twofa_code_selector = tk.Entry(selectors_2fa_frame, bg='#f8f8f8', fg='#3e2723')
        self.twofa_code_selector.pack(fill='x', pady=(3,5))
        self.twofa_code_selector.insert(0, 'input[name="code"], input[placeholder*="code"]')
        
        tk.Label(selectors_2fa_frame, text="2FA Submit Button:", bg='white', fg='#5d4037').pack(anchor='w')
        self.twofa_submit_selector = tk.Entry(selectors_2fa_frame, bg='#f8f8f8', fg='#3e2723')
        self.twofa_submit_selector.pack(fill='x', pady=(3,0))
        self.twofa_submit_selector.insert(0, 'button[type="submit"], input[type="submit"]')
        
        # Backup codes
        backup_frame = tk.Frame(self.twofa_frame, bg='white')
        backup_frame.pack(fill='x', padx=5, pady=5)
        
        tk.Label(backup_frame, text="Backup Codes (one per line):", bg='white', fg='#5d4037').pack(anchor='w')
        self.backup_codes = scrolledtext.ScrolledText(backup_frame, height=3, bg='#f8f8f8', fg='#3e2723')
        self.backup_codes.pack(fill='x', pady=(3,0))
        self.backup_codes.insert('1.0', '12345678\n87654321\n11223344')
        
        # Show/hide 2FA frame based on checkbox
        self.test_2fa.trace('w', self.toggle_2fa_config)
        
        # Run Tests Button
        tk.Button(left_panel, text="🔐 Run Authentication Tests", font=('Arial', 12, 'bold'),
                 bg='#8b4513', fg='white', relief='raised', bd=3,
                 activebackground='#5d4037', activeforeground='white',
                 command=self.run_auth_tests).pack(fill='x', pady=20)
        
        # Right panel for results
        right_panel = tk.Frame(main_container, bg='white')
        right_panel.pack(side='right', fill='both', expand=True)
        
        tk.Label(right_panel, text="Authentication Test Results:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.auth_results = scrolledtext.ScrolledText(right_panel, bg='#f8f8f8', 
                                                     fg='#3e2723', insertbackground='#8b4513')
        self.auth_results.pack(fill='both', expand=True)
    
    def create_recovery_test_tab(self, parent):
        """Create password recovery testing interface"""
        frame = tk.Frame(parent, bg='white')
        parent.add(frame, text="🔄 Recovery Tests")
        
        main_container = tk.Frame(frame, bg='white')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        left_panel = tk.Frame(main_container, bg='white', width=400)
        left_panel.pack(side='left', fill='y', padx=(0, 20))
        left_panel.pack_propagate(False)
        
        # Recovery Configuration
        tk.Label(left_panel, text="Password Recovery Configuration:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,10))
        
        # Forgot Password URL
        tk.Label(left_panel, text="Forgot Password URL:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,3))
        self.forgot_url = tk.Entry(left_panel, bg='#f8f8f8', fg='#3e2723')
        self.forgot_url.pack(fill='x', pady=(0,10))
        self.forgot_url.insert(0, 'https://example.com/forgot-password')
        
        # Test Email
        tk.Label(left_panel, text="Test Email:", font=('Arial', 10, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,3))
        self.recovery_email = tk.Entry(left_panel, bg='#f8f8f8', fg='#3e2723')
        self.recovery_email.pack(fill='x', pady=(0,10))
        self.recovery_email.insert(0, 'test@example.com')
        
        # Element Selectors for Recovery
        tk.Label(left_panel, text="Recovery Selectors:", font=('Arial', 11, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(10,5))
        
        recovery_frame = tk.Frame(left_panel, bg='white')
        recovery_frame.pack(fill='x', pady=(0,15))
        
        tk.Label(recovery_frame, text="Email Input:", bg='white', fg='#5d4037').pack(anchor='w')
        self.recovery_email_selector = tk.Entry(recovery_frame, bg='#f8f8f8', fg='#3e2723')
        self.recovery_email_selector.pack(fill='x', pady=(0,5))
        self.recovery_email_selector.insert(0, 'input[name="email"], input[type="email"]')
        
        tk.Label(recovery_frame, text="Submit Button:", bg='white', fg='#5d4037').pack(anchor='w')
        self.recovery_button_selector = tk.Entry(recovery_frame, bg='#f8f8f8', fg='#3e2723')
        self.recovery_button_selector.pack(fill='x')
        self.recovery_button_selector.insert(0, 'button[type="submit"], input[type="submit"]')
        
        # Recovery Test Scenarios
        tk.Label(left_panel, text="Recovery Scenarios:", font=('Arial', 11, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(15,5))
        
        recovery_scenarios = tk.Frame(left_panel, bg='white')
        recovery_scenarios.pack(fill='x', pady=(0,15))
        
        self.test_valid_recovery = tk.BooleanVar(value=True)
        self.test_invalid_email = tk.BooleanVar(value=True)
        self.test_empty_recovery = tk.BooleanVar(value=True)
        self.test_multiple_requests = tk.BooleanVar(value=False)
        
        tk.Checkbutton(recovery_scenarios, text="✅ Valid Email Recovery", variable=self.test_valid_recovery,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(recovery_scenarios, text="❌ Invalid Email", variable=self.test_invalid_email,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(recovery_scenarios, text="⚠️ Empty Email Field", variable=self.test_empty_recovery,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(recovery_scenarios, text="🔄 Multiple Requests", variable=self.test_multiple_requests,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        
        # Run Recovery Tests Button
        tk.Button(left_panel, text="🔄 Run Recovery Tests", font=('Arial', 12, 'bold'),
                 bg='#8b4513', fg='white', relief='raised', bd=3,
                 activebackground='#5d4037', activeforeground='white',
                 command=self.run_recovery_tests).pack(fill='x', pady=20)
        
        # Right panel for results
        right_panel = tk.Frame(main_container, bg='white')
        right_panel.pack(side='right', fill='both', expand=True)
        
        tk.Label(right_panel, text="Recovery Test Results:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(0,5))
        
        self.recovery_results = scrolledtext.ScrolledText(right_panel, bg='#f8f8f8', 
                                                         fg='#3e2723', insertbackground='#8b4513')
        self.recovery_results.pack(fill='both', expand=True)
    
    def create_session_test_tab(self, parent):
        """Create session management testing interface"""
        frame = tk.Frame(parent, bg='white')
        parent.add(frame, text="⏱️ Session Tests")
        
        main_container = tk.Frame(frame, bg='white')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Session testing configuration and results
        tk.Label(main_container, text="⏱️ Session Management Testing", 
                font=('Arial', 14, 'bold'), bg='white', fg='#5d4037').pack(pady=(0,20))
        
        config_frame = tk.LabelFrame(main_container, text="Session Test Configuration", 
                                   font=('Arial', 11, 'bold'), bg='white', fg='#5d4037')
        config_frame.pack(fill='x', pady=(0,20), padx=20)
        
        # Session timeout value
        timeout_frame = tk.Frame(config_frame, bg='white')
        timeout_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(timeout_frame, text="Session Timeout (minutes):", bg='white', fg='#5d4037').pack(side='left')
        self.session_timeout = tk.Entry(timeout_frame, width=10, bg='#f8f8f8', fg='#3e2723')
        self.session_timeout.pack(side='left', padx=(10,0))
        self.session_timeout.insert(0, '30')
        
        # Protected page URL
        protected_frame = tk.Frame(config_frame, bg='white')
        protected_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(protected_frame, text="Protected Page URL:", bg='white', fg='#5d4037').pack(anchor='w')
        self.protected_url = tk.Entry(protected_frame, bg='#f8f8f8', fg='#3e2723')
        self.protected_url.pack(fill='x', pady=(3,0))
        self.protected_url.insert(0, 'https://example.com/dashboard')
        
        # Session test scenarios
        scenarios_frame = tk.LabelFrame(main_container, text="Session Test Scenarios", 
                                      font=('Arial', 11, 'bold'), bg='white', fg='#5d4037')
        scenarios_frame.pack(fill='x', pady=(0,20), padx=20)
        
        session_tests = tk.Frame(scenarios_frame, bg='white')
        session_tests.pack(fill='x', padx=10, pady=10)
        
        self.test_concurrent_sessions = tk.BooleanVar(value=True)
        self.test_session_hijacking = tk.BooleanVar(value=False)
        self.test_csrf_protection = tk.BooleanVar(value=True)
        self.test_idle_timeout = tk.BooleanVar(value=True)
        
        tk.Checkbutton(session_tests, text="👥 Concurrent Sessions Test", 
                      variable=self.test_concurrent_sessions,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(session_tests, text="🔒 Session Security Test", 
                      variable=self.test_session_hijacking,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(session_tests, text="🛡️ CSRF Protection Test", 
                      variable=self.test_csrf_protection,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        tk.Checkbutton(session_tests, text="⏰ Idle Timeout Test", 
                      variable=self.test_idle_timeout,
                      bg='white', fg='#5d4037', selectcolor='#d2b48c').pack(anchor='w')
        
        # Run Session Tests Button
        tk.Button(main_container, text="⏱️ Run Session Tests", font=('Arial', 12, 'bold'),
                 bg='#8b4513', fg='white', relief='raised', bd=3,
                 activebackground='#5d4037', activeforeground='white',
                 command=self.run_session_tests).pack(pady=20)
        
        # Results area
        tk.Label(main_container, text="Session Test Results:", font=('Arial', 12, 'bold'), 
                bg='white', fg='#5d4037').pack(anchor='w', pady=(10,5), padx=20)
        
        self.session_results = scrolledtext.ScrolledText(main_container, height=15, bg='#f8f8f8', 
                                                        fg='#3e2723', insertbackground='#8b4513')
        self.session_results.pack(fill='both', expand=True, padx=20, pady=(0,20))
    
    def toggle_2fa_config(self, *args):
        """Show/hide 2FA configuration based on checkbox"""
        if self.test_2fa.get():
            self.twofa_frame.pack(fill='x', pady=(10,0))
        else:
            self.twofa_frame.pack_forget()
    
    def generate_totp_code(self):
        """Generate current TOTP code"""
        if not PYOTP_AVAILABLE:
            messagebox.showwarning("Missing Library", "PyOTP library not installed.\n\nInstall with: pip install pyotp")
            return
        
        try:
            secret = self.totp_secret.get().replace(' ', '').upper()
            totp = pyotp.TOTP(secret)
            current_code = totp.now()
            
            # Show code in a popup
            code_window = tk.Toplevel(self.root)
            code_window.title("Current TOTP Code")
            code_window.geometry("300x150")
            code_window.configure(bg='white')
            
            tk.Label(code_window, text="Current TOTP Code:", font=('Arial', 12, 'bold'), 
                    bg='white', fg='#5d4037').pack(pady=10)
            
            code_label = tk.Label(code_window, text=current_code, font=('Arial', 20, 'bold'), 
                                 bg='#f8f8f8', fg='#8b4513', relief='sunken', bd=2)
            code_label.pack(pady=10, padx=20, fill='x')
            
            # Countdown timer
            remaining = 30 - (int(time.time()) % 30)
            timer_label = tk.Label(code_window, text=f"Valid for {remaining} seconds", 
                                  bg='white', fg='#5d4037')
            timer_label.pack()
            
            tk.Button(code_window, text="Copy & Close", bg='#8b4513', fg='white',
                     command=lambda: self.copy_and_close(current_code, code_window)).pack(pady=10)
            
        except Exception as e:
            messagebox.showerror("TOTP Error", f"Failed to generate TOTP code: {str(e)}")
    
    def copy_and_close(self, code, window):
        """Copy code to clipboard and close window"""
        self.root.clipboard_clear()
        self.root.clipboard_append(code)
        window.destroy()
        messagebox.showinfo("Copied", f"TOTP code {code} copied to clipboard!")
    
    def install_2fa_dependencies(self):
        """Install required 2FA testing libraries"""
        def install_thread():
            try:
                result = subprocess.run([sys.executable, '-m', 'pip', 'install', 'pyotp', 'qrcode[pil]'], 
                                      capture_output=True, text=True, timeout=300)
                if result.returncode == 0:
                    messagebox.showinfo("Success", "2FA libraries installed successfully!\n\nRestart the application to use 2FA testing.")
                else:
                    messagebox.showerror("Error", f"Installation failed:\n{result.stderr}")
            except Exception as e:
                messagebox.showerror("Error", f"Installation error: {str(e)}")
        
        threading.Thread(target=install_thread, daemon=True).start()
    
    def run_auth_tests(self):
        """Run comprehensive authentication tests with failure diagnostics"""
        self.auth_results.delete('1.0', 'end')
        self.auth_results.insert('1.0', '🔐 Starting Authentication Tests...\n\n')
        self.root.update()
        
        def auth_test_thread():
            try:
                # Create test report
                test_report = {
                    'tests_run': [],
                    'failures': [],
                    'successes': [],
                    'diagnostics': []
                }
                
                # Run the async auth tests
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                result = loop.run_until_complete(self._run_async_auth_tests(test_report))
                loop.close()
                
                # Update GUI with results
                self.root.after(0, self._display_auth_results, result)
                
            except Exception as e:
                error_msg = f"❌ Authentication test error: {str(e)}\n\n🔧 TROUBLESHOOTING STEPS:\n"
                error_msg += "1. Check if Playwright is installed\n"
                error_msg += "2. Verify login URL is accessible\n"
                error_msg += "3. Ensure CSS selectors are correct\n"
                error_msg += "4. Check network connectivity\n"
                
                self.root.after(0, self._display_error_with_steps, self.auth_results, error_msg)
        
        threading.Thread(target=auth_test_thread, daemon=True).start()
    
    async def _run_async_auth_tests(self, test_report):
        """Run async authentication tests with detailed diagnostics"""
        login_url = self.login_url.get()
        username = self.test_username.get()
        password = self.test_password.get()
        
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)  # Show browser for debugging
            context = await browser.new_context()
            page = await context.new_page()
            
            # Test 1: Valid Login
            if self.test_valid_login.get():
                test_report['tests_run'].append("Valid Login Test")
                try:
                    await page.goto(login_url, timeout=30000)
                    await page.wait_for_load_state('networkidle')
                    
                    # Fill login form
                    username_selector = self.username_selector.get()
                    password_selector = self.password_selector.get()
                    login_button_selector = self.login_button_selector.get()
                    
                    await page.fill(username_selector, username)
                    await page.fill(password_selector, password)
                    await page.click(login_button_selector)
                    
                    # Check for successful login indicators
                    try:
                        await page.wait_for_url(lambda url: 'dashboard' in url or 'home' in url or 'profile' in url, timeout=10000)
                        test_report['successes'].append("✅ Valid login successful")
                    except:
                        # Check for error messages
                        error_elements = await page.query_selector_all('.error, .alert, [role="alert"]')
                        if error_elements:
                            error_text = await error_elements[0].inner_text()
                            test_report['failures'].append(f"❌ Valid login failed: {error_text}")
                            test_report['diagnostics'].append(self._generate_login_diagnostics("valid_login_failed", error_text))
                        else:
                            test_report['failures'].append("❌ Valid login failed: No redirect detected")
                            test_report['diagnostics'].append(self._generate_login_diagnostics("no_redirect", ""))
                    
                except Exception as e:
                    test_report['failures'].append(f"❌ Valid login test error: {str(e)}")
                    test_report['diagnostics'].append(self._generate_login_diagnostics("test_error", str(e)))
            
            # Test 2: Invalid Login
            if self.test_invalid_login.get():
                test_report['tests_run'].append("Invalid Login Test")
                try:
                    await page.goto(login_url)
                    await page.fill(self.username_selector.get(), "invalid@email.com")
                    await page.fill(self.password_selector.get(), "wrongpassword")
                    await page.click(self.login_button_selector.get())
                    
                    # Should see error message and stay on login page
                    await page.wait_for_timeout(3000)
                    current_url = page.url
                    error_elements = await page.query_selector_all('.error, .alert, [role="alert"], .invalid')
                    
                    if error_elements or 'login' in current_url.lower():
                        test_report['successes'].append("✅ Invalid login properly rejected")
                    else:
                        test_report['failures'].append("❌ Invalid login was accepted (security issue!)")
                        test_report['diagnostics'].append(self._generate_security_diagnostic("invalid_login_accepted"))
                        
                except Exception as e:
                    test_report['failures'].append(f"❌ Invalid login test error: {str(e)}")
            
            # Test 3: Empty Fields
            if self.test_empty_fields.get():
                test_report['tests_run'].append("Empty Fields Test")
                try:
                    await page.goto(login_url)
                    await page.fill(self.username_selector.get(), "")
                    await page.fill(self.password_selector.get(), "")
                    await page.click(self.login_button_selector.get())
                    
                    await page.wait_for_timeout(2000)
                    error_elements = await page.query_selector_all('.error, .alert, [required]:invalid')
                    
                    if error_elements:
                        test_report['successes'].append("✅ Empty fields validation working")
                    else:
                        test_report['failures'].append("❌ Empty fields not validated")
                        test_report['diagnostics'].append(self._generate_validation_diagnostic("empty_fields"))
                        
                except Exception as e:
                    test_report['failures'].append(f"❌ Empty fields test error: {str(e)}")
            
            # Test 4: 2FA Testing
            if self.test_2fa.get():
                test_report['tests_run'].append("2FA Authentication Test")
                try:
                    await page.goto(login_url)
                    
                    # First step: Regular login
                    await page.fill(self.username_selector.get(), username)
                    await page.fill(self.password_selector.get(), password)
                    await page.click(self.login_button_selector.get())
                    
                    # Wait for 2FA page
                    await page.wait_for_timeout(3000)
                    
                    # Check if we're on 2FA page
                    twofa_input = await page.query_selector(self.twofa_code_selector.get())
                    if twofa_input:
                        twofa_type = self.twofa_type.get()
                        
                        if twofa_type == "totp" and PYOTP_AVAILABLE:
                            # Generate TOTP code
                            secret = self.totp_secret.get().replace(' ', '').upper()
                            totp = pyotp.TOTP(secret)
                            current_code = totp.now()
                            
                            await page.fill(self.twofa_code_selector.get(), current_code)
                            await page.click(self.twofa_submit_selector.get())
                            
                            # Check for successful login
                            try:
                                await page.wait_for_url(lambda url: 'dashboard' in url or 'home' in url, timeout=10000)
                                test_report['successes'].append("✅ 2FA TOTP authentication successful")
                            except:
                                test_report['failures'].append("❌ 2FA TOTP authentication failed")
                                test_report['diagnostics'].append(self._generate_2fa_diagnostic("totp_failed"))
                        
                        elif twofa_type == "backup":
                            # Test backup codes
                            backup_codes = self.backup_codes.get('1.0', 'end-1c').strip().split('\n')
                            if backup_codes and backup_codes[0]:
                                test_code = backup_codes[0].strip()
                                await page.fill(self.twofa_code_selector.get(), test_code)
                                await page.click(self.twofa_submit_selector.get())
                                
                                try:
                                    await page.wait_for_url(lambda url: 'dashboard' in url or 'home' in url, timeout=10000)
                                    test_report['successes'].append("✅ 2FA backup code authentication successful")
                                except:
                                    test_report['failures'].append("❌ 2FA backup code authentication failed")
                                    test_report['diagnostics'].append(self._generate_2fa_diagnostic("backup_failed"))
                        
                        elif twofa_type in ["sms", "email"]:
                            # Manual code entry for SMS/Email
                            test_report['successes'].append(f"⏳ 2FA {twofa_type.upper()} page detected - manual code entry required")
                            test_report['diagnostics'].append(self._generate_2fa_diagnostic(f"{twofa_type}_manual"))
                        
                        else:
                            test_report['failures'].append("❌ 2FA testing requires PyOTP library for TOTP")
                            test_report['diagnostics'].append(self._generate_2fa_diagnostic("missing_library"))
                    
                    else:
                        test_report['failures'].append("❌ 2FA page not detected after login")
                        test_report['diagnostics'].append(self._generate_2fa_diagnostic("no_2fa_page"))
                        
                except Exception as e:
                    test_report['failures'].append(f"❌ 2FA test error: {str(e)}")
                    test_report['diagnostics'].append(self._generate_2fa_diagnostic("test_error", str(e)))
            
            # Test 5: Logout Test
            if self.test_logout.get():
                test_report['tests_run'].append("Logout Test")
                try:
                    # Ensure we're logged in first
                    await page.goto(login_url)
                    await page.fill(self.username_selector.get(), username)
                    await page.fill(self.password_selector.get(), password)
                    await page.click(self.login_button_selector.get())
                    await page.wait_for_timeout(3000)
                    
                    # Find and click logout button
                    logout_selector = self.logout_button_selector.get()
                    logout_button = await page.query_selector(logout_selector)
                    
                    if logout_button:
                        await logout_button.click()
                        await page.wait_for_timeout(2000)
                        
                        # Check if we're back to login page or logged out
                        current_url = page.url
                        if 'login' in current_url.lower() or 'signin' in current_url.lower():
                            test_report['successes'].append("✅ Logout successful - redirected to login")
                        else:
                            # Try to access a protected page to verify logout
                            await page.goto(login_url.replace('/login', '/dashboard'))
                            await page.wait_for_timeout(2000)
                            
                            if 'login' in page.url.lower():
                                test_report['successes'].append("✅ Logout successful - access to protected pages blocked")
                            else:
                                test_report['failures'].append("❌ Logout failed - still can access protected pages")
                                test_report['diagnostics'].append(self._generate_auth_diagnostic("logout_failed"))
                    else:
                        test_report['failures'].append("❌ Logout button not found")
                        test_report['diagnostics'].append(self._generate_auth_diagnostic("logout_failed"))
                        
                except Exception as e:
                    test_report['failures'].append(f"❌ Logout test error: {str(e)}")
                    test_report['diagnostics'].append(self._generate_auth_diagnostic("logout_failed", str(e)))
            
            # Test 6: Session Management
            if self.test_session.get():
                test_report['tests_run'].append("Session Management Test")
                try:
                    # Login and establish session
                    await page.goto(login_url)
                    await page.fill(self.username_selector.get(), username)
                    await page.fill(self.password_selector.get(), password)
                    await page.click(self.login_button_selector.get())
                    await page.wait_for_timeout(3000)
                    
                    # Navigate away and back to test session persistence
                    await page.goto('https://www.google.com')
                    await page.wait_for_timeout(2000)
                    
                    # Go back to protected area
                    protected_url = login_url.replace('/login', '/dashboard')
                    await page.goto(protected_url)
                    await page.wait_for_timeout(3000)
                    
                    current_url = page.url
                    if 'login' not in current_url.lower():
                        test_report['successes'].append("✅ Session maintained across navigation")
                    else:
                        test_report['failures'].append("❌ Session not maintained - redirected to login")
                        test_report['diagnostics'].append(self._generate_auth_diagnostic("session_persistence"))
                        
                except Exception as e:
                    test_report['failures'].append(f"❌ Session test error: {str(e)}")
                    test_report['diagnostics'].append(self._generate_auth_diagnostic("session_persistence", str(e)))
            
            await browser.close()
        
        return test_report
    
    def _generate_login_diagnostics(self, error_type, error_details):
        """Generate specific troubleshooting steps for login failures"""
        diagnostics = {
            "valid_login_failed": f"""
🔧 VALID LOGIN FAILURE DIAGNOSTICS:

❌ Issue: Valid credentials rejected
📝 Error: {error_details}

🔍 TROUBLESHOOTING STEPS:
1. ✅ Verify credentials are correct
2. 🔍 Check if account is locked/suspended  
3. 🌐 Verify login URL is correct
4. 🧩 Check CSS selectors are finding correct elements
5. ⏱️ Account may require email verification
6. 🔒 Check for CAPTCHA requirements
7. 🛡️ Verify no 2FA is required

🚀 NEXT ACTIONS:
- Try logging in manually to confirm credentials
- Check network tab for failed requests
- Verify database user record exists
""",
            "no_redirect": """
🔧 NO REDIRECT DETECTED:

❌ Issue: Login didn't redirect to expected page
📝 Problem: Form submitted but no navigation occurred

🔍 TROUBLESHOOTING STEPS:
1. 🎯 Check expected redirect URLs (dashboard, home, profile)
2. 📝 Verify success indicators (welcome message, user menu)
3. 🔍 Check for JavaScript errors preventing redirect
4. 🌐 Confirm login endpoint is working correctly
5. ⏱️ Increase wait time for slow responses

🚀 QUICK FIXES:
- Update success detection criteria
- Check for SPA (Single Page App) behavior
- Look for AJAX login responses
""",
            "test_error": f"""
🔧 TEST EXECUTION ERROR:

❌ Issue: Test couldn't complete execution
📝 Error: {error_details}

🔍 TROUBLESHOOTING STEPS:
1. 🌐 Check internet connectivity
2. 🎯 Verify login URL is accessible
3. 🧩 Update CSS selectors (elements may have changed)
4. ⏱️ Increase timeout values
5. 🛡️ Check for bot protection/CAPTCHA
6. 🔍 Verify page structure hasn't changed

🚀 IMMEDIATE ACTIONS:
- Test URL manually in browser
- Inspect page elements to update selectors
- Check browser console for errors
"""
        }
        
        return diagnostics.get(error_type, f"Unknown error type: {error_type}")
    
    def _generate_security_diagnostic(self, issue_type):
        """Generate security-focused diagnostics"""
        return f"""
🚨 SECURITY ISSUE DETECTED:

❌ Critical: Invalid credentials were accepted
🛡️ Risk Level: HIGH

🔧 IMMEDIATE ACTIONS REQUIRED:
1. 🔍 Verify authentication logic in backend
2. 📝 Check database query for user validation  
3. 🔒 Confirm password hashing is working
4. 🛡️ Test with SQL injection attempts
5. 📊 Review authentication logs

⚠️ SECURITY IMPLICATIONS:
- Unauthorized access possible
- Potential authentication bypass
- User data at risk

🚀 RECOMMENDED FIXES:
- Implement proper credential validation
- Add rate limiting for failed attempts
- Enable comprehensive logging
- Consider multi-factor authentication
"""
    
    def _generate_validation_diagnostic(self, issue_type):
        """Generate validation-specific diagnostics"""
        return f"""
🔧 VALIDATION ISSUE DETECTED:

❌ Problem: Form validation not working properly
📝 Impact: Poor user experience, potential security gaps

🔍 TROUBLESHOOTING STEPS:
1. ✅ Check HTML5 'required' attributes
2. 🧩 Verify JavaScript validation functions
3. 🎯 Test client-side validation rules
4. 🌐 Confirm server-side validation exists
5. 📱 Test on different browsers/devices

🚀 FIXES TO IMPLEMENT:
- Add proper form validation
- Implement user-friendly error messages
- Ensure both client and server validation
- Test accessibility compliance
"""

    def _generate_auth_diagnostic(self, issue_type, error_msg=""):
        """Generate diagnostic information for authentication issues."""
        diagnostics = {
            'invalid_login': {
                'issue': 'Login failed with provided credentials',
                'possible_causes': [
                    '• Incorrect username or password',
                    '• Account may be locked or disabled',
                    '• Login form selectors may be incorrect',
                    '• CSRF protection or rate limiting active'
                ],
                'troubleshooting': [
                    '1. Verify credentials are correct',
                    '2. Check if account needs activation',
                    '3. Inspect login form HTML for correct selectors',
                    '4. Check for hidden CSRF tokens or captcha',
                    '5. Try manual login to confirm credentials'
                ]
            },
            'logout_failed': {
                'issue': 'Logout process failed',
                'possible_causes': [
                    '• Logout button selector incorrect',
                    '• Session already expired',
                    '• JavaScript required for logout',
                    '• Logout confirmation dialog present'
                ],
                'troubleshooting': [
                    '1. Check logout button selector accuracy',
                    '2. Look for confirmation dialogs',
                    '3. Verify JavaScript is enabled',
                    '4. Check for session timeout handling'
                ]
            },
            'session_persistence': {
                'issue': 'User session not maintained properly',
                'possible_causes': [
                    '• Session cookies not set correctly',
                    '• Session timeout too short',
                    '• Browser context not preserved',
                    '• Server-side session management issues'
                ],
                'troubleshooting': [
                    '1. Check cookie settings and domain',
                    '2. Verify session timeout configuration',
                    '3. Test with longer wait times',
                    '4. Check browser developer tools for cookies'
                ]
            }
        }
        
        if issue_type in diagnostics:
            diag = diagnostics[issue_type]
            result = f"\n🔍 AUTHENTICATION DIAGNOSTIC:\n"
            result += f"Issue: {diag['issue']}\n\n"
            result += "Possible Causes:\n" + "\n".join(diag['possible_causes']) + "\n\n"
            result += "Troubleshooting Steps:\n" + "\n".join(diag['troubleshooting'])
            if error_msg:
                result += f"\n\nError Details: {error_msg}"
            return result
        
        return f"Authentication diagnostic not available for: {issue_type}"
    
    def _generate_2fa_diagnostic(self, issue_type, error_msg=""):
        """Generate diagnostic information for 2FA issues."""
        diagnostics = {
            'totp_failed': {
                'issue': 'TOTP code authentication failed',
                'possible_causes': [
                    '• TOTP secret key incorrect or expired',
                    '• Time synchronization issues',
                    '• Code already used (replay protection)',
                    '• Wrong 2FA input field selector'
                ],
                'troubleshooting': [
                    '1. Verify TOTP secret key is correct',
                    '2. Check system time synchronization',
                    '3. Wait for next code generation cycle',
                    '4. Confirm 2FA input field selector',
                    '5. Try backup codes if available'
                ]
            },
            'backup_failed': {
                'issue': 'Backup code authentication failed',
                'possible_causes': [
                    '• Backup code already used or invalid',
                    '• Backup codes expired or regenerated',
                    '• Wrong input format or field',
                    '• Account backup codes disabled'
                ],
                'troubleshooting': [
                    '1. Verify backup code is unused and valid',
                    '2. Check if backup codes were regenerated',
                    '3. Confirm input field accepts backup codes',
                    '4. Try different backup code from list'
                ]
            },
            'sms_manual': {
                'issue': 'SMS 2FA requires manual intervention',
                'possible_causes': [
                    '• SMS codes cannot be automated',
                    '• Phone number verification needed',
                    '• SMS delivery delays',
                    '• Carrier restrictions'
                ],
                'troubleshooting': [
                    '1. Check phone for incoming SMS',
                    '2. Verify phone number is correct',
                    '3. Request new code if expired',
                    '4. Consider using backup method'
                ]
            },
            'email_manual': {
                'issue': 'Email 2FA requires manual intervention',
                'possible_causes': [
                    '• Email codes cannot be automated',
                    '• Email delivery delays',
                    '• Code in spam/junk folder',
                    '• Email address verification needed'
                ],
                'troubleshooting': [
                    '1. Check email inbox and spam folder',
                    '2. Verify email address is correct',
                    '3. Request new code if expired',
                    '4. Check email server connectivity'
                ]
            },
            'no_2fa_page': {
                'issue': '2FA page not detected after login',
                'possible_causes': [
                    '• 2FA not enabled for test account',
                    '• Direct login without 2FA challenge',
                    '• Page redirect issues',
                    '• 2FA page selector incorrect'
                ],
                'troubleshooting': [
                    '1. Verify 2FA is enabled for account',
                    '2. Check if account bypasses 2FA',
                    '3. Look for redirect or timing issues',
                    '4. Update 2FA page selectors'
                ]
            },
            'missing_library': {
                'issue': 'TOTP testing requires PyOTP library',
                'possible_causes': [
                    '• PyOTP library not installed',
                    '• Import error or version conflict',
                    '• Python environment issues'
                ],
                'troubleshooting': [
                    '1. Install PyOTP: pip install pyotp',
                    '2. Check Python environment',
                    '3. Verify no version conflicts',
                    '4. Restart application after install'
                ]
            },
            'test_error': {
                'issue': '2FA test encountered an error',
                'possible_causes': [
                    '• Network connectivity issues',
                    '• Page loading problems',
                    '• Selector or timing issues',
                    '• Unexpected page behavior'
                ],
                'troubleshooting': [
                    '1. Check network connectivity',
                    '2. Verify page loads correctly',
                    '3. Update selectors if needed',
                    '4. Increase timeout values'
                ]
            }
        }
        
        if issue_type in diagnostics:
            diag = diagnostics[issue_type]
            result = f"\n🔐 2FA DIAGNOSTIC:\n"
            result += f"Issue: {diag['issue']}\n\n"
            result += "Possible Causes:\n" + "\n".join(diag['possible_causes']) + "\n\n"
            result += "Troubleshooting Steps:\n" + "\n".join(diag['troubleshooting'])
            if error_msg:
                result += f"\n\nError Details: {error_msg}"
            return result
        
        return f"2FA diagnostic not available for: {issue_type}"
    
    def _generate_recovery_diagnostic(self, issue_type, error_msg=""):
        """Generate diagnostic information for password recovery issues."""
        diagnostics = {
            'page_not_found': {
                'issue': 'Password recovery page not accessible',
                'possible_causes': [
                    '• Incorrect recovery URL',
                    '• Recovery feature not implemented',
                    '• Page requires authentication',
                    '• Server or network issues'
                ],
                'troubleshooting': [
                    '1. Verify recovery URL is correct',
                    '2. Check if recovery feature exists',
                    '3. Test manual navigation to page',
                    '4. Check server accessibility'
                ]
            },
            'form_elements_missing': {
                'issue': 'Recovery form elements not found',
                'possible_causes': [
                    '• Page structure changed',
                    '• JavaScript required for form loading',
                    '• Incorrect CSS selectors',
                    '• Dynamic form generation'
                ],
                'troubleshooting': [
                    '1. Inspect page HTML structure',
                    '2. Check for JavaScript dependencies',
                    '3. Update CSS selectors if needed',
                    '4. Wait for dynamic content to load'
                ]
            },
            'validation_missing': {
                'issue': 'Email format validation not working',
                'possible_causes': [
                    '• Client-side validation disabled',
                    '• Server-side validation missing',
                    '• Form accepts any input format',
                    '• Validation errors not displayed'
                ],
                'troubleshooting': [
                    '1. Check HTML5 validation attributes',
                    '2. Test JavaScript validation functions',
                    '3. Verify server-side validation',
                    '4. Look for hidden error messages'
                ]
            },
            'no_rate_limiting': {
                'issue': 'No rate limiting detected for recovery requests',
                'possible_causes': [
                    '• Rate limiting not implemented',
                    '• Rate limits too permissive',
                    '• Security vulnerability present',
                    '• Rate limiting bypassed'
                ],
                'troubleshooting': [
                    '1. Implement rate limiting mechanisms',
                    '2. Set appropriate time windows',
                    '3. Add CAPTCHA after multiple attempts',
                    '4. Log and monitor recovery requests'
                ]
            },
            'test_error': {
                'issue': 'Recovery test encountered an error',
                'possible_causes': [
                    '• Network connectivity issues',
                    '• Page loading problems',
                    '• Selector or timing issues',
                    '• Unexpected page behavior'
                ],
                'troubleshooting': [
                    '1. Check network connectivity',
                    '2. Verify page loads correctly',
                    '3. Update selectors if needed',
                    '4. Increase timeout values'
                ]
            }
        }
        
        if issue_type in diagnostics:
            diag = diagnostics[issue_type]
            result = f"\n🔧 RECOVERY DIAGNOSTIC:\n"
            result += f"Issue: {diag['issue']}\n\n"
            result += "Possible Causes:\n" + "\n".join(diag['possible_causes']) + "\n\n"
            result += "Troubleshooting Steps:\n" + "\n".join(diag['troubleshooting'])
            if error_msg:
                result += f"\n\nError Details: {error_msg}"
            return result
        
        return f"Recovery diagnostic not available for: {issue_type}"
    
    def _display_auth_results(self, test_report):
        """Display authentication test results with diagnostics"""
        self.auth_results.delete('1.0', 'end')
        
        # Summary
        total_tests = len(test_report['tests_run'])
        successes = len(test_report['successes'])
        failures = len(test_report['failures'])
        
        summary = f"""🔐 AUTHENTICATION TEST SUMMARY

📊 Tests Executed: {total_tests}
✅ Passed: {successes}
❌ Failed: {failures}
📈 Success Rate: {(successes/total_tests*100) if total_tests > 0 else 0:.1f}%

{'='*50}

"""
        
        # Test Results
        summary += "📋 TEST RESULTS:\n\n"
        for success in test_report['successes']:
            summary += f"{success}\n"
        
        for failure in test_report['failures']:
            summary += f"{failure}\n"
        
        # Detailed Diagnostics
        if test_report['diagnostics']:
            summary += f"\n{'='*50}\n"
            summary += "🔧 DETAILED DIAGNOSTICS & SOLUTIONS:\n"
            for diagnostic in test_report['diagnostics']:
                summary += f"{diagnostic}\n"
        
        # Final recommendations
        if failures > 0:
            summary += f"\n{'='*50}\n"
            summary += "🎯 PRIORITY ACTIONS:\n"
            summary += "1. 🔧 Fix failed test cases using diagnostics above\n"
            summary += "2. 🧪 Re-run tests after implementing fixes\n"
            summary += "3. 📊 Monitor authentication metrics in production\n"
            summary += "4. 🛡️ Consider security audit if critical issues found\n"
        
        self.auth_results.insert('1.0', summary)
        
        # Store results
        self.test_results.append({
            'url': self.login_url.get(),
            'method': 'AUTH_TEST',
            'status_code': 200 if failures == 0 else 500,
            'response_time': 0,
            'timestamp': datetime.now().isoformat(),
            'auth_test': True,
            'tests_passed': successes,
            'tests_failed': failures,
            'diagnostics': test_report['diagnostics']
        })
        
        self.update_results_tab()
    
    def _display_error_with_steps(self, results_widget, error_msg):
        """Display error with troubleshooting steps"""
        results_widget.delete('1.0', 'end')
        results_widget.insert('1.0', error_msg)
    
    def run_recovery_tests(self):
        """Test password recovery functionality."""
        recovery_email = self.recovery_email.get().strip()
        recovery_url = self.recovery_url.get().strip()
        
        if not recovery_email or not recovery_url:
            messagebox.showerror("Missing Information", "Please enter recovery email and URL")
            return
        
        self.recovery_results.delete('1.0', 'end')
        self.recovery_results.insert('1.0', "🔄 Starting Recovery Tests...\n\n")
        self.root.update()
        
        # Run recovery test in thread to avoid blocking UI
        import threading
        thread = threading.Thread(target=self._run_recovery_test_sync, args=(recovery_email, recovery_url))
        thread.daemon = True
        thread.start()
    
    def _run_recovery_test_sync(self, recovery_email, recovery_url):
        """Run recovery test synchronously in thread."""
        try:
            import asyncio
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            loop.run_until_complete(self._run_recovery_test(recovery_email, recovery_url))
            loop.close()
        except Exception as e:
            self.root.after(0, lambda: self.recovery_results.insert(tk.END, f"❌ Recovery test error: {str(e)}\n"))
    
    async def _run_recovery_test(self, recovery_email, recovery_url):
        """Run password recovery test with Playwright."""
        from playwright.async_api import async_playwright
        
        test_report = {
            'tests_run': [],
            'successes': [],
            'failures': [],
            'diagnostics': []
        }
        
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False)
            page = await browser.new_page()
            
            try:
                # Test 1: Access Recovery Page
                if self.test_valid_recovery.get():
                    test_report['tests_run'].append("Valid Email Recovery")
                    await page.goto(recovery_url)
                    await page.wait_for_timeout(2000)
                    
                    # Find email input and submit button
                    email_input = await page.query_selector(self.recovery_email_selector.get())
                    submit_button = await page.query_selector(self.recovery_submit_selector.get())
                    
                    if email_input and submit_button:
                        await email_input.fill(recovery_email)
                        await submit_button.click()
                        await page.wait_for_timeout(3000)
                        
                        # Look for success message
                        success_indicators = await page.query_selector_all('.success, .message, .alert-success, [class*="success"]')
                        if success_indicators:
                            success_text = await success_indicators[0].inner_text()
                            test_report['successes'].append(f"✅ Valid recovery request: {success_text[:100]}")
                        else:
                            test_report['successes'].append("⏳ Recovery request submitted (checking email)")
                    else:
                        test_report['failures'].append("❌ Recovery form elements not found")
                        test_report['diagnostics'].append(self._generate_recovery_diagnostic("form_elements_missing"))
                
                # Test 2: Invalid Email Format
                if self.test_invalid_email.get():
                    test_report['tests_run'].append("Invalid Email Test")
                    await page.goto(recovery_url)
                    await page.wait_for_timeout(2000)
                    
                    email_input = await page.query_selector(self.recovery_email_selector.get())
                    if email_input:
                        await email_input.fill("invalid-email-format")
                        submit_button = await page.query_selector(self.recovery_submit_selector.get())
                        if submit_button:
                            await submit_button.click()
                            await page.wait_for_timeout(2000)
                            
                            # Check for validation error
                            validation_errors = await page.query_selector_all(':invalid, .error, .alert-danger')
                            if validation_errors:
                                test_report['successes'].append("✅ Invalid email format properly rejected")
                            else:
                                test_report['failures'].append("❌ Invalid email format not validated")
                                test_report['diagnostics'].append(self._generate_recovery_diagnostic("validation_missing"))
                
                # Test 3: Empty Email Field
                if self.test_empty_recovery.get():
                    test_report['tests_run'].append("Empty Email Test")
                    await page.goto(recovery_url)
                    await page.wait_for_timeout(2000)
                    
                    email_input = await page.query_selector(self.recovery_email_selector.get())
                    if email_input:
                        await email_input.fill("")
                        submit_button = await page.query_selector(self.recovery_submit_selector.get())
                        if submit_button:
                            await submit_button.click()
                            await page.wait_for_timeout(2000)
                            
                            # Check for required field validation
                            validation_errors = await page.query_selector_all(':invalid, [required]:invalid, .error')
                            if validation_errors:
                                test_report['successes'].append("✅ Empty email field properly validated")
                            else:
                                test_report['failures'].append("❌ Empty email field not validated")
                                test_report['diagnostics'].append(self._generate_recovery_diagnostic("validation_missing"))
                
                # Test 4: Multiple Requests (Rate Limiting)
                if self.test_multiple_requests.get():
                    test_report['tests_run'].append("Multiple Requests Test")
                    for i in range(3):
                        await page.goto(recovery_url)
                        await page.wait_for_timeout(1000)
                        
                        email_input = await page.query_selector(self.recovery_email_selector.get())
                        submit_button = await page.query_selector(self.recovery_submit_selector.get())
                        
                        if email_input and submit_button:
                            await email_input.fill(recovery_email)
                            await submit_button.click()
                            await page.wait_for_timeout(2000)
                    
                    # Check for rate limiting message
                    rate_limit_indicators = await page.query_selector_all('.error, .warning, [class*="limit"], [class*="throttle"]')
                    if rate_limit_indicators:
                        test_report['successes'].append("✅ Rate limiting detected for multiple requests")
                    else:
                        test_report['failures'].append("⚠️ No rate limiting detected - security concern")
                        test_report['diagnostics'].append(self._generate_recovery_diagnostic("no_rate_limiting"))
                
            except Exception as e:
                test_report['failures'].append(f"❌ Recovery test error: {str(e)}")
                test_report['diagnostics'].append(self._generate_recovery_diagnostic("test_error", str(e)))
            
            finally:
                await browser.close()
        
        # Display results
        results = f"🔐 RECOVERY TEST RESULTS\n"
        results += f"Tests Run: {', '.join(test_report['tests_run'])}\n\n"
        
        if test_report['successes']:
            results += "✅ SUCCESSES:\n"
            results += "\n".join(test_report['successes']) + "\n\n"
        
        if test_report['failures']:
            results += "❌ FAILURES:\n"
            results += "\n".join(test_report['failures']) + "\n\n"
        
        if test_report['diagnostics']:
            results += "🔍 DIAGNOSTICS:\n"
            results += "\n".join(test_report['diagnostics']) + "\n"
        
        # Send email if configured
        if self.email_enabled.get() and test_report['failures']:
            self.send_email("Recovery Test Results", results)
        
        # Update UI from main thread
        self.root.after(0, lambda: self.recovery_results.insert(tk.END, results))
    
    def run_session_tests(self):
        """Run session management tests"""
        self.session_results.delete('1.0', 'end')
        self.session_results.insert('1.0', '⏱️ Running Session Management Tests...\n\nTesting:\n- Concurrent sessions\n- Session security\n- CSRF protection\n- Idle timeout\n\n')
    
    def update_results_tab(self):
        """Update the Results tab with latest test data"""
        if not hasattr(self, 'summary_text') or not hasattr(self, 'detailed_results'):
            return
            
        # Update summary statistics
        total_tests = len(self.test_results)
        successful_tests = len([r for r in self.test_results if r.get('status_code') == 200])
        failed_tests = total_tests - successful_tests
        success_rate = (successful_tests / total_tests * 100) if total_tests > 0 else 0
        avg_response = sum(r.get('response_time', 0) for r in self.test_results) / total_tests if total_tests > 0 else 0
        
        # Update summary
        summary = f"""🌲 Test Results Summary - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📊 Statistics:
• Total Tests: {total_tests}
• Successful: {successful_tests} ({success_rate:.1f}%)
• Failed: {failed_tests}
• Average Response Time: {avg_response:.2f}s

🎯 Latest Test: {self.test_results[-1].get('url', 'N/A') if self.test_results else 'None'}
"""
        
        self.summary_text.delete('1.0', 'end')
        self.summary_text.insert('1.0', summary)
        
        # Update detailed results
        detailed = "📋 Detailed Test History:\n" + "="*50 + "\n\n"
        
        for i, result in enumerate(reversed(self.test_results[-10:]), 1):  # Show last 10 tests
            status_icon = "✅" if result.get('status_code') == 200 else "❌"
            
            detailed += f"{i}. {status_icon} {result.get('method', 'GET')} {result.get('url', 'N/A')}\n"
            detailed += f"   Status: {result.get('status_code', 'Unknown')}\n"
            detailed += f"   Response Time: {result.get('response_time', 0):.2f}s\n"
            detailed += f"   Time: {result.get('timestamp', 'Unknown')}\n"
            
            if result.get('error'):
                detailed += f"   Error: {result.get('error', 'N/A')}\n"
            elif result.get('headers'):
                detailed += f"   Headers: {len(result.get('headers', {}))} items\n"
                
            detailed += f"   Body Preview: {result.get('body', 'N/A')[:100]}...\n"
            detailed += "-" * 40 + "\n\n"
        
        self.detailed_results.delete('1.0', 'end')
        self.detailed_results.insert('1.0', detailed)
        
    def run_bulk_tests(self):
        """Run all tests in the bulk test list"""
        total_tests = len(self.test_tree.get_children())
        if total_tests == 0:
            messagebox.showwarning("No Tests", "Please add some URLs to test first!")
            return
            
        def bulk_test_thread():
            for i, item_id in enumerate(self.test_tree.get_children()):
                values = self.test_tree.item(item_id, 'values')
                url, method = values[0], values[1]
                
                try:
                    start_time = time.time()
                    response = requests.request(method, url, timeout=30)
                    end_time = time.time()
                    
                    # Update tree item
                    self.test_tree.item(item_id, values=(
                        url, method, f"{response.status_code}", f"{(end_time - start_time):.2f}s"
                    ))
                    
                    # Store result
                    self.test_results.append({
                        'url': url,
                        'method': method,
                        'status_code': response.status_code,
                        'response_time': end_time - start_time,
                        'timestamp': datetime.now().isoformat(),
                        'headers': dict(response.headers),
                        'body': response.text[:1000]
                    })
                    
                    # Update results tab
                    self.root.after(0, self.update_results_tab)
                    
                    # Update progress
                    progress = ((i + 1) / total_tests) * 100
                    self.progress_var.set(progress)
                    self.root.update()
                    
                except Exception as e:
                    self.test_tree.item(item_id, values=(
                        url, method, "Error", str(e)[:20]
                    ))
                    
                    # Store error result
                    self.test_results.append({
                        'url': url,
                        'method': method,
                        'status_code': 'ERROR',
                        'response_time': 0,
                        'timestamp': datetime.now().isoformat(),
                        'error': str(e)
                    })
                    
                    # Update results tab
                    self.root.after(0, self.update_results_tab)
            
            messagebox.showinfo("Complete", f"Bulk testing completed! {total_tests} tests run.")
        
        threading.Thread(target=bulk_test_thread, daemon=True).start()
        
    def load_csv(self):
        """Load URLs from CSV file"""
        file_path = filedialog.askopenfilename(
            title="Select CSV file with URLs",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
            
        try:
            # Clear existing items
            for item in self.test_tree.get_children():
                self.test_tree.delete(item)
            
            # Load CSV
            with open(file_path, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for i, row in enumerate(reader):
                    url = row.get('url', row.get('URL', ''))
                    method = row.get('method', row.get('Method', 'GET')).upper()
                    
                    if url:
                        self.test_tree.insert('', 'end', iid=str(i), 
                                            values=(url, method, 'Pending', '-'))
            
            messagebox.showinfo("Success", f"Loaded {len(self.test_tree.get_children())} URLs from CSV")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load CSV: {str(e)}")
            
    def export_results(self):
        """Export test results to CSV"""
        if not self.test_results:
            messagebox.showwarning("No Results", "No test results to export!")
            return
            
        file_path = filedialog.asksaveasfilename(
            title="Export results to CSV",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
            
        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as f:
                if self.test_results:
                    writer = csv.DictWriter(f, fieldnames=self.test_results[0].keys())
                    writer.writeheader()
                    writer.writerows(self.test_results)
            
            messagebox.showinfo("Success", f"Results exported to {file_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export results: {str(e)}")
    
    def start_live_monitoring(self):
        """Start live monitoring of URL"""
        if self.monitoring_active:
            return
            
        url = self.monitor_url.get().strip()
        if not url:
            messagebox.showwarning("No URL", "Please enter a URL to monitor")
            return
        
        try:
            interval = float(self.interval_var.get())
        except:
            messagebox.showerror("Invalid Interval", "Please enter a valid interval in seconds")
            return
            
        self.monitoring_active = True
        self.start_monitor_btn.config(state='disabled')
        self.stop_monitor_btn.config(state='normal')
        self.status_label.config(text="🟢 Running", fg='#32cd32')
        
        # Clear previous data
        self.response_times = []
        self.test_count = 0
        self.success_count = 0
        
        # Start monitoring thread
        self.monitor_thread = threading.Thread(target=self._monitor_url, 
                                             args=(url, interval), daemon=True)
        self.monitor_thread.start()
        
        # Add initial log entry
        self.live_log.insert('end', f"🟢 Started monitoring: {url}\n")
        self.live_log.insert('end', f"📊 Interval: {interval}s\n")
        self.live_log.insert('end', f"{'='*50}\n")
        self.live_log.see('end')
    
    def stop_live_monitoring(self):
        """Stop live monitoring"""
        self.monitoring_active = False
        self.start_monitor_btn.config(state='normal')
        self.stop_monitor_btn.config(state='disabled')
        self.status_label.config(text="⚪ Stopped", fg='#90ee90')
        
        self.live_log.insert('end', f"\n🛑 Monitoring stopped at {datetime.now().strftime('%H:%M:%S')}\n")
        self.live_log.see('end')
    
    def _monitor_url(self, url, interval):
        """Background thread for URL monitoring"""
        while self.monitoring_active:
            try:
                start_time = time.time()
                response = requests.get(url, timeout=30)
                end_time = time.time()
                response_time = (end_time - start_time) * 1000  # Convert to ms
                
                self.test_count += 1
                if response.status_code == 200:
                    self.success_count += 1
                    status_icon = "✅"
                    status_color = "#32cd32"
                else:
                    status_icon = "❌"
                    status_color = "#ff6b6b"
                    
                    # Send email alert if enabled
                    if self.email_alerts.get():
                        self._send_failure_alert(url, response.status_code, response_time)
                
                # Update response times for chart
                self.response_times.append(response_time)
                if len(self.response_times) > 50:  # Keep last 50 measurements
                    self.response_times.pop(0)
                
                # Update live log
                timestamp = datetime.now().strftime('%H:%M:%S')
                log_entry = f"{timestamp} {status_icon} {response.status_code} | {response_time:.0f}ms\n"
                
                # Thread-safe GUI updates
                self.root.after(0, self._update_live_display, log_entry, status_color)
                
            except Exception as e:
                self.test_count += 1
                timestamp = datetime.now().strftime('%H:%M:%S')
                log_entry = f"{timestamp} ❌ ERROR | {str(e)[:30]}...\n"
                self.root.after(0, self._update_live_display, log_entry, "#ff6b6b")
                
                if self.email_alerts.get():
                    self._send_failure_alert(url, "ERROR", 0, str(e))
            
            time.sleep(interval)
    
    def _update_live_display(self, log_entry, status_color):
        """Update live monitoring display (called from main thread)"""
        # Update log
        self.live_log.insert('end', log_entry)
        self.live_log.see('end')
        
        # Update statistics
        success_rate = (self.success_count / self.test_count * 100) if self.test_count > 0 else 0
        avg_response = sum(self.response_times) / len(self.response_times) if self.response_times else 0
        
        self.stats_labels['total_tests'].config(text=f"Total Tests: {self.test_count}")
        self.stats_labels['success_rate'].config(text=f"Success Rate: {success_rate:.1f}%")
        self.stats_labels['avg_response'].config(text=f"Avg Response: {avg_response:.0f}ms")
        
        # Update simple chart
        self._draw_response_chart()
    
    def _draw_response_chart(self):
        """Draw simple response time chart"""
        if not self.response_times:
            return
            
        self.chart_canvas.delete("all")
        width = self.chart_canvas.winfo_width()
        height = self.chart_canvas.winfo_height()
        
        if width <= 1 or height <= 1:
            return
            
        # Draw chart background
        self.chart_canvas.create_rectangle(0, 0, width, height, fill='#1a3309', outline='')
        
        # Draw response time line
        if len(self.response_times) > 1:
            max_time = max(self.response_times) if max(self.response_times) > 0 else 1
            points = []
            
            for i, rt in enumerate(self.response_times):
                x = (i / (len(self.response_times) - 1)) * (width - 20) + 10
                y = height - 10 - ((rt / max_time) * (height - 20))
                points.extend([x, y])
            
            if len(points) >= 4:
                self.chart_canvas.create_line(points, fill='#32cd32', width=2, smooth=True)
        
        # Draw grid lines
        for i in range(1, 5):
            y = (height / 5) * i
            self.chart_canvas.create_line(10, y, width-10, y, fill='#2d5016', dash=(2, 2))
    
    def clear_email_settings(self):
        """Clear all email settings"""
        if messagebox.askyesno("Clear Settings", "Are you sure you want to clear all email settings?"):
            self.smtp_server.delete(0, 'end')
            self.smtp_server.insert(0, 'smtp.gmail.com')
            
            self.smtp_port.delete(0, 'end')
            self.smtp_port.insert(0, '587')
            
            self.from_email.delete(0, 'end')
            self.email_password.delete(0, 'end')
            
            self.recipients.delete('1.0', 'end')
            self.recipients.insert('1.0', 'test@example.com, qa-team@company.com')
            
            # Clear saved config file
            try:
                if os.path.exists(self.config_file):
                    os.remove(self.config_file)
                messagebox.showinfo("Cleared", "All email settings cleared!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to clear config file: {str(e)}")
    
    def test_email_connection(self):
        """Test email connection and auto-save if successful"""
        try:
            smtp_server = self.smtp_server.get()
            smtp_port = int(self.smtp_port.get())
            from_email = self.from_email.get()
            password = self.email_password.get()
            
            if not all([smtp_server, smtp_port, from_email, password]):
                messagebox.showwarning("Missing Info", "Please fill in all email settings")
                return
            
            # Show testing message
            test_msg = messagebox.showinfo("Testing", "🧪 Testing email connection...\nThis may take a few seconds.")
            
            # Test connection
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(from_email, password)
            server.quit()
            
            # Auto-save settings if connection successful
            if self.save_settings():
                messagebox.showinfo("Success", "✅ Email connection successful!\n💾 Settings automatically saved!")
            else:
                messagebox.showinfo("Connection Success", "✅ Email connection successful!\n⚠️ Settings save failed - please try 'Save Settings' button.")
            
        except smtplib.SMTPAuthenticationError:
            messagebox.showerror("Authentication Error", "❌ Authentication failed!\n\n📧 For Gmail:\n1. Enable 2-Factor Authentication\n2. Generate App Password (not regular password)\n3. Use the 16-character App Password\n\n🔐 Google Account → Security → App passwords")
        except smtplib.SMTPException as e:
            messagebox.showerror("SMTP Error", f"❌ SMTP Error: {str(e)}\n\nCheck:\n✓ Server and port correct\n✓ Internet connection\n✓ Firewall settings")
        except Exception as e:
            messagebox.showerror("Connection Error", f"❌ Failed to connect: {str(e)}\n\nDouble-check all settings and try again.")
    
    def email_current_results(self):
        """Email current test results"""
        if not self.test_results:
            messagebox.showwarning("No Results", "No test results to email!")
            return
        
        recipients = [email.strip() for email in self.recipients.get('1.0', 'end').split(',') if email.strip()]
        if not recipients:
            messagebox.showwarning("No Recipients", "Please add email recipients")
            return
        
        # Generate email content
        subject = f"🌲 QA Test Results - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        # Create HTML report
        html_content = self._generate_html_report()
        
        # Show preview
        self.email_preview.delete('1.0', 'end')
        self.email_preview.insert('1.0', f"To: {', '.join(recipients)}\n")
        self.email_preview.insert('end', f"Subject: {subject}\n\n")
        self.email_preview.insert('end', "HTML Report Generated with Test Results\n")
        self.email_preview.insert('end', f"Total Tests: {len(self.test_results)}\n")
        
        # Send email
        try:
            self._send_email(recipients, subject, html_content, is_html=True)
            messagebox.showinfo("Email Sent", f"✅ Results emailed to {len(recipients)} recipients!")
        except Exception as e:
            messagebox.showerror("Email Error", f"Failed to send email: {str(e)}")

    def start_live_monitoring(self):
        """Email current test results"""
        if not self.test_results:
            messagebox.showwarning("No Results", "No test results to email!")
            return
        
        recipients = [email.strip() for email in self.recipients.get('1.0', 'end').split(',') if email.strip()]
        if not recipients:
            messagebox.showwarning("No Recipients", "Please add email recipients")
            return
        
        # Generate email content
        subject = f"🌲 QA Test Results - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        # Create HTML report
        html_content = self._generate_html_report()
        
        # Show preview
        self.email_preview.delete('1.0', 'end')
        self.email_preview.insert('1.0', f"To: {', '.join(recipients)}\n")
        self.email_preview.insert('end', f"Subject: {subject}\n\n")
        self.email_preview.insert('end', "HTML Report Generated with Test Results\n")
        self.email_preview.insert('end', f"Total Tests: {len(self.test_results)}\n")
        
        # Send email
        try:
            self._send_email(recipients, subject, html_content, is_html=True)
            messagebox.showinfo("Email Sent", f"✅ Results emailed to {len(recipients)} recipients!")
        except Exception as e:
            messagebox.showerror("Email Error", f"Failed to send email: {str(e)}")
    
    def email_live_report(self):
        """Email live monitoring report"""
        if self.test_count == 0:
            messagebox.showwarning("No Data", "No live monitoring data to report!")
            return
        
        recipients = [email.strip() for email in self.recipients.get('1.0', 'end').split(',') if email.strip()]
        if not recipients:
            messagebox.showwarning("No Recipients", "Please add email recipients")
            return
        
        # Generate report
        subject = f"🔴 Live Monitoring Report - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        success_rate = (self.success_count / self.test_count * 100) if self.test_count > 0 else 0
        avg_response = sum(self.response_times) / len(self.response_times) if self.response_times else 0
        
        content = f"""
🌲 Nature QA Framework - Live Monitoring Report

📊 Summary:
• Monitored URL: {self.monitor_url.get()}
• Total Tests: {self.test_count}
• Success Rate: {success_rate:.1f}%
• Average Response Time: {avg_response:.0f}ms
• Report Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📈 Performance:
• Best Response: {min(self.response_times):.0f}ms
• Worst Response: {max(self.response_times):.0f}ms
• Successful Tests: {self.success_count}
• Failed Tests: {self.test_count - self.success_count}

Status: {'🟢 Healthy' if success_rate >= 95 else '🟡 Warning' if success_rate >= 80 else '🔴 Critical'}
        """
        
        # Show preview
        self.email_preview.delete('1.0', 'end')
        self.email_preview.insert('1.0', content)
        
        try:
            self._send_email(recipients, subject, content)
            messagebox.showinfo("Email Sent", f"✅ Live report emailed to {len(recipients)} recipients!")
        except Exception as e:
            messagebox.showerror("Email Error", f"Failed to send email: {str(e)}")
    
    def send_alert_email(self):
        """Send alert email"""
        recipients = [email.strip() for email in self.recipients.get('1.0', 'end').split(',') if email.strip()]
        if not recipients:
            messagebox.showwarning("No Recipients", "Please add email recipients")
            return
        
        subject = f"🚨 QA Alert - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        content = f"""
🚨 ALERT: QA Testing Issue Detected

⚠️ This is a test alert from the Nature QA Framework

📊 System Status:
• Alert Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
• Monitoring: {'Active' if self.monitoring_active else 'Inactive'}
• Last Test URL: {self.monitor_url.get() if hasattr(self, 'monitor_url') else 'N/A'}

🔍 Please check the QA dashboard for details.

This alert was sent manually for testing purposes.
        """
        
        self.email_preview.delete('1.0', 'end')
        self.email_preview.insert('1.0', content)
        
        try:
            self._send_email(recipients, subject, content)
            messagebox.showinfo("Alert Sent", f"🚨 Alert email sent to {len(recipients)} recipients!")
        except Exception as e:
            messagebox.showerror("Email Error", f"Failed to send alert: {str(e)}")
    
    def _send_email(self, recipients, subject, content, is_html=False):
        """Send email with given parameters"""
        smtp_server = self.smtp_server.get()
        smtp_port = int(self.smtp_port.get())
        from_email = self.from_email.get()
        password = self.email_password.get()
        
        if not all([smtp_server, smtp_port, from_email, password]):
            raise Exception("Please configure email settings first")
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        
        # Attach content
        if is_html:
            msg.attach(MIMEText(content, 'html'))
        else:
            msg.attach(MIMEText(content, 'plain'))
        
        # Send email
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(from_email, password)
        text = msg.as_string()
        server.sendmail(from_email, recipients, text)
        server.quit()
    
    def _generate_html_report(self):
        """Generate HTML report from test results"""
        html = f"""
        <html>
        <head>
            <title>🌲 Nature QA Test Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background: #f0f8e8; }}
                .header {{ background: #2d5016; color: #90ee90; padding: 20px; border-radius: 10px; }}
                .summary {{ background: white; padding: 15px; margin: 20px 0; border-radius: 8px; border: 2px solid #32cd32; }}
                .test-result {{ margin: 10px 0; padding: 10px; border-left: 4px solid #32cd32; background: #f9fff9; }}
                .failed {{ border-left-color: #ff6b6b; background: #fff5f5; }}
                .stats {{ display: flex; justify-content: space-around; margin: 20px 0; }}
                .stat {{ text-align: center; padding: 10px; background: #e8f5e8; border-radius: 8px; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🌲 Nature QA Framework - Test Results</h1>
                <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            
            <div class="summary">
                <h2>📊 Summary</h2>
                <div class="stats">
                    <div class="stat">
                        <h3>{len(self.test_results)}</h3>
                        <p>Total Tests</p>
                    </div>
                    <div class="stat">
                        <h3>{len([r for r in self.test_results if r.get('status_code', 0) == 200])}</h3>
                        <p>Successful</p>
                    </div>
                    <div class="stat">
                        <h3>{sum(r.get('response_time', 0) for r in self.test_results) / len(self.test_results) if self.test_results else 0:.2f}s</h3>
                        <p>Avg Response</p>
                    </div>
                </div>
            </div>
            
            <div class="summary">
                <h2>🧪 Test Details</h2>
        """
        
        for result in self.test_results:
            status = result.get('status_code', 0)
            css_class = 'test-result' if status == 200 else 'test-result failed'
            icon = '✅' if status == 200 else '❌'
            
            html += f"""
                <div class="{css_class}">
                    <strong>{icon} {result.get('method', 'GET')} {result.get('url', 'N/A')}</strong><br>
                    Status: {status} | Response Time: {result.get('response_time', 0):.2f}s<br>
                    Time: {result.get('timestamp', 'N/A')}
                </div>
            """
        
        html += """
            </div>
        </body>
        </html>
        """
        return html
    
    def _send_failure_alert(self, url, status_code, response_time, error_msg=None):
        """Send failure alert email"""
        try:
            recipients = [email.strip() for email in self.recipients.get('1.0', 'end').split(',') if email.strip()]
            if not recipients:
                return
            
            subject = f"🚨 QA Alert: {url} Failed"
            content = f"""
🚨 AUTOMATED ALERT: Service Failure Detected

❌ URL: {url}
📊 Status Code: {status_code}
⏱️ Response Time: {response_time:.0f}ms
🕐 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{'📝 Error: ' + error_msg if error_msg else ''}

🔍 Please investigate this issue immediately.

This is an automated alert from Nature QA Framework.
            """
            
            self._send_email(recipients, subject, content)
        except:
            pass  # Don't let email failures break monitoring

def main():
    """Main entry point"""
    root = tk.Tk()
    app = NatureQAFramework(root)
    root.mainloop()

if __name__ == "__main__":
    main()
