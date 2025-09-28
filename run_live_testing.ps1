#!/usr/bin/env powershell
# 🔴 LIVE QA TESTING WITH DASHBOARD
# This script opens the live dashboard and runs tests simultaneously

Write-Host "🚀 STARTING LIVE QA TESTING EXPERIENCE..." -ForegroundColor Green
Write-Host "🔴 Opening Live Dashboard..." -ForegroundColor Yellow

# Open the live dashboard in browser
Start-Process "http://localhost:5002"

Write-Host "⏱️ Waiting 3 seconds for dashboard to load..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

Write-Host "🎯 Starting Ultimate QA Framework with Live Visualization..." -ForegroundColor Green
Write-Host ""
Write-Host "📊 You can now watch the tests run in real-time on the dashboard!" -ForegroundColor Cyan
Write-Host "🌐 Dashboard URL: http://localhost:5002" -ForegroundColor Yellow
Write-Host ""

# Run the QA framework
python ultimate_qa_framework.py

Write-Host ""
Write-Host "✅ Live testing session complete!" -ForegroundColor Green
Write-Host "📧 Check your email for reports with footage!" -ForegroundColor Yellow
Read-Host "Press Enter to close"
