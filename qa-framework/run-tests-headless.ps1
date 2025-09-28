# Headless Playwright test runner using main script
param()

# Call main script with headless mode
& "$PSScriptRoot\run-tests.ps1" -mode "headless"
