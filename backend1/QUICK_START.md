# 🚀 Quick Start Guide

## One-Command Startup

Just run one of these commands to start everything automatically:

### Windows (Recommended)
```cmd
start_server.bat
```
**Or double-click** `start_server.bat` in File Explorer

### PowerShell
```powershell
.\start_server.ps1
```

### Cross-Platform (Python)
```bash
python startup.py
```

---

## What Happens Automatically? ✨

When you run any startup script:

1. ✅ Activates virtual environment
2. ✅ Runs database migrations
3. ✅ Creates test user (if doesn't exist)
4. ✅ Starts Django development server

---

## 🔐 Test User Credentials

| Field | Value |
|-------|-------|
| **Username** | `testuser` |
| **Email** | `test@cdhi.com` |
| **Password** | `Cdhi@123` |
| **Privileges** | Superuser/Admin |

> **Note:** You can log in using either email or username

---

## 🌐 Access URLs

After starting the server:

- **Main App:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/
- **API Root:** http://127.0.0.1:8000/api/

---

## 🛑 Stop the Server

Press `CTRL + C` in the terminal

---

## ⚙️ Manual Commands (If Needed)

### Activate Virtual Environment
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Create/Check Test User
```bash
python manage.py create_test_user
```

### Run Migrations
```bash
python manage.py migrate
```

### Start Server
```bash
python manage.py runserver
```

---

## 📋 First-Time Setup Only

If this is your first time:

1. Make sure Python 3.x is installed
2. Open terminal in `backend1` directory
3. Run: `python -m venv venv`
4. Run: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
5. Run: `pip install -r requirements.txt`
6. Then use the quick start commands above!

---

## 💡 Tips

- The test user is created automatically on first run
- Running the script multiple times is safe - it won't create duplicate users
- All migrations are applied automatically
- The server runs on port 8000 by default

---

## ❓ Having Issues?

1. Make sure virtual environment is activated
2. Ensure all packages are installed: `pip install -r requirements.txt`
3. Check that Python 3.x is installed
4. See `README.md` for detailed troubleshooting

---

**Happy Coding! 🎉**

