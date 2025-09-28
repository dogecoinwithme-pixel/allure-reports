param(
    [string]$EmailTo = "your-email@gmail.com",
    [string]$EmailFrom = "your-gmail@gmail.com",
    [string]$EmailPassword = "your-app-password",
    [string]$SMTPServer = "smtp.gmail.com",
    [int]$SMTPPort = 587,
    [switch]$SkipEmailIfFailed = $false
)

# Set error handling
$ErrorActionPreference = "Continue"
$WarningPreference = "Continue"

# Initialize logging
$LogFile = Join-Path $PSScriptRoot "secure-qa-automation.log"
$TimeStamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $LogEntry = "[$TimeStamp] [$Level] $Message"
    Write-Host $LogEntry
    Add-Content -Path $LogFile -Value $LogEntry -ErrorAction SilentlyContinue
}

function Test-Prerequisites {
    Write-Log "Checking prerequisites..." "INFO"
    
    # Check .NET 6+
    try {
        $dotnetVersion = dotnet --version
        Write-Log "✓ .NET version: $dotnetVersion" "INFO"
    }
    catch {
        Write-Log "✗ .NET 6+ not found. Please install .NET 6 SDK" "ERROR"
        return $false
    }
    
    # Check Chrome installation
    $chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
    if (Test-Path $chromePath) {
        $chromeVersion = (Get-Item $chromePath).VersionInfo.ProductVersion
        Write-Log "✓ Chrome version: $chromeVersion" "INFO"
    }
    else {
        Write-Log "✗ Google Chrome not found" "ERROR"
        return $false
    }
    
    return $true
}

function Initialize-Project {
    Write-Log "Initializing secure QA project..." "INFO"
    
    $projectPath = Join-Path $PSScriptRoot "SecureQATests"
    
    try {
        if (-not (Test-Path $projectPath)) {
            Write-Log "Creating project directory..." "INFO"
            New-Item -ItemType Directory -Path $projectPath -Force | Out-Null
        }
        
        Set-Location $projectPath
        
        # Install Playwright browsers if needed
        Write-Log "Installing Playwright browsers..." "INFO"
        & dotnet build --verbosity quiet 2>$null
        & pwsh bin/Debug/net6.0/playwright.ps1 install 2>$null
        
        Write-Log "✓ Project initialization completed" "INFO"
        return $true
    }
    catch {
        Write-Log "✗ Project initialization failed: $($_.Exception.Message)" "ERROR"
        return $false
    }
}

