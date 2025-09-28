# 🚀 COMPREHENSIVE QA AUTOMATION SUITE
# Enterprise-grade testing framework with threat analysis
# Run this script to execute all testing tools and generate reports

Write-Host "🚀 COMPREHENSIVE QA AUTOMATION SUITE" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python detected: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python not found! Please install Python 3.8+ first." -ForegroundColor Red
    exit 1
}

# Check if required packages are installed
Write-Host "🔧 Checking dependencies..." -ForegroundColor Yellow

$packages = @("playwright", "selenium", "requests", "azure-devops", "pytest", "flask")
$missingPackages = @()

foreach ($package in $packages) {
    try {
        python -c "import $package" 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ $package" -ForegroundColor Green
        } else {
            $missingPackages += $package
        }
    } catch {
        $missingPackages += $package
    }
}

if ($missingPackages.Count -gt 0) {
    Write-Host "📦 Installing missing packages..." -ForegroundColor Yellow
    pip install $missingPackages
}

# Install Playwright browsers if needed
Write-Host "🎭 Setting up Playwright browsers..." -ForegroundColor Yellow
playwright install

Write-Host ""
Write-Host "🎯 MENU - Select an option:" -ForegroundColor Cyan
Write-Host "1. Run Ultimate 5-Tool Test Suite (Selenium + Playwright + Cypress + API + Azure)" -ForegroundColor White
Write-Host "2. Run Original Comprehensive Suite (4 Tools)" -ForegroundColor White
Write-Host "3. Run Cypress Tests Only" -ForegroundColor White
Write-Host "4. Test Email Configuration" -ForegroundColor Yellow
Write-Host "5. Start Dashboard Only" -ForegroundColor White
Write-Host "6. Run Tests + Start Dashboard" -ForegroundColor White
Write-Host "7. 🔴 Run Tests with LIVE DASHBOARD" -ForegroundColor Green
Write-Host "8. View Latest Report" -ForegroundColor White
Write-Host "9. Open Cypress Test Runner" -ForegroundColor White
Write-Host "10. Exit" -ForegroundColor Red
Write-Host ""

$choice = Read-Host "Enter your choice (1-10)"

switch ($choice) {
    "1" {
        Write-Host "🚀 Running ULTIMATE 5-TOOL test suite..." -ForegroundColor Green
        Write-Host "🔧 Selenium + 🎭 Playwright + 🌲 Cypress + 🌐 API + ☁️ Azure" -ForegroundColor Yellow
        python ultimate_qa_framework.py
        Write-Host ""
        Write-Host "✅ Ultimate tests completed! Check qa_reports folder for results." -ForegroundColor Green
    }
    "2" {
        Write-Host "🚀 Running original comprehensive test suite..." -ForegroundColor Green
        python comprehensive_qa_framework.py
        Write-Host ""
        Write-Host "✅ Tests completed! Check qa_reports folder for results." -ForegroundColor Green
    }
    "3" {
        Write-Host "🌲 Running Cypress tests only..." -ForegroundColor Green
        npx cypress run --headless
        Write-Host ""
        Write-Host "✅ Cypress tests completed!" -ForegroundColor Green
    }
    "4" {
        Write-Host "� Testing email configuration..." -ForegroundColor Yellow
        python test_email.py
        Write-Host ""
        Read-Host "Press Enter to continue"
    }
    "5" {
        Write-Host "�📊 Starting dashboard..." -ForegroundColor Green
        Write-Host "🌐 Dashboard will open at: http://localhost:5001" -ForegroundColor Yellow
        python dashboard.py
    }
    "6" {
        Write-Host "🚀 Running ultimate tests and starting dashboard..." -ForegroundColor Green
        
        # Run ultimate tests first
        python ultimate_qa_framework.py
        
        Write-Host ""
        Write-Host "📊 Starting dashboard..." -ForegroundColor Green
        Write-Host "🌐 Dashboard will open at: http://localhost:5001" -ForegroundColor Yellow
        
        # Start dashboard
        Start-Process python -ArgumentList "dashboard.py" -NoNewWindow
        
        # Open browser
        Start-Sleep -Seconds 2
        Start-Process "http://localhost:5001"
        
        Write-Host "✅ Dashboard started! Press Ctrl+C to stop." -ForegroundColor Green
        Read-Host "Press Enter to exit"
    }
    "7" {
        Write-Host "🔴 Running Ultimate Tests with LIVE DASHBOARD..." -ForegroundColor Green
        Write-Host "🌐 Live Dashboard will open at: http://localhost:5002" -ForegroundColor Yellow
        
        # Start tests with live dashboard
        python ultimate_qa_framework.py
        
        Write-Host ""
        Write-Host "✅ Tests completed! Check the live dashboard for real-time results." -ForegroundColor Green
        Write-Host "🌐 Dashboard URL: http://localhost:5002" -ForegroundColor Yellow
        Read-Host "Press Enter to continue"
    }
    "8" {
        Write-Host "📄 Opening latest report..." -ForegroundColor Green
        $latestReport = Get-ChildItem -Path "qa_reports" -Filter "*.html" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($latestReport) {
            Start-Process $latestReport.FullName
        } else {
            Write-Host "❌ No reports found. Run tests first!" -ForegroundColor Red
        }
    }
    "8" {
        Write-Host "📄 Opening latest report..." -ForegroundColor Green
        $latestReport = Get-ChildItem -Path "qa_reports" -Filter "*.html" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
        if ($latestReport) {
            Start-Process $latestReport.FullName
        } else {
            Write-Host "❌ No reports found. Run tests first!" -ForegroundColor Red
        }
    }
    "9" {
        Write-Host "🌲 Opening Cypress Test Runner..." -ForegroundColor Green
        npx cypress open
    }
    "10" {
        Write-Host "👋 Goodbye!" -ForegroundColor Green
        exit 0
    }
    default {
        Write-Host "❌ Invalid choice. Please run the script again." -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "🏁 QA Automation Suite Complete!" -ForegroundColor Cyan
