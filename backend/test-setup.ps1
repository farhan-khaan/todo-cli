#!/usr/bin/env pwsh
# Quick test script to verify backend setup

Write-Host "`n Testing Task CRUD API Backend Setup...`n" -ForegroundColor Cyan

# Test 1: Python
Write-Host "1. Checking Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "   OK $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "   ERROR Python not found" -ForegroundColor Red
    exit 1
}

# Test 2: Project structure
Write-Host "`n2. Checking project structure..." -ForegroundColor Yellow
$requiredDirs = @("app", "tests", "alembic")
foreach ($dir in $requiredDirs) {
    if (Test-Path $dir) {
        Write-Host "   OK $dir/ exists" -ForegroundColor Green
    } else {
        Write-Host "   ERROR $dir/ missing" -ForegroundColor Red
    }
}

# Test 3: Required files
Write-Host "`n3. Checking required files..." -ForegroundColor Yellow
$requiredFiles = @(
    "app/main.py",
    "app/config.py",
    "app/database.py",
    "app/models/task.py",
    "requirements.txt",
    ".env"
)
foreach ($file in $requiredFiles) {
    if (Test-Path $file) {
        Write-Host "   OK $file" -ForegroundColor Green
    } else {
        Write-Host "   WARN $file missing" -ForegroundColor Yellow
        if ($file -eq ".env") {
            Write-Host "      Run: Copy-Item .env.example .env" -ForegroundColor Gray
        }
    }
}

# Test 4: Check if dependencies installed
Write-Host "`n4. Checking dependencies..." -ForegroundColor Yellow
$depsInstalled = $false
try {
    python -c "import fastapi" 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   OK FastAPI installed" -ForegroundColor Green
        $depsInstalled = $true
    } else {
        Write-Host "   ERROR FastAPI not installed" -ForegroundColor Red
    }
} catch {
    Write-Host "   ERROR Dependencies not installed" -ForegroundColor Red
}

# Test 5: Try importing app
if ($depsInstalled) {
    Write-Host "`n5. Testing app imports..." -ForegroundColor Yellow
    $result = python -c "import sys; sys.path.insert(0, '.'); from app.main import app; from app.config import settings; from app.models.task import Task; print('OK')" 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   OK All imports successful" -ForegroundColor Green
    } else {
        Write-Host "   ERROR Import failed: $result" -ForegroundColor Red
    }
}

# Summary
Write-Host "`n============================================================" -ForegroundColor Cyan
Write-Host "SUMMARY" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

if (-not $depsInstalled) {
    Write-Host "`nDependencies not installed yet" -ForegroundColor Yellow
    Write-Host "`nNext steps:" -ForegroundColor Cyan
    Write-Host "  1. Run: .\setup.ps1" -ForegroundColor White
    Write-Host "  2. Update .env with your database URL" -ForegroundColor White
    Write-Host "  3. Run: pytest" -ForegroundColor White
} else {
    Write-Host "`nBackend setup looks good!" -ForegroundColor Green
    Write-Host "`nNext steps:" -ForegroundColor Cyan
    Write-Host "  1. Update .env with your database URL" -ForegroundColor White
    Write-Host "  2. Run migrations: alembic upgrade head" -ForegroundColor White
    Write-Host "  3. Run tests: pytest" -ForegroundColor White
    Write-Host "  4. Start server: uvicorn app.main:app --reload" -ForegroundColor White
}

Write-Host ""