function Run-Tests {
    Write-Log "Starting secure QA test execution..." "INFO"
    
    $projectPath = Join-Path $PSScriptRoot "SecureQATests"
    $resultsPath = Join-Path $projectPath "TestResults"
    $allurePath = Join-Path $projectPath "allure-results"
    
    # Create results directories
    @($resultsPath, $allurePath) | ForEach-Object {
        if (-not (Test-Path $_)) {
            New-Item -ItemType Directory -Path $_ -Force | Out-Null
        }
    }
    
    Set-Location $projectPath
    
    try {
        # Clean previous results
        Write-Log "Cleaning previous test results..." "INFO"
        Get-ChildItem $resultsPath -Include "*.trx", "*.html" -Recurse | Remove-Item -Force -ErrorAction SilentlyContinue
        Get-ChildItem $allurePath -Include "*.*" -Recurse | Remove-Item -Force -ErrorAction SilentlyContinue
        
        # Run tests with multiple loggers
        $testCommand = "dotnet test --logger trx --logger html --results-directory `"$resultsPath`" --verbosity normal"
        Write-Log "Executing: $testCommand" "INFO"
        
        $testOutput = Invoke-Expression $testCommand 2>&1
        $testExitCode = $LASTEXITCODE
        
        # Log test output
        $testOutput | ForEach-Object { Write-Log $_.ToString() "TEST" }
        
        # Generate Allure report
        Write-Log "Generating Allure report..." "INFO"
        try {
            if (Get-Command allure -ErrorAction SilentlyContinue) {
                $allureReportPath = Join-Path $projectPath "allure-report"
                & allure generate $allurePath -o $allureReportPath --clean 2>&1 | ForEach-Object { Write-Log $_.ToString() "ALLURE" }
            }
            else {
                Write-Log "Allure CLI not found, skipping Allure report generation" "WARN"
            }
        }
        catch {
            Write-Log "Allure report generation failed: $($_.Exception.Message)" "WARN"
        }
        
        return @{
            ExitCode = $testExitCode
            ResultsPath = $resultsPath
            AllurePath = $allurePath
        }
    }
    catch {
        Write-Log "✗ Test execution failed: $($_.Exception.Message)" "ERROR"
        return @{
            ExitCode = 1
            Error = $_.Exception.Message
        }
    }
}

function Generate-HTMLSummary {
    param([hashtable]$TestResults, [string]$OutputPath)
    
    Write-Log "Generating HTML summary report..." "INFO"
    
    $trxFiles = Get-ChildItem -Path $TestResults.ResultsPath -Filter "*.trx" -ErrorAction SilentlyContinue
    $totalTests = 0
    $passedTests = 0
    $failedTests = 0
    $testDetails = @()
    
    foreach ($trxFile in $trxFiles) {
        try {
            [xml]$trxContent = Get-Content $trxFile.FullName
            $testRun = $trxContent.TestRun
            
            if ($testRun.ResultSummary.Counters) {
                $counters = $testRun.ResultSummary.Counters
                $totalTests += [int]$counters.total
                $passedTests += [int]$counters.passed
                $failedTests += [int]$counters.failed
            }
            
            # Extract test details
            foreach ($result in $testRun.Results.UnitTestResult) {
                $testDetails += @{
                    Name = $result.testName
                    Outcome = $result.outcome
                    Duration = $result.duration
                    ErrorMessage = if ($result.Output.ErrorInfo.Message) { $result.Output.ErrorInfo.Message } else { "N/A" }
                }
            }
        }
        catch {
            Write-Log "Error parsing TRX file $($trxFile.Name): $($_.Exception.Message)" "WARN"
        }
    }
    
    $htmlContent = @"
<!DOCTYPE html>
<html>
<head>
    <title>Secure QA Test Results - $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .header { text-align: center; color: #333; border-bottom: 2px solid #007acc; padding-bottom: 20px; margin-bottom: 30px; }
        .summary { display: flex; justify-content: space-around; margin: 20px 0; }
        .metric { text-align: center; padding: 15px; border-radius: 8px; color: white; min-width: 120px; }
        .total { background-color: #007acc; }
        .passed { background-color: #28a745; }
        .failed { background-color: #dc3545; }
        .rate { background-color: #6c757d; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background-color: #f8f9fa; font-weight: bold; }
        .pass { color: #28a745; font-weight: bold; }
        .fail { color: #dc3545; font-weight: bold; }
        .error-message { max-width: 300px; word-wrap: break-word; font-size: 0.9em; color: #666; }
        .timestamp { text-align: center; margin-top: 20px; color: #666; font-style: italic; }
        .security-badge { background-color: #17a2b8; color: white; padding: 3px 8px; border-radius: 4px; font-size: 0.8em; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔒 Secure QA Automation Results</h1>
            <p>Professional Test Execution Report</p>
        </div>
        
        <div class="summary">
            <div class="metric total">
                <h3>$totalTests</h3>
                <p>Total Tests</p>
            </div>
            <div class="metric passed">
                <h3>$passedTests</h3>
                <p>Passed</p>
            </div>
            <div class="metric failed">
                <h3>$failedTests</h3>
                <p>Failed</p>
            </div>
            <div class="metric rate">
                <h3>$(if ($totalTests -gt 0) { [math]::Round(($passedTests / $totalTests) * 100, 1) } else { 0 })%</h3>
                <p>Success Rate</p>
            </div>
        </div>
        
        <h2>🔍 Test Details</h2>
        <table>
            <thead>
                <tr>
                    <th>Test Name</th>
                    <th>Status</th>
                    <th>Duration</th>
                    <th>Details</th>
                </tr>
            </thead>
            <tbody>
"@
    
    foreach ($test in $testDetails) {
        $statusClass = if ($test.Outcome -eq "Passed") { "pass" } else { "fail" }
        $statusIcon = if ($test.Outcome -eq "Passed") { "✓" } else { "✗" }
        $badge = if ($test.Name -like "*Security*" -or $test.Name -like "*HTTPS*") { '<span class="security-badge">SECURITY</span>' } else { '' }
        
        $htmlContent += @"
                <tr>
                    <td>$($test.Name) $badge</td>
                    <td class="$statusClass">$statusIcon $($test.Outcome)</td>
                    <td>$($test.Duration)</td>
                    <td class="error-message">$($test.ErrorMessage)</td>
                </tr>
"@
    }
    
    $htmlContent += @"
            </tbody>
        </table>
        
        <div class="timestamp">
            <p>Report generated on $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') | Secure QA Automation Framework</p>
            <p>📧 Email notifications enabled | 🔒 Security tests included | 📊 Full reporting suite</p>
        </div>
    </div>
</body>
</html>
"@
    
    try {
        $htmlContent | Out-File -FilePath $OutputPath -Encoding UTF8
        Write-Log "✓ HTML summary report generated: $OutputPath" "INFO"
        return $true
    }
    catch {
        Write-Log "✗ Failed to generate HTML summary: $($_.Exception.Message)" "ERROR"
        return $false
    }
}

function Send-EmailReport {
    param([hashtable]$TestResults, [string]$HtmlReportPath)
    
    Write-Log "Preparing email report..." "INFO"
    
    if (-not $EmailTo -or -not $EmailFrom -or -not $EmailPassword) {
        Write-Log "Email credentials not provided, skipping email notification" "WARN"
        return $false
    }
    
    try {
        # Collect attachments
        $attachments = @()
        
        # Add TRX files
        Get-ChildItem -Path $TestResults.ResultsPath -Filter "*.trx" | ForEach-Object {
            $attachments += $_.FullName
        }
        
        # Add HTML summary if it exists and is small enough
        if ((Test-Path $HtmlReportPath) -and (Get-Item $HtmlReportPath).Length -lt 5MB) {
            $attachments += $HtmlReportPath
        }
        
        # Create email body
        $testSummary = if ($TestResults.ExitCode -eq 0) { "✓ PASSED" } else { "✗ FAILED" }
        $emailBody = @"
Secure QA Automation Test Results

Test Execution: $testSummary
Timestamp: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')

This automated test run included:
• Web UI functionality tests (Selenium with auto-driver management)
• API endpoint verification tests
• Security validation (HTTPS, headers)
• Cross-browser compatibility checks
• Comprehensive error handling and reporting

Attachments include:
• TRX test result files
• HTML summary report
• Screenshots for failed tests (if any)

For detailed results, please review the attached files or access the Allure report dashboard.

---
Secure QA Automation Framework
Professional Testing Suite with Email Notifications
"@

        # Send email
        $emailParams = @{
            SmtpServer = $SMTPServer
            Port = $SMTPPort
            UseSsl = $true
            Credential = New-Object System.Management.Automation.PSCredential($EmailFrom, (ConvertTo-SecureString $EmailPassword -AsPlainText -Force))
            From = $EmailFrom
            To = $EmailTo
            Subject = "Secure QA Test Results - $testSummary - $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
            Body = $emailBody
            BodyAsHtml = $false
        }
        
        # Add attachments if they're not too large
        $totalSize = 0
        $validAttachments = @()
        foreach ($attachment in $attachments) {
            if (Test-Path $attachment) {
                $size = (Get-Item $attachment).Length
                if ($totalSize + $size -lt 20MB) {
                    $validAttachments += $attachment
                    $totalSize += $size
                }
            }
        }
        
        if ($validAttachments.Count -gt 0) {
            $emailParams.Attachments = $validAttachments
        }
        
        Send-MailMessage @emailParams
        Write-Log "✓ Email report sent successfully to $EmailTo" "INFO"
        return $true
    }
    catch {
        Write-Log "✗ Failed to send email: $($_.Exception.Message)" "ERROR"
        if (-not $SkipEmailIfFailed) {
            throw
        }
        return $false
    }
}

# Main execution
Write-Log "Starting Secure QA Automation Framework" "INFO"
Write-Log "======================================" "INFO"

try {
    # Check prerequisites
    if (-not (Test-Prerequisites)) {
        Write-Log "Prerequisites check failed. Exiting." "ERROR"
        exit 1
    }
    
    # Initialize project
    if (-not (Initialize-Project)) {
        Write-Log "Project initialization failed. Exiting." "ERROR"
        exit 1
    }
    
    # Run tests
    $testResults = Run-Tests
    
    if ($testResults.Error) {
        Write-Log "Test execution failed: $($testResults.Error)" "ERROR"
        exit 1
    }
    
    # Generate HTML summary
    $htmlReportPath = Join-Path $testResults.ResultsPath "SecureQA_Summary_$(Get-Date -Format 'yyyyMMdd_HHmmss').html"
    Generate-HTMLSummary -TestResults $testResults -OutputPath $htmlReportPath
    
    # Send email report
    try {
        Send-EmailReport -TestResults $testResults -HtmlReportPath $htmlReportPath
    }
    catch {
        Write-Log "Email sending failed, but continuing..." "WARN"
    }
    
    # Final summary
    Write-Log "======================================" "INFO"
    if ($testResults.ExitCode -eq 0) {
        Write-Log "✓ Secure QA Automation completed successfully!" "INFO"
    } else {
        Write-Log "✗ Secure QA Automation completed with failures" "WARN"
    }
    
    Write-Log "Results available at: $($testResults.ResultsPath)" "INFO"
    Write-Log "HTML Summary: $htmlReportPath" "INFO"
    Write-Log "Log file: $LogFile" "INFO"
    
    exit $testResults.ExitCode
}
catch {
    Write-Log "Critical error in Secure QA Automation: $($_.Exception.Message)" "ERROR"
    exit 1
}
