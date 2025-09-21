# 🚀 VS Code Usage Guide for Job Guidance Chatbot

This comprehensive guide will help you use the Job Guidance Chatbot effectively within Visual Studio Code.

## 📂 Opening the Project in VS Code

### Method 1: Open Workspace File (Recommended)
1. **Open VS Code**
2. **File → Open Workspace from File...**
3. **Navigate to**: `C:\Users\nikhi\hackathon_polynomial_solver\job_guidance_chatbot\job_guidance_chatbot.code-workspace`
4. **Click Open**

### Method 2: Open Folder
1. **Open VS Code**
2. **File → Open Folder**
3. **Navigate to**: `C:\Users\nikhi\hackathon_polynomial_solver\job_guidance_chatbot`
4. **Click Select Folder**

## 🎯 Quick Start in VS Code

### 1. **Immediate Launch** (Recommended)
**Press `Ctrl+Shift+P` → Type "Tasks: Run Task" → Select "🚀 Start Chatbot Interactive Mode"**

### 2. **Using the Debug Panel**
1. Press `F5` or go to **Run and Debug** (Ctrl+Shift+D)
2. Select **"🚀 Launch Chatbot Interactive"** 
3. Click the **green play button**

### 3. **Using Integrated Terminal**
1. Press `Ctrl+`` (backtick) to open terminal
2. Type: `python main.py start`
3. Press Enter

## 🛠️ VS Code Features & Tools

### 📋 **Available Tasks** (Ctrl+Shift+P → Tasks: Run Task)

| Task | Description | Usage |
|------|-------------|--------|
| 🚀 **Start Chatbot Interactive Mode** | Launch full chatbot experience | **Primary way to use the app** |
| 🔍 **Analyze Job Role** | Quick job role analysis | Prompts for job role input |
| ✨ **Get Motivational Message** | Instant motivation boost | Quick inspiration |
| 📋 **Show Version Info** | Display version details | Check app version |
| 🧪 **Run All Tests** | Execute test suite | Verify code quality |
| 📦 **Install Dependencies** | Install required packages | Setup/troubleshooting |
| 🎨 **Format Code with Black** | Auto-format Python code | Code styling |
| 🔧 **Setup Project** | Automated setup script | First-time setup |

### 🐛 **Debug Configurations** (F5 or Run & Debug Panel)

| Configuration | Purpose | When to Use |
|--------------|---------|-------------|
| 🚀 **Launch Chatbot Interactive** | Full app debugging | Main debugging mode |
| 🔍 **Debug Job Analysis** | Debug specific job analysis | Testing job role features |
| ✨ **Get Motivation** | Debug motivational system | Testing motivation features |
| 🧪 **Debug Tests** | Debug test suite | Troubleshooting tests |
| 🐍 **Debug Current File** | Debug any Python file | File-specific debugging |

## 🎮 How to Use the Chatbot in VS Code

### **Method 1: Interactive Terminal (Best Experience)**

1. **Launch**: Press `Ctrl+Shift+P` → "Tasks: Run Task" → "🚀 Start Chatbot Interactive Mode"
2. **Navigate**: Use the beautiful menu system:
   ```
   🔧 Available Commands
   ┌─────────┬────────────────────────────────────────┐
   │Command  │Description                              │
   ├─────────┼────────────────────────────────────────┤
   │1        │🔍 Analyze a Job Role                   │
   │2        │📅 Generate Preparation Plan           │
   │3        │🗝️ Create Master Key Plan              │
   │4        │💬 Chat with Assistant                 │
   │5        │🎯 Get Motivational Message            │
   │6        │📊 View Current Session Info           │
   │7        │💾 Save Chat History                   │
   │8        │❌ Exit                                │
   └─────────┴────────────────────────────────────────┘
   ```
3. **Interact**: Choose options 1-8 to navigate through features

### **Method 2: Quick Commands**

**Using Tasks Panel:**
- `Ctrl+Shift+P` → "Tasks: Run Task" → Select desired task
- Get instant results without full interface

**Using Terminal:**
```bash
python main.py analyze "Data Scientist"    # Quick job analysis
python main.py motivate                    # Instant motivation
python main.py version                     # Check version
```

### **Method 3: Debug Mode (For Development)**

1. **Set Breakpoints**: Click left margin of code lines
2. **Start Debugging**: Press `F5` → Select "🚀 Launch Chatbot Interactive"
3. **Step Through**: Use F10 (step over), F11 (step into), F5 (continue)

## 📱 VS Code Interface Elements

### **1. Explorer Panel** (Ctrl+Shift+E)
```
📁 job_guidance_chatbot/
├── 📄 main.py              # ← Main entry point
├── 📁 src/
│   ├── 📄 chatbot.py       # ← Core AI logic
│   └── 📄 cli_interface.py # ← User interface
├── 📁 tests/
│   └── 📄 test_chatbot.py  # ← Test suite
├── 📄 .env                 # ← API configuration
├── 📄 requirements.txt     # ← Dependencies
└── 📄 README.md            # ← Documentation
```

### **2. Terminal Panel** (Ctrl+`)
- **Integrated PowerShell** for running commands
- **Auto-activates** project environment
- **Multiple terminals** supported

