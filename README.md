# 🚀 CDHI Project Management System

> A comprehensive project management solution designed to help teams efficiently manage projects, tasks, activities, and collaboration from inception to completion.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Django](https://img.shields.io/badge/Django-4.2-green.svg)](https://www.djangoproject.com/)
[![React](https://img.shields.io/badge/React-18+-61DAFB.svg)](https://reactjs.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Table of Contents

- [Key Features](#-key-features)
- [Technologies Used](#-technologies-used)
- [Quick Start](#-quick-start)
- [Complete Setup Guide](#-complete-setup-guide)
- [Documentation](#-documentation)
- [Project Structure](#-project-structure)
- [Contributing](#-contributing)

---

## ✨ Key Features

### Project Management
- **📊 Project Tracking**: Create and manage multiple projects with detailed information
- **🎯 Activity Planning**: Break down projects into manageable activities
- **✅ Task Management**: Create, assign, and track tasks with status updates
- **👥 Team Collaboration**: Assign team members to projects and tasks
- **📎 File Attachments**: Upload and manage project documents and files

### Task Features
- **📝 Task Checklists**: Create detailed checklists for each task
- **🔄 Kanban Board**: Visual task management with drag-and-drop
- **🏷️ Task Status**: Track tasks through multiple status stages
- **💬 Comments & Issues**: Report and discuss task-related issues
- **📅 Due Dates**: Set and track task deadlines

### Calendar & Events
- **📆 Calendar View**: Visualize all events and deadlines
- **🔔 Notifications**: Stay updated with real-time notifications
- **⏰ Event Management**: Create and manage project events
- **📍 Drag & Drop**: Easy event rescheduling

### Collaboration Tools
- **🗂️ Todo Lists**: Personal and team todo management
- **📊 Dashboard**: Overview of all projects and activities
- **📈 Analytics**: Track project progress and performance
- **🔍 Search & Filter**: Quickly find projects, tasks, and activities

### Authentication & Security
- **🔐 JWT Authentication**: Secure token-based authentication
- **👤 User Roles**: Role-based access control
- **🛡️ Admin Panel**: Comprehensive admin interface with Jazzmin theme

---

## 🛠️ Technologies Used

### Backend
- **Django 4.2.11** - Python web framework
- **Django REST Framework 3.14.0** - RESTful API
- **Django CORS Headers** - Cross-origin resource sharing
- **JWT Authentication** - djangorestframework-simplejwt
- **Django Jazzmin** - Modern admin interface
- **Pillow** - Image processing
- **SQLite** - Database (development)

### Frontend
- **React 18+** - JavaScript library
- **Material-UI (MUI)** - UI components
- **Axios** - HTTP client
- **FullCalendar** - Calendar component
- **React Router** - Navigation
- **SweetAlert2** - Beautiful alerts
- **TailwindCSS** - Utility-first CSS

### Development Tools
- **Git** - Version control
- **npm** - Package manager
- **pip** - Python package manager

---

## ⚡ Quick Start

### For New Developers (First Time Setup)

#### 🎯 Super Quick Install (Recommended):

**Backend (One Command!):**
```bash
cd backend1
install.bat              # Windows (or just double-click!)
./install.sh             # Mac/Linux
```

**Frontend:**
```bash
cd CDHIPMS
npm install
```

**Done! See [INSTALLATION_SUMMARY.md](INSTALLATION_SUMMARY.md) for details.**

#### 📚 Detailed Guide:

👉 **[READ THE COMPLETE SETUP GUIDE](SETUP_GUIDE.md)** 👈

The complete guide covers:
- Prerequisites installation
- Step-by-step backend setup
- Step-by-step frontend setup
- Troubleshooting common issues
- Testing and verification

### Already Set Up? Quick Commands:

#### Start Backend (Option 1 - Automated):
```bash
cd backend1
start_server.bat    # Windows - Just double-click this file!
```

#### Start Backend (Option 2 - Manual):
```bash
cd backend1
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux
python manage.py runserver
```

#### Start Frontend:
```bash
cd CDHIPMS
npm start
```

---

## 📖 Complete Setup Guide

### 🆕 First Time Setup? Start Here!

**[📚 Complete Setup Guide for New Developers →](SETUP_GUIDE.md)**

This comprehensive guide includes:

1. **Prerequisites** - What you need to install
2. **Clone Repository** - Get the code
3. **Backend Setup** - Python, Django, virtual environment
4. **Frontend Setup** - Node.js, React, dependencies
5. **Verification** - Ensure everything works
6. **Troubleshooting** - Fix common issues
7. **Setup Checklist** - Track your progress

### Quick Links to Documentation:

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Complete setup instructions for new developers
- **[backend1/README.md](backend1/README.md)** - Backend-specific documentation
- **[backend1/QUICK_START.md](backend1/QUICK_START.md)** - Quick reference guide
- **[backend1/API_ENDPOINTS.md](backend1/API_ENDPOINTS.md)** - Complete API documentation
- **[INTEGRATION_COMPLETE.md](INTEGRATION_COMPLETE.md)** - Feature overview and integration details

---

## 🔐 Default Credentials

After setup, use these credentials to login:

| Field | Value |
|-------|-------|
| **Email** | test@cdhi.com |
| **Username** | testuser |
| **Password** | Cdhi@123 |
| **Type** | Superuser/Admin |

### Access URLs:
- **Frontend Application:** http://localhost:3000/
- **Backend API:** http://127.0.0.1:8000/api/
- **Admin Panel:** http://127.0.0.1:8000/admin/

---

## 📁 Project Structure

```
Project_MAnagment/
│
├── backend1/                          # Django Backend
│   ├── api/                           # User authentication
│   ├── projects/                      # Project management
│   ├── tasks/                         # Task & activity management
│   ├── events/                        # Calendar events
│   ├── todolist/                      # Todo items
│   ├── backend/                       # Django configuration
│   ├── manage.py                      # Django CLI
│   ├── requirements.txt               # Python dependencies
│   ├── start_server.bat               # Quick start script
│   └── README.md                      # Backend docs
│
├── CDHIPMS/                           # React Frontend
│   ├── src/
│   │   ├── components/                # Reusable components
│   │   ├── views/                     # Page views
│   │   ├── context/                   # State management
│   │   ├── utils/                     # Helper functions
│   │   └── App.js                     # Main app
│   ├── package.json                   # Dependencies
│   └── public/                        # Static assets
│
├── SETUP_GUIDE.md                     # Complete setup instructions
├── INTEGRATION_COMPLETE.md            # Integration details
└── README.md                          # This file
```

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | **START HERE** - Complete setup guide for new developers |
| [INTEGRATION_COMPLETE.md](INTEGRATION_COMPLETE.md) | Complete feature list and integration status |
| [backend1/README.md](backend1/README.md) | Backend-specific documentation |
| [backend1/QUICK_START.md](backend1/QUICK_START.md) | Quick reference for daily development |
| [backend1/API_ENDPOINTS.md](backend1/API_ENDPOINTS.md) | Complete API endpoint documentation |
| [backend1/ENDPOINT_FIX_SUMMARY.md](backend1/ENDPOINT_FIX_SUMMARY.md) | Frontend-backend synchronization details |

---

## 🚀 Development Workflow

### Daily Development:

1. **Pull Latest Changes**
   ```bash
   git pull origin main
   ```

2. **Start Backend**
   ```bash
   cd backend1
   venv\Scripts\activate
   python manage.py runserver
   ```

3. **Start Frontend** (new terminal)
   ```bash
   cd CDHIPMS
   npm start
   ```

4. **Make Changes**
   - Edit code
   - Test in browser
   - Check for errors

5. **Commit Changes**
   ```bash
   git add .
   git commit -m "Description of changes"
   git push origin your-branch
   ```

---

## 🧪 Testing

### Backend Testing:
```bash
# Check for issues
python manage.py check

# Run tests
python manage.py test

# Create test user
python manage.py create_test_user
```

### Frontend Testing:
- Open http://localhost:3000/
- Login with test credentials
- Test all features manually
- Check browser console for errors (F12)

---

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the Repository**
2. **Clone Your Fork**
   ```bash
   git clone https://github.com/your-username/project-management-system.git
   ```
3. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Make Changes**
5. **Test Thoroughly**
6. **Commit and Push**
   ```bash
   git add .
   git commit -m "Add your feature"
   git push origin feature/your-feature-name
   ```
7. **Create Pull Request**

---

## 📞 Support & Help

### Getting Help:

1. **Check Documentation** - Start with [SETUP_GUIDE.md](SETUP_GUIDE.md)
2. **Common Issues** - Check the Troubleshooting section in setup guide
3. **Browser Console** - Press F12 to see errors
4. **Terminal Output** - Check for backend errors
5. **Contact Team** - Reach out to other developers

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🌟 Acknowledgments

- University of Gondar, Ethiopia
- CDHI (Center for Digital Health Innovations)
- All contributors and developers

---

## 📈 Status

✅ **Backend:** Fully functional  
✅ **Frontend:** Fully functional  
✅ **API:** All endpoints working  
✅ **Documentation:** Complete  
✅ **Integration:** Verified and tested  

---

## 🎯 Getting Started Right Now

**👉 New to this project?**

1. **Read [SETUP_GUIDE.md](SETUP_GUIDE.md)** - Complete step-by-step instructions
2. **Install Prerequisites** - Python, Node.js, Git
3. **Clone & Setup** - Follow the guide
4. **Login & Explore** - Use test credentials
5. **Start Developing** - Make your first change!

**👉 Already set up?**

```bash
# Terminal 1 - Backend
cd backend1 && start_server.bat

# Terminal 2 - Frontend  
cd CDHIPMS && npm start
```

---

**Happy Coding! 🚀**

**Need help? Start with [SETUP_GUIDE.md](SETUP_GUIDE.md)**

