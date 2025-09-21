#!/usr/bin/env python3
"""
Create a sharing package for the Job Guidance Chatbot project
"""

import os
import shutil
import zipfile
from datetime import datetime
from pathlib import Path

def create_sharing_package():
    """Create a zip file with all project files for sharing"""
    
    # Project directory
    project_dir = Path(__file__).parent
    
    # Create timestamp for the zip file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    zip_filename = f"Job_Guidance_Chatbot_{timestamp}.zip"
    zip_path = project_dir.parent / zip_filename
    
    # Files and folders to include
    include_patterns = [
        "src/",
        "tests/",
        ".vscode/",
        "docs/",
        "data/",
        "main.py",
        "setup.py",
        "requirements.txt",
        "README.md",
        "VS_CODE_USAGE_GUIDE.md",
        "VSCODE_QUICK_TEST.md",
        "DEPLOYMENT_SUMMARY.md",
        "SERVER_BUSY_GUIDE.md",
        "CURRENT_STATUS_SOLUTION.md",
        "job_guidance_chatbot.code-workspace"
    ]
    
    # Files to exclude (sensitive or unnecessary)
    exclude_patterns = [
        ".env",  # Contains API key - will create template
        "__pycache__/",
        "*.pyc",
        ".pytest_cache/",
        "*.log",
        "chat_history_*.json"
    ]
    
    print("🚀 Creating sharing package for Job Guidance Chatbot...")
    print(f"📦 Package name: {zip_filename}")
    print(f"📍 Location: {zip_path}")
    
    try:
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            
            # Add project files
            for root, dirs, files in os.walk(project_dir):
                # Skip excluded directories
                dirs[:] = [d for d in dirs if not any(exc in d for exc in exclude_patterns)]
                
                for file in files:
                    file_path = Path(root) / file
                    relative_path = file_path.relative_to(project_dir)
                    
                    # Skip excluded files
                    if any(exc in str(relative_path) for exc in exclude_patterns):
                        continue
                    
                    # Skip .env file (will create template instead)
                    if file == '.env':
                        continue
                    
                    zipf.write(file_path, f"job_guidance_chatbot/{relative_path}")
                    print(f"✅ Added: {relative_path}")
            
            # Create .env template
            env_template = "# Add your Google Gemini API key here\nGEMINI_API_KEY=your_api_key_here"
            zipf.writestr("job_guidance_chatbot/.env.template", env_template)
            print("✅ Added: .env.template")
            
            # Add sharing instructions
            sharing_instructions = create_sharing_instructions()
            zipf.writestr("job_guidance_chatbot/SHARING_INSTRUCTIONS.md", sharing_instructions)
            print("✅ Added: SHARING_INSTRUCTIONS.md")
        
        print(f"\n🎉 Successfully created sharing package!")
        print(f"📦 File: {zip_path}")
        print(f"📏 Size: {zip_path.stat().st_size / 1024 / 1024:.2f} MB")
        
        return str(zip_path)
        
    except Exception as e:
        print(f"❌ Error creating package: {str(e)}")
        return None

def create_sharing_instructions():
    """Create instructions for the person receiving the project"""
    return """# 🚀 Job Guidance Chatbot - Setup Instructions

## 📋 **What You've Received**

You've received a complete AI-powered Job Guidance Chatbot that provides:
- ✅ Career role analysis
- ✅ 3-6 month preparation plans  
- ✅ Interview strategies
- ✅ ChatGPT-like career chat
- ✅ VS Code integration
- ✅ Professional codebase

## 🛠️ **Quick Setup (5 minutes)**

### **Step 1: Install Python**
- Download Python 3.8+ from https://python.org
- Make sure to check "Add Python to PATH" during installation

### **Step 2: Get Google Gemini API Key**
1. Go to https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy your API key

### **Step 3: Setup Project**
1. **Extract the ZIP file** to your desired location
2. **Open folder** in VS Code or terminal
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Setup API key**:
   - Rename `.env.template` to `.env`
   - Replace `your_api_key_here` with your actual API key

### **Step 4: Run the Chatbot**
```bash
python main.py start
```

## 🎯 **VS Code Integration**

### **Open in VS Code:**
1. Open VS Code
2. File → Open Workspace from File
3. Select `job_guidance_chatbot.code-workspace`

### **Quick Start in VS Code:**
- Press `Ctrl+Shift+P`
- Type "Tasks: Run Task"
- Select "🚀 Start Chatbot Interactive Mode"

## 🎮 **How to Use**

### **Interactive Menu:**
1. Analyze job roles
2. Generate preparation plans
3. Create interview strategies
4. Chat naturally about careers
5. Get daily motivation

### **Sample Questions for Chat:**
- "How do I start learning Machine Learning?"
- "What skills do I need for Data Science?"
- "Help me prepare for a Python developer interview"
- "I want to switch careers to tech"

## 📚 **Documentation**

- `README.md` - Complete user guide
- `VS_CODE_USAGE_GUIDE.md` - VS Code instructions
- `CURRENT_STATUS_SOLUTION.md` - Troubleshooting guide

## 🆘 **If You Need Help**

1. Read the `README.md` file
2. Check `CURRENT_STATUS_SOLUTION.md` for common issues
3. The project includes fallback responses for when Google servers are busy

## 🎉 **You're All Set!**

Your AI career mentor is ready to help you succeed!

Start with: `python main.py start`

---
*Built with ❤️ using Google Gemini AI, Python, and VS Code*
"""

if __name__ == "__main__":
    package_path = create_sharing_package()
    if package_path:
        print(f"\n🎁 Ready to share! Send this file to your friend:")
        print(f"📂 {package_path}")
    else:
        print("❌ Failed to create sharing package")