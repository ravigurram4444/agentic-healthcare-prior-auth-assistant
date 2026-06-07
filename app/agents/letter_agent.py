def letter_agent(summary, icd10_codes, cpt_codes, policy_match):
    icd_text = ", ".join(
        [f"{item['code']} - {item['description']}" for item in icd10_codes]
    ) or "No ICD-10 code found"

    cpt_text = ", ".join(
        [f"{item['code']} - {item['description']}" for item in cpt_codes]
    ) or "No CPT code found"

    matched = policy_match.get("matched_criteria", [])

    letter = f"""
Dear Medical Review Team,

I am requesting prior authorization for the requested procedure based on the patient's clinical condition and medical necessity.

Clinical Summary:
{summary}

Suggested ICD-10 Codes:
{icd_text}

Suggested CPT Codes:
{cpt_text}

Medical Necessity:
The patient meets the payer policy criteria based on the following matched requirements:
{chr(10).join(["- " + item for item in matched])}

The requested service is medically necessary for diagnosis confirmation, treatment planning, and appropriate care management.

Sincerely,
Provider Review Team
"""

    return {
        "prior_authorization_letter": letter.strip()
    }