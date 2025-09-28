param(
    [string]$EmailFrom = "dogecoinwithme@gmail.com",
    [string]$EmailTo1 = "eddiegaines759@gmail.com",
    [string]$EmailTo2 = "dogecoinwithme@gmail.com",
    [string]$SmtpServer = "smtp.gmail.com",
    [int]$SmtpPort = 587,
    [string]$Password = "lvoz gyjh zuab dsya"
)

Write-Host "REAL ENTERPRISE QA STARTING" -ForegroundColor Green

# Run tests
dotnet test --logger "trx;LogFileName=TestResult.trx" --verbosity normal

# Find the actual TRX file
$trxFile = Get-ChildItem -Recurse -Name "*.trx" | Select-Object -First 1
if ($trxFile) {
    Write-Host "Found TRX: $trxFile" -ForegroundColor Green
    
    [xml]$xml = Get-Content $trxFile
    $testRun = $xml.TestRun
    $counters = $testRun.ResultSummary.Counters
    
    $totalTests = if ($counters) { [int]$counters.total } else { 0 }
    $passedTests = if ($counters) { [int]$counters.passed } else { 0 }
    $failedTests = if ($counters) { [int]$counters.failed } else { 0 }
    $successRate = if ($totalTests -gt 0) { [math]::Round(($passedTests / $totalTests) * 100, 1) } else { 0 }
    
    $timestamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
    
    # Simple, working HTML
    $htmlReport = @"
<!DOCTYPE html>
<html>
<head>
    <title>Enterprise QA Results</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
        .header { background: #1976d2; color: white; padding: 20px; border-radius: 8px; text-align: center; }
        .metrics { display: flex; gap: 20px; margin: 20px 0; }
        .metric { background: white; padding: 20px; border-radius: 8px; text-align: center; flex: 1; }
        .metric h3 { margin: 0; font-size: 2em; }
        .results { background: white; padding: 20px; border-radius: 8px; margin-top: 20px; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 10px; border-bottom: 1px solid #ddd; text-align: left; }
        th { background: #f8f9fa; }
        .pass { color: #28a745; font-weight: bold; }
        .fail { color: #dc3545; font-weight: bold; }
    </style>
</head>
<body>
    <div class="header">
        <h1>Enterprise QA Test Results</h1>
        <p>Generated: $timestamp</p>
    </div>
    
    <div class="metrics">
        <div class="metric">
            <h3 style="color: #1976d2;">$totalTests</h3>
            <p>Total Tests</p>
        </div>
        <div class="metric">
            <h3 style="color: #28a745;">$passedTests</h3>
            <p>Passed</p>
        </div>
        <div class="metric">
            <h3 style="color: #dc3545;">$failedTests</h3>
            <p>Failed</p>
        </div>
        <div class="metric">
            <h3 style="color: #6f42c1;">$successRate%</h3>
            <p>Success Rate</p>
        </div>
    </div>
    
    <div class="results">
        <h2>Test Results</h2>
        <table>
            <tr><th>Test</th><th>Status</th><th>Duration</th></tr>
"@

    foreach ($result in $testRun.Results.UnitTestResult) {
        $name = $result.testName
        $outcome = $result.outcome
        $duration = $result.duration
        $statusClass = if ($outcome -eq "Passed") { "pass" } else { "fail" }
        
        $htmlReport += "<tr><td>$name</td><td class='$statusClass'>$outcome</td><td>$duration</td></tr>"
    }

    $htmlReport += @"
        </table>
    </div>
</body>
</html>
"@

    # Save HTML
    $htmlFile = "enterprise-report.html"
    $htmlReport | Out-File -FilePath $htmlFile -Encoding UTF8
    Write-Host "Report saved: $htmlFile" -ForegroundColor Green
    
    # Open report
    Start-Process $htmlFile
    
    # Send emails
    try {
        $SecurePassword = ConvertTo-SecureString $Password -AsPlainText -Force
        $Credential = New-Object System.Management.Automation.PSCredential($EmailFrom, $SecurePassword)
        
        $subject = "Enterprise QA Results - $successRate% Success"
        $body = @"
Enterprise QA Test Results

Total Tests: $totalTests
Passed: $passedTests
Failed: $failedTests
Success Rate: $successRate%

Generated: $timestamp

See attached HTML report for full details.
"@

        # Send to first recipient
        Send-MailMessage -From $EmailFrom -To $EmailTo1 -Subject $subject -Body $body -SmtpServer $SmtpServer -Port $SmtpPort -UseSsl -Credential $Credential -Attachments @($htmlFile, $trxFile)
        Write-Host "Email sent to $EmailTo1" -ForegroundColor Green
        
        # Send to second recipient
        Send-MailMessage -From $EmailFrom -To $EmailTo2 -Subject $subject -Body $body -SmtpServer $SmtpServer -Port $SmtpPort -UseSsl -Credential $Credential -Attachments @($htmlFile, $trxFile)
        Write-Host "Email sent to $EmailTo2" -ForegroundColor Green
        
        Write-Host "ALL EMAILS SENT SUCCESSFULLY!" -ForegroundColor Green
        
    } catch {
        Write-Host "Email error: $($_.Exception.Message)" -ForegroundColor Red
    }
    
    Write-Host ""
    Write-Host "ENTERPRISE QA COMPLETE" -ForegroundColor Cyan
    Write-Host "Tests: $totalTests | Passed: $passedTests | Failed: $failedTests" -ForegroundColor White
    Write-Host "Success Rate: $successRate%" -ForegroundColor Yellow
    Write-Host "Report: $htmlFile" -ForegroundColor Green
    
} else {
    Write-Host "No TRX file found!" -ForegroundColor Red
}
