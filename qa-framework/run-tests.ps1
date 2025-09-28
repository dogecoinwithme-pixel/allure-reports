param([string]$mode = 'headed')
# Always run from the script's directory (qa-framework/qa-framework)
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $scriptDir

# Configurable parameters
$ConfigPath = "$scriptDir\run-tests.config.ps1"
if (Test-Path $ConfigPath) {
    . $ConfigPath
} else {
    $EmailFrom = "dogecoinwithme@gmail.com"
    $EmailTo = "eddiegaines759@gmail.com,dogecoinwithme@gmail.com"
    $SMTPServer = "smtp.gmail.com"
    $SMTPPort = 587
    $Username = "dogecoinwithme@gmail.com"
    $Password = "lvoz gyjh zuab dsya" # Use Gmail App Password

# Logging
$LogPath = "$scriptDir\run-tests.log"
function Log($msg) {
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -Path $LogPath -Value "$timestamp $msg"
    Write-Host "$timestamp $msg"
}

# Check for Playwright and Allure
function Test-ToolInstalled {
    param([string]$tool)
    $output = npx $tool --version 2>$null
    if ($null -eq $output) {
        Log "ERROR: $tool is not installed or not found in PATH."
        exit 1
    }
}
Test-ToolInstalled "playwright"
Test-ToolInstalled "allure"

if ($mode -eq "headless") {
    $pwMode = "--headless"
} else {
    $pwMode = "--headed"
}

# Clean old Allure results and report
try {
    if (Test-Path allure-results) { Remove-Item -Recurse -Force allure-results }
    if (Test-Path allure-report) { Remove-Item -Recurse -Force allure-report }
    Log "Cleaned old results."
} catch {
    Log "Error cleaning old results: $_"
}

# Run Playwright tests
$pwExit = 0
try {
    npx playwright test $pwMode
    Log "Playwright tests completed."
} catch {
    Log "Error running Playwright tests: $_"
    $pwExit = 1
}

# Add a delay to ensure all results are written before generating the report
Start-Sleep -Seconds 5
$allureExit = 0
try {
    npx allure generate allure-results --clean -o allure-report
    Log "Allure report generated."
} catch {
    Log "Error generating Allure report: $_"
    $allureExit = 1
}

# Wait for report generation to finish, then open in browser
if (Test-Path allure-report\index.html) {
    Start-Process "$(Resolve-Path allure-report\index.html)"
    Log "Allure report opened in browser."
} else {
    Log "Allure report not found. Please check for errors."
}

# Zip the Playwright HTML report and Allure report folders
$zipExit = 0
$zipSize = 0
try {
    $zipItems = @()
    $zipItems += Get-ChildItem -Path reports -File | Where-Object { $_.Extension -notin '.webm','.mp4','.zip','.trace' -and $_.Length -lt 10000000 } | Select-Object -ExpandProperty FullName
    if (Test-Path 'allure-report') {
        $mainReportFiles = @('index.html','styles.css','app.js','favicon.ico')
        foreach ($file in $mainReportFiles) {
            $filePath = Join-Path 'allure-report' $file
            if (Test-Path $filePath) {
                $zipItems += $filePath
            }
        }
    }
    # Filter out suspicious file types before zipping
    $safeZipItems = @()
    foreach ($item in $zipItems) {
        $ext = [System.IO.Path]::GetExtension($item)
        if ($ext -notin '.exe', '.bat', '.cmd', '.js', '.msi', '.vbs', '.scr', '.pif', '.com', '.cpl', '.jar', '.wsf', '.ps1') {
            $safeZipItems += $item
        }
    }
    Compress-Archive -Path $safeZipItems -DestinationPath PlaywrightReport.zip -Force
    $zipSize = (Get-Item PlaywrightReport.zip).Length
    Log "Reports zipped. Size: $zipSize bytes."
} catch {
    Log "Error zipping reports: $_"
    $zipExit = 1
}

# Send email with summary and attach zip if small (<7MB)
$Subject = "Playwright Test Results"
$ReportPath = "reports\index.html"
$Summary = ""
function Get-FixSuggestion($errorLine) {
    if ($errorLine -match "element not found") {
        return "Check selector and page load timing."
    } elseif ($errorLine -match "timeout") {
        return "Increase timeout or check network issues."
    } elseif ($errorLine -match "assertion failed") {
        return "Verify expected value and test data."
    } else {
        return "Review error context and stack trace."
    }
}

$Summary = ""
if (Test-Path $ReportPath) {
    $failures = Get-Content $ReportPath | Select-String -Pattern "failed|error|exception" | ForEach-Object { $_.Line }
    if ($failures) {
        $Body += "`n`nTest Failures and Errors:`n"
        foreach ($line in $failures) {
            $Body += "$line`n"
            $Body += "Suggested Fix: $(Get-FixSuggestion($line))`n"
        }
    } else {
        $Body += "`n`nNo summary found in report."
    }
}
}
if (-not $Summary) {
    $Summary = "No summary found in report."
}

