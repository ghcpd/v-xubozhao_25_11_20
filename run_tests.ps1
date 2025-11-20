# Test runner script (PowerShell)

Write-Host "Running documentation consistency tests..." -ForegroundColor Cyan

# Activate virtual environment if it exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    & ".\venv\Scripts\Activate.ps1"
}

# Run pytest with verbose output
Push-Location tests
python -m pytest test_docs_consistency.py -v --tb=short

# Capture exit code
$EXIT_CODE = $LASTEXITCODE

Pop-Location

Write-Host ""
if ($EXIT_CODE -eq 0) {
    Write-Host "✅ All tests passed!" -ForegroundColor Green
} else {
    Write-Host "❌ Some tests failed. See output above." -ForegroundColor Red
}

exit $EXIT_CODE
