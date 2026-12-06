def calculate_progress(completed_tasks, total_tasks):
    if total_tasks == 0:
        return 0

    progress = (completed_tasks / total_tasks) * 100

    return round(progress, 2)


def get_progress_status(progress):
    if progress >= 80:
        return "Excellent Progress"

    elif progress >= 50:
        return "Good Progress"

    elif progress >= 25:
        return "Needs Improvement"

    return "Just Getting Started"