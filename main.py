#!/usr/bin/env python3
"""
Job Guidance Chatbot - Main Entry Point

An AI-powered comprehensive job role guidance and preparation assistant
that provides tailored advice, preparation plans, and motivational support.

Usage:
    python main.py              # Start interactive mode
    python main.py analyze "Software Developer"  # Analyze specific job role
    python main.py motivate     # Get motivational message
    python main.py version      # Show version info
"""

import sys
import os
import asyncio
from pathlib import Path

# Add src directory to Python path
current_dir = Path(__file__).parent
src_dir = current_dir / "src"
sys.path.insert(0, str(src_dir))

from src.cli_interface import app

def main():
    """Main entry point for the Job Guidance Chatbot application"""
    try:
        # Check if .env file exists
        env_path = current_dir / ".env"
        if not env_path.exists():
            print("⚠️  Warning: .env file not found!")
            print("📝 Please create a .env file with your GEMINI_API_KEY")
            print("Example: GEMINI_API_KEY=your_api_key_here")
            print()
            
        # Run the Typer CLI app
        app()
        
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted by user. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"❌ An unexpected error occurred: {str(e)}")
        print("🔧 Please check your configuration and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()