#!/usr/bin/env pwsh
# Backend setup script

Write-Host "🚀 Setting up Task CRUD API Backend..." -ForegroundColor Green

# Check Python
Write-Host "`n1. Checking Python installation..." -ForegroundColor Cyan
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python not found. Please install Python 3.11+" -ForegroundColor Red
    exit 1
}
Write-Host "✅ $pythonVersion" -ForegroundColor Green

# Create virtual environment
Write-Host "`n2. Creating virtual environment..." -ForegroundColor Cyan
if (Test-Path "venv") {
    Write-Host "⚠️  Virtual environment already exists" -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "✅ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`n3. Activating virtual environment..." -ForegroundColor Cyan
if ($IsWindows -or $env:OS -like "*Windows*") {
    & .\venv\Scripts\Activate.ps1
} else {
    & ./venv/bin/Activate.ps1
}
Write-Host "✅ Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host "`n4. Installing dependencies..." -ForegroundColor Cyan
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
Write-Host "✅ Dependencies installed" -ForegroundColor Green

# Copy .env if not exists
Write-Host "`n5. Setting up environment variables..." -ForegroundColor Cyan
if (Test-Path ".env") {
    Write-Host "⚠️  .env already exists" -ForegroundColor Yellow
} else {
    Copy-Item .env.example .env
    Write-Host "✅ .env created from .env.example" -ForegroundColor Green
    Write-Host "⚠️  Please update .env with your actual values" -ForegroundColor Yellow
}

# Run tests
Write-Host "`n6. Running tests..." -ForegroundColor Cyan
pytest -v
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ All tests passed!" -ForegroundColor Green
} else {
    Write-Host "❌ Some tests failed" -ForegroundColor Red
}

Write-Host "`n✨ Setup complete!" -ForegroundColor Green
Write-Host "`nNext steps:" -ForegroundColor Cyan
Write-Host "  1. Update backend/.env with your database URL and secrets"
Write-Host "  2. Run: cd backend && uvicorn app.main:app --reload"
Write-Host "  3. Visit: http://localhost:8000/api/v1/docs"
