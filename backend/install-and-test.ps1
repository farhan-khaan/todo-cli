#!/usr/bin/env pwsh
# Install dependencies and run tests

Write-Host "`n=== Installing Dependencies and Running Tests ===`n" -ForegroundColor Cyan

# Step 1: Check Python
Write-Host "Step 1: Checking Python..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "   Found: $pythonVersion`n" -ForegroundColor Green

# Step 2: Upgrade pip
Write-Host "Step 2: Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "   pip upgraded`n" -ForegroundColor Green

# Step 3: Install dependencies
Write-Host "Step 3: Installing dependencies..." -ForegroundColor Yellow
Write-Host "   This may take a few minutes...`n" -ForegroundColor Gray

$startTime = Get-Date
pip install -r requirements-dev.txt --quiet
$endTime = Get-Date
$duration = ($endTime - $startTime).TotalSeconds

Write-Host "   Dependencies installed in $([math]::Round($duration, 1)) seconds`n" -ForegroundColor Green

# Step 4: Verify key imports
Write-Host "Step 4: Verifying installations..." -ForegroundColor Yellow
$imports = @(
    "fastapi",
    "uvicorn",
    "sqlmodel",
    "pydantic",
    "pytest",
    "alembic"
)

foreach ($module in $imports) {
    python -c "import $module" 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   OK $module" -ForegroundColor Green
    } else {
        Write-Host "   ERROR $module failed to import" -ForegroundColor Red
    }
}

# Step 5: Run tests
Write-Host "`nStep 5: Running tests...`n" -ForegroundColor Yellow
Write-Host "=" * 60 -ForegroundColor Cyan

pytest -v --tb=short

Write-Host "`n" + ("=" * 60) -ForegroundColor Cyan

# Step 6: Show coverage
Write-Host "`nStep 6: Generating coverage report...`n" -ForegroundColor Yellow
pytest --cov=app --cov-report=term-missing --cov-report=html -q

# Summary
Write-Host "`n=== Summary ===" -ForegroundColor Cyan
Write-Host "   Dependencies: Installed" -ForegroundColor Green
Write-Host "   Tests: See results above" -ForegroundColor Yellow
Write-Host "   Coverage: See htmlcov/index.html" -ForegroundColor Yellow
Write-Host "`nNext: Review test results and fix any failures`n" -ForegroundColor White
