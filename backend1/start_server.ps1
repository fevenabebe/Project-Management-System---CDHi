Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "   Django Server Startup Script" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "[1/4] Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
Write-Host "Virtual environment activated!" -ForegroundColor Green
Write-Host ""

Write-Host "[2/4] Running database migrations..." -ForegroundColor Yellow
python manage.py migrate
Write-Host "Migrations completed!" -ForegroundColor Green
Write-Host ""

Write-Host "[3/4] Creating/checking test user..." -ForegroundColor Yellow
python manage.py create_test_user
Write-Host ""

Write-Host "[4/4] Starting Django development server..." -ForegroundColor Yellow
Write-Host "Server will be available at: http://127.0.0.1:8000/" -ForegroundColor Green
Write-Host "Admin panel: http://127.0.0.1:8000/admin/" -ForegroundColor Green
Write-Host ""
Write-Host "Test User Credentials:" -ForegroundColor Cyan
Write-Host "  Username: testuser" -ForegroundColor White
Write-Host "  Email: test@cdhi.com" -ForegroundColor White
Write-Host "  Password: Cdhi@123" -ForegroundColor White
Write-Host ""
Write-Host "Press CTRL+C to stop the server" -ForegroundColor Yellow
Write-Host "==========================================" -ForegroundColor Cyan
python manage.py runserver

