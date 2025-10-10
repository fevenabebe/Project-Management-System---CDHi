# Backend Setup Instructions

## Prerequisites
- Python 3.x installed on your system

## Quick Start (Automated)

### Option 1: Windows Batch Script (Recommended for Windows)
Simply double-click or run:
```bash
start_server.bat
```

### Option 2: PowerShell Script
```powershell
.\start_server.ps1
```

### Option 3: Python Startup Script (Cross-platform)
```bash
python startup.py
```

All automated scripts will:
1. ✓ Activate virtual environment
2. ✓ Run database migrations
3. ✓ Create test user automatically
4. ✓ Start the development server

## Test User Credentials
A test user is automatically created when you run the startup scripts:

- **Username:** `testuser`
- **Email:** `test@cdhi.com`
- **Password:** `Cdhi@123`

This user has admin/superuser privileges. You can log in using either the email or username.

---

## Manual Setup (If needed)

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Create Test User
```bash
python manage.py create_test_user
```

### 6. Start Development Server
```bash
python manage.py runserver
```

---

## Installed Packages
- Django 4.2.11
- Django REST Framework 3.14.0
- Django REST Framework SimpleJWT 5.3.0
- Django CORS Headers 4.3.1
- Django Jazzmin 3.0.1 (Admin UI)
- Pillow 11.3.0 (Image Processing)
- PyJWT 2.9.0
- setuptools 80.9.0
- Additional dependencies: pytz, sqlparse, asgiref, tzdata

## Server URLs
- **Main Application:** `http://127.0.0.1:8000/`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`
- **API Root:** `http://127.0.0.1:8000/api/`

## Custom Management Commands

### Create Test User
```bash
python manage.py create_test_user
```
Creates a test user with email `test@cdhi.com` and password `Cdhi@123` (if it doesn't already exist).

