import os
import json
import asyncio
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime
import google.generativeai as genai
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.text import Text

# Load environment variables
load_dotenv()

console = Console()

@dataclass
class JobRoleInfo:
    """Data class for job role information"""
    role: str
    description: str
    required_skills: List[str]
    qualifications: List[str]
    career_path: List[str]
    industry_trends: List[str]
    salary_range: str
    growth_opportunities: List[str]

@dataclass
class PreparationPlan:
    """Data class for preparation plan"""
    timeline: str
    key_topics: List[str]
    resources: Dict[str, List[str]]
    projects: List[str]
    networking_opportunities: List[str]
    milestones: List[Dict[str, str]]

@dataclass
class MasterKeyPlan:
    """Data class for Master Key Plan"""
    interview_questions: List[Dict[str, str]]
    resume_tips: List[str]
    portfolio_guidelines: List[str]
    communication_strategies: List[str]
    assessment_tips: List[str]

class JobGuidanceChatbot:
    """AI Chatbot for comprehensive job role guidance"""
    
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        # Configure Gemini API
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Initialize chat history
        self.chat_history = []
        
    def _log_interaction(self, user_input: str, response: str):
        """Log user interactions for feedback and improvement"""
        interaction = {
            "timestamp": datetime.now().isoformat(),
            "user_input": user_input,
            "response": response[:200] + "..." if len(response) > 200 else response
        }
        self.chat_history.append(interaction)
    
    async def get_job_role_info(self, job_role: str) -> JobRoleInfo:
        """Retrieve comprehensive job role information using Gemini API"""
        
        prompt = f"""
        As an expert career counselor, provide comprehensive information about the job role: {job_role}
        
        Please provide the following information in a structured JSON format:
        
        {{
            "role": "{job_role}",
            "description": "Detailed job description (2-3 sentences)",
            "required_skills": ["list of 5-8 key technical and soft skills required"],
            "qualifications": ["list of 3-5 typical qualifications or educational requirements"],
            "career_path": ["list of 4-5 career progression steps from entry to senior level"],
            "industry_trends": ["list of 3-5 current industry trends affecting this role"],
            "salary_range": "Typical salary range for this role (entry to experienced level)",
            "growth_opportunities": ["list of 3-4 growth opportunities in this field"]
        }}
        
        Ensure all information is current, accurate, and relevant to the job market in 2024-2025.
        """
        
        try:
            response = await asyncio.to_thread(self.model.generate_content, prompt)
            
            # Extract JSON from response
            response_text = response.text
            
            # Find JSON content between curly braces
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response_text[start_idx:end_idx]
                job_info_dict = json.loads(json_str)
                
                return JobRoleInfo(**job_info_dict)
            else:
                raise ValueError("No valid JSON found in response")
                
        except Exception as e:
            console.print(f"[red]Error retrieving job information: {str(e)}[/red]")
            # Return default structure if API fails
            return JobRoleInfo(
                role=job_role,
                description=f"Professional role in {job_role} field",
                required_skills=["Technical skills", "Communication", "Problem-solving"],
                qualifications=["Relevant degree", "Experience", "Certifications"],
                career_path=["Entry level", "Mid-level", "Senior level", "Leadership"],
                industry_trends=["Industry trends data unavailable"],
                salary_range="Competitive salary range",
                growth_opportunities=["Career growth opportunities available"]
            )
    
    async def generate_preparation_plan(self, job_role: str, job_info: JobRoleInfo) -> PreparationPlan:
        """Generate a detailed 3-6 month preparation plan"""
        
        prompt = f"""
        Create a comprehensive 3-6 month preparation plan for someone aspiring to become a {job_role}.
        
        Based on the following job information:
        - Required Skills: {', '.join(job_info.required_skills)}
        - Qualifications: {', '.join(job_info.qualifications)}
        
        Provide a structured JSON response:
        
        {{
            "timeline": "3-6 months",
            "key_topics": ["list of 6-8 key areas to focus on"],
            "resources": {{
                "books": ["3-5 recommended books"],
                "online_courses": ["3-5 online courses with platform names"],
                "certifications": ["2-4 relevant certifications"],
                "websites": ["3-5 useful websites/blogs"],
                "tools": ["3-5 tools/software to learn"]
            }},
            "projects": ["4-6 hands-on projects to build portfolio"],
            "networking_opportunities": ["3-5 networking strategies and events"],
            "milestones": [
                {{"month": "Month 1", "goal": "specific milestone"}},
                {{"month": "Month 2", "goal": "specific milestone"}},
                {{"month": "Month 3", "goal": "specific milestone"}},
                {{"month": "Month 4", "goal": "specific milestone"}},
                {{"month": "Month 5", "goal": "specific milestone"}},
                {{"month": "Month 6", "goal": "specific milestone"}}
            ]
        }}
        
        Make the plan specific, actionable, and realistic for someone preparing for this role.
        """
        
        try:
            response = await asyncio.to_thread(self.model.generate_content, prompt)
            response_text = response.text
            
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response_text[start_idx:end_idx]
                plan_dict = json.loads(json_str)
                
                return PreparationPlan(**plan_dict)
            else:
                raise ValueError("No valid JSON found in response")
                
        except Exception as e:
            console.print(f"[red]Error generating preparation plan: {str(e)}[/red]")
            return PreparationPlan(
                timeline="3-6 months",
                key_topics=["Core skills", "Industry knowledge", "Practical experience"],
                resources={
                    "books": ["Industry-relevant books"],
                    "online_courses": ["Online learning platforms"],
                    "certifications": ["Professional certifications"],
                    "websites": ["Industry websites"],
                    "tools": ["Professional tools"]
                },
                projects=["Portfolio projects"],
                networking_opportunities=["Professional networking"],
                milestones=[{"month": f"Month {i}", "goal": f"Milestone {i}"} for i in range(1, 7)]
            )
    
    async def generate_master_key_plan(self, job_role: str) -> MasterKeyPlan:
        """Generate Master Key Plan for interview and assessment success"""
        
        prompt = f"""
        Create a Master Key Plan for excelling in {job_role} interviews and assessments.
        
        Provide a structured JSON response:
        
        {{
            "interview_questions": [
                {{"question": "Common interview question", "best_practice": "How to answer effectively"}},
                {{"question": "Technical question", "best_practice": "Approach and key points"}},
                {{"question": "Behavioral question", "best_practice": "STAR method response"}},
                {{"question": "Situational question", "best_practice": "Problem-solving approach"}},
                {{"question": "Role-specific question", "best_practice": "Domain expertise demonstration"}}
            ],
            "resume_tips": ["5-7 specific tips for creating a strong resume for this role"],
            "portfolio_guidelines": ["4-6 guidelines for building an impressive portfolio"],
            "communication_strategies": ["4-6 strategies for effective communication in interviews"],
            "assessment_tips": ["4-6 tips for technical assessments and tests"]
        }}
        
        Make the advice specific to {job_role} and current industry standards.
        """
        
        try:
            response = await asyncio.to_thread(self.model.generate_content, prompt)
            response_text = response.text
            
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response_text[start_idx:end_idx]
                master_plan_dict = json.loads(json_str)
                
                return MasterKeyPlan(**master_plan_dict)
            else:
                raise ValueError("No valid JSON found in response")
                
        except Exception as e:
            console.print(f"[red]Error generating Master Key Plan: {str(e)}[/red]")
            return MasterKeyPlan(
                interview_questions=[
                    {"question": "Tell me about yourself", "best_practice": "Prepare a concise professional summary"},
                    {"question": "Why do you want this role?", "best_practice": "Show genuine interest and research"},
                    {"question": "What are your strengths?", "best_practice": "Provide specific examples"},
                    {"question": "Describe a challenge you faced", "best_practice": "Use STAR method"},
                    {"question": "Where do you see yourself in 5 years?", "best_practice": "Align with career progression"}
                ],
                resume_tips=["Tailor to job description", "Highlight relevant experience", "Use action verbs"],
                portfolio_guidelines=["Showcase best work", "Include diverse projects", "Document your process"],
                communication_strategies=["Practice active listening", "Ask thoughtful questions", "Be authentic"],
                assessment_tips=["Prepare thoroughly", "Think aloud", "Stay calm under pressure"]
            )
    
    def get_motivational_message(self) -> str:
        """Generate motivational message for career preparation"""
        messages = [
            "🌟 Every expert was once a beginner. Your journey to becoming a skilled professional starts with a single step!",
            "💪 Persistence and dedication are your greatest assets. Keep pushing forward, and success will follow!",
            "🚀 The path to your dream career may be challenging, but every skill you learn brings you closer to your goal!",
            "✨ Believe in your potential! With consistent effort and the right preparation, you can achieve anything!",
            "🎯 Focus on progress, not perfection. Each day of preparation makes you stronger and more capable!",
            "🌈 Your future self will thank you for the hard work you put in today. Keep going!",
            "💎 Diamonds are formed under pressure. Your challenges are shaping you into a brilliant professional!",
            "🔥 Your determination to succeed is your superpower. Channel it into focused action!",
            "⭐ Success is not just about talent; it's about consistent effort and smart preparation. You've got this!"
        ]
        
        import random
        return random.choice(messages)
    
    async def chat_response(self, user_input: str, context: Dict[str, Any] = None) -> str:
        """Handle general chat responses with contextual awareness and retry logic"""
        
        # Simplified, direct prompt for better reliability
        prompt = user_input
        
        # Add context if available but keep it simple
        if context and context.get('job_role'):
            prompt = f"As a career guidance expert helping someone interested in {context['job_role']}, please answer: {user_input}"
        
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # Use a fresh model instance to avoid any cached issues
                model = genai.GenerativeModel('gemini-1.5-flash')
                response = await asyncio.to_thread(model.generate_content, prompt)
                
                if response and response.text:
                    response_text = response.text.strip()
                    self._log_interaction(user_input, response_text)
                    return response_text
                else:
                    raise ValueError("Empty response received")
                    
            except Exception as e:
                error_str = str(e)
                print(f"Attempt {attempt + 1} failed: {error_str}")
                
                # If it's the last attempt, provide helpful responses or fallback content
                if attempt == max_retries - 1:
                    if "API key" in error_str or "expired" in error_str.lower():
                        return "I'm having trouble with my API connection right now. This might be temporary. Try asking your question again in a moment, or use the other menu options which might work better."
                    elif "rate" in error_str.lower() or "quota" in error_str.lower():
                        return "I'm getting too many requests right now. Please wait a moment and try again. You can also explore the other menu options!"
                    elif "overloaded" in error_str.lower() or "503" in error_str:
                        return self._get_fallback_response(user_input)
                    else:
                        return f"I'm having technical difficulties right now. The servers might be busy. Please try again in a few minutes, or use the other menu options for detailed career guidance!"
                
                # Exponential backoff: wait longer between retries
                wait_time = 2 ** attempt  # 2, 4, 8 seconds
                await asyncio.sleep(wait_time)
        
        return "I'm sorry, I couldn't process your request right now. Please try again later or explore the other menu options."
    
    def _get_fallback_response(self, user_input: str) -> str:
        """Provide helpful fallback responses when API is unavailable"""
        user_input_lower = user_input.lower()
        
        # Machine Learning questions
        if "machine learning" in user_input_lower or "ml" in user_input_lower:
            return """
🚀 **Getting Started with Machine Learning**

Great question! Here's a practical roadmap to start your ML journey:

**1. Build Your Foundation (Month 1-2)**
- **Math**: Statistics, linear algebra basics
- **Programming**: Python (start with basics)
- **Tools**: Jupyter notebooks, pandas, numpy

**2. Learn ML Fundamentals (Month 2-3)**
- Take Andrew Ng's Machine Learning course (Coursera)
- Understand supervised vs unsupervised learning
- Practice with scikit-learn library

**3. Hands-on Practice (Month 3-4)**
- Work with datasets (Iris, Titanic, Boston Housing)
- Build your first prediction models
- Create projects for your portfolio

**4. Recommended Resources**
- **Books**: "Hands-On Machine Learning" by Aurélien Géron
- **Courses**: Coursera ML Specialization, Udacity ML Nanodegree
- **Practice**: Kaggle competitions, Google Colab

*💡 The API servers are busy right now, but I can still help! Try using the main menu options for detailed job analysis and preparation plans.*
            """
        
        # Programming questions
        elif any(word in user_input_lower for word in ['programming', 'coding', 'developer', 'software']):
            return """
👨‍💻 **Starting Your Programming Journey**

**Choose Your First Language:**
- **Python**: Great for beginners, versatile (web, data, AI)
- **JavaScript**: Essential for web development
- **Java**: Popular for enterprise applications

**Learning Path:**
1. **Basics**: Variables, loops, functions
2. **Problem Solving**: Practice on LeetCode, HackerRank
3. **Projects**: Build real applications
4. **Version Control**: Learn Git/GitHub

**Free Resources:**
- **Python**: Python.org tutorial, "Automate the Boring Stuff"
- **JavaScript**: MDN Web Docs, FreeCodeCamp
- **Practice**: Codecademy, Khan Academy

*💡 For detailed programming career guidance, try the main menu option 1 to analyze specific developer roles!*
            """
        
        # Data Science questions
        elif "data science" in user_input_lower or "data scientist" in user_input_lower:
            return """
📊 **Becoming a Data Scientist**

**Essential Skills:**
- **Programming**: Python/R for data analysis
- **Statistics**: Descriptive & inferential statistics
- **Tools**: Excel, SQL, Tableau/Power BI
- **Machine Learning**: Predictive modeling

**Career Path:**
1. **Data Analyst** → 2. **Junior Data Scientist** → 3. **Data Scientist** → 4. **Senior/Lead**

**Key Steps:**
1. Learn SQL for database queries
2. Master Python pandas for data manipulation
3. Study statistics and probability
4. Build portfolio projects with real datasets
5. Learn data visualization tools

**Salary Range**: $70K - $150K+ (varies by location)

*💡 Use menu option 1 for a complete Data Scientist role analysis with current market trends!*
            """
        
        # Interview preparation
        elif any(word in user_input_lower for word in ['interview', 'preparation', 'job search']):
            return """
🎯 **Interview Preparation Essentials**

**Technical Interviews:**
- Review fundamentals of your field
- Practice coding problems (if applicable)
- Prepare for system design questions
- Know your projects inside and out

**Behavioral Questions (STAR Method):**
- Situation, Task, Action, Result
- Prepare stories showing leadership, problem-solving
- Examples of overcoming challenges

**Common Questions:**
- "Tell me about yourself"
- "Why do you want this role?"
- "Describe a challenging project"
- "Where do you see yourself in 5 years?"

**Before the Interview:**
- Research the company thoroughly
- Prepare thoughtful questions to ask
- Practice with mock interviews

*💡 For role-specific interview strategies, use menu option 3 to create your Master Key Plan!*
            """
        
        # Career change questions
        elif any(word in user_input_lower for word in ['change', 'switch', 'transition', 'career change']):
            return """
🔄 **Making a Successful Career Transition**

**Planning Your Transition:**
1. **Assess Your Skills**: What transfers to your new field?
2. **Identify Gaps**: What new skills do you need?
3. **Create a Timeline**: Realistic 6-12 month plan
4. **Build a Bridge**: Find connecting opportunities

**Common Transition Paths:**
- Marketing → Product Management
- Finance → Data Analysis
- Teaching → Training/HR
- Any Field → Tech (with proper training)

**Transition Strategies:**
- Take on relevant projects in current role
- Build skills through online courses
- Network with people in target field
- Consider internships or entry-level positions
- Highlight transferable skills on resume

*💡 For a detailed transition plan, use menu option 1 to analyze your target role and option 2 for a preparation roadmap!*
            """
        
        # General career advice
        else:
            return """
🌟 **General Career Guidance**

The AI servers are temporarily busy, but I can still help you! Here are some universal career tips:

**Career Growth Principles:**
- **Continuous Learning**: Stay updated with industry trends
- **Networking**: Build genuine professional relationships
- **Skill Development**: Focus on both technical and soft skills
- **Goal Setting**: Set clear, measurable career objectives

**Next Steps You Can Take:**
1. **Use Menu Option 1**: Get detailed analysis of any job role
2. **Use Menu Option 2**: Generate a 3-6 month preparation plan
3. **Use Menu Option 3**: Create interview success strategies
4. **Try Again Later**: The AI chat will work when servers are less busy

**Quick Wins:**
- Update your LinkedIn profile
- Start a learning project
- Connect with industry professionals
- Practice your elevator pitch

*💡 While the AI chat is temporarily unavailable, the other menu options provide comprehensive career guidance!*
            """
    
    def save_chat_history(self, filename: str = None):
        """Save chat history to file for feedback analysis"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"chat_history_{timestamp}.json"
        
        filepath = f"data/{filename}"
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.chat_history, f, indent=2, ensure_ascii=False)
            console.print(f"[green]Chat history saved to {filepath}[/green]")
        except Exception as e:
            console.print(f"[red]Error saving chat history: {str(e)}[/red]")
    
    def display_job_info(self, job_info: JobRoleInfo):
        """Display job role information in a formatted way"""
        
        content = f"""
