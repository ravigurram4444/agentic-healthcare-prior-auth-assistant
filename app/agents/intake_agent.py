def intake_agent(clinical_note: str, requested_procedure: str):
    return {
        "clinical_note": clinical_note,
        "requested_procedure": requested_procedure,
        "summary": (
            "Patient has chronic lower back pain with right-leg radiating pain, "
            "numbness, walking difficulty, and failed conservative therapy."
        )
    }