### **3. Debug Console**
- **View variables** during debugging
- **Execute commands** in debug context
- **Real-time inspection** of chatbot state

### **4. Problems Panel** (Ctrl+Shift+M)
- **Lint errors** and warnings
- **Code quality** issues
- **Quick fixes** available

## 🎯 Common Usage Scenarios

### **Scenario 1: Analyzing a New Job Role**
1. **Quick Way**: `Ctrl+Shift+P` → Tasks → "🔍 Analyze Job Role" → Enter job title
2. **Interactive Way**: Launch full chatbot → Option 1 → Enter job role
3. **Debug Way**: F5 → "🔍 Debug Job Analysis" (for developers)

### **Scenario 2: Getting Career Preparation Plan**
1. **Best Practice**: 
   - Launch interactive mode
   - Choose Option 1 (Analyze Job Role)
   - When prompted, choose to generate preparation plan
   - Get comprehensive 3-6 month roadmap

### **Scenario 3: Daily Motivation**
1. **Instant**: `Ctrl+Shift+P` → Tasks → "✨ Get Motivational Message"
2. **Terminal**: `python main.py motivate`
3. **Scheduled**: Set up VS Code task to run at startup

### **Scenario 4: Developing/Testing Features**
1. **Run Tests**: `Ctrl+Shift+P` → Tasks → "🧪 Run All Tests"
2. **Debug Code**: Set breakpoints → F5 → Step through code
3. **Format Code**: `Ctrl+Shift+P` → Tasks → "🎨 Format Code with Black"

## 🔧 VS Code Settings & Customization

### **Recommended Extensions** (Auto-suggested when opening)
- **Python** - Core Python support
- **Pylance** - Advanced Python language features
- **Black Formatter** - Automatic code formatting
- **Code Spell Checker** - Catch typos in comments
- **Jupyter** - Notebook support (future feature)

### **Keyboard Shortcuts**
| Shortcut | Action |
|----------|--------|
| `Ctrl+Shift+P` | Command Palette (most important!) |
| `F5` | Start Debugging |
| `Ctrl+F5` | Run Without Debugging |
| `Ctrl+`` | Toggle Terminal |
| `Ctrl+Shift+E` | Explorer |
| `Ctrl+Shift+D` | Debug Panel |
| `Ctrl+Shift+U` | Output Panel |
| `F1` | Help |

### **Customizing for Your Workflow**
1. **Change Color Theme**: `Ctrl+K, Ctrl+T` → Select theme
2. **Adjust Font Size**: `Ctrl+,` → Search "font size"
3. **Modify Keybindings**: `Ctrl+K, Ctrl+S` → Customize shortcuts

## 💡 Pro Tips for VS Code Usage

### **1. Multi-Terminal Workflow**
- **Terminal 1**: Interactive chatbot session
- **Terminal 2**: Quick commands and testing
- **Terminal 3**: Development tasks (git, pip, etc.)

### **2. Efficient Testing**
```bash
# In VS Code terminal:
python -m pytest tests/ -v                    # Run all tests
python -m pytest tests/test_chatbot.py -v     # Run specific tests
python -m pytest tests/ -v --tb=short         # Shorter error output
```

### **3. Live Development**
1. **Edit code** in `src/chatbot.py` or `src/cli_interface.py`
2. **Save changes** (Ctrl+S)
3. **Restart chatbot** in terminal
4. **Test immediately** - no restart needed for many changes

### **4. Using the Integrated Git**
- **Source Control Panel**: Ctrl+Shift+G
- **Commit changes**: Stage → Enter message → Commit
- **View history**: Git Graph extension (optional)

## 🚨 Troubleshooting in VS Code

### **Python Interpreter Issues**
1. **Command Palette**: `Ctrl+Shift+P`
2. **Type**: "Python: Select Interpreter"
3. **Choose**: System Python or virtual environment

### **Module Import Errors**
1. **Check Terminal**: Are you in the right directory?
2. **Restart VS Code**: File → Restart
3. **Reinstall**: `pip install -r requirements.txt`

### **API Key Issues**
1. **Check .env file**: Should contain `GEMINI_API_KEY=your_key`
2. **Reload window**: `Ctrl+Shift+P` → "Developer: Reload Window"

### **Terminal Issues**
1. **New Terminal**: `Ctrl+Shift+`` 
2. **Change Shell**: `Ctrl+Shift+P` → "Terminal: Select Default Profile"
3. **Clear Terminal**: `Ctrl+K` (in terminal)

## 🎉 Ready to Go!

**Your VS Code is now perfectly configured for the Job Guidance Chatbot!**

### **Start Now:**
1. **Press `Ctrl+Shift+P`**
2. **Type**: "Tasks: Run Task"  
3. **Select**: "🚀 Start Chatbot Interactive Mode"
4. **Begin your career guidance journey!**

### **Quick Access Menu:**
- **F5** → Debug/Run chatbot
- **Ctrl+Shift+P** → Command palette for tasks
- **Ctrl+`` → Open terminal for direct commands

---

**🚀 Happy coding and career planning with your AI-powered Job Guidance Chatbot in VS Code! 🚀**