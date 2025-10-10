# ⚡ Installation Summary - Super Quick Guide

## 🎯 For New Developers: 3 Simple Commands

### 1️⃣ Backend Installation (One Command!)

```bash
cd backend1
install.bat              # Windows (or double-click this file!)
```

**Mac/Linux:**
```bash
cd backend1
chmod +x install.sh && ./install.sh
```

**What this does:**
- ✅ Creates virtual environment (`venv`)
- ✅ Activates virtual environment
- ✅ Installs ALL 12 packages from `requirements.txt`
- ✅ Runs database migrations
- ✅ Creates test user automatically

**Time: ~3 minutes** ⏱️

---

### 2️⃣ Frontend Installation (One Command!)

```bash
cd CDHIPMS
npm install
```

**What this does:**
- ✅ Installs all React dependencies
- ✅ Installs Material-UI, Axios, FullCalendar, etc.

**Time: ~2 minutes** ⏱️

---

### 3️⃣ Start Everything

**Terminal 1 - Backend:**
```bash
cd backend1
start_server.bat         # Windows
./start_server.sh        # Mac/Linux
```

**Terminal 2 - Frontend:**
```bash
cd CDHIPMS
npm start
```

**Done! Open browser:** http://localhost:3000/

---

## 📦 What's in requirements.txt?

The `backend1/requirements.txt` file contains **12 essential packages**:

```txt
Django==4.2.11                        ← Web framework
djangorestframework==3.14.0           ← REST API
djangorestframework-simplejwt==5.3.0  ← JWT auth
django-cors-headers==4.3.1            ← CORS support
django-jazzmin==3.0.1                 ← Beautiful admin UI
Pillow==11.3.0                        ← Image processing
PyJWT==2.9.0                          ← JWT tokens
pytz==2025.2                          ← Timezones
sqlparse==0.5.3                       ← SQL parsing
asgiref==3.8.1                        ← ASGI support
tzdata==2025.2                        ← Timezone data
setuptools==80.9.0                    ← Package tools
```

**The `install.bat` script installs ALL of these automatically!**

---

## 🔐 Login Credentials (Auto-Created)

| Field | Value |
|-------|-------|
| **Email** | test@cdhi.com |
| **Username** | testuser |
| **Password** | Cdhi@123 |

---

## 📁 Important Files

### Installation Scripts:
- **`backend1/install.bat`** ← Windows one-command install
- **`backend1/install.sh`** ← Mac/Linux one-command install
- **`backend1/requirements.txt`** ← All Python packages

### Startup Scripts:
- **`backend1/start_server.bat`** ← Windows startup
- **`backend1/start_server.sh`** ← Mac/Linux startup
- **`backend1/startup.py`** ← Python startup (cross-platform)

### Frontend:
- **`CDHIPMS/package.json`** ← All Node packages

---

## 🚀 Complete Setup Timeline

| Step | Command | Time |
|------|---------|------|
| 1. Clone repo | `git clone <url>` | 1 min |
| 2. Backend install | `cd backend1 && install.bat` | 3 min |
| 3. Frontend install | `cd CDHIPMS && npm install` | 2 min |
| 4. Start backend | `start_server.bat` | 30 sec |
| 5. Start frontend | `npm start` | 30 sec |
| **TOTAL** | | **~7 minutes** |

---

## ✅ Verification Checklist

After installation, verify:

- [ ] Backend runs without errors on port 8000
- [ ] Can access: http://127.0.0.1:8000/api/
- [ ] Can access: http://127.0.0.1:8000/admin/
- [ ] Frontend runs without errors on port 3000
- [ ] Can access: http://localhost:3000/
- [ ] Can login with test@cdhi.com / Cdhi@123
- [ ] Dashboard loads successfully
- [ ] No errors in browser console (F12)

---

## 🐛 Quick Troubleshooting

### Backend Issues:

**"python not recognized"**
```bash
# Use python3 on Mac/Linux
python3 -m venv venv
```

**"Module not found"**
```bash
# Ensure venv is activated (you should see (venv) in prompt)
cd backend1
venv\Scripts\activate              # Windows
source venv/bin/activate           # Mac/Linux
pip install -r requirements.txt
```

### Frontend Issues:

**npm install fails**
```bash
npm install --legacy-peer-deps
```

**Port 3000 in use**
```bash
# Press Y when prompted to use different port
# Or kill the process using port 3000
```

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| **[SETUP_GUIDE.md](SETUP_GUIDE.md)** | Complete step-by-step guide |
| **[backend1/INSTALL.md](backend1/INSTALL.md)** | Detailed backend installation |
| **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** | Quick command reference |
| **[README.md](README.md)** | Project overview |

---

## 💡 Key Points

✅ **requirements.txt is essential** - It lists all Python packages  
✅ **One command installs everything** - Use `install.bat` or `install.sh`  
✅ **Virtual environment is automatic** - The install script creates it  
✅ **Test user is auto-created** - No manual user creation needed  
✅ **Works on Windows, Mac, and Linux** - Scripts for all platforms  

---

## 🎓 For Developers

### Understanding requirements.txt:

The `requirements.txt` file is a standard Python convention that lists all package dependencies with their versions. When you run:

```bash
pip install -r requirements.txt
```

pip reads this file and installs every package listed. This ensures all developers have the exact same environment.

### Why virtual environment?

A virtual environment (`venv`) isolates your project's packages from your system's Python. This prevents conflicts between different projects.

### Why automated scripts?

The `install.bat` and `install.sh` scripts automate repetitive tasks:
1. Create venv
2. Activate venv
3. Install packages
4. Run migrations
5. Create test user

Instead of running 5 commands, you run 1! 🎉

---

## 🎯 Summary

**For new developers:**
1. Run `install.bat` in backend1 folder
2. Run `npm install` in CDHIPMS folder
3. Start both servers
4. Login and start developing!

**Total time: ~7 minutes**

**That's it! You're ready to code! 🚀**

---

## 🆘 Need More Help?

- **Quick Setup:** [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Detailed Install:** [backend1/INSTALL.md](backend1/INSTALL.md)
- **Daily Commands:** [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- **API Docs:** [backend1/API_ENDPOINTS.md](backend1/API_ENDPOINTS.md)

---

**Remember: `requirements.txt` + `install.bat` = Easy Setup! 🎉**

