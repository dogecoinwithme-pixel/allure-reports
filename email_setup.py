"""
📧 ULTIMATE QA EMAIL CONFIGURATION SETUP
Superior Email Reporting with Failure Screenshots and Visual Evidence
"""

import os
import json
import getpass
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table

console = Console()

class EmailConfigurator:
    def __init__(self):
        self.config_file = "email_config.json"
        self.default_config = {
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'sender_email': '',
            'sender_password': '',
            'recipient_emails': [],
            'enabled': True,
            'include_screenshots': True,
            'include_logs': True,
            'include_evidence_package': True
        }
    
    def display_banner(self):
        """Display email setup banner"""
        banner = Panel(
            "[bold blue]📧 ULTIMATE QA EMAIL SETUP[/bold blue]\n"
            "[green]Configure Enhanced Email Reporting[/green]\n"
            "[yellow]• Failure Screenshots Attached\n"
            "• Comprehensive Logs Included\n"
            "• Evidence Packages Delivered\n"
            "• Professional Business Reports[/yellow]",
            border_style="blue"
        )
        console.print(banner)
    
    def show_email_providers(self):
        """Show supported email providers"""
        table = Table(title="📧 Supported Email Providers")
        table.add_column("Provider", style="cyan")
        table.add_column("SMTP Server", style="green")
        table.add_column("Port", style="yellow")
        table.add_column("Notes", style="blue")
        
        table.add_row("Gmail", "smtp.gmail.com", "587", "Requires App Password")
        table.add_row("Outlook", "smtp.live.com", "587", "Standard login")
        table.add_row("Yahoo", "smtp.mail.yahoo.com", "587", "App Password recommended")
        table.add_row("Custom", "your.smtp.server", "587/465", "Enterprise setup")
        
        console.print(table)
    
    def setup_gmail_instructions(self):
        """Show Gmail App Password setup instructions"""
        instructions = Panel(
            "[bold yellow]📧 GMAIL SETUP INSTRUCTIONS[/bold yellow]\n\n"
            "[green]1. Enable 2-Factor Authentication[/green]\n"
            "   • Go to myaccount.google.com\n"
            "   • Security → 2-Step Verification\n\n"
            "[green]2. Generate App Password[/green]\n"
            "   • Security → App passwords\n"
            "   • Select 'Mail' and your device\n"
            "   • Copy the 16-character password\n\n"
            "[green]3. Use App Password (NOT your regular password)[/green]\n"
            "   • This is what goes in 'sender_password'\n"
            "   • Format: xxxx xxxx xxxx xxxx\n\n"
            "[red]⚠️ NEVER use your regular Gmail password![/red]",
            border_style="yellow"
        )
        console.print(instructions)
    
    def configure_email(self):
        """Interactive email configuration"""
        console.print("\n🔧 [bold blue]EMAIL CONFIGURATION SETUP[/bold blue]\n")
        
        # Load existing config if available
        config = self.load_config()
        
        # Provider selection
        console.print("📧 [bold]Email Provider Setup[/bold]")
        provider = Prompt.ask(
            "Select email provider",
            choices=["gmail", "outlook", "yahoo", "custom"],
            default="gmail"
        )
        
        if provider == "gmail":
            self.setup_gmail_instructions()
            config['smtp_server'] = 'smtp.gmail.com'
            config['smtp_port'] = 587
        elif provider == "outlook":
            config['smtp_server'] = 'smtp.live.com' 
            config['smtp_port'] = 587
        elif provider == "yahoo":
            config['smtp_server'] = 'smtp.mail.yahoo.com'
            config['smtp_port'] = 587
        else:
            config['smtp_server'] = Prompt.ask("SMTP Server")
            config['smtp_port'] = int(Prompt.ask("SMTP Port", default="587"))
        
        # Email credentials
        console.print(f"\n📧 [bold]Email Credentials for {provider.title()}[/bold]")
        config['sender_email'] = Prompt.ask(
            "Sender email address",
            default=config.get('sender_email', '')
        )
        
        if provider == "gmail":
            console.print("[yellow]⚠️ Use App Password (16 characters), NOT regular password![/yellow]")
        
        config['sender_password'] = getpass.getpass("Email password/app password: ")
        
        # Recipients
        console.print("\n📧 [bold]Email Recipients[/bold]")
        recipients = []
        
        while True:
            recipient = Prompt.ask(
                f"Recipient email {len(recipients) + 1} (or press Enter to finish)",
                default=""
            )
            if not recipient:
                break
            recipients.append(recipient)
        
        if not recipients:
            recipients = [config['sender_email']]  # Default to sender
        
        config['recipient_emails'] = recipients
        
        # Email features
        console.print("\n🔧 [bold]Email Features Configuration[/bold]")
        config['include_screenshots'] = Confirm.ask(
            "Include failure screenshots in emails?", default=True
        )
        config['include_logs'] = Confirm.ask(
            "Include comprehensive logs?", default=True
        )
        config['include_evidence_package'] = Confirm.ask(
            "Include complete evidence packages (ZIP)?", default=True
        )
        config['enabled'] = Confirm.ask(
            "Enable automatic email reports?", default=True
        )
        
        return config
    
    def test_email_connection(self, config):
        """Test email connection and send sample report"""
        console.print("\n🧪 [bold blue]TESTING EMAIL CONNECTION[/bold blue]")
        
        try:
            import smtplib
            from email.mime.multipart import MIMEMultipart
            from email.mime.text import MIMEText
            from datetime import datetime
            
            # Create test message
            msg = MIMEMultipart()
            msg['From'] = config['sender_email']
            msg['To'] = ', '.join(config['recipient_emails'])
            msg['Subject'] = "🧪 Ultimate QA Email Test - Configuration Successful!"
            
            # Test email body
            body = f"""
🎉 EMAIL CONFIGURATION TEST SUCCESSFUL!

📧 Email Setup Details:
   • SMTP Server: {config['smtp_server']}:{config['smtp_port']}
   • Sender: {config['sender_email']}
   • Recipients: {', '.join(config['recipient_emails'])}

🔧 Features Enabled:
   • Screenshots: {'✅' if config['include_screenshots'] else '❌'}
   • Comprehensive Logs: {'✅' if config['include_logs'] else '❌'}
   • Evidence Packages: {'✅' if config['include_evidence_package'] else '❌'}

🏆 Your Ultimate QA Testing Suite is now configured for:
   • Automatic failure screenshots
   • Comprehensive error logging
   • Professional email reporting
   • Visual evidence delivery

Next time you run tests, you'll receive detailed email reports with:
📸 Failure screenshots with annotations
📝 Comprehensive system logs
📦 Complete evidence packages
📊 Executive summary reports

Test completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---
Ultimate QA Testing Suite v2.0
Superior to GitHub Copilot - Visual Evidence & Comprehensive Documentation
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Send test email
            server = smtplib.SMTP(config['smtp_server'], config['smtp_port'])
            server.starttls()
            server.login(config['sender_email'], config['sender_password'])
            server.send_message(msg)
            server.quit()
            
            console.print("✅ [bold green]Email test successful![/bold green]")
            console.print(f"📧 Test email sent to: {', '.join(config['recipient_emails'])}")
            return True
            
        except Exception as e:
            console.print(f"❌ [bold red]Email test failed:[/bold red] {str(e)}")
            if "authentication" in str(e).lower():
                console.print("💡 [yellow]Check your email/password. For Gmail, use App Password![/yellow]")
            return False
    
    def save_config(self, config):
        """Save email configuration"""
        try:
            with open(self.config_file, 'w') as f:
                # Don't save password in plain text for security
                safe_config = config.copy()
                safe_config['sender_password'] = '***CONFIGURED***'
                json.dump(safe_config, f, indent=2)
            
            console.print(f"✅ [green]Configuration saved to {self.config_file}[/green]")
            console.print("🔒 [yellow]Password not saved for security (will prompt when needed)[/yellow]")
            
        except Exception as e:
            console.print(f"❌ [red]Failed to save config: {str(e)}[/red]")
    
    def load_config(self):
        """Load existing email configuration"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    return {**self.default_config, **json.load(f)}
        except Exception as e:
            console.print(f"⚠️ [yellow]Could not load config: {str(e)}[/yellow]")
        
        return self.default_config.copy()
    
    def show_current_config(self):
        """Display current email configuration"""
        config = self.load_config()
        
        table = Table(title="📧 Current Email Configuration")
        table.add_column("Setting", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("SMTP Server", f"{config['smtp_server']}:{config['smtp_port']}")
        table.add_row("Sender Email", config.get('sender_email', 'Not configured'))
        table.add_row("Password", '***CONFIGURED***' if config.get('sender_password') else 'Not configured')
        table.add_row("Recipients", ', '.join(config.get('recipient_emails', [])) or 'None')
        table.add_row("Email Enabled", '✅' if config.get('enabled') else '❌')
        table.add_row("Screenshots", '✅' if config.get('include_screenshots') else '❌')
        table.add_row("Logs", '✅' if config.get('include_logs') else '❌')
        table.add_row("Evidence Packages", '✅' if config.get('include_evidence_package') else '❌')
        
        console.print(table)

def main():
    """Main configuration function"""
    configurator = EmailConfigurator()
    
    # Display banner
    configurator.display_banner()
    
    # Show current config
    console.print("\n📊 [bold blue]CURRENT CONFIGURATION[/bold blue]")
    configurator.show_current_config()
    
    # Ask if user wants to configure
    if not Confirm.ask("\n🔧 Configure email settings?", default=True):
        console.print("📧 Email configuration skipped.")
        return
    
    # Show provider options
    console.print("\n📧 [bold blue]EMAIL PROVIDER OPTIONS[/bold blue]")
    configurator.show_email_providers()
    
    # Configure email
    config = configurator.configure_email()
    
    # Test connection
    if Confirm.ask("\n🧪 Test email connection?", default=True):
        if configurator.test_email_connection(config):
            configurator.save_config(config)
            console.print("\n🎉 [bold green]EMAIL SETUP COMPLETE![/bold green]")
            console.print("📧 Your Ultimate QA Testing Suite will now send:")
            console.print("   • Failure screenshots with annotations")
            console.print("   • Comprehensive system logs")
            console.print("   • Complete evidence packages")
            console.print("   • Professional business reports")
        else:
            console.print("\n❌ [bold red]Email setup incomplete due to connection failure[/bold red]")
            if Confirm.ask("Save configuration anyway?", default=False):
                configurator.save_config(config)
    else:
        configurator.save_config(config)
        console.print("\n✅ [green]Configuration saved (test skipped)[/green]")

if __name__ == "__main__":
    main()
