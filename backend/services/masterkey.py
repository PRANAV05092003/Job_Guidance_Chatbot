from typing import List
try:
    from ..models import Strategy
except ImportError:
    from models import Strategy

# Stub implementation; replace with your ML logic

def interview_strategies(job_role: str) -> List[Strategy]:
    return [
        Strategy(title="STAR Method", content="Answer using Situation, Task, Action, Result.", icon="Sparkles"),
        Strategy(title="Portfolio", content="Show 2-3 projects relevant to the role.", icon="Folder"),
        Strategy(title="Ask Back", content="Prepare 3 thoughtful questions to ask.", icon="HelpCircle"),
    ]
