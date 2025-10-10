# 🚀 Backend Installation Guide

## ⚡ One-Command Installation (Recommended)

### Windows:
```bash
cd backend1
install.bat
```
**Or simply double-click `install.bat` in File Explorer!**

### Mac/Linux:
```bash
cd backend1
chmod +x install.sh
./install.sh
```

This single command will:
1. ✅ Create virtual environment
2. ✅ Activate virtual environment
3. ✅ Install all packages from `requirements.txt`
4. ✅ Run database migrations
5. ✅ Create test user automatically

**That's it! Setup complete!**

---

## 📦 What Gets Installed (requirements.txt)

The following packages will be automatically installed:

```txt
Django==4.2.11                        # Web framework
djangorestframework==3.14.0           # REST API
djangorestframework-simplejwt==5.3.0  # JWT authentication
django-cors-headers==4.3.1            # CORS support
django-jazzmin==3.0.1                 # Admin UI theme
Pillow==11.3.0                        # Image processing
PyJWT==2.9.0                          # JWT tokens
pytz==2025.2                          # Timezone support
sqlparse==0.5.3                       # SQL parsing
asgiref==3.8.1                        # ASGI support
tzdata==2025.2                        # Timezone data
setuptools==80.9.0                    # Python packaging
```

---

## 🔧 Manual Installation (Alternative)

If you prefer to run commands manually:

### Step 1: Navigate to Backend Directory
```bash
cd backend1
```

### Step 2: Create Virtual Environment
**Windows:**
```bash
python -m venv venv
```

**Mac/Linux:**
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment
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

You should see `(venv)` at the start of your prompt.

### Step 4: Install All Dependencies
```bash
pip install -r requirements.txt
```

This reads `requirements.txt` and installs all packages listed.

**Expected output:**
```
Collecting Django==4.2.11
Downloading Django-4.2.11-py3-none-any.whl (8.0 MB)
...
Successfully installed Django-4.2.11 ...
```

### Step 5: Run Migrations
```bash
python manage.py migrate
```

### Step 6: Create Test User
```bash
python manage.py create_test_user
```

---

## 🚀 Starting the Server

After installation, start the server:

### Option 1: Automated Script (Recommended)
**Windows:**
```bash
start_server.bat
```

**Mac/Linux:**
```bash
chmod +x start_server.sh
./start_server.sh
```

### Option 2: Manual
```bash
# Activate virtual environment first
venv\Scripts\activate              # Windows
source venv/bin/activate           # Mac/Linux

# Start server
python manage.py runserver
```

---

## ✅ Verify Installation

### Check Django Version
```bash
python manage.py --version
```
Should show: `4.2.11`

### Check Installed Packages
```bash
pip list
```
Should show all packages from requirements.txt

### Check Database
```bash
python manage.py showmigrations
```
All migrations should have `[X]` marks

### Test Server
```bash
python manage.py runserver
```
Then visit: http://127.0.0.1:8000/api/

---

## 🔐 Test Credentials

After installation, you can login with:

| Field | Value |
|-------|-------|
| Username | testuser |
| Email | test@cdhi.com |
| Password | Cdhi@123 |
| Type | Superuser |

---

## 🐛 Troubleshooting Installation

### Issue: "python not recognized"
**Solution:** 
- Python is not in your PATH
- Try `python3` instead of `python` (Mac/Linux)
- Reinstall Python and check "Add to PATH"

### Issue: "pip not recognized"
**Solution:**
- Virtual environment not activated
- Run activation command again
- Check for `(venv)` in your prompt

### Issue: "Failed to install packages"
**Solution:**
```bash
# Upgrade pip first
pip install --upgrade pip

# Try installing again
pip install -r requirements.txt
```

### Issue: "Permission denied"
**Solution:**
- Run terminal as Administrator (Windows)
- Use `sudo` (Mac/Linux) - but better to fix permissions
- On Mac/Linux: `chmod +x install.sh`

### Issue: "Module not found" after installation
**Solution:**
- Make sure virtual environment is activated
- Check you're in the right directory (backend1)
- Reinstall: `pip install -r requirements.txt`

### Issue: "Package conflicts"
**Solution:**
```bash
# Use legacy peer deps resolution
pip install -r requirements.txt --force-reinstall
```

---

## 🔄 Updating Dependencies

### Update All Packages
```bash
pip install -r requirements.txt --upgrade
```

### Update Single Package
```bash
pip install --upgrade django
```

### Save New Dependencies
```bash
pip freeze > requirements.txt
```

---

## 📝 Adding New Packages

1. **Install the package:**
   ```bash
   pip install package-name
   ```

2. **Update requirements.txt:**
   ```bash
   pip freeze > requirements.txt
   ```

3. **Commit the updated requirements.txt**

---

## 🗑️ Uninstall / Clean Up

### Remove Virtual Environment
**Windows:**
```bash
deactivate
rmdir /s venv
```

**Mac/Linux:**
```bash
deactivate
rm -rf venv
```

### Fresh Install
```bash
# Remove old virtual environment
rm -rf venv                        # Mac/Linux
rmdir /s venv                      # Windows

# Run install script again
./install.sh                       # Mac/Linux
install.bat                        # Windows
```

---

## 📚 Related Documentation

- **[README.md](README.md)** - Backend overview
- **[QUICK_START.md](QUICK_START.md)** - Quick reference
- **[../SETUP_GUIDE.md](../SETUP_GUIDE.md)** - Complete setup guide

---

## ⏱️ Installation Time

- **Automated install:** 3-5 minutes
- **Manual install:** 5-10 minutes

Most time is spent downloading packages from PyPI.

---

## 💡 Pro Tips

✅ Always activate virtual environment before running commands  
✅ Use `pip list` to see installed packages  
✅ Use `pip show package-name` to see package details  
✅ Keep virtual environment in `.gitignore`  
✅ Commit `requirements.txt` to version control  
✅ Document any new dependencies you add  

---

## 🎉 You're Done!

After successful installation:

1. **Start the server:**
   ```bash
   start_server.bat              # Windows
   ./start_server.sh             # Mac/Linux
   ```

2. **Access the application:**
   - API: http://127.0.0.1:8000/api/
   - Admin: http://127.0.0.1:8000/admin/

3. **Login with test credentials**

4. **Start developing!**

---

**Questions? Check [SETUP_GUIDE.md](../SETUP_GUIDE.md) for more help!**

