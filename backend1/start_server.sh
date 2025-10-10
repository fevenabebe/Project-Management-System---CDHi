#!/bin/bash

echo "=========================================="
echo "  Django Server Startup Script"
echo "=========================================="
echo ""

echo "[1/4] Activating virtual environment..."
source venv/bin/activate
echo "Virtual environment activated!"
echo ""

echo "[2/4] Running database migrations..."
python manage.py migrate
echo "Migrations completed!"
echo ""

echo "[3/4] Creating/checking test user..."
python manage.py create_test_user
echo ""

echo "[4/4] Starting Django development server..."
echo "Server will be available at: http://127.0.0.1:8000/"
echo "Admin panel: http://127.0.0.1:8000/admin/"
echo ""
echo "Test User Credentials:"
echo "  Username: testuser"
echo "  Email: test@cdhi.com"
echo "  Password: Cdhi@123"
echo ""
echo "Press CTRL+C to stop the server"
echo "=========================================="
python manage.py runserver

