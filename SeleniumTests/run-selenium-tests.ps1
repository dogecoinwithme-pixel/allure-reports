param(
    [string]$EmailFrom = "dogecoinwithme@gmail.com",
    [string]$EmailTo = "eddiegaines759@gmail.com,dogecoinwithme@gmail.com",
    [string]$SmtpServer = "smtp.gmail.com",
    [int]$SmtpPort = 587,
    [string]$Password = "lvoz gyjh zuab dsya" # Use your Gmail App Password
)


$TestResultsTrx = "TestResult.trx"
$TestResultsHtml = "TestResult.html"

# Run Selenium tests and output results to TRX (XML)
Write-Host "Running Selenium tests..."
dotnet test --logger:"trx;LogFileName=$TestResultsTrx"

# Convert TRX to HTML (simple summary)
if (Test-Path $TestResultsTrx) {
    $xml = [xml](Get-Content $TestResultsTrx)
    $html = "<html><head><title>Selenium Test Results</title></head><body><h1>Selenium Test Results</h1>"
    foreach ($unitTestResult in $xml.TestRun.Results.UnitTestResult) {
        $html += "<div><b>$($unitTestResult.testName)</b>: $($unitTestResult.outcome)</div>"
    }
    $html += "</body></html>"
    Set-Content -Path $TestResultsHtml -Value $html
    Write-Host "Test results HTML generated: $TestResultsHtml"
    Start-Process $TestResultsHtml
}

# Send email with both TRX and HTML results if they exist and are not empty
$SecurePassword = ConvertTo-SecureString $Password -AsPlainText -Force
$Credential = New-Object System.Management.Automation.PSCredential($EmailFrom, $SecurePassword)
$Body = "Selenium test results attached."
$Attachments = @()
if (Test-Path $TestResultsTrx -and (Get-Item $TestResultsTrx).Length -gt 0) { $Attachments += $TestResultsTrx }
if (Test-Path $TestResultsHtml -and (Get-Item $TestResultsHtml).Length -gt 0) { $Attachments += $TestResultsHtml }

if ($Attachments.Count -gt 0) {
    try {
        Send-MailMessage -From $EmailFrom -To $EmailTo -Subject "Selenium Test Results" -Body $Body -SmtpServer $SmtpServer -Port $SmtpPort -UseSsl -Credential $Credential -Attachments $Attachments
        Write-Host "Email sent successfully with test results."
    } catch {
        Write-Host "Error sending email: $($_.Exception.Message)"
    }
} else {
    Write-Host "No valid test result files to attach. Email not sent."
}
