from typing import List
try:
    from ..models import PlanItem
except ImportError:
    from models import PlanItem

# Stub implementation; replace with your ML logic

def generate_plan(job_role: str, duration_weeks: int, experience_level: str) -> tuple[str, List[PlanItem]]:
    summary = f"A {duration_weeks}-week plan to prepare for {job_role.title()} ({experience_level})."
    timeline: List[PlanItem] = []
    for week in range(1, duration_weeks + 1):
        timeline.append(
            PlanItem(
                week=week,
                title=f"Week {week}: Core Concepts",
                tasks=[
                    f"Study {job_role} fundamentals",
                    "Practice 5 problems",
                    "Build a mini-project",
                ],
            )
        )
    return summary, timeline
