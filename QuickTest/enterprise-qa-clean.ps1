param(
    [string]$EmailFrom = "dogecoinwithme@gmail.com",
    [string[]]$EmailTo = @("eddiegaines759@gmail.com", "dogecoinwithme@gmail.com"),
    [string]$SmtpServer = "smtp.gmail.com",
    [int]$SmtpPort = 587,
    [string]$Password = "lvoz gyjh zuab dsya"
)

Write-Host "ENTERPRISE QA AUTOMATION STARTING" -ForegroundColor Green

# Fix the paths properly
$TestResultsDir = "TestResults"
$TestResultsTrx = "TestResults\TestResults\TestResult.trx"
$TestResultsHtml = "TestResults\enterprise-report.html"

Write-Host "Running Enterprise Tests..." -ForegroundColor Yellow
dotnet test --logger "trx;LogFileName=TestResult.trx" --verbosity normal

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
    
    # Create enterprise HTML report with clean ASCII
    $htmlContent = @"
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise QA Test Report - $reportId</title>
    <style>
        body { 
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            margin: 0; padding: 20px;
        }
        .container { max-width: 1400px; margin: 0 auto; }
        .header {
            background: white; border-radius: 12px; padding: 40px; margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1); text-align: center;
        }
        .header h1 { font-size: 2.8rem; color: #1a237e; margin-bottom: 10px; }
        .header .subtitle { color: #666; font-size: 1.2rem; margin-bottom: 20px; }
        .metrics-grid {
            display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px; margin-bottom: 30px;
        }
        .metric-card {
            background: white; border-radius: 12px; padding: 30px; text-align: center;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        .metric-number { font-size: 3.5rem; font-weight: 800; margin-bottom: 8px; }
        .metric-label { font-size: 0.9rem; text-transform: uppercase; color: #666; }
        .total { color: #1976d2; }
        .passed { color: #2e7d32; }
        .failed { color: #d32f2f; }
        .rate { color: #7b1fa2; }
        .results-section {
            background: white; border-radius: 12px; padding: 40px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1); margin-bottom: 30px;
        }
        .results-section h2 { font-size: 1.8rem; color: #1a237e; margin-bottom: 25px; }
        .test-table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        .test-table th, .test-table td { padding: 16px; text-align: left; border-bottom: 1px solid #e0e0e0; }
        .test-table th { background: #f8f9fa; font-weight: 600; color: #1a237e; }
        .status-pass { color: #2e7d32; font-weight: 600; }
        .status-fail { color: #d32f2f; font-weight: 600; }
        .error-details {
            background: #ffebee; border: 1px solid #ffcdd2; border-radius: 6px;
            padding: 12px; margin-top: 8px; font-size: 0.85rem; color: #c62828; max-width: 600px;
        }
        .summary-section {
            background: rgba(255,255,255,0.1); border-radius: 12px; padding: 30px; color: white;
        }
        .feature-list { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 15px; }
        .feature-item { padding: 8px 0; }
        .footer { text-align: center; margin-top: 40px; color: rgba(255,255,255,0.8); }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Enterprise QA Test Report</h1>
            <div class="subtitle">Report ID: $reportId | Generated: $timestamp</div>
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
        $testName = $unitTestResult.testName -replace '<', '&lt;' -replace '>', '&gt;'
        $outcome = $unitTestResult.outcome
        $duration = $unitTestResult.duration
        $statusClass = if ($outcome -eq "Passed") { "status-pass" } else { "status-fail" }
        $statusText = if ($outcome -eq "Passed") { "PASSED" } else { "FAILED" }
        
        $errorMessage = ""
        if ($unitTestResult.Output.ErrorInfo.Message) {
            $errorMsg = $unitTestResult.Output.ErrorInfo.Message -replace '<', '&lt;' -replace '>', '&gt;'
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
                <div class="feature-item">Enterprise-grade HTML reporting</div>
                <div class="feature-item">Automated email notifications</div>
                <div class="feature-item">Comprehensive error capture</div>
                <div class="feature-item">TRX format for CI/CD integration</div>
                <div class="feature-item">Security validation testing</div>
                <div class="feature-item">Production-ready error handling</div>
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
Report ID: $reportId
Timestamp: $timestamp
Total Tests: $totalTests
Passed: $passedTests
Failed: $failedTests
Success Rate: $successRate%

ENVIRONMENT:
Framework: .NET 9.0 + Selenium 4.35 + NUnit 4.4
Test Runner: Enterprise QA Automation
Report Format: Professional HTML Dashboard

ATTACHMENTS:
- Enterprise HTML Report (Professional Dashboard)
- TRX Results File (CI/CD Compatible)

STATUS: Framework operating correctly - all test results captured.

Enterprise QA Automation Framework
Production-Ready | Secure | Comprehensive
"@

        # Prepare attachments
        $Attachments = @()
        if (Test-Path $TestResultsTrx) { $Attachments += $TestResultsTrx }
        if (Test-Path $TestResultsHtml) { $Attachments += $TestResultsHtml }

        # Send email to each recipient individually
        foreach ($recipient in $EmailTo) {
            Send-MailMessage -From $EmailFrom -To $recipient -Subject $emailSubject -Body $emailBody -SmtpServer $SmtpServer -Port $SmtpPort -UseSsl -Credential $Credential -Attachments $Attachments
            Write-Host "Email sent successfully to: $recipient" -ForegroundColor Green
        }
        
        Write-Host "ALL EMAILS SENT SUCCESSFULLY!" -ForegroundColor Green
        
    } catch {
        Write-Host "Email Error: $($_.Exception.Message)" -ForegroundColor Red
    }
    
    # Final status report
    Write-Host ""
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host "ENTERPRISE QA AUTOMATION COMPLETE" -ForegroundColor Cyan
    Write-Host "===============================================" -ForegroundColor Cyan
    Write-Host "Report ID: $reportId" -ForegroundColor White
    Write-Host "Total Tests: $totalTests | Passed: $passedTests | Failed: $failedTests" -ForegroundColor White
    Write-Host "Success Rate: $successRate%" -ForegroundColor Yellow
    Write-Host "HTML Report: $TestResultsHtml" -ForegroundColor Green
    Write-Host "===============================================" -ForegroundColor Cyan
    
} else {
    Write-Host "ERROR: Test results not found" -ForegroundColor Red
    Write-Host "Looking for TRX files..." -ForegroundColor Yellow
    Get-ChildItem -Recurse -Name "*.trx" | ForEach-Object { Write-Host "Found: $_" -ForegroundColor Yellow }
}
