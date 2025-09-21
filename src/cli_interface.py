import asyncio
import os
import sys
from typing import Optional
import typer
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.markdown import Markdown

# Add src directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from chatbot import JobGuidanceChatbot

app = typer.Typer(
    name="Job Guidance Chatbot",
    help="AI-powered comprehensive job role guidance and preparation assistant"
)
console = Console()

class JobGuidanceInterface:
    """Interactive command-line interface for the job guidance chatbot"""
    
    def __init__(self):
        self.chatbot = None
        self.current_job_role = None
        self.job_info = None
        self.preparation_plan = None
        self.master_key_plan = None
        
    def display_welcome(self):
        """Display welcome screen"""
        welcome_text = """
# 🚀 Welcome to Your AI Job Guidance Assistant!

I'm here to help you excel in your career journey. I can provide:

✅ **Comprehensive Job Role Analysis** - Get detailed information about any job role
📅 **Personalized Preparation Plans** - 3-6 month roadmaps tailored to your goals  
🗝️ **Master Key Plans** - Interview strategies and success tips
💬 **Interactive Support** - Ask me anything about your career preparation
🎯 **Motivational Guidance** - Stay inspired throughout your journey

Let's get started on building your successful career!
        """
        
        console.print(Panel(Markdown(welcome_text), title="🎯 Job Guidance Chatbot", border_style="bright_blue"))
    
    def display_menu(self):
        """Display main menu options"""
        table = Table(title="🔧 Available Commands", show_header=True, header_style="bold magenta")
        table.add_column("Command", style="cyan", no_wrap=True)
        table.add_column("Description", style="white")
        
        table.add_row("1", "🔍 Analyze a Job Role")
        table.add_row("2", "📅 Generate Preparation Plan")
        table.add_row("3", "🗝️ Create Master Key Plan")
        table.add_row("4", "💬 Chat with Assistant")
        table.add_row("5", "🎯 Get Motivational Message")
        table.add_row("6", "📊 View Current Session Info")
        table.add_row("7", "💾 Save Chat History")
        table.add_row("8", "❌ Exit")
        
        console.print(table)
        console.print()
    
    async def analyze_job_role(self):
        """Handle job role analysis"""
        job_role = Prompt.ask("🎯 Enter the job role you want to analyze", default="Software Developer")
        
        console.print(f"\n🔍 Analyzing job role: [bold cyan]{job_role}[/bold cyan]")
        console.print("⏳ Please wait while I gather comprehensive information...")
        
        try:
            self.job_info = await self.chatbot.get_job_role_info(job_role)
            self.current_job_role = job_role
            
            self.chatbot.display_job_info(self.job_info)
            
            # Ask if user wants to generate preparation plan
            if Confirm.ask("\n📅 Would you like to generate a preparation plan for this role?"):
                await self.generate_preparation_plan()
                
        except Exception as e:
            console.print(f"[red]❌ Error analyzing job role: {str(e)}[/red]")
    
    async def generate_preparation_plan(self):
        """Handle preparation plan generation"""
        if not self.job_info or not self.current_job_role:
            console.print("[yellow]⚠️ Please analyze a job role first![/yellow]")
            return
        
        console.print(f"\n📅 Generating preparation plan for: [bold cyan]{self.current_job_role}[/bold cyan]")
        console.print("⏳ Creating your personalized roadmap...")
        
        try:
            self.preparation_plan = await self.chatbot.generate_preparation_plan(
                self.current_job_role, self.job_info
            )
            
            self.chatbot.display_preparation_plan(self.preparation_plan)
            
            # Ask if user wants master key plan
            if Confirm.ask("\n🗝️ Would you like to create a Master Key Plan for interview success?"):
                await self.create_master_key_plan()
                
        except Exception as e:
            console.print(f"[red]❌ Error generating preparation plan: {str(e)}[/red]")
    
    async def create_master_key_plan(self):
        """Handle Master Key Plan creation"""
        if not self.current_job_role:
            console.print("[yellow]⚠️ Please analyze a job role first![/yellow]")
            return
        
        console.print(f"\n🗝️ Creating Master Key Plan for: [bold cyan]{self.current_job_role}[/bold cyan]")
        console.print("⏳ Preparing your success strategy...")
        
        try:
            self.master_key_plan = await self.chatbot.generate_master_key_plan(self.current_job_role)
            self.chatbot.display_master_key_plan(self.master_key_plan)
            
        except Exception as e:
            console.print(f"[red]❌ Error creating Master Key Plan: {str(e)}[/red]")
    
    async def chat_with_assistant(self):
        """Handle interactive chat with ChatGPT-like experience"""
        
        # Welcome message
        welcome_message = """
# 💬 Career Guidance Assistant

Hi there! I'm your AI career coach, powered by Google Gemini. I'm here to help you with:

✨ **Career Planning** - Find your ideal job path  
🎯 **Skill Development** - Learn what to focus on  
📚 **Learning Resources** - Get personalized recommendations  
🚀 **Interview Prep** - Master your job interviews  
💼 **Career Transitions** - Navigate career changes  

Just chat with me naturally - ask me anything about your career goals!

*Examples:*
- "How do I start learning Machine Learning?"
- "What skills do I need for Product Management?"
- "Help me prepare for a Data Scientist interview"
- "I want to switch from marketing to tech, how?"
        """
        
        console.print(Panel(Markdown(welcome_message), title="🤖 Welcome to Career Chat", border_style="bright_blue"))
        console.print("\n💡 [dim]Type your question below. Use 'exit', 'quit', or 'menu' to return to main menu.[/dim]\n")
        
        conversation_history = []
        
        while True:
            # Get user input with a friendly prompt
            try:
                user_input = Prompt.ask("[bold cyan]You[/bold cyan]").strip()
            except KeyboardInterrupt:
                console.print("\n👋 Chat interrupted. Returning to main menu...")
                break
            
            # Check for exit commands
            if user_input.lower() in ['exit', 'quit', 'back', 'menu', 'return']:
                console.print("\n👋 Thanks for chatting! Returning to main menu...\n")
                break
            
            if not user_input:
                console.print("[yellow]💭 Please enter a question or type 'exit' to return to menu.[/yellow]")
                continue
            
            # Show thinking indicator
            console.print("\n[dim]🤖 Assistant is thinking...[/dim]")
            
            try:
                # Build context-aware prompt
                context_info = ""
                if self.current_job_role:
                    context_info = f"\nContext: User is interested in or preparing for: {self.current_job_role}"
                
                # Add conversation history for continuity
                history_context = ""
                if conversation_history:
                    recent_history = conversation_history[-3:]  # Last 3 exchanges
                    history_context = "\nRecent conversation:\n"
                    for i, (q, a) in enumerate(recent_history, 1):
                        history_context += f"Q{i}: {q[:100]}{'...' if len(q) > 100 else ''}\n"
                        history_context += f"A{i}: {a[:100]}{'...' if len(a) > 100 else ''}\n"
                
                # Enhanced prompt for better responses
                enhanced_prompt = f"""
You are an expert AI career guidance counselor and mentor. Your goal is to provide helpful, practical, and encouraging career advice.

User's question: {user_input}
{context_info}{history_context}

Respond in a conversational, friendly, and professional manner. Include:
1. Direct answer to their question
2. Practical actionable steps
3. Specific recommendations (tools, resources, skills)
4. Encouragement and motivation
5. Follow-up suggestions or related advice

Keep your response focused, helpful, and easy to understand. Use examples when helpful.
                """
                
                response = await self.chatbot.chat_response(enhanced_prompt)
                
                # Store conversation for context
                conversation_history.append((user_input, response))
                
                # Clean up response and display
                clean_response = response.strip()
                
                console.print(f"\n[bold green]🤖 Assistant[/bold green]")
                console.print(Panel(Markdown(clean_response), border_style="green", padding=(1, 2)))
                
                # Suggest follow-up actions based on the conversation
                self._suggest_follow_up_actions(user_input, clean_response)
                
                console.print()  # Add spacing
                
            except Exception as e:
                error_msg = str(e)
                console.print(f"\n[red]❌ I encountered an issue: {error_msg}[/red]")
                
                # Provide helpful error guidance
                if "API key" in error_msg.lower() or "expired" in error_msg.lower():
                    console.print("[yellow]💡 This might be an API key issue. The chatbot will continue working for other features.[/yellow]")
                elif "rate" in error_msg.lower() or "quota" in error_msg.lower():
                    console.print("[yellow]💡 Rate limit reached. Please wait a moment and try again.[/yellow]")
                else:
                    console.print("[yellow]💡 Let's try a different question or return to the main menu.[/yellow]")
                
                console.print("\n[dim]You can still use other features from the main menu![/dim]\n")
    
    def _suggest_follow_up_actions(self, user_question: str, assistant_response: str):
        """Suggest relevant follow-up actions based on the conversation"""
        question_lower = user_question.lower()
        response_lower = assistant_response.lower()
        
        suggestions = []
        
        # Detect if they're asking about a specific job role
        job_keywords = ['data scientist', 'product manager', 'software developer', 'engineer', 'analyst', 'designer', 'marketing', 'sales']
        mentioned_role = None
        for keyword in job_keywords:
            if keyword in question_lower or keyword in response_lower:
                mentioned_role = keyword.title()
                break
        
        if mentioned_role and not self.current_job_role:
            suggestions.append(f"💡 Want a detailed analysis of {mentioned_role}? Try option 1 from the main menu!")
        
        # Learning-related suggestions
        if any(word in question_lower for word in ['learn', 'study', 'course', 'skill']):
            suggestions.append("📚 Need a structured learning plan? I can create a 3-6 month preparation roadmap!")
        
        # Interview-related suggestions  
        if any(word in question_lower for word in ['interview', 'preparation', 'questions']):
            suggestions.append("🎯 Want interview strategies? I can create a Master Key Plan for interview success!")
        
        # Career change suggestions
        if any(word in question_lower for word in ['switch', 'change', 'transition', 'move']):
            suggestions.append("🚀 Planning a career change? Let's analyze your target role and create a transition plan!")
        
        # Show suggestions if any
        if suggestions:
            console.print("[dim]" + "\n".join(suggestions) + "[/dim]")
    
    def show_motivational_message(self):
        """Display motivational message"""
        message = self.chatbot.get_motivational_message()
        console.print(Panel(Text(message, justify="center", style="bold bright_yellow"), 
                          title="✨ Motivation Boost", border_style="yellow"))
    
    def show_session_info(self):
        """Display current session information"""
        info_table = Table(title="📊 Current Session Information", show_header=True, header_style="bold blue")
        info_table.add_column("Item", style="cyan")
        info_table.add_column("Status", style="white")
        
        info_table.add_row("Job Role", self.current_job_role or "Not selected")
        info_table.add_row("Job Analysis", "✅ Complete" if self.job_info else "❌ Not done")
        info_table.add_row("Preparation Plan", "✅ Generated" if self.preparation_plan else "❌ Not generated")
        info_table.add_row("Master Key Plan", "✅ Created" if self.master_key_plan else "❌ Not created")
        info_table.add_row("Chat History", f"{len(self.chatbot.chat_history)} interactions")
        
        console.print(info_table)
    
    def save_chat_history(self):
        """Save chat history to file"""
        if not self.chatbot.chat_history:
            console.print("[yellow]⚠️ No chat history to save![/yellow]")
            return
        
        filename = Prompt.ask("Enter filename (optional)", default="")
        self.chatbot.save_chat_history(filename if filename else None)
    
    async def run(self):
        """Main interface loop"""
        try:
            # Initialize chatbot
            console.print("🔄 Initializing AI Chatbot...")
            self.chatbot = JobGuidanceChatbot()
            console.print("✅ Chatbot initialized successfully!\n")
            
            # Display welcome screen
            self.display_welcome()
            
            # Main interaction loop
            while True:
                self.display_menu()
                
                choice = Prompt.ask("🎯 Choose an option", choices=["1", "2", "3", "4", "5", "6", "7", "8"])
                
                if choice == "1":
                    await self.analyze_job_role()
                elif choice == "2":
                    await self.generate_preparation_plan()
                elif choice == "3":
                    await self.create_master_key_plan()
                elif choice == "4":
                    await self.chat_with_assistant()
                elif choice == "5":
                    self.show_motivational_message()
                elif choice == "6":
                    self.show_session_info()
                elif choice == "7":
                    self.save_chat_history()
                elif choice == "8":
                    console.print("\n👋 Thank you for using Job Guidance Chatbot!")
                    console.print("🌟 Keep pushing towards your career goals! Success awaits you!")
                    break
                
                console.print()
                
        except KeyboardInterrupt:
            console.print("\n\n👋 Session interrupted. Goodbye!")
        except Exception as e:
            console.print(f"\n[red]❌ An error occurred: {str(e)}[/red]")
            console.print("🔄 Please try again or contact support.")

# CLI Commands using Typer
@app.command()
def start():
    """Start the interactive job guidance chatbot"""
    interface = JobGuidanceInterface()
    asyncio.run(interface.run())

@app.command()
def analyze(job_role: str):
    """Analyze a specific job role"""
    async def analyze_role():
        try:
            chatbot = JobGuidanceChatbot()
            job_info = await chatbot.get_job_role_info(job_role)
            chatbot.display_job_info(job_info)
        except Exception as e:
            console.print(f"[red]Error: {str(e)}[/red]")
    
    asyncio.run(analyze_role())

@app.command()
def motivate():
    """Get a motivational message"""
    try:
        chatbot = JobGuidanceChatbot()
        message = chatbot.get_motivational_message()
        console.print(Panel(Text(message, justify="center", style="bold bright_yellow"), 
                          title="✨ Motivation Boost", border_style="yellow"))
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@app.command()
def version():
    """Show version information"""
    console.print("🤖 Job Guidance Chatbot v1.0.0")
    console.print("💡 Powered by Google Gemini AI")
    console.print("🚀 Your AI-powered career companion!")

if __name__ == "__main__":
    app()