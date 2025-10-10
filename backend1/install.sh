#!/bin/bash

echo "=========================================="
echo "  CDHI Backend - One-Command Setup"
echo "=========================================="
echo ""

echo "[1/5] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    echo "Make sure Python 3 is installed"
    exit 1
fi
echo "Virtual environment created!"
echo ""

echo "[2/5] Activating virtual environment..."
source venv/bin/activate
echo "Activated!"
echo ""

echo "[3/5] Installing all dependencies from requirements.txt..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "All packages installed!"
echo ""

echo "[4/5] Running database migrations..."
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "WARNING: Migrations had issues, but continuing..."
fi
echo "Migrations completed!"
echo ""

echo "[5/5] Creating test user..."
python manage.py create_test_user
echo ""

echo "=========================================="
echo "  Setup Complete!"
echo "=========================================="
echo ""
echo "Test User Credentials:"
echo "  Username: testuser"
echo "  Email: test@cdhi.com"
echo "  Password: Cdhi@123"
echo ""
echo "Next Steps:"
echo "  1. Start the server: ./start_server.sh"
echo "  2. Or manually: python manage.py runserver"
echo ""
echo "=========================================="

