def generate_summary(bowling_order, projected_runs, baseline_runs=None):
    """
    Generate a simple text summary of simulation results.
    baseline_runs: runs of actual GT strategy for comparison (optional).
    """
    order_str = ", ".join(bowling_order)
    summary = f"Simulated bowling order for overs 17-20: {order_str}.\n"
    summary += f"Projected runs conceded: {projected_runs:.2f} runs."

    if baseline_runs is not None:
        diff = baseline_runs - projected_runs
        if diff > 0:
            summary += f" This is {diff:.2f} runs better than the baseline strategy."
        else:
            summary += f" This is {-diff:.2f} runs worse than the baseline strategy."

    return summary
