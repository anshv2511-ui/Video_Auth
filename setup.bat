@echo off
echo ================================
echo Video Authentication System Setup
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo [1/6] Installing Django and dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2/6] Creating database migrations...
python manage.py makemigrations accounts
python manage.py makemigrations videos

echo.
echo [3/6] Applying migrations to database...
python manage.py migrate

echo.
echo [4/6] Creating media directories...
if not exist "media" mkdir media
if not exist "media\videos" mkdir media\videos

echo.
echo [5/6] Collecting static files (if needed)...
REM python manage.py collectstatic --noinput

echo.
echo [6/6] Setup complete!
echo.
echo ================================
echo   SETUP COMPLETED SUCCESSFULLY
echo ================================
echo.
echo Next steps:
echo 1. Create superuser (optional): python manage.py createsuperuser
echo 2. Start development server: python manage.py runserver
echo 3. Open browser: http://127.0.0.1:8000/
echo.
echo Admin interface: http://127.0.0.1:8000/admin/
echo.
pause