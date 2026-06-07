def load_payer_policy(policy_path: str = "app/data/payer_policy_mri.txt"):
    with open(policy_path, "r", encoding="utf-8") as file:
        return file.read()


def check_policy_match(clinical_text: str, policy_text: str):
    clinical_lower = clinical_text.lower()

    criteria = {
        "Pain greater than 6 weeks": any(
            term in clinical_lower
            for term in ["8 months", "more than 6 weeks", "chronic"]
        ),
        "Conservative therapy attempted": any(
            term in clinical_lower
            for term in ["physical therapy", "nsaids", "activity modification"]
        ),
        "Neurological symptoms present": any(
            term in clinical_lower
            for term in ["numbness", "radiates", "radiating pain", "difficulty walking"]
        ),
        "Imaging needed for treatment planning": any(
            term in clinical_lower
            for term in ["mri", "further evaluation", "treatment planning"]
        )
    }

    matched = [key for key, value in criteria.items() if value]
    missing = [key for key, value in criteria.items() if not value]

    return {
        "matched_count": len(matched),
        "total_count": len(criteria),
        "matched_criteria": matched,
        "missing_criteria": missing
    }