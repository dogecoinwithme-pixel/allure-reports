Write-Host "🚀 STARTING LIVE QA TESTING..." -ForegroundColor Green
Start-Process "http://localhost:5002"
Start-Sleep -Seconds 2
Write-Host "🔴 Dashboard opened! Watch live testing..." -ForegroundColor Yellow
python ultimate_qa_framework.py
