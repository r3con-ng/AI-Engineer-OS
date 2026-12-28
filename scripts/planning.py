"""Optional deterministic planning and state checks, not an AI runtime."""
import math

FIELDS = {"schema_version", "profile", "integrations", "plan", "competencies",
          "projects", "review_queue", "sessions", "blockers", "next_action"}

def number(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0

def estimate(remaining_hours, weekly_hours):
    if not number(remaining_hours) or not number(weekly_hours) or weekly_hours > 168:
        raise ValueError("Use finite nonnegative hours and no more than 168 hours/week")
    if weekly_hours == 0:
        return None
    usable = weekly_hours * 0.8
    if usable == 0:
        raise ValueError("Availability is too small to calculate a schedule")
    estimates = [remaining_hours * m / usable for m in (0.75, 1, 1.25)]
    if not all(math.isfinite(x) for x in estimates):
        raise ValueError("Estimate exceeds the numeric range")
    low, typical, high = map(math.ceil, estimates)
    return {"low_weeks": low, "weeks": typical, "high_weeks": high}

def validate_state(state):
    if not isinstance(state, dict) or not FIELDS <= state.keys():
        raise ValueError("Missing required state fields")
    if type(state["schema_version"]) is not int or state["schema_version"] != 1:
        raise ValueError("Unsupported version")
    for field in ("profile", "integrations", "plan"):
        if not isinstance(state[field], dict):
            raise ValueError(f"{field} must be an object")
    for field in ("competencies", "projects", "review_queue", "sessions", "blockers"):
        if not isinstance(state[field], list):
            raise ValueError(f"{field} must be a list")
    profile = state["profile"]
    if "weekly_hours" not in profile:
        raise ValueError("Missing weekly_hours")
    hours = profile["weekly_hours"]
    if hours is not None and (not number(hours) or hours > 168):
        raise ValueError("Invalid weekly_hours")
    seen = set()
    for c in state["competencies"]:
        if not isinstance(c, dict) or not isinstance(c.get("id"), str) or not c["id"].strip():
            raise ValueError("Invalid competency id")
        if c["id"] in seen:
            raise ValueError("Duplicate competency id")
        seen.add(c["id"])
        score = c.get("score")
        if type(score) is not int or not 0 <= score <= 4:
            raise ValueError("Invalid competency score")
        if score and not c.get("evidence"):
            raise ValueError("Evidence needed for a positive score")
    return True
