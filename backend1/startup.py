#!/usr/bin/env python
"""
Automated startup script for Django backend
This script will:
1. Run migrations
2. Create test user (if doesn't exist)
3. Start the development server
"""

import os
import sys
import subprocess

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"\n{'='*50}")
    print(f"{description}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, check=True)
        print(f"✓ {description} completed successfully!")
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"✗ Error during {description}")
        print(f"Error: {e}")
        return False

def main():
    print("\n" + "="*50)
    print("   CDHI Django Server Startup")
    print("="*50)
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("Error: manage.py not found. Please run this script from the backend1 directory.")
        sys.exit(1)
    
    # Step 1: Run migrations
    if not run_command("python manage.py migrate", "Running database migrations"):
        print("\nWarning: Migrations failed, but continuing...")
    
    # Step 2: Create test user
    if not run_command("python manage.py create_test_user", "Creating/checking test user"):
        print("\nWarning: User creation check failed, but continuing...")
    
    # Display credentials
    print("\n" + "="*50)
    print("   Test User Credentials")
    print("="*50)
    print("Username: testuser")
    print("Email:    test@cdhi.com")
    print("Password: Cdhi@123")
    print("="*50)
    
    # Step 3: Start server
    print("\n" + "="*50)
    print("   Starting Development Server")
    print("="*50)
    print("\nServer URLs:")
    print("  Main:  http://127.0.0.1:8000/")
    print("  Admin: http://127.0.0.1:8000/admin/")
    print("\nPress CTRL+C to stop the server")
    print("="*50 + "\n")
    
    try:
        subprocess.run("python manage.py runserver", shell=True)
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
        sys.exit(0)

if __name__ == "__main__":
    main()

