# 🚀 Job Guidance Chatbot

An AI-powered comprehensive job role guidance and preparation assistant that serves as your personal career mentor. Get tailored advice, detailed preparation plans, motivational support, and real-time information sourced from Google Gemini AI.

## ✨ Features

### 🎯 Core Functionality
- **📋 Comprehensive Job Role Analysis** - Detailed information about any job role including:
  - Job descriptions and requirements
  - Required skills and qualifications  
  - Career progression paths
  - Industry trends and salary ranges
  - Growth opportunities

- **📅 Personalized Preparation Plans** - 3-6 month tailored roadmaps featuring:
  - Key topics and skills to focus on
  - Curated learning resources (books, courses, certifications)
  - Hands-on projects to build your portfolio
  - Networking opportunities and industry events
  - Monthly milestones and goals

- **🗝️ Master Key Plan** - Interview and assessment success strategies:
  - Common interview questions with best practices
  - Resume building and optimization tips
  - Portfolio development guidelines
  - Communication and presentation strategies
  - Technical assessment preparation

- **💬 Interactive AI Assistant** - Real-time chat support for:
  - Career-specific questions and guidance
  - Personalized advice based on your job goals
  - Motivational support and encouragement
  - Follow-up questions and clarifications

- **🎯 Motivational Support** - Stay inspired with:
  - Personalized motivational messages
  - Progress tracking and celebration
  - Persistence and dedication reminders

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key

### Setup Instructions

1. **Clone or download the project**
```bash
git clone <repository_url>
cd job_guidance_chatbot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure API Key**
Create a `.env` file in the project root:
```bash
GEMINI_API_KEY=your_google_gemini_api_key_here
```

4. **Run the application**
```bash
python main.py start
```

## 🚀 Usage

### Interactive Mode (Recommended)
Start the full interactive experience:
```bash
python main.py start
```

This launches the comprehensive interface where you can:
- Analyze job roles
- Generate preparation plans
- Create Master Key Plans
- Chat with the AI assistant
- Get motivational messages
- Track your progress

### Quick Commands
For specific tasks, use these direct commands:

```bash
# Analyze a specific job role
python main.py analyze "Software Developer"

# Get a motivational boost
python main.py motivate

# Check version information
python main.py version
```

## 📱 User Interface

### Main Menu Options
1. **🔍 Analyze a Job Role** - Get comprehensive job information
2. **📅 Generate Preparation Plan** - Create your learning roadmap
3. **🗝️ Create Master Key Plan** - Develop interview strategies
4. **💬 Chat with Assistant** - Interactive Q&A session
5. **🎯 Get Motivational Message** - Boost your motivation
6. **📊 View Current Session Info** - Track your progress
7. **💾 Save Chat History** - Export your conversation
8. **❌ Exit** - End your session

### Sample Workflow
1. **Start with Job Analysis**: Enter your target job role (e.g., "Data Scientist")
2. **Generate Preparation Plan**: Get a detailed 3-6 month learning path
3. **Create Master Key Plan**: Develop interview and assessment strategies
4. **Interactive Chat**: Ask specific questions about your preparation
5. **Stay Motivated**: Get regular encouragement messages

## 🔧 Technical Architecture

### Core Components
- **`chatbot.py`** - Main AI chatbot class with Gemini API integration
- **`cli_interface.py`** - Interactive command-line interface
- **`main.py`** - Application entry point
- **`test_chatbot.py`** - Comprehensive test suite

### Data Models
- **`JobRoleInfo`** - Structured job role information
- **`PreparationPlan`** - Detailed learning roadmap
- **`MasterKeyPlan`** - Interview success strategies

### Key Features
- **Async API Calls** - Non-blocking interactions with Gemini API
- **Rich Terminal UI** - Beautiful, formatted output with colors and panels
- **Error Handling** - Graceful fallbacks when API is unavailable
- **Chat History** - Automatic logging of all interactions
- **Feedback Collection** - Built-in analytics for improvement

## 🧪 Testing

Run the comprehensive test suite:
```bash
# Run all tests
pytest tests/ -v

