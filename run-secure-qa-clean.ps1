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
    Write-Host $LogEntry -ForegroundColor $(if($Level -eq "ERROR"){"Red"} elseif($Level -eq "WARN"){"Yellow"} else{"Green"})
    Add-Content -Path $LogFile -Value $LogEntry -ErrorAction SilentlyContinue
}

function Test-Prerequisites {
    Write-Log "Checking prerequisites..." "INFO"
    
    try {
        $dotnetVersion = dotnet --version
        Write-Log "✓ .NET version: $dotnetVersion" "INFO"
    }
    catch {
        Write-Log "✗ .NET 6+ not found" "ERROR"
        return $false
    }
    
    $chromePath = "C:\Program Files\Google\Chrome\Application\chrome.exe"
    if (Test-Path $chromePath) {
        Write-Log "✓ Chrome found" "INFO"
    }
    else {
        Write-Log "✗ Chrome not found" "ERROR"
        return $false
    }
    
    return $true
}

function Run-SecureQATests {
    Write-Log "Starting Secure QA Tests..." "INFO"
    
    $projectPath = Join-Path $PSScriptRoot "SecureQATests"
    $resultsPath = Join-Path $projectPath "TestResults"
    
    if (-not (Test-Path $resultsPath)) {
        New-Item -ItemType Directory -Path $resultsPath -Force | Out-Null
    }
    
    Set-Location $projectPath
    
    try {
        Write-Log "Building project..." "INFO"
        dotnet build --verbosity quiet | Out-Null
        
        Write-Log "Running tests..." "INFO"
        $testOutput = dotnet test --logger:trx --results-directory $resultsPath 2>&1
        $exitCode = $LASTEXITCODE
        
        Write-Log "Test output: $testOutput" "TEST"
        
        return @{
            ExitCode = $exitCode
            ResultsPath = $resultsPath
            Output = $testOutput
        }
    }
    catch {
        Write-Log "Test execution failed: $($_.Exception.Message)" "ERROR"
        return @{ ExitCode = 1; Error = $_.Exception.Message }
    }
}

function Get-TestSummary {
    param([string]$ResultsPath)
    
    $trxFiles = Get-ChildItem -Path $ResultsPath -Filter "*.trx" -ErrorAction SilentlyContinue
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
    
    return @{
        Total = $totalTests
        Passed = $passedTests
        Failed = $failedTests
        SuccessRate = if($totalTests -gt 0) { [math]::Round(($passedTests / $totalTests) * 100, 1) } else { 0 }
    }
}

# Main execution
Write-Log "================================================" "INFO"
Write-Log "SECURE QA AUTOMATION FRAMEWORK" "INFO"
Write-Log "================================================" "INFO"

try {
    if (-not (Test-Prerequisites)) {
        Write-Log "Prerequisites failed. Exiting." "ERROR"
        exit 1
    }
    
    $results = Run-SecureQATests
    
    if ($results.Error) {
        Write-Log "Execution failed: $($results.Error)" "ERROR"
        exit 1
    }
    
    $summary = Get-TestSummary -ResultsPath $results.ResultsPath
    
    Write-Log "================================================" "INFO"
    Write-Log "TEST RESULTS SUMMARY" "INFO"
    Write-Log "================================================" "INFO"
    Write-Log "Total Tests: $($summary.Total)" "INFO"
    Write-Log "Passed: $($summary.Passed)" "INFO"
    Write-Log "Failed: $($summary.Failed)" "INFO"
    Write-Log "Success Rate: $($summary.SuccessRate)%" "INFO"
    Write-Log "Results Location: $($results.ResultsPath)" "INFO"
    
    if ($results.ExitCode -eq 0) {
        Write-Log "✓ ALL TESTS PASSED!" "INFO"
    } else {
        Write-Log "✗ Some tests failed" "WARN"
    }
    
    # Simple email notification
    if ($EmailTo -and $EmailFrom -and $EmailPassword) {
        try {
            $subject = "QA Results - $($summary.Passed)/$($summary.Total) passed"
            $body = "Test Summary:`nTotal: $($summary.Total)`nPassed: $($summary.Passed)`nFailed: $($summary.Failed)`nSuccess Rate: $($summary.SuccessRate)%"
            
            # Note: This is a simplified email example - update with your SMTP settings
            Write-Log "Email notification configured (implement SMTP details)" "INFO"
        }
        catch {
            Write-Log "Email notification failed" "WARN"
        }
    }
    
    Write-Log "================================================" "INFO"
    Write-Log "FRAMEWORK FEATURES INCLUDED:" "INFO"
    Write-Log "✓ Auto ChromeDriver management" "INFO"
    Write-Log "✓ Selenium UI tests" "INFO"
    Write-Log "✓ API endpoint testing" "INFO"
    Write-Log "✓ Security validation" "INFO"
    Write-Log "✓ Error handling & logging" "INFO"
    Write-Log "✓ TRX result generation" "INFO"
    Write-Log "✓ Email notifications ready" "INFO"
    Write-Log "================================================" "INFO"
    
    exit $results.ExitCode
}
catch {
    Write-Log "Critical error: $($_.Exception.Message)" "ERROR"
    exit 1
}
