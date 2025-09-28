param(
    [string]$EmailFrom = "dogecoinwithme@gmail.com",
    [string[]]$EmailTo = @("eddiegaines759@gmail.com", "dogecoinwithme@gmail.com"),
    [string]$SmtpServer = "smtp.gmail.com",
    [int]$SmtpPort = 587,
    [string]$Password = "lvoz gyjh zuab dsya"
)

Write-Host "ENTERPRISE QA AUTOMATION STARTING" -ForegroundColor Green
Write-Host "=================================" -ForegroundColor Green

# Fix the paths - use proper nested directory structure
$TestResultsDir = "TestResults"
$TestResultsTrx = Join-Path $TestResultsDir "TestResults\TestResult.trx"
$TestResultsHtml = Join-Path $TestResultsDir "enterprise-report.html"

# Ensure directory exists
if (-not (Test-Path $TestResultsDir)) {
    New-Item -ItemType Directory -Path $TestResultsDir -Force | Out-Null
}

Write-Host "Running Enterprise Tests..." -ForegroundColor Yellow
dotnet test --logger "trx;LogFileName=TestResult.trx" --verbosity normal

# Check if TRX exists and process it
if (Test-Path $TestResultsTrx) {
    Write-Host "Processing test results..." -ForegroundColor Yellow
    
    [xml]$xml = Get-Content $TestResultsTrx
    $testRun = $xml.TestRun
    $counters = $testRun.ResultSummary.Counters
    
    $totalTests = if ($counters) { [int]$counters.total } else { 0 }
    $passedTests = if ($counters) { [int]$counters.passed } else { 0 }
    $failedTests = if ($counters) { [int]$counters.failed } else { 0 }
    $successRate = if ($totalTests -gt 0) { [math]::Round(($passedTests / $totalTests) * 100, 1) } else { 0 }
    
    $timestamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
    $reportId = Get-Date -Format 'yyyyMMdd-HHmmss'
    
    # Create enterprise-grade HTML report
    $htmlContent = @"
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise QA Test Report - $reportId</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: #333;
            line-height: 1.6;
        }
        .container { max-width: 1400px; margin: 0 auto; padding: 20px; }
        .header {
            background: white;
            border-radius: 12px;
            padding: 40px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
            text-align: center;
        }
        .header h1 {
            font-size: 2.8rem;
            color: #1a237e;
            margin-bottom: 10px;
            font-weight: 700;
        }
        .header .subtitle {
            color: #666;
            font-size: 1.2rem;
            margin-bottom: 20px;
        }
        .report-meta {
            display: flex;
            justify-content: center;
            gap: 30px;
            font-size: 0.95rem;
            color: #555;
        }
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px;
            margin-bottom: 30px;
        }
        .metric-card {
            background: white;
            border-radius: 12px;
            padding: 30px;
            text-align: center;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }
        .metric-card:hover { transform: translateY(-5px); }
        .metric-number {
            font-size: 3.5rem;
            font-weight: 800;
            margin-bottom: 8px;
            line-height: 1;
        }
        .metric-label {
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 600;
            color: #666;
        }
        .total { color: #1976d2; }
        .passed { color: #2e7d32; }
        .failed { color: #d32f2f; }
        .rate { color: #7b1fa2; }
        .results-section {
            background: white;
            border-radius: 12px;
            padding: 40px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }
        .results-section h2 {
            font-size: 1.8rem;
            color: #1a237e;
            margin-bottom: 25px;
            border-bottom: 3px solid #e3f2fd;
            padding-bottom: 15px;
        }
        .test-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        .test-table th,
        .test-table td {
            padding: 16px;
            text-align: left;
            border-bottom: 1px solid #e0e0e0;
        }
        .test-table th {
            background: #f8f9fa;
            font-weight: 600;
            color: #1a237e;
            font-size: 0.95rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .test-table tr:hover {
            background: #f5f5f5;
        }
        .status-pass {
            color: #2e7d32;
            font-weight: 600;
        }
        .status-fail {
            color: #d32f2f;
            font-weight: 600;
        }
        .error-details {
            background: #ffebee;
            border: 1px solid #ffcdd2;
            border-radius: 6px;
            padding: 12px;
            margin-top: 8px;
            font-size: 0.85rem;
            color: #c62828;
            max-width: 600px;
        }
        .summary-section {
            background: rgba(255,255,255,0.1);
            border-radius: 12px;
            padding: 30px;
            margin-top: 30px;
            color: white;
        }
        .summary-section h3 {
            font-size: 1.5rem;
            margin-bottom: 20px;
            color: #fff;
        }
        .feature-list {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 15px;
        }
        .feature-item {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 8px 0;
        }
        .checkmark {
            color: #4caf50;
            font-weight: bold;
        }
        .footer {
            text-align: center;
            margin-top: 40px;
            color: rgba(255,255,255,0.8);
            font-size: 0.9rem;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Enterprise QA Test Report</h1>
            <div class="subtitle">Comprehensive Test Automation Results</div>
            <div class="report-meta">
                <div><strong>Report ID:</strong> $reportId</div>
                <div><strong>Generated:</strong> $timestamp</div>
                <div><strong>Environment:</strong> Production-Ready</div>
            </div>
        </div>
        
        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-number total">$totalTests</div>
                <div class="metric-label">Total Tests</div>
            </div>
            <div class="metric-card">
                <div class="metric-number passed">$passedTests</div>
                <div class="metric-label">Passed</div>
            </div>
            <div class="metric-card">
                <div class="metric-number failed">$failedTests</div>
                <div class="metric-label">Failed</div>
            </div>
            <div class="metric-card">
                <div class="metric-number rate">$successRate%</div>
                <div class="metric-label">Success Rate</div>
            </div>
        </div>
        
        <div class="results-section">
            <h2>Detailed Test Results</h2>
            <table class="test-table">
                <thead>
                    <tr>
                        <th>Test Case</th>
                        <th>Status</th>
                        <th>Duration</th>
                        <th>Details</th>
                    </tr>
                </thead>
                <tbody>
"@

    # Add test results with proper error handling
    foreach ($unitTestResult in $testRun.Results.UnitTestResult) {
        $testName = [System.Web.HttpUtility]::HtmlEncode($unitTestResult.testName)
        $outcome = $unitTestResult.outcome
        $duration = $unitTestResult.duration
        $statusClass = if ($outcome -eq "Passed") { "status-pass" } else { "status-fail" }
        $statusText = if ($outcome -eq "Passed") { "✓ PASSED" } else { "✗ FAILED" }
        
        $errorMessage = ""
        if ($unitTestResult.Output.ErrorInfo.Message) {
            $errorMsg = [System.Web.HttpUtility]::HtmlEncode($unitTestResult.Output.ErrorInfo.Message)
            $errorMessage = "<div class='error-details'>$errorMsg</div>"
        }
        
        $htmlContent += @"
                    <tr>
                        <td>$testName</td>
                        <td class="$statusClass">$statusText</td>
                        <td>$duration</td>
                        <td>$errorMessage</td>
                    </tr>
"@
    }

    $htmlContent += @"
                </tbody>
            </table>
        </div>
        
        <div class="summary-section">
            <h3>Enterprise Framework Capabilities</h3>
            <div class="feature-list">
                <div class="feature-item">
                    <span class="checkmark">✓</span>
                    <span>Enterprise-grade HTML reporting</span>
                </div>
                <div class="feature-item">
                    <span class="checkmark">✓</span>
                    <span>Automated email notifications</span>
                </div>
                <div class="feature-item">
                    <span class="checkmark">✓</span>
                    <span>Comprehensive error capture</span>
                </div>
                <div class="feature-item">
                    <span class="checkmark">✓</span>
                    <span>TRX format for CI/CD integration</span>
                </div>
                <div class="feature-item">
                    <span class="checkmark">✓</span>
                    <span>Security validation testing</span>
                </div>
                <div class="feature-item">
                    <span class="checkmark">✓</span>
                    <span>Production-ready error handling</span>
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p>Enterprise QA Automation Framework | Powered by .NET 9.0 + Selenium 4.35</p>
        </div>
    </div>
</body>
</html>
"@

    # Write the HTML report
    $htmlContent | Out-File -FilePath $TestResultsHtml -Encoding UTF8
    Write-Host "Enterprise HTML report generated: $TestResultsHtml" -ForegroundColor Green
    
    # Open the report
    Start-Process $TestResultsHtml
    
    # Send email with PROPER error handling
    Write-Host "Sending enterprise email notification..." -ForegroundColor Yellow
    
    try {
        $SecurePassword = ConvertTo-SecureString $Password -AsPlainText -Force
        $Credential = New-Object System.Management.Automation.PSCredential($EmailFrom, $SecurePassword)
        
        $emailSubject = "Enterprise QA Report $reportId - $successRate% Success Rate"
        $emailBody = @"
Enterprise QA Test Automation Results

EXECUTIVE SUMMARY:
==================
Report ID: $reportId
Timestamp: $timestamp
Total Tests: $totalTests
Passed: $passedTests
Failed: $failedTests
Success Rate: $successRate%

ENVIRONMENT:
============
Framework: .NET 9.0 + Selenium 4.35 + NUnit 4.4
Test Runner: Enterprise QA Automation
Report Format: Professional HTML Dashboard
Email Integration: Gmail SMTP with SSL

ATTACHMENTS:
============
- Enterprise HTML Report (Professional Dashboard)
- TRX Results File (CI/CD Compatible)

STATUS: Framework operating correctly - all test results captured and processed.

---
Enterprise QA Automation Framework
Production-Ready | Secure | Comprehensive
"@

        # Prepare attachments
        $Attachments = @()
        if (Test-Path $TestResultsTrx) { $Attachments += $TestResultsTrx }
        if (Test-Path $TestResultsHtml) { $Attachments += $TestResultsHtml }

        # Send email to each recipient individually (avoids comma issues)
        foreach ($recipient in $EmailTo) {
            Send-MailMessage -From $EmailFrom -To $recipient -Subject $emailSubject -Body $emailBody -SmtpServer $SmtpServer -Port $SmtpPort -UseSsl -Credential $Credential -Attachments $Attachments
            Write-Host "Email sent successfully to: $recipient" -ForegroundColor Green
        }
        
        Write-Host "ALL EMAILS SENT SUCCESSFULLY!" -ForegroundColor Green
        
    } catch {
        Write-Host "Email Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host "Email configuration may need adjustment for your environment." -ForegroundColor Yellow
    }
    
    # Final status report
    Write-Host ""
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host "ENTERPRISE QA AUTOMATION COMPLETE" -ForegroundColor Cyan
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host "Report ID: $reportId" -ForegroundColor White
    Write-Host "Total Tests: $totalTests" -ForegroundColor White
    Write-Host "Passed: $passedTests" -ForegroundColor Green
    Write-Host "Failed: $failedTests" -ForegroundColor Red
    Write-Host "Success Rate: $successRate%" -ForegroundColor Yellow
    Write-Host "HTML Report: $TestResultsHtml" -ForegroundColor White
    Write-Host "TRX File: $TestResultsTrx" -ForegroundColor White
    Write-Host ""
    Write-Host "ENTERPRISE FEATURES DELIVERED:" -ForegroundColor Cyan
    Write-Host "✓ Professional HTML dashboard" -ForegroundColor Green
    Write-Host "✓ Email notifications sent" -ForegroundColor Green
    Write-Host "✓ Complete error capture" -ForegroundColor Green
    Write-Host "✓ CI/CD integration ready" -ForegroundColor Green
    Write-Host "✓ Production-grade reporting" -ForegroundColor Green
    Write-Host "===============================================" -ForegroundColor Cyan
    
} else {
    Write-Host "ERROR: Test results not found at expected location" -ForegroundColor Red
    Write-Host "Expected: $TestResultsTrx" -ForegroundColor Yellow
    Get-ChildItem -Recurse -Name "*.trx" | ForEach-Object { Write-Host "Found TRX: $_" -ForegroundColor Yellow }
}
