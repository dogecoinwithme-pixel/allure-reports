param(
    [string]$EmailFrom = "dogecoinwithme@gmail.com",
    [string]$EmailTo1 = "eddiegaines759@gmail.com", 
    [string]$EmailTo2 = "dogecoinwithme@gmail.com",
    [string]$SmtpServer = "smtp.gmail.com",
    [int]$SmtpPort = 587,
    [string]$Password = "lvoz gyjh zuab dsya"
)

Write-Host "Running QA Tests..." -ForegroundColor Green

# Run tests and capture output
dotnet test --logger "trx" --verbosity normal

# Find TRX file
$trxFiles = Get-ChildItem -Recurse -Filter "*.trx"
if ($trxFiles.Count -eq 0) {
    Write-Host "No TRX files found!" -ForegroundColor Red
    exit 1
}

$trxFile = $trxFiles[0].FullName
Write-Host "Using TRX: $trxFile" -ForegroundColor Yellow

# Parse results
[xml]$xml = Get-Content $trxFile
$testRun = $xml.TestRun
$counters = $testRun.ResultSummary.Counters

$totalTests = [int]$counters.total
$passedTests = [int]$counters.passed  
$failedTests = [int]$counters.failed
$successRate = [math]::Round(($passedTests / $totalTests) * 100, 1)

Write-Host "Tests: $totalTests | Passed: $passedTests | Failed: $failedTests | Rate: $successRate%" -ForegroundColor Cyan

# Create simple HTML report
$timestamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
$htmlFile = "qa-report.html"

$html = @"
<!DOCTYPE html>
<html>
<head><title>QA Results</title>
<style>
body{font-family:Arial;margin:20px;background:#f5f5f5}
.header{background:#007acc;color:white;padding:20px;text-align:center}
.metrics{display:flex;gap:20px;margin:20px 0}
.metric{background:white;padding:20px;text-align:center;flex:1}
.results{background:white;padding:20px;margin-top:20px}
table{width:100%;border-collapse:collapse}
th,td{padding:10px;border-bottom:1px solid #ddd;text-align:left}
th{background:#f8f9fa}
.pass{color:green;font-weight:bold}
.fail{color:red;font-weight:bold}
</style>
</head>
<body>
<div class="header"><h1>QA Test Results</h1><p>$timestamp</p></div>
<div class="metrics">
<div class="metric"><h2>$totalTests</h2><p>Total</p></div>
<div class="metric"><h2>$passedTests</h2><p>Passed</p></div>
<div class="metric"><h2>$failedTests</h2><p>Failed</p></div>
<div class="metric"><h2>$successRate%</h2><p>Success</p></div>
</div>
<div class="results"><h2>Test Details</h2><table><tr><th>Test</th><th>Status</th><th>Duration</th></tr>
"@

foreach ($result in $testRun.Results.UnitTestResult) {
    $name = $result.testName
    $outcome = $result.outcome
    $duration = $result.duration
    $class = if ($outcome -eq "Passed") { "pass" } else { "fail" }
    $html += "<tr><td>$name</td><td class='$class'>$outcome</td><td>$duration</td></tr>"
}

$html += "</table></div></body></html>"

$html | Out-File -FilePath $htmlFile -Encoding UTF8
Write-Host "Report saved: $htmlFile" -ForegroundColor Green

# Open report
Start-Process $htmlFile

# Send emails
try {
    $SecurePassword = ConvertTo-SecureString $Password -AsPlainText -Force
    $Credential = New-Object System.Management.Automation.PSCredential($EmailFrom, $SecurePassword)
    
    $subject = "QA Results - $successRate% Success ($passedTests/$totalTests passed)"
    $body = @"
QA Test Results

Total: $totalTests
Passed: $passedTests
Failed: $failedTests
Success Rate: $successRate%

Generated: $timestamp

HTML report and TRX file attached.
"@

    # Send to each recipient separately
    Send-MailMessage -From $EmailFrom -To $EmailTo1 -Subject $subject -Body $body -SmtpServer $SmtpServer -Port $SmtpPort -UseSsl -Credential $Credential -Attachments @($htmlFile, $trxFile)
    Write-Host "Email sent to $EmailTo1" -ForegroundColor Green
    
    Send-MailMessage -From $EmailFrom -To $EmailTo2 -Subject $subject -Body $body -SmtpServer $SmtpServer -Port $SmtpPort -UseSsl -Credential $Credential -Attachments @($htmlFile, $trxFile)  
    Write-Host "Email sent to $EmailTo2" -ForegroundColor Green
    
    Write-Host "ALL EMAILS SENT!" -ForegroundColor Green
    
} catch {
    Write-Host "Email failed: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""
Write-Host "QA AUTOMATION COMPLETE" -ForegroundColor Green
Write-Host "Report: $htmlFile" -ForegroundColor Yellow