# Add Allure report URL to email body
$AllureReportUrl = "file://$scriptDir/allure-report/index.html"
$Body = "Playwright test results summary:\n$Summary\n\nAllure Report: $AllureReportUrl"

$attachZip = $false
if ($zipSize -gt 0 -and $zipSize -lt 7000000) {
    $attachZip = $true
}

try {
    Log "Attempting to send email..."
    Log "SMTP Server: $SMTPServer"
    Log "SMTP Port: $SMTPPort"
    Log "Email From: $EmailFrom"
    Log "Email To: $EmailTo"
    Log "Subject: $Subject"
    Log "Body: $Body"
    if ($attachZip) {
        Log "Attaching PlaywrightReport.zip (size: $zipSize bytes)"
        $AttachmentPath = "PlaywrightReport.zip"
        Write-Host "Attachment path: $AttachmentPath" | Tee-Object -FilePath $LogFile -Append
        Write-Host "Email recipients: $EmailTo" | Tee-Object -FilePath $LogFile -Append
        if (Test-Path $AttachmentPath -and ((Get-Item $AttachmentPath).Length -gt 0)) {
            try {
                Send-MailMessage -From $EmailFrom -To $EmailTo -Subject $Subject -Body $Body -SmtpServer $SMTPServer -Port $SMTPPort -UseSsl -Credential (New-Object System.Management.Automation.PSCredential($Username, (ConvertTo-SecureString $Password -AsPlainText -Force))) -Attachments $AttachmentPath
                Write-Host "Email sent successfully with attachment." | Tee-Object -FilePath $LogFile -Append
            } catch {
                Write-Host "Error sending email with attachment: $($_.Exception.Message)" | Tee-Object -FilePath $LogFile -Append
                Write-Host "Attachment blocked or too large, sending email with only report link." | Tee-Object -FilePath $LogFile -Append
                try {
                    $BodyNoAttachment = $Body + "`n`nAttachment was blocked or too large. Please view the report online: file://C:/Users/dogeboy/qa-framework/qa-framework/allure-report/index.html"
                    Send-MailMessage -From $EmailFrom -To $EmailTo -Subject $Subject -Body $BodyNoAttachment -SmtpServer $SMTPServer -Port $SMTPPort -UseSsl -Credential (New-Object System.Management.Automation.PSCredential($Username, (ConvertTo-SecureString $Password -AsPlainText -Force)))
                    Write-Host "Email sent successfully (report link only)." | Tee-Object -FilePath $LogFile -Append
                } catch {
                    Write-Host "Error sending email (report link only): $($_.Exception.Message)" | Tee-Object -FilePath $LogFile -Append
                }
            }
        } else {
            Write-Host "Attachment not found or empty, sending email with only report link." | Tee-Object -FilePath $LogFile -Append
            try {
                $BodyNoAttachment = $Body + "`n`nAttachment not found or empty. Please view the report online: file://C:/Users/dogeboy/qa-framework/qa-framework/allure-report/index.html"
                Send-MailMessage -From $EmailFrom -To $EmailTo -Subject $Subject -Body $BodyNoAttachment -SmtpServer $SMTPServer -Port $SMTPPort -UseSsl -Credential (New-Object System.Management.Automation.PSCredential($Username, (ConvertTo-SecureString $Password -AsPlainText -Force)))
                Write-Host "Email sent successfully (report link only)." | Tee-Object -FilePath $LogFile -Append
            } catch {
                Write-Host "Error sending email (report link only): $($_.Exception.Message)" | Tee-Object -FilePath $LogFile -Append
            }
        }
        Log "Report summary and zip sent to dev team."
    } else {
        try {
            Send-MailMessage -From $EmailFrom -To $EmailTo -Subject $Subject -Body $Body -SmtpServer $SMTPServer -Port $SMTPPort -UseSsl -Credential (New-Object System.Management.Automation.PSCredential($Username, (ConvertTo-SecureString $Password -AsPlainText -Force)))
            Write-Host "Email sent successfully (no attachment)." | Tee-Object -FilePath $LogFile -Append
        } catch {
            Write-Host "Error sending email (no attachment): $($_.Exception.Message)" | Tee-Object -FilePath $LogFile -Append
        }
        Log "Report summary sent to dev team."
    }
} catch {
    Log "Error sending email: $_"
}

# Exit codes for CI/CD
if ($pwExit -ne 0 -or $allureExit -ne 0 -or $zipExit -ne 0) {
    Log "Script finished with errors."
    exit 1
} else {
    Log "Script finished successfully."
    exit 0
}
