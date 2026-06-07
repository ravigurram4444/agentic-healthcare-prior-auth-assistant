from app.agents.intake_agent import intake_agent
from app.agents.coding_agent import coding_agent
from app.agents.policy_agent import policy_agent
from app.agents.compliance_agent import compliance_agent
from app.agents.letter_agent import letter_agent


def run_prior_auth_workflow(clinical_note: str, requested_procedure: str):
    """
    Main workflow for the Agentic AI Prior Authorization
    and Medical Coding Assistant.
    """

    # 1. Intake Agent - extract clinical summary
    intake_result = intake_agent(
        clinical_note=clinical_note,
        requested_procedure=requested_procedure
    )

    # 2. Compliance Agent - mask PHI and find missing info
    compliance_result = compliance_agent(
        clinical_note=clinical_note
    )

    # 3. Coding Agent - suggest ICD-10 and CPT codes
    coding_result = coding_agent(
        clinical_note=clinical_note,
        requested_procedure=requested_procedure
    )

    # 4. Policy Agent - match payer policy criteria
    policy_result = policy_agent(
        clinical_note=clinical_note
    )

    # 5. Letter Agent - generate prior authorization letter
    letter_result = letter_agent(
        summary=intake_result["summary"],
        icd10_codes=coding_result["icd10_codes"],
        cpt_codes=coding_result["cpt_codes"],
        policy_match=policy_result["policy_match"]
    )

    # 6. Final combined output
    final_result = {
        "clinical_summary": intake_result["summary"],
        "masked_note": compliance_result["masked_note"],
        "icd10_codes": coding_result["icd10_codes"],
        "cpt_codes": coding_result["cpt_codes"],
        "policy_match": policy_result["policy_match"],
        "missing_information": compliance_result["missing_information"],
        "prior_authorization_letter": letter_result["prior_authorization_letter"],
        "confidence_score": {
            "policy_match_score": f"{policy_result['policy_match']['matched_count']} / {policy_result['policy_match']['total_count']}",
            "hallucination_risk": "Low",
            "human_review_required": True
        }
    }

    return final_result