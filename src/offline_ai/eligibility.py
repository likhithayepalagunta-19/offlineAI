def exam_attendance(attendance, condonation):
    """Evaluate the attendance condition only, not overall exam eligibility."""
    if attendance is None:
        outcome = "unknown"
        explanation = "Enter your aggregate semester attendance."
    elif attendance >= 75:
        outcome = "met"
        explanation = "Your aggregate attendance meets the 75% minimum."
    elif attendance < 65:
        outcome = "not_met"
        explanation = "Aggregate attendance below 65% cannot be condoned."
    elif condonation == "granted":
        outcome = "conditional"
        explanation = "Condonation was granted. Confirm that you paid the required fee."
    elif condonation == "denied":
        outcome = "not_met"
        explanation = "The 75% minimum is not met and condonation was not granted."
    else:
        outcome = "unknown"
        explanation = "Condonation may be granted by the committee; it is not automatic."
    return {
        "status": outcome,
        "answer": explanation,
        "page": 7,
        "clause": "GR24 §6(a–d), attendance requirements",
    }
