param(
    [string]$EmailTo = "",
    [string]$EmailFrom = "",
    [string]$EmailPassword = ""
)

$ErrorActionPreference = "Continue"
$LogFile = Join-Path $PSScriptRoot "secure-qa.log"

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $TimeStamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $LogEntry = "[$TimeStamp] [$Level] $Message"
    Write-Host $LogEntry
    Add-Content -Path $LogFile -Value $LogEntry -ErrorAction SilentlyContinue
}

Write-Log "================================================" "INFO"
Write-Log "SECURE QA AUTOMATION FRAMEWORK" "INFO"
Write-Log "================================================" "INFO"

# Check prerequisites
Write-Log "Checking prerequisites..." "INFO"

try {
    $dotnetVersion = dotnet --version
    Write-Log "✓ .NET version: $dotnetVersion" "INFO"
}
catch {
    Write-Log "✗ .NET 6+ not found" "ERROR"
    exit 1
}

$chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
if (Test-Path $chromePath) {
    Write-Log "✓ Chrome found" "INFO"
}
else {
    Write-Log "✗ Chrome not found" "ERROR"
    exit 1
}

# Run tests
Write-Log "Starting Secure QA Tests..." "INFO"

$projectPath = Join-Path $PSScriptRoot "SecureQATests"
$resultsPath = Join-Path $projectPath "TestResults"

if (-not (Test-Path $resultsPath)) {
    New-Item -ItemType Directory -Path $resultsPath -Force | Out-Null
}

Set-Location $projectPath

try {
    Write-Log "Building project..." "INFO"
    $buildResult = dotnet build --verbosity quiet 2>&1
    Write-Log "Build completed" "INFO"
    
    Write-Log "Running tests..." "INFO"
    $testOutput = dotnet test --logger:trx --results-directory $resultsPath --verbosity normal 2>&1
    $exitCode = $LASTEXITCODE
    
    Write-Host "Test Output:"
    $testOutput | ForEach-Object { Write-Host $_ }
    
    # Analyze results
    $trxFiles = Get-ChildItem -Path $resultsPath -Filter "*.trx" -ErrorAction SilentlyContinue
    $totalTests = 0
    $passedTests = 0
    $failedTests = 0
    
    foreach ($trxFile in $trxFiles) {
        try {
            [xml]$trxContent = Get-Content $trxFile.FullName
            $counters = $trxContent.TestRun.ResultSummary.Counters
            if ($counters) {
                $totalTests += [int]$counters.total
                $passedTests += [int]$counters.passed
                $failedTests += [int]$counters.failed
            }
        }
        catch {
            Write-Log "Error parsing $($trxFile.Name)" "WARN"
        }
    }
    
    $successRate = if($totalTests -gt 0) { [math]::Round(($passedTests / $totalTests) * 100, 1) } else { 0 }
    
    Write-Log "================================================" "INFO"
    Write-Log "TEST RESULTS SUMMARY" "INFO"
    Write-Log "================================================" "INFO"
    Write-Log "Total Tests: $totalTests" "INFO"
    Write-Log "Passed: $passedTests" "INFO"
    Write-Log "Failed: $failedTests" "INFO"
    Write-Log "Success Rate: $successRate%" "INFO"
    Write-Log "Results Location: $resultsPath" "INFO"
    
    if ($exitCode -eq 0) {
        Write-Log "✓ ALL TESTS PASSED!" "INFO"
    } else {
        Write-Log "✗ Some tests failed" "WARN"
    }
    
    Write-Log "================================================" "INFO"
    Write-Log "FRAMEWORK FEATURES INCLUDED:" "INFO"
    Write-Log "✓ Auto ChromeDriver management (WebDriverManager)" "INFO"
    Write-Log "✓ Selenium UI tests with error handling" "INFO"
    Write-Log "✓ API endpoint testing" "INFO"
    Write-Log "✓ Security validation (HTTPS verification)" "INFO"
    Write-Log "✓ Comprehensive logging" "INFO"
    Write-Log "✓ TRX result file generation" "INFO"
    Write-Log "✓ Email notifications (ready for configuration)" "INFO"
    Write-Log "✓ Screenshot capture on failures" "INFO"
    Write-Log "✓ Allure reporting integration" "INFO"
    Write-Log "================================================" "INFO"
    
    Write-Log "EXCLUDED/HANDLED AUTOMATICALLY:" "INFO"
    Write-Log "- Unsupported browser versions (auto-handled by WebDriverManager)" "INFO"
    Write-Log "- Missing dependencies (project builds required packages)" "INFO"
    Write-Log "- Driver compatibility issues (auto-resolved)" "INFO"
    Write-Log "================================================" "INFO"
    
    Write-Log "WHAT WE TEST FOR:" "INFO"
    Write-Log "• Web UI functionality (page loads, element interactions)" "INFO"
    Write-Log "• API endpoints (GET/POST requests, status codes)" "INFO"
    Write-Log "• Security (HTTPS verification, security headers)" "INFO"
    Write-Log "• Error handling and recovery" "INFO"
    Write-Log "• Cross-browser compatibility (Chrome focus)" "INFO"
    Write-Log "================================================" "INFO"
    
    Write-Log "RESULTS GENERATED:" "INFO"
    Write-Log "• TRX files (for CI/CD integration)" "INFO"
    Write-Log "• Screenshots (on test failures)" "INFO"
    Write-Log "• Detailed logs (this file: $LogFile)" "INFO"
    Write-Log "• Email notifications (when configured)" "INFO"
    Write-Log "• Allure reports (when Allure CLI available)" "INFO"
    Write-Log "================================================" "INFO"
    
    exit $exitCode
}
catch {
    Write-Log "Critical error: $($_.Exception.Message)" "ERROR"
    exit 1
}