# {job_info.role}

## Job Description
{job_info.description}

## Required Skills
{chr(10).join(f'• {skill}' for skill in job_info.required_skills)}

## Qualifications
{chr(10).join(f'• {qual}' for qual in job_info.qualifications)}

## Career Path
{chr(10).join(f'{i+1}. {step}' for i, step in enumerate(job_info.career_path))}

## Industry Trends
{chr(10).join(f'• {trend}' for trend in job_info.industry_trends)}

## Salary Range
{job_info.salary_range}

## Growth Opportunities
{chr(10).join(f'• {opportunity}' for opportunity in job_info.growth_opportunities)}
        """
        
        console.print(Panel(Markdown(content), title="📋 Job Role Information", border_style="blue"))
    
    def display_preparation_plan(self, plan: PreparationPlan):
        """Display preparation plan in a formatted way"""
        
        resources_text = ""
        for category, items in plan.resources.items():
            resources_text += f"\n### {category.replace('_', ' ').title()}\n"
            resources_text += '\n'.join(f'• {item}' for item in items) + "\n"
        
        milestones_text = '\n'.join(f'• **{milestone["month"]}**: {milestone["goal"]}' 
                                   for milestone in plan.milestones)
        
        content = f"""
# 📅 {plan.timeline} Preparation Plan

