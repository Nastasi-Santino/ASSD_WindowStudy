#!/usr/bin/env python
"""
Installation and setup helper for Harris Window Analysis Tool
Run this script to verify and install all dependencies
"""

import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✓ Python version: {sys.version.split()[0]}")
    return True

def check_and_install_packages():
    """Check and install required packages"""
    packages = {
        'PyQt5': 'PyQt5>=5.15.0',
        'matplotlib': 'matplotlib>=3.3.0',
        'numpy': 'numpy>=1.19.0',
        'scipy': 'scipy>=1.5.0',
    }
    
    print("\nChecking dependencies...")
    missing = []
    
    for package_name, package_spec in packages.items():
        try:
            __import__(package_name)
            print(f"✓ {package_name}")
        except ImportError:
            print(f"❌ {package_name} - NOT INSTALLED")
            missing.append(package_spec)
    
    if missing:
        print("\nInstalling missing packages...")
        for package in missing:
            print(f"  Installing {package}...")
            try:
                subprocess.check_call(
                    [sys.executable, "-m", "pip", "install", "--upgrade", package]
                )
                print(f"  ✓ {package} installed successfully")
            except subprocess.CalledProcessError as e:
                print(f"  ❌ Failed to install {package}")
                print(f"     Error: {e}")
                return False
    
    return True

def main():
    print("=" * 60)
    print("Harris Window Analysis - Setup Helper")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        print("\nPlease upgrade Python and try again.")
        sys.exit(1)
    
    # Check and install packages
    if not check_and_install_packages():
        print("\n❌ Some packages failed to install")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✓ All dependencies are installed and ready!")
    print("=" * 60)
    print("\nYou can now run the application:")
    print("  python main.py")
    print("\n" + "=" * 60)

if __name__ == '__main__':
    main()
