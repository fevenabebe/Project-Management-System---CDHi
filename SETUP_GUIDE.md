# 🚀 Complete Setup Guide for New Developers

Welcome! This guide will help you set up the CDHI Project Management System from scratch.

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

### Required Software:
- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **Node.js 14+** - [Download Node.js](https://nodejs.org/)
- **Git** - [Download Git](https://git-scm.com/downloads/)
- **Code Editor** - VS Code, PyCharm, or your preferred editor

### Verify Installation:
Open a terminal/command prompt and run:
```bash
python --version    # Should show Python 3.8 or higher
node --version      # Should show Node 14 or higher
npm --version       # Should show npm 6 or higher
git --version       # Should show git version
```

---

## 📥 Step 1: Clone the Repository

```bash
# Clone the repository
git clone <repository-url>

# Navigate to the project directory
cd Project_MAnagment
```

---

## 🐍 Step 2: Backend Setup (Django)

### ⚡ Option 1: One-Command Installation (RECOMMENDED)

Navigate to backend directory and run the install script:

**Windows:**
```bash
cd backend1
install.bat
```
**Or just double-click `install.bat` in File Explorer!**

**Mac/Linux:**
```bash
cd backend1
chmod +x install.sh
./install.sh
```

This single command automatically:
- ✅ Creates virtual environment
- ✅ Activates virtual environment
- ✅ Installs ALL packages from `requirements.txt`
- ✅ Runs database migrations
- ✅ Creates test user

**That's it! Skip to Step 3 (Frontend Setup)**

---

### Option 2: Manual Installation (If you prefer step-by-step)

### 2.1 Navigate to Backend Directory
```bash
cd backend1
```

### 2.2 Create Virtual Environment
**Windows:**
```bash
python -m venv venv
```

**Mac/Linux:**
```bash
python3 -m venv venv
```

### 2.3 Activate Virtual Environment
**Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` at the beginning of your terminal prompt.

### 2.4 Install Python Dependencies from requirements.txt
```bash
pip install -r requirements.txt
```

This command reads `requirements.txt` and installs all packages:
- Django 4.2.11
- Django REST Framework 3.14.0
- Django CORS Headers 4.3.1
- Django Jazzmin 3.0.1 (Admin UI)
- JWT Authentication 5.3.0
- Pillow 11.3.0 (Image processing)
- setuptools 80.9.0
- And all other required packages

### 2.5 Run Database Migrations
```bash
python manage.py migrate
```

This creates all necessary database tables.

### 2.6 Create Test User (Automatic)
```bash
python manage.py create_test_user
```

This creates a test superuser with these credentials:
- **Username:** `testuser`
- **Email:** `test@cdhi.com`
- **Password:** `Cdhi@123`

### 2.7 (Optional) Create Your Own Superuser
If you want to create your own admin account:
```bash
python manage.py createsuperuser
```
Follow the prompts to enter email, username, and password.

### 2.8 Start Backend Server
```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

**Leave this terminal running!**

---

## ⚛️ Step 3: Frontend Setup (React)

### 3.1 Open a New Terminal
Keep the backend server running and open a **NEW** terminal window.

### 3.2 Navigate to Frontend Directory
```bash
cd CDHIPMS
```

### 3.3 Install Node Dependencies
```bash
npm install
```

This will install all required React packages including:
- React & React DOM
- Material-UI components
- Axios for API calls
- FullCalendar
- SweetAlert2
- And all other frontend dependencies

**Note:** This may take 2-5 minutes depending on your internet connection.

### 3.4 (Optional) If npm install fails:
If you encounter errors, try:
```bash
npm install --legacy-peer-deps
```

### 3.5 Start Frontend Development Server
```bash
npm start
```

The browser should automatically open to `http://localhost:3000/`

If it doesn't open automatically, manually navigate to: **http://localhost:3000/**

---

## ✅ Step 4: Verify Everything Works

### 4.1 Backend Verification
Open your browser and check:

1. **API Root:** http://127.0.0.1:8000/api/
   - Should show available endpoints

2. **Admin Panel:** http://127.0.0.1:8000/admin/
   - Login with: `test@cdhi.com` / `Cdhi@123`
   - Should see the Jazzmin admin interface

### 4.2 Frontend Verification
1. Frontend should open at: **http://localhost:3000/**
2. You should see the login page
3. Login with:
   - **Email:** `test@cdhi.com`
   - **Password:** `Cdhi@123`
4. After login, you should see the dashboard

### 4.3 Check Browser Console
- Press `F12` to open Developer Tools
- Check the Console tab
- There should be **no red errors**
- You might see some warnings (that's okay)

---

## 🎯 Quick Start (After Initial Setup)

After you've completed the setup once, use these commands to start the servers:

### Start Backend:
**Option 1: Automatic Script (Windows)**
```bash
cd backend1
start_server.bat
```
Just double-click `start_server.bat` in File Explorer!

**Option 2: Manual**
```bash
cd backend1
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
python manage.py runserver
```

### Start Frontend:
```bash
cd CDHIPMS
npm start
```

---

## 📁 Project Structure Overview

```
Project_MAnagment/
│
├── backend1/                          # Django Backend
│   ├── venv/                          # Virtual environment (created by you)
│   ├── api/                           # User authentication app
│   ├── projects/                      # Projects management
│   ├── tasks/                         # Tasks & activities
│   ├── events/                        # Calendar events
│   ├── todolist/                      # Todo items
│   ├── backend/                       # Django settings
│   │   ├── settings.py                # Main settings
│   │   └── urls.py                    # URL routing
│   ├── manage.py                      # Django management
│   ├── requirements.txt               # Python dependencies
│   ├── db.sqlite3                     # Database (created after migration)
│   ├── start_server.bat               # Quick start script (Windows)
│   ├── start_server.ps1               # PowerShell script
│   ├── startup.py                     # Python script
│   └── README.md                      # Backend documentation
│
├── CDHIPMS/                           # React Frontend
│   ├── node_modules/                  # Node packages (created by npm install)
│   ├── public/                        # Static files
│   ├── src/                           # React source code
│   │   ├── components/                # Reusable components
│   │   ├── views/                     # Page views
│   │   ├── context/                   # React context (Auth, etc.)
│   │   ├── utils/                     # Helper functions
│   │   ├── App.js                     # Main application
│   │   └── index.js                   # Entry point
│   ├── package.json                   # Node dependencies
│   └── package-lock.json              # Locked versions
│
├── SETUP_GUIDE.md                     # This file
├── INTEGRATION_COMPLETE.md            # Complete feature list
└── README.md                          # Project overview
```

---

## 🔧 Common Issues & Solutions

### Issue 1: "python not recognized"
**Solution:** Python is not in your PATH. 
- Reinstall Python and check "Add Python to PATH" during installation
- Or use `python3` instead of `python` (Mac/Linux)

### Issue 2: "venv\Scripts\activate is not recognized"
**Solution:** You're not in the backend1 directory.
```bash
cd backend1
venv\Scripts\activate
```

### Issue 3: "pip: command not found"
**Solution:** Virtual environment not activated.
- Make sure you see `(venv)` in your terminal
- Reactivate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)

### Issue 4: "npm: command not found"
**Solution:** Node.js not installed or not in PATH.
- Download and install Node.js from https://nodejs.org/

### Issue 5: Backend shows "Port 8000 already in use"
**Solution:** Another Django server is running.
- Find and close the other terminal running Django
- Or change port: `python manage.py runserver 8001`

### Issue 6: Frontend shows "Port 3000 already in use"
**Solution:** Another React app is running.
- Close the other application
- Or when prompted, press `Y` to run on a different port

### Issue 7: "Cannot connect to backend" errors in frontend
**Solution:** Backend is not running.
- Make sure Django server is running on http://127.0.0.1:8000/
- Check that you can access http://127.0.0.1:8000/api/ in your browser

### Issue 8: Login fails with correct credentials
**Solution:** 
1. Ensure test user was created:
   ```bash
   python manage.py create_test_user
   ```
2. Check backend terminal for errors
3. Clear browser cache and try again

### Issue 9: Database errors after pulling new code
**Solution:** Run migrations again:
```bash
python manage.py migrate
```

### Issue 10: Frontend shows blank page
**Solution:**
1. Check browser console (F12) for errors
2. Ensure backend is running
3. Clear browser cache (Ctrl+Shift+Delete)
4. Try in incognito/private mode

---

## 📚 Important Files & Configuration

### Backend Configuration (`backend1/backend/settings.py`)
```python
# Database (default: SQLite)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# API Base URL
# Frontend expects: http://127.0.0.1:8000/api/

# CORS Settings (allows frontend to connect)
CORS_ALLOW_ALL_ORIGINS = True  # For development only!
```

### Frontend Configuration (`CDHIPMS/src/utils/useAxios.js`)
```javascript
// Backend API URL
const baseURL = "http://127.0.0.1:8000/api";
```

---

## 🔐 Default Credentials

### Test User (Auto-Created):
- **Username:** `testuser`
- **Email:** `test@cdhi.com`
- **Password:** `Cdhi@123`
- **Type:** Superuser (full admin access)

### Access Points:
- **Frontend:** http://localhost:3000/
- **Backend API:** http://127.0.0.1:8000/api/
- **Admin Panel:** http://127.0.0.1:8000/admin/

---

## 🎓 Learning the Codebase

### Backend (Django):
1. **Models:** Check `backend1/api/models.py`, `backend1/projects/models.py`, etc.
2. **Views:** Check `views.py` files in each app
3. **URLs:** Check `urls.py` files to understand endpoints
4. **Serializers:** Check `serializers.py` files for API data structure

### Frontend (React):
1. **Components:** `CDHIPMS/src/components/` - Reusable UI components
2. **Views:** `CDHIPMS/src/views/` - Full page views
3. **API Calls:** `CDHIPMS/src/utils/useAxios.js` - How API calls are made
4. **Authentication:** `CDHIPMS/src/context/AuthContext.js` - Login/auth logic

---

## 📖 Additional Documentation

- **`backend1/README.md`** - Backend-specific guide
- **`backend1/QUICK_START.md`** - Quick reference
- **`backend1/API_ENDPOINTS.md`** - Complete API documentation
- **`INTEGRATION_COMPLETE.md`** - Feature overview

---

## 🧪 Testing the Application

### Manual Testing Steps:

1. **Login**
   - Go to http://localhost:3000/
   - Login with test credentials
   - Should redirect to dashboard

2. **Create Project**
   - Navigate to Projects
   - Click "Add Project"
   - Fill in details and save
   - Should appear in project list

3. **Create Activity**
   - Select a project
   - Create new activity
   - Add details and save

4. **Create Tasks**
   - Within an activity
   - Add tasks
   - Assign team members
   - Add checklist items

5. **Upload Files**
   - Open a task
   - Upload attachments
   - Verify download works

6. **Test Calendar**
   - Navigate to Calendar
   - Add events
   - Drag and drop to reschedule

---

## 🚀 Next Steps After Setup

1. **Explore the Application**
   - Click through all menus
   - Try creating projects, activities, tasks
   - Test all features

2. **Understand the Code**
   - Read through key files
   - Understand the API endpoints
   - Check how components interact

3. **Make Small Changes**
   - Change a UI color
   - Modify a text label
   - See changes in real-time

4. **Read Documentation**
   - Review API_ENDPOINTS.md
   - Understand authentication flow
   - Learn the data models

5. **Start Development**
   - Pick a feature to implement
   - Create a new branch
   - Make your changes
   - Test thoroughly

---

## 📞 Getting Help

### If you encounter issues:

1. **Check this guide** - Most common issues are covered above
2. **Check browser console** - Press F12 and look for errors
3. **Check terminal output** - Look for error messages
4. **Search the error message** - Google or Stack Overflow
5. **Check documentation** - API_ENDPOINTS.md and other docs
6. **Ask the team** - Reach out to other developers

### Useful Commands:

```bash
# Check Django for issues
python manage.py check

# View all Django commands
python manage.py help

# Check migrations status
python manage.py showmigrations

# Create new migration
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Run Python shell with Django context
python manage.py shell
```

---

## ✅ Setup Checklist

Use this checklist to ensure everything is set up correctly:

### Prerequisites:
- [ ] Python 3.8+ installed
- [ ] Node.js 14+ installed
- [ ] Git installed
- [ ] Code editor installed

### Backend Setup:
- [ ] Repository cloned
- [ ] Navigated to `backend1` directory
- [ ] Virtual environment created
- [ ] Virtual environment activated (see `(venv)` in terminal)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Migrations applied (`python manage.py migrate`)
- [ ] Test user created
- [ ] Backend server starts without errors
- [ ] Can access http://127.0.0.1:8000/api/
- [ ] Can login to http://127.0.0.1:8000/admin/

### Frontend Setup:
- [ ] New terminal opened
- [ ] Navigated to `CDHIPMS` directory
- [ ] Node modules installed (`npm install`)
- [ ] Frontend server starts without errors
- [ ] Browser opens to http://localhost:3000/
- [ ] No errors in browser console
- [ ] Can login with test credentials
- [ ] Dashboard loads successfully

### Verification:
- [ ] Both servers running simultaneously
- [ ] Can create projects
- [ ] Can create activities
- [ ] Can create tasks
- [ ] Can upload files
- [ ] Calendar works
- [ ] All features accessible

---

## 🎉 Congratulations!

If you've completed all the steps, your development environment is ready!

**You can now:**
- ✅ Develop new features
- ✅ Fix bugs
- ✅ Test changes
- ✅ Contribute to the project

**Happy Coding! 🚀**

---

## 📝 Summary Commands

### First Time Setup:
```bash
# Backend
cd backend1
python -m venv venv
venv\Scripts\activate              # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py create_test_user
python manage.py runserver

# Frontend (in new terminal)
cd CDHIPMS
npm install
npm start
```

### Daily Development:
```bash
# Backend
cd backend1
venv\Scripts\activate              # Windows
python manage.py runserver

# Frontend (in new terminal)
cd CDHIPMS
npm start
```

### Quick Start (After Setup):
```bash
# Backend (Windows)
cd backend1
start_server.bat

# Frontend
cd CDHIPMS
npm start
```

---

**Last Updated:** 2025  
**Project:** CDHI Project Management System  
**Status:** ✅ Production Ready

