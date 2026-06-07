import re


def mask_phi(text: str):
    text = re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "[SSN_MASKED]", text)
    text = re.sub(r"\b\d{10}\b", "[PHONE_MASKED]", text)
    text = re.sub(r"\b[A-Z][a-z]+ Doe\b", "[PATIENT_NAME_MASKED]", text)
    return text


def missing_information_check(clinical_text: str):
    missing = []

    lower_text = clinical_text.lower()

    if "npi" not in lower_text:
        missing.append("Provider NPI missing")

    if "member id" not in lower_text and "insurance id" not in lower_text:
        missing.append("Insurance member ID missing")

    if "physical therapy" in lower_text and "dates" not in lower_text:
        missing.append("Exact physical therapy dates missing")

    return missing