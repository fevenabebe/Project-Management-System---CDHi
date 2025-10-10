@echo off
echo ==========================================
echo   CDHI Backend - One-Command Setup
echo ==========================================
echo.

echo [1/5] Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    echo Make sure Python is installed and in your PATH
    pause
    exit /b 1
)
echo Virtual environment created!
echo.

echo [2/5] Activating virtual environment...
call venv\Scripts\activate
echo Activated!
echo.

echo [3/5] Installing all dependencies from requirements.txt...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo All packages installed!
echo.

echo [4/5] Running database migrations...
python manage.py migrate
if %errorlevel% neq 0 (
    echo WARNING: Migrations had issues, but continuing...
)
echo Migrations completed!
echo.

echo [5/5] Creating test user...
python manage.py create_test_user
echo.

echo ==========================================
echo   Setup Complete!
echo ==========================================
echo.
echo Test User Credentials:
echo   Username: testuser
echo   Email: test@cdhi.com
echo   Password: Cdhi@123
echo.
echo Next Steps:
echo   1. Start the server: start_server.bat
echo   2. Or manually: python manage.py runserver
echo.
echo ==========================================
pause

