
def calculate_downtime(hours: float, cost_per_hour: float):
    """
    Calculate the total financial loss caused by machine downtime.
    """
    total_cost = hours * cost_per_hour

    return {
        "tool": "calculate_downtime",
        "downtime_hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_downtime_cost": round(total_cost, 2)
    }


def estimate_repair_cost(parts_cost: float, labor_cost: float):
    """
    Calculate the total equipment repair cost.
    """
    total_cost = parts_cost + labor_cost

    return {
        "tool": "estimate_repair_cost",
        "parts_cost": parts_cost,
        "labor_cost": labor_cost,
        "total_repair_cost": round(total_cost, 2)
    }


def generate_summary(report_text: str):
    """
    Generate a structured summary of a maintenance report.
    """
    report_text = report_text.strip()

    if not report_text:
        raise ValueError("Report text cannot be empty.")

    return {
        "tool": "generate_summary",
        "summary": report_text[:300],
        "original_length": len(report_text)
    }