## 🎯 Key Topics to Focus On
{chr(10).join(f'• {topic}' for topic in plan.key_topics)}

## 📚 Recommended Resources
{resources_text}

## 🛠️ Practical Projects
{chr(10).join(f'• {project}' for project in plan.projects)}

## 🤝 Networking Opportunities
{chr(10).join(f'• {opportunity}' for opportunity in plan.networking_opportunities)}

## 🏆 Monthly Milestones
{milestones_text}
        """
        
        console.print(Panel(Markdown(content), title="🗓️ Your Preparation Roadmap", border_style="green"))
    
    def display_master_key_plan(self, master_plan: MasterKeyPlan):
        """Display Master Key Plan in a formatted way"""
        
        questions_text = ""
        for q in master_plan.interview_questions:
            questions_text += f"\n**Q: {q['question']}**\n"
            questions_text += f"*Best Practice*: {q['best_practice']}\n"
        
        content = f"""
# 🗝️ Master Key Plan for Success

## 💬 Common Interview Questions & Best Practices
{questions_text}

## 📄 Resume Building Tips
{chr(10).join(f'• {tip}' for tip in master_plan.resume_tips)}

## 📁 Portfolio Guidelines
{chr(10).join(f'• {guideline}' for guideline in master_plan.portfolio_guidelines)}

## 🗣️ Communication Strategies
{chr(10).join(f'• {strategy}' for strategy in master_plan.communication_strategies)}

## 📝 Assessment Tips
{chr(10).join(f'• {tip}' for tip in master_plan.assessment_tips)}
        """
        
        console.print(Panel(Markdown(content), title="🎯 Master Key Plan", border_style="yellow"))