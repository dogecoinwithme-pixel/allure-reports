# Locust load test runner
param()

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $scriptDir

# Configurable parameters (reuse from main config if present)
$ConfigPath = "$scriptDir\run-tests.config.ps1"
if (Test-Path $ConfigPath) {
    . $ConfigPath
} else {
    $EmailFrom = "dogecoinwithme@gmail.com"
    $EmailTo = "eddiegaines759@gmail.com"
    $SMTPServer = "smtp.gmail.com"
    $SMTPPort = 587
    $Username = "dogecoinwithme@gmail.com"
    $Password = "lvoz gyjh zuab dsya" # Use Gmail App Password
}

# Run Locust load tests
$locustLog = "$scriptDir\locust.log"
try {
    locust -f "$scriptDir\..\locustfile.py" --headless -u 10 -r 2 -t 1m --csv locust_report > $locustLog
    Write-Host "Locust load test completed."
} catch {
    Write-Host "Error running Locust: $_"
}

# Email summary
$Summary = ""
if (Test-Path "$scriptDir\locust_report_stats.csv") {
    $Summary = Get-Content "$scriptDir\locust_report_stats.csv" | Select-Object -First 10
}
if (-not $Summary) {
    $Summary = "No Locust summary found."
}
$Body = "Locust load test summary:\n$Summary"

try {
    Send-MailMessage -From $EmailFrom -To $EmailTo -Subject "Locust Load Test Results" -Body $Body -SmtpServer $SMTPServer -Port $SMTPPort -UseSsl -Credential (New-Object System.Management.Automation.PSCredential($Username, (ConvertTo-SecureString $Password -AsPlainText -Force)))
    Write-Host "Locust summary sent to dev team."
} catch {
    Write-Host "Error sending Locust email: $_"
}
