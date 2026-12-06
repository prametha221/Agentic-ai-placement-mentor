def generate_plan(weak_areas, strong_areas):
    plan = []

    for index, topic in enumerate(weak_areas):
        plan.append({
            "day": f"Day {index + 1}",
            "subject": topic,
            "task": f"Study important concepts and practice questions from {topic}.",
            "difficulty": "Medium",
            "hours": 2
        })

    for topic in strong_areas:
        plan.append({
            "day": f"Revision Day",
            "subject": topic,
            "task": f"Revise concepts and solve advanced questions from {topic}.",
            "difficulty": "Hard",
            "hours": 1
        })

    return plan
