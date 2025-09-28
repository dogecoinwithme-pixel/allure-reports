#!/usr/bin/env python3
"""
🌲 INTERACTIVE NATURE QA FRAMEWORK 🌲
Test ANY URL or API endpoint - Interactive as fuck!
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import requests
import threading
import json
import webbrowser
import time
from datetime import datetime
import configparser
import os

class NatureQAFramework:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🌲 Interactive Nature QA Framework 🌲")
        self.root.geometry("1200x800")
        self.root.configure(bg='#2d5016')
        
        self.test_results = []
        self.create_ui()
        
    def create_ui(self):
        # Header
        header = tk.Frame(self.root, bg='#2d5016')
        header.pack(fill='x', padx=20, pady=10)
        
        tk.Label(header, text="🌲 INTERACTIVE NATURE QA FRAMEWORK 🌲", 
                font=('Arial', 20, 'bold'), bg='#2d5016', fg='#90ee90').pack()
        tk.Label(header, text="🚀 Plug in ANY URL or API and test the hell out of it!", 
                font=('Arial', 12), bg='#2d5016', fg='#32cd32').pack(pady=5)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#2d5016')
        main_container.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left panel - Input
        left_panel = tk.Frame(main_container, bg='#2d5016', width=400)
        left_panel.pack(side='left', fill='y', padx=(0,10))
        left_panel.pack_propagate(False)
        
        # URL/API Input
        tk.Label(left_panel, text="🌍 URL or API Endpoint:", font=('Arial', 14, 'bold'), 
                bg='#2d5016', fg='#90ee90').pack(anchor='w', pady=(0,5))
        
        self.url_entry = tk.Entry(left_panel, font=('Arial', 12), bg='#1a3309', fg='#90ee90', 
                                 insertbackground='#90ee90')
        self.url_entry.pack(fill='x', pady=(0,15))
        self.url_entry.insert(0, "https://jsonplaceholder.typicode.com/posts/1")
        
        # HTTP Method
        tk.Label(left_panel, text="HTTP Method:", font=('Arial', 12, 'bold'), 
                bg='#2d5016', fg='#90ee90').pack(anchor='w', pady=(0,5))
        
        method_frame = tk.Frame(left_panel, bg='#2d5016')
        method_frame.pack(fill='x', pady=(0,15))
        
        self.method_var = tk.StringVar(value="GET")
        methods = ["GET", "POST", "PUT", "DELETE"]
        for method in methods:
            tk.Radiobutton(method_frame, text=method, variable=self.method_var, value=method,
                          bg='#2d5016', fg='#90ee90', selectcolor='#32cd32').pack(side='left', padx=5)
        
        # Headers
        tk.Label(left_panel, text="Headers (JSON):", font=('Arial', 12, 'bold'), 
                bg='#2d5016', fg='#90ee90').pack(anchor='w', pady=(0,5))
        
        self.headers_text = scrolledtext.ScrolledText(left_panel, height=6, bg='#1a3309', 
                                                     fg='#90ee90', insertbackground='#90ee90')
        self.headers_text.pack(fill='x', pady=(0,15))
        self.headers_text.insert('1.0', '{"Content-Type": "application/json"}')
        
        # Body
        tk.Label(left_panel, text="Body (JSON):", font=('Arial', 12, 'bold'), 
                bg='#2d5016', fg='#90ee90').pack(anchor='w', pady=(0,5))
        
        self.body_text = scrolledtext.ScrolledText(left_panel, height=6, bg='#1a3309', 
                                                  fg='#90ee90', insertbackground='#90ee90')
        self.body_text.pack(fill='x', pady=(0,15))
        self.body_text.insert('1.0', '{"title": "foo", "body": "bar", "userId": 1}')
        
        # Execute button
        self.execute_button = tk.Button(left_panel, text="🚀 Execute", font=('Arial', 14, 'bold'), 
                                       bg='#32cd32', fg='#ffffff', command=self.execute_request)
        self.execute_button.pack(fill='x', pady=(0,10))
        
        # Right panel - Output
        right_panel = tk.Frame(main_container, bg='#2d5016')
        right_panel.pack(side='right', fill='both', expand=True)
        
        # Tabs
        self.tab_control = ttk.Notebook(right_panel)
        
        self.response_tab = ttk.Frame(self.tab_control)
        self.tab_control.add(self.response_tab, text='Response')
        
        self.history_tab = ttk.Frame(self.tab_control)
        self.tab_control.add(self.history_tab, text='History')
        
        self.tab_control.pack(fill='both', expand=True)
        
        # Response view
        self.response_view = scrolledtext.ScrolledText(self.response_tab, bg='#1a3309', 
                                                       fg='#90ee90', insertbackground='#90ee90')
        self.response_view.pack(fill='both', expand=True)
        
        # History view
        self.history_view = scrolledtext.ScrolledText(self.history_tab, bg='#1a3309', 
                                                     fg='#90ee90', insertbackground='#90ee90')
        self.history_view.pack(fill='both', expand=True)
        
        # Email config UI
        email_frame = tk.LabelFrame(left_panel, text="Email Settings", bg='#2d5016', fg='#90ee90', font=('Arial', 12, 'bold'))
        email_frame.pack(fill='x', pady=(10, 10))

        self.email_config = self.load_email_config()
        self.sender_email_var = tk.StringVar(value=self.email_config.get('sender_email', ''))
        self.recipient_email_var = tk.StringVar(value=self.email_config.get('recipient_email', ''))
        self.smtp_server_var = tk.StringVar(value=self.email_config.get('smtp_server', ''))
        self.smtp_port_var = tk.StringVar(value=self.email_config.get('smtp_port', ''))
        self.email_password_var = tk.StringVar(value=self.email_config.get('password', ''))

        tk.Label(email_frame, text="Sender Email:", bg='#2d5016', fg='#90ee90').grid(row=0, column=0, sticky='w', padx=5, pady=2)
        tk.Entry(email_frame, textvariable=self.sender_email_var, width=30).grid(row=0, column=1, padx=5, pady=2)
        tk.Label(email_frame, text="Recipient Email:", bg='#2d5016', fg='#90ee90').grid(row=1, column=0, sticky='w', padx=5, pady=2)
        tk.Entry(email_frame, textvariable=self.recipient_email_var, width=30).grid(row=1, column=1, padx=5, pady=2)
        tk.Label(email_frame, text="SMTP Server:", bg='#2d5016', fg='#90ee90').grid(row=2, column=0, sticky='w', padx=5, pady=2)
        tk.Entry(email_frame, textvariable=self.smtp_server_var, width=30).grid(row=2, column=1, padx=5, pady=2)
        tk.Label(email_frame, text="SMTP Port:", bg='#2d5016', fg='#90ee90').grid(row=3, column=0, sticky='w', padx=5, pady=2)
        tk.Entry(email_frame, textvariable=self.smtp_port_var, width=30).grid(row=3, column=1, padx=5, pady=2)
        tk.Label(email_frame, text="Password:", bg='#2d5016', fg='#90ee90').grid(row=4, column=0, sticky='w', padx=5, pady=2)
        tk.Entry(email_frame, textvariable=self.email_password_var, width=30, show='*').grid(row=4, column=1, padx=5, pady=2)

        tk.Button(email_frame, text="Save Email Settings", command=self.save_email_settings, bg='#32cd32', fg='white').grid(row=5, column=0, columnspan=2, pady=8)

    def save_email_settings(self):
        email_config = {
            'sender_email': self.sender_email_var.get(),
            'recipient_email': self.recipient_email_var.get(),
            'smtp_server': self.smtp_server_var.get(),
            'smtp_port': self.smtp_port_var.get(),
            'password': self.email_password_var.get()
        }
        self.save_email_config(email_config)
        messagebox.showinfo("Saved", "Email settings saved!")
        
    def execute_request(self):
        url = self.url_entry.get().strip()
        method = self.method_var.get()
        headers = self.parse_headers(self.headers_text.get('1.0', 'end-1c'))
        body = self.parse_body(self.body_text.get('1.0', 'end-1c'))
        
        if not url:
            messagebox.showerror("Error", "URL or API Endpoint is required.")
            return
        
        self.log_request(url, method, headers, body)
        
        try:
            response = requests.request(method, url, headers=headers, json=body)
            self.show_response(response)
            self.save_to_history(url, method, headers, body, response)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")
    
    def parse_headers(self, headers_text):
        headers = {}
        try:
            headers = json.loads(headers_text)
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Invalid JSON format in headers.")
        return headers
    
    def parse_body(self, body_text):
        body = {}
        try:
            body = json.loads(body_text)
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Invalid JSON format in body.")
        return body
    
    def show_response(self, response):
        self.response_view.delete('1.0', 'end')
        self.response_view.insert('1.0', f"Status Code: {response.status_code}\n\n")
        self.response_view.insert('end', f"Response Body:\n{response.text}")
        
        # Highlight status code
        self.response_view.tag_configure("status_code", foreground="#32cd32", font=('Arial', 12, 'bold'))
        self.response_view.tag_add("status_code", "1.0", "1.end")
        
        # Format JSON response
        try:
            response_json = response.json()
            formatted_json = json.dumps(response_json, indent=4)
            self.response_view.insert('end', "\nFormatted JSON Response:\n")
            self.response_view.insert('end', formatted_json)
        except json.JSONDecodeError:
            pass  # Response is not in JSON format
    
    def log_request(self, url, method, headers, body):
        print(f"Request - URL: {url}, Method: {method}, Headers: {headers}, Body: {body}")
    
    def save_to_history(self, url, method, headers, body, response):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history_view.insert('end', f"[{timestamp}] {method} {url}\n")
        self.history_view.insert('end', f"Headers: {headers}\n")
        self.history_view.insert('end', f"Body: {body}\n")
        self.history_view.insert('end', f"Response: {response.status_code} {response.text}\n\n")
        self.history_view.see('end')
    
    def load_email_config(self):
        config_path = os.path.join(os.path.dirname(__file__), 'config', 'user_email.ini')
        config = configparser.ConfigParser()
        if os.path.exists(config_path):
            config.read(config_path)
            return dict(config['email'])
        return {'smtp_server': '', 'smtp_port': '', 'sender_email': '', 'password': '', 'recipient_email': ''}

    def save_email_config(self, email_config):
        config_path = os.path.join(os.path.dirname(__file__), 'config', 'user_email.ini')
        config = configparser.ConfigParser()
        config['email'] = email_config
        with open(config_path, 'w') as f:
            config.write(f)
        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = NatureQAFramework()
    app.run()