# Run specific test categories
pytest tests/test_chatbot.py::TestJobGuidanceChatbot -v
pytest tests/test_chatbot.py::TestIntegration -v
```

### Test Coverage
- Unit tests for all core functionality
- Integration tests for complete workflows
- Error handling and edge cases
- API mocking for reliable testing

## 📊 Example Output

### Job Role Analysis
```
📋 Job Role Information
┌─────────────────────────────────────────────────────────┐
│ # Software Developer                                    │
│                                                         │
│ ## Job Description                                      │
│ Designs, develops, and maintains software applications │
│ using various programming languages and frameworks.     │
│                                                         │
│ ## Required Skills                                      │
│ • Python Programming                                    │
│ • JavaScript and Web Development                        │
│ • Database Management                                   │
│ • Problem-solving and Debugging                         │
│ • Version Control (Git)                                 │
└─────────────────────────────────────────────────────────┘
```

### Preparation Plan
```
🗓️ Your Preparation Roadmap
┌─────────────────────────────────────────────────────────┐
│ # 📅 3-6 months Preparation Plan                        │
│                                                         │
│ ## 🎯 Key Topics to Focus On                           │
│ • Programming Fundamentals                              │
│ • Web Development Frameworks                           │
│ • Database Design and Management                        │
│ • Software Testing and Debugging                       │
│                                                         │
│ ## 📚 Recommended Resources                            │
│                                                         │
│ ### Books                                               │
│ • Clean Code by Robert Martin                          │
│ • Python Crash Course by Eric Matthes                  │
│                                                         │
│ ### Online Courses                                      │
│ • Coursera: Python for Everybody                       │
│ • Udemy: Complete Web Development Bootcamp             │
└─────────────────────────────────────────────────────────┘
```

## 🔒 Privacy & Security

- **API Key Security** - Keys stored securely in environment variables
- **Data Privacy** - No personal data stored permanently
- **Chat History** - Optional local storage for user reference
- **Compliance** - Adheres to Google Gemini API usage policies

## 🚀 Deployment

### MVP Deployment Options

1. **Local Desktop Application**
   ```bash
   python main.py start
   ```

2. **Containerized Deployment**
   ```dockerfile
   FROM python:3.9-slim
   COPY . /app
   WORKDIR /app
   RUN pip install -r requirements.txt
   CMD ["python", "main.py", "start"]
   ```

3. **Cloud Deployment**
   - Deploy to cloud platforms (AWS, GCP, Azure)
   - Configure environment variables for API keys
   - Set up logging and monitoring

## 🔄 Continuous Improvement

### Feedback Collection
The system automatically collects:
- User interaction patterns
- Feature usage statistics
- Error rates and types
- User satisfaction indicators

### Enhancement Roadmap
- 🌐 Web interface development
- 📱 Mobile app version
- 🤖 Advanced AI model integration
- 📈 Analytics dashboard
- 🎨 Custom UI themes

## 🛟 Support & Troubleshooting

### Common Issues

**API Key Not Found**
```bash
Error: GEMINI_API_KEY not found in environment variables
Solution: Create .env file with valid API key
```

**Import Errors**
```bash
Error: ModuleNotFoundError: No module named 'google.generativeai'
Solution: pip install -r requirements.txt
```

**Connection Issues**
```bash
Error: Failed to connect to Gemini API
Solution: Check internet connection and API key validity
```

### Getting Help
1. Check this README for common solutions
2. Run tests to verify setup: `pytest tests/ -v`
3. Review chat history for error patterns
4. Contact support with specific error messages

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add comprehensive tests
4. Submit a pull request with detailed description

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Google Gemini AI** - Powering our intelligent responses
- **Rich Library** - Beautiful terminal formatting
- **Typer** - Elegant CLI interface framework
- **Python Community** - For excellent libraries and tools

---

**🚀 Ready to accelerate your career journey? Start your personalized guidance today!**

```bash
python main.py start
```

---

# 🌐 Web App (Full-Stack) Setup

This project now includes a modern full-stack web app with:
- FastAPI backend wrapping your ML logic
- Vite + React + Tailwind CSS + Redux Toolkit frontend
- Framer Motion animations and Lucide icons

Follow the steps below to run locally.

## 📁 Project Structure

```text
job_guidance_chatbot/
├─ backend/
│  ├─ app.py                 # FastAPI application with endpoints
│  ├─ models.py              # Pydantic request/response models
│  ├─ services/              # Stubs wrapping ML logic (replace with real)
│  │  ├─ analyzer.py
│  │  ├─ planner.py
│  │  ├─ masterkey.py
│  │  ├─ chat.py
│  │  ├─ motivate.py
│  ├─ requirements.txt
│  ├─ .env.example
│  ├─ Dockerfile
│  └─ __init__.py
└─ frontend/
    ├─ src/
    │  ├─ components/         # Header, Hero, ActionButtons, ChatWindow, Dashboard
    │  ├─ store/              # Redux Toolkit store and slices
    │  ├─ api/                # Axios client
    │  ├─ main.tsx, App.tsx, styles.css
    ├─ index.html, package.json, vite.config.ts
    ├─ tailwind.config.cjs, postcss.config.cjs, tsconfig.json
    ├─ .env.example
    └─ Dockerfile
