from app.mcp_tools.coding_tools import lookup_icd10_codes, lookup_cpt_codes


def coding_agent(clinical_note: str, requested_procedure: str):
    icd10_codes = lookup_icd10_codes(clinical_note)
    cpt_codes = lookup_cpt_codes(requested_procedure)

    return {
        "icd10_codes": icd10_codes,
        "cpt_codes": cpt_codes
    }