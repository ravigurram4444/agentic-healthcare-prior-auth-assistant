from app.workflow import run_prior_auth_workflow


if __name__ == "__main__":
    with open("app/data/sample_clinical_note.txt", "r", encoding="utf-8") as file:
        clinical_note = file.read()

    requested_procedure = "MRI lumbar spine without contrast"

    result = run_prior_auth_workflow(clinical_note, requested_procedure)

    print("\nClinical Summary:")
    print(result["clinical_summary"])

    print("\nICD-10 Codes:")
    print(result["icd10_codes"])

    print("\nCPT Codes:")
    print(result["cpt_codes"])

    print("\nPolicy Match:")
    print(result["policy_match"])

    print("\nMissing Information:")
    print(result["missing_information"])

    print("\nPrior Authorization Letter:")
    print(result["prior_authorization_letter"])