```

## 🔧 Backend (FastAPI) Setup

1) Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows PowerShell / CMD
# source .venv/bin/activate  # macOS / Linux
```

2) Install dependencies

```bash
pip install -r backend/requirements.txt
```

3) Configure environment variables

- Copy `backend/.env.example` to `backend/.env` and update values:

```env
GEMINI_API_KEY=your_gemini_api_key_here
ALLOWED_ORIGINS=http://localhost:5173
PORT=8000
```

4) Run the backend server (from the repository root)

```bash
uvicorn backend.app:app --reload --port 8000
```

The API will be available at: http://localhost:8000

### REST Endpoints

- POST `/analyze` → Analyze job roles
- POST `/plan` → Generate preparation plans
- POST `/masterkey` → Provide interview strategies
- POST `/chat` → Interactive AI assistant response
- POST `/motivate` → Motivational messages

Note: `backend/services/*.py` contain stub logic. Replace with your existing ML logic (`main.py`, `chatbot.py`, etc.).

## 🎨 Frontend (React + Tailwind + Redux Toolkit) Setup

1) Configure environment variables

- Copy `frontend/.env.example` to `frontend/.env` and update if needed:

```env
VITE_API_BASE_URL=http://localhost:8000
```

2) Install dependencies and run the dev server

```bash
cd frontend
npm install
npm run dev
```

The app runs on: http://localhost:5173

### UI Highlights

- Landing page with Hero and action buttons
- Chat interface with smooth animations
- Dashboard with analysis, plan timeline, strategies, and motivation tabs
- Responsive Tailwind styling with gradients, rounded cards, and hover transitions

## 🔗 Frontend ↔ Backend Integration

- API base URL is read from `VITE_API_BASE_URL` in the frontend `.env`.
- CORS is enabled in `backend/app.py` using `ALLOWED_ORIGINS`.
- Redux Toolkit slices handle async calls to the backend in `frontend/src/store/slices/*`.

## 🐳 Docker (Optional)

Build and run backend container:

```bash
docker build -t job-guidance-backend ./backend
docker run -p 8000:8000 --env-file backend/.env job-guidance-backend
```

Build and run frontend container:

```bash
docker build -t job-guidance-frontend ./frontend
docker run -p 8080:80 job-guidance-frontend
```

Then open http://localhost:8080 (frontend) which should call http://localhost:8000 (backend).

## ✅ Tips

- If you change backend origins, update `ALLOWED_ORIGINS` in `backend/.env`.
- Replace service stubs with your ML logic while keeping the same Pydantic request/response models.
- For production, consider a reverse proxy (NGINX) and HTTPS.