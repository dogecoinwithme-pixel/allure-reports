# Bandit security analysis runner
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

# Run Bandit security analysis
$banditLog = "$scriptDir\bandit.log"
try {
    bandit -r "$scriptDir\..\tests" > $banditLog
    Write-Host "Bandit security analysis completed."
} catch {
    Write-Host "Error running Bandit: $_"
}

# Email summary
$Summary = ""
if (Test-Path $banditLog) {
    $Summary = Get-Content $banditLog | Select-Object -First 20
}
if (-not $Summary) {
    $Summary = "No Bandit summary found."
}
$Body = "Bandit security analysis summary:\n$Summary"

try {
    Send-MailMessage -From $EmailFrom -To $EmailTo -Subject "Bandit Security Analysis Results" -Body $Body -SmtpServer $SMTPServer -Port $SMTPPort -UseSsl -Credential (New-Object System.Management.Automation.PSCredential($Username, (ConvertTo-SecureString $Password -AsPlainText -Force)))
    Write-Host "Bandit summary sent to dev team."
} catch {
    Write-Host "Error sending Bandit email: $_"
}
