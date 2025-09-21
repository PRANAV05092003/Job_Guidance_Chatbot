#!/usr/bin/env python3
"""
Setup script for Job Guidance Chatbot

This script helps you set up and test the Job Guidance Chatbot application.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_banner():
    """Print setup banner"""
    print("=" * 60)
    print("🚀 JOB GUIDANCE CHATBOT SETUP")
    print("=" * 60)
    print("Setting up your AI-powered career guidance assistant...")
    print()

def check_python_version():
    """Check Python version compatibility"""
    print("🔍 Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        print("   Please upgrade Python and try again")
        return False
    else:
        print(f"✅ Python {sys.version.split()[0]} is compatible")
        return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Error: Failed to install dependencies")
        print("   Please run: pip install -r requirements.txt")
        return False

def setup_environment():
    """Set up environment configuration"""
    print("\n🔧 Setting up environment...")
    
    env_file = Path(".env")
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    print("📝 Creating .env file...")
    api_key = input("Enter your Google Gemini API key: ").strip()
    
    if not api_key:
        print("⚠️  Warning: No API key provided")
        print("   You can add it later to the .env file")
        api_key = "your_gemini_api_key_here"
    
    try:
        with open(".env", "w") as f:
            f.write(f"GEMINI_API_KEY={api_key}\n")
        print("✅ Environment configuration created")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def run_tests():
    """Run tests to verify setup"""
    print("\n🧪 Running tests...")
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ All tests passed!")
            return True
        else:
            print("⚠️  Some tests failed, but the application should still work")
            print("   Check your API key if you see API-related failures")
            return True
    except FileNotFoundError:
        print("⚠️  pytest not found, skipping tests")
        print("   Install pytest to run tests: pip install pytest")
        return True

def test_basic_functionality():
    """Test basic chatbot functionality"""
    print("\n🔍 Testing basic functionality...")
    try:
        # Add the src directory to Python path
        sys.path.insert(0, str(Path("src")))
        
        from chatbot import JobGuidanceChatbot
        
        # Test initialization (this will test API key loading)
        chatbot = JobGuidanceChatbot()
        
        # Test motivational message (doesn't require API call)
        message = chatbot.get_motivational_message()
        
        if message and len(message) > 0:
            print("✅ Basic functionality test passed")
            print(f"   Sample motivational message: {message[:50]}...")
            return True
        else:
            print("❌ Basic functionality test failed")
            return False
            
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def display_usage_instructions():
    """Display usage instructions"""
    print("\n" + "=" * 60)
    print("🎉 SETUP COMPLETE!")
    print("=" * 60)
    print()
    print("🚀 Ready to start your career guidance journey!")
    print()
    print("💻 Quick Start Commands:")
    print("   python main.py start           # Start interactive mode")
    print("   python main.py analyze 'Data Scientist'  # Analyze job role")
    print("   python main.py motivate        # Get motivation boost")
    print("   python main.py version         # Show version info")
    print()
    print("📚 Next Steps:")
    print("   1. Run: python main.py start")
    print("   2. Choose option 1 to analyze your target job role")
    print("   3. Follow the prompts to generate your preparation plan")
    print("   4. Use the chat feature for personalized advice")
    print()
    print("❓ Need Help?")
    print("   - Read the README.md for detailed instructions")
    print("   - Check the docs/ folder for additional resources")
    print("   - Run tests with: pytest tests/ -v")
    print()
    print("🌟 Good luck with your career preparation!")

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Setup environment
    if not setup_environment():
        sys.exit(1)
    
    # Run tests
    run_tests()
    
    # Test basic functionality
    test_basic_functionality()
    
    # Display usage instructions
    display_usage_instructions()

if __name__ == "__main__":
    main()