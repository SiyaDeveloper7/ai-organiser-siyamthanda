"""Business rules: what matters most, and why."""
from datetime import date

def rank(action: dict, today: date) -> dict:
    score = {"high": 30, "medium": 20, "low": 10}[action["priority"]]
    bucket, why = "later", f"{action['priority']} priority"
    if action["due"]:
        days = (date.fromisoformat(action["due"]) - today).days
        if days < 0:
            score, bucket, why = score + 60, "now", f"{-days} days overdue"
        elif days <= 2:
            score, bucket, why = score + 40, "now", "due today" if days == 0 else f"due in {days} days"
        else:
            score += max(0, 20 - days)
    elif action["priority"] == "high":
        bucket = "now"
    # Gaps are surfaced instead of guessed
    missing = [k for k in ("owner", "due") if not action[k]]
    if bucket == "later" and missing:
        bucket = "unclear"
    return {**action, "score": score, "bucket": bucket, "why": why, "missing": missing}
