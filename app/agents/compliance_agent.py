from app.mcp_tools.compliance_tools import mask_phi, missing_information_check


def compliance_agent(clinical_note: str):
    masked_note = mask_phi(clinical_note)
    missing_info = missing_information_check(clinical_note)

    return {
        "masked_note": masked_note,
        "missing_information": missing_info
    }