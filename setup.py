#!/usr/bin/env python3
"""
Video Authentication System - Setup Script
Automated setup for the Django video authentication application
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during: {description}")
        print(f"Command: {command}")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        'media',
        'media/videos',
        'static',
    ]
    
    print("\n📁 Creating directories...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created: {directory}")

def main():
    """Main setup function"""
    print("=" * 50)
    print("🎬 VIDEO AUTHENTICATION SYSTEM SETUP")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", 
                      "Installing Django and dependencies"):
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Make migrations for accounts app
    if not run_command("python manage.py makemigrations accounts", 
                      "Creating accounts app migrations"):
        sys.exit(1)
    
    # Make migrations for videos app
    if not run_command("python manage.py makemigrations videos", 
                      "Creating videos app migrations"):
        sys.exit(1)
    
    # Apply migrations
    if not run_command("python manage.py migrate", 
                      "Applying database migrations"):
        sys.exit(1)
    
    # Success message
    print("\n" + "=" * 50)
    print("🎉 SETUP COMPLETED SUCCESSFULLY!")
    print("=" * 50)
    
    print("\n📋 Next Steps:")
    print("1. Create superuser (optional):")
    print("   python manage.py createsuperuser")
    print("\n2. Start development server:")
    print("   python manage.py runserver")
    print("\n3. Open your browser:")
    print("   http://127.0.0.1:8000/")
    print("\n4. Admin interface:")
    print("   http://127.0.0.1:8000/admin/")
    
    print("\n🔧 System Information:")
    print(f"   OS: {platform.system()} {platform.release()}")
    print(f"   Python: {sys.version}")
    print(f"   Working Directory: {os.getcwd()}")

if __name__ == "__main__":
    main()