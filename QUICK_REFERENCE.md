# 📋 Quick Reference Card

> **Print this page for quick access to common commands and information!**

---

## 🚀 Daily Startup Commands

### Backend (Choose One):

**Option 1 - Automated (Windows):**
```bash
cd backend1
start_server.bat
```

**Option 2 - Manual:**
```bash
cd backend1
venv\Scripts\activate              # Windows
source venv/bin/activate           # Mac/Linux
python manage.py runserver
```

### Frontend:
```bash
cd CDHIPMS
npm start
```

---

## 🔐 Login Credentials

| Field | Value |
|-------|-------|
| **Email** | test@cdhi.com |
| **Username** | testuser |
| **Password** | Cdhi@123 |

---

## 🌐 Access URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000/ |
| Backend API | http://127.0.0.1:8000/api/ |
| Admin Panel | http://127.0.0.1:8000/admin/ |

---

## 🛠️ Common Django Commands

```bash
# Activate virtual environment
venv\Scripts\activate              # Windows
source venv/bin/activate           # Mac/Linux

# Check for issues
python manage.py check

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Create test user
python manage.py create_test_user

# Run server
python manage.py runserver

# Run on different port
python manage.py runserver 8001

# Django shell
python manage.py shell
```

---

## 📦 Common npm Commands

```bash
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build

# Clear cache and reinstall
npm cache clean --force
npm install

# Install with legacy peer deps
npm install --legacy-peer-deps
```

---

## 🐛 Troubleshooting Quick Fixes

### Backend won't start:
```bash
cd backend1
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend won't start:
```bash
cd CDHIPMS
npm install --legacy-peer-deps
npm start
```

### Can't login:
```bash
cd backend1
venv\Scripts\activate
python manage.py create_test_user
```

### Database errors:
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 📁 Important File Locations

| File | Path |
|------|------|
| Django Settings | `backend1/backend/settings.py` |
| Main URLs | `backend1/backend/urls.py` |
| User Model | `backend1/api/models.py` |
| Requirements | `backend1/requirements.txt` |
| Frontend Config | `CDHIPMS/src/utils/useAxios.js` |
| Auth Context | `CDHIPMS/src/context/AuthContext.js` |

---

## 🔍 Key API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/token/` | POST | Login |
| `/api/register/` | POST | Register |
| `/api/users/` | GET | List users |
| `/api/project/` | GET/POST | Projects |
| `/api/activitylist/` | GET/POST | Activities |
| `/api/tasklist/` | GET/POST | Tasks |
| `/api/events/` | GET/POST | Events |
| `/api/notifications/` | GET | Notifications |

---

## 🔧 Git Commands

```bash
# Check status
git status

# Pull latest changes
git pull origin main

# Create new branch
git checkout -b feature/feature-name

# Stage changes
git add .

# Commit changes
git commit -m "Description"

# Push changes
git push origin branch-name

# Switch branches
git checkout branch-name

# View branches
git branch -a
```

---

## 📞 First Time Setup

1. **Install Prerequisites:**
   - Python 3.8+
   - Node.js 14+
   - Git

2. **Clone Repository:**
   ```bash
   git clone <repo-url>
   cd Project_MAnagment
   ```

3. **Backend Setup:**
   ```bash
   cd backend1
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py create_test_user
   ```

4. **Frontend Setup:**
   ```bash
   cd CDHIPMS
   npm install
   ```

5. **Start Servers:**
   - Backend: `cd backend1 && start_server.bat`
   - Frontend: `cd CDHIPMS && npm start`

---

## ❌ Common Errors & Solutions

| Error | Solution |
|-------|----------|
| Port already in use | Kill process or use different port |
| Module not found | Reinstall dependencies |
| Permission denied | Run as administrator/sudo |
| Command not found | Check PATH or use full path |
| Login fails | Create test user again |
| 404 errors | Check backend is running |
| CORS errors | Check backend CORS settings |

---

## 📚 Documentation Links

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Complete setup guide
- **[README.md](README.md)** - Project overview
- **[backend1/API_ENDPOINTS.md](backend1/API_ENDPOINTS.md)** - API docs
- **[INTEGRATION_COMPLETE.md](INTEGRATION_COMPLETE.md)** - Features

---

## 💡 Pro Tips

- ✅ Keep both servers running during development
- ✅ Check browser console (F12) for frontend errors
- ✅ Check terminal for backend errors
- ✅ Use admin panel for database management
- ✅ Test user is auto-created with startup script
- ✅ Use `--help` flag to see command options
- ✅ Commit early and often
- ✅ Test before pushing to repository

---

## 🆘 Need Help?

1. Check **[SETUP_GUIDE.md](SETUP_GUIDE.md)** for detailed instructions
2. Check browser console (F12) for errors
3. Check terminal output for error messages
4. Search the error on Google/Stack Overflow
5. Ask team members for help

---

**Keep this handy for quick reference! 📌**

**Last Updated:** 2025 | **Project:** CDHI PMS

