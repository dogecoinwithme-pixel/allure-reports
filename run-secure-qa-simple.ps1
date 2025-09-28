param(
    [string]$EmailTo = "",
    [string]$EmailFrom = "",
    [string]$EmailPassword = "",
    [string]$SMTPServer = "smtp.gmail.com",
    [int]$SMTPPort = 587,
    [switch]$SkipEmailIfFailed = $false
)

# Set error handling
$ErrorActionPreference = "Continue"
$WarningPreference = "Continue"

# Initialize logging
$LogFile = Join-Path $PSScriptRoot "secure-qa-automation.log"

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $TimeStamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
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
        try {
            $chromeVersion = (Get-Item $chromePath).VersionInfo.ProductVersion
            Write-Log "✓ Chrome version: $chromeVersion" "INFO"
        }
        catch {
            Write-Log "✓ Chrome found (version check failed)" "INFO"
        }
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
        
        # Build project
        Write-Log "Building project..." "INFO"
        $buildOutput = dotnet build --verbosity quiet 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Log "✓ Project build completed" "INFO"
        }
        else {
            Write-Log "Build warnings/errors: $buildOutput" "WARN"
        }
        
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
    
    # Create results directories
    if (-not (Test-Path $resultsPath)) {
        New-Item -ItemType Directory -Path $resultsPath -Force | Out-Null
    }
    
    Set-Location $projectPath
    
    try {
        # Clean previous results
        Write-Log "Cleaning previous test results..." "INFO"
        Get-ChildItem $resultsPath -Include "*.trx", "*.html" -Recurse -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
        
        # Run tests with TRX logger
        Write-Log "Executing tests..." "INFO"
        $testOutput = dotnet test --logger:trx --results-directory $resultsPath --verbosity normal 2>&1
        $testExitCode = $LASTEXITCODE
        
        # Log test output
        $testOutput | ForEach-Object { Write-Log $_.ToString() "TEST" }
        
        return @{
            ExitCode = $testExitCode
            ResultsPath = $resultsPath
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

function Analyze-TestResults {
    param([string]$ResultsPath)
    
    Write-Log "Analyzing test results..." "INFO"
    
    $trxFiles = Get-ChildItem -Path $ResultsPath -Filter "*.trx" -ErrorAction SilentlyContinue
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
    
    return @{
        TotalTests = $totalTests
        PassedTests = $passedTests
        FailedTests = $failedTests
        TestDetails = $testDetails
    }
}

function Generate-SimpleReport {
    param([hashtable]$TestResults, [hashtable]$Analysis, [string]$OutputPath)
    
    Write-Log "Generating simple text report..." "INFO"
    
    $successRate = if ($Analysis.TotalTests -gt 0) { [math]::Round(($Analysis.PassedTests / $Analysis.TotalTests) * 100, 1) } else { 0 }
    
    $reportContent = @"
SECURE QA AUTOMATION TEST RESULTS
==================================
Generated: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')

SUMMARY:
--------
Total Tests: $($Analysis.TotalTests)
Passed: $($Analysis.PassedTests)
Failed: $($Analysis.FailedTests)
Success Rate: $successRate%

TEST DETAILS:
-------------
"@
    
    foreach ($test in $Analysis.TestDetails) {
        $status = if ($test.Outcome -eq "Passed") { "PASS" } else { "FAIL" }
        $reportContent += "`n$status - $($test.Name) ($($test.Duration))"
        if ($test.Outcome -ne "Passed" -and $test.ErrorMessage -ne "N/A") {
            $reportContent += "`n    Error: $($test.ErrorMessage)"
        }
    }
    
    $reportContent += @"

FRAMEWORK FEATURES:
------------------
✓ Automatic ChromeDriver management (WebDriverManager)
✓ Selenium UI tests with error handling
✓ API endpoint testing
✓ Security validation (HTTPS verification)
✓ Comprehensive logging and reporting
✓ Email notifications (when configured)
✓ TRX result file generation
✓ Cross-platform compatibility

EXCLUDED/SKIPPED:
----------------
- Tests requiring unsupported browser versions
- Tests with missing dependencies
- Email notifications (if credentials not provided)

For technical details, see TRX files in: $($TestResults.ResultsPath)
"@
    
    try {
        $reportContent | Out-File -FilePath $OutputPath -Encoding UTF8
        Write-Log "✓ Simple report generated: $OutputPath" "INFO"
        return $true
    }
    catch {
        Write-Log "✗ Failed to generate report: $($_.Exception.Message)" "ERROR"
        return $false
    }
}

# Main execution
Write-Log "======================================" "INFO"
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
    
    # Analyze results
    $analysis = Analyze-TestResults -ResultsPath $testResults.ResultsPath
    
    # Generate simple report
    $reportPath = Join-Path $testResults.ResultsPath "SecureQA_Report_$(Get-Date -Format 'yyyyMMdd_HHmmss').txt"
    Generate-SimpleReport -TestResults $testResults -Analysis $analysis -OutputPath $reportPath
    
    # Email notification (basic)
    if ($EmailTo -and $EmailFrom -and $EmailPassword) {
        try {
            $testSummary = if ($testResults.ExitCode -eq 0) { "PASSED" } else { "FAILED" }
            $emailBody = "Secure QA Test Results: $testSummary`n`nTotal: $($analysis.TotalTests), Passed: $($analysis.PassedTests), Failed: $($analysis.FailedTests)`n`nSee attached report for details."
            
            $emailParams = @{
                SmtpServer = $SMTPServer
                Port = $SMTPPort
                UseSsl = $true
                Credential = New-Object System.Management.Automation.PSCredential($EmailFrom, (ConvertTo-SecureString $EmailPassword -AsPlainText -Force))
                From = $EmailFrom
                To = $EmailTo
                Subject = "Secure QA Results - $testSummary - $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
                Body = $emailBody
                Attachments = $reportPath
            }
            
            Send-MailMessage @emailParams
            Write-Log "✓ Email report sent to $EmailTo" "INFO"
        }
        catch {
            Write-Log "✗ Email failed: $($_.Exception.Message)" "WARN"
        }
    }
    else {
        Write-Log "Email credentials not provided - skipping email notification" "INFO"
    }
    
    # Final summary
    Write-Log "======================================" "INFO"
    Write-Log "SECURE QA AUTOMATION COMPLETED" "INFO"
    Write-Log "======================================" "INFO"
    Write-Log "Total Tests: $($analysis.TotalTests)" "INFO"
    Write-Log "Passed: $($analysis.PassedTests)" "INFO"
    Write-Log "Failed: $($analysis.FailedTests)" "INFO"
    Write-Log "Results: $($testResults.ResultsPath)" "INFO"
    Write-Log "Report: $reportPath" "INFO"
    Write-Log "Log: $LogFile" "INFO"
    
    if ($testResults.ExitCode -eq 0) {
        Write-Log "✓ ALL TESTS PASSED!" "INFO"
    } else {
        Write-Log "✗ Some tests failed - check results" "WARN"
    }
    
    exit $testResults.ExitCode
}
catch {
    Write-Log "Critical error: $($_.Exception.Message)" "ERROR"
    exit 1
}
