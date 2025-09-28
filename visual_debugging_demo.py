"""
🔍 ULTIMATE QA FAILURE SCREENSHOT ANALYZER
Demonstrates superior visual debugging capabilities vs GitHub Copilot
"""

import os
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from rich.console import Console
from rich.panel import Panel

console = Console()

def analyze_failure_screenshot():
    """Analyze the failure screenshot to show debugging capabilities"""
    
    screenshots_dir = Path("failure_artifacts/screenshots")
    
    if not screenshots_dir.exists():
        console.print("❌ No screenshots found. Run the testing suite first.", style="red")
        return
    
    screenshots = list(screenshots_dir.glob("*.png"))
    
    if not screenshots:
        console.print("❌ No PNG screenshots found.", style="red")
        return
    
    # Analyze the latest screenshot
    latest_screenshot = max(screenshots, key=os.path.getctime)
    
    console.print(f"\n🔍 [bold blue]ANALYZING FAILURE SCREENSHOT[/bold blue]")
    console.print(f"📸 File: {latest_screenshot.name}")
    
    try:
        # Load and analyze the image
        image = Image.open(latest_screenshot)
        width, height = image.size
        file_size = latest_screenshot.stat().st_size
        
        console.print(f"📏 Dimensions: {width}x{height} pixels")
        console.print(f"📦 File size: {file_size / 1024:.1f} KB")
        
        # Check if image has annotations (our failure screenshots have red borders)
        # Sample pixels from edges to detect red borders
        edge_pixels = [
            image.getpixel((0, 0)),      # Top-left
            image.getpixel((width-1, 0)), # Top-right
            image.getpixel((0, height-1)), # Bottom-left
            image.getpixel((width-1, height-1)) # Bottom-right
        ]
        
        has_red_border = any(pixel[0] > 200 and pixel[1] < 50 and pixel[2] < 50 for pixel in edge_pixels)
        
        if has_red_border:
            console.print("✅ Screenshot has failure annotations (red border detected)", style="green")
        else:
            console.print("⚠️ Screenshot may not have failure annotations", style="yellow")
        
        # Create analysis summary
        analysis = f"""
🔍 **SCREENSHOT ANALYSIS SUMMARY**

📸 **Visual Evidence Captured**:
   • Screenshot: {latest_screenshot.name}
   • Dimensions: {width}x{height} pixels
   • File size: {file_size / 1024:.1f} KB
   • Annotations: {'✅ Present' if has_red_border else '❌ Not detected'}

🏆 **Ultimate QA Advantages**:
   • Automatic screenshot capture at moment of failure
   • Red border highlighting to indicate failure state
   • Error details overlaid on screenshot
   • Timestamp and test context included
   • System information embedded in metadata

❌ **GitHub Copilot Limitations**:
   • No screenshot capability
   • No visual evidence capture
   • Text-based error messages only
   • No failure context visualization
   • No automated documentation

📊 **Debugging Superiority**:
   Visual evidence shows EXACTLY what happened during the failure,
   providing context that text-based tools like GitHub Copilot cannot match.
        """
        
        console.print(Panel(analysis, title="🔍 Visual Debugging Analysis", border_style="blue"))
        
        # Show file path for manual inspection
        console.print(f"\n📁 Screenshot location: {latest_screenshot.absolute()}")
        console.print("💡 Open this file to see the annotated failure screenshot!")
        
        return str(latest_screenshot.absolute())
        
    except Exception as e:
        console.print(f"❌ Error analyzing screenshot: {str(e)}", style="red")
        return None

def demonstrate_visual_superiority():
    """Demonstrate why visual evidence is superior"""
    
    console.print("\n🎯 [bold blue]WHY VISUAL EVIDENCE IS SUPERIOR[/bold blue]\n")
    
    advantages = [
        "🔍 **Instant Context**: See exactly what the user would see",
        "🎯 **Precise Location**: Visual identification of problem areas",
        "📊 **State Capture**: Complete UI state at moment of failure",
        "🔴 **Clear Highlighting**: Red borders indicate failure conditions",
        "📝 **Overlay Information**: Error details directly on screenshot",
        "⏰ **Timestamp Context**: When the failure occurred",
        "🖼️ **Visual Debugging**: Better than text descriptions",
        "📱 **Cross-Platform**: Works across all browser types"
    ]
    
    for advantage in advantages:
        console.print(advantage, style="green")
    
    console.print(f"\n❌ [bold red]GitHub Copilot Cannot Provide:[/bold red]")
    limitations = [
        "Visual screenshots of failures",
        "UI state at time of error",
        "Annotated failure evidence",
        "Visual context for debugging",
        "Comprehensive failure documentation",
        "Automated evidence collection"
    ]
    
    for limitation in limitations:
        console.print(f"• {limitation}", style="red")

def main():
    """Main demonstration"""
    
    # Title
    title = Panel(
        "[bold blue]🔍 ULTIMATE QA VISUAL DEBUGGING[/bold blue]\n"
        "[green]Superior Screenshot Analysis & Failure Documentation[/green]\n"
        "[yellow]Visual Evidence That GitHub Copilot Cannot Provide[/yellow]",
        border_style="blue"
    )
    console.print(title)
    
    # Analyze screenshot
    screenshot_path = analyze_failure_screenshot()
    
    # Show visual superiority
    demonstrate_visual_superiority()
    
    # Final message
    if screenshot_path:
        console.print(f"\n🎉 [bold green]VISUAL DEBUGGING DEMONSTRATION COMPLETE![/bold green]")
        console.print(f"📸 Screenshot with annotations: {Path(screenshot_path).name}")
        console.print("🏆 [bold blue]This is why Ultimate QA is superior to GitHub Copilot![/bold blue]")
    else:
        console.print("\n⚠️ [bold yellow]Run the testing suite first to generate failure screenshots[/bold yellow]")
        console.print("Command: python ultimate_testing_suite.py")

if __name__ == "__main__":
    main()
