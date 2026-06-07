import pandas as pd


def lookup_icd10_codes(clinical_text: str, csv_path: str = "app/data/icd10_codes.csv"):
    df = pd.read_csv(csv_path)
    results = []

    clinical_text_lower = clinical_text.lower()

    for _, row in df.iterrows():
        keywords = str(row["keywords"]).lower().split(",")
        matched_keywords = [
            kw.strip()
            for kw in keywords
            if kw.strip() in clinical_text_lower
        ]

        if matched_keywords:
            results.append({
                "code": row["code"],
                "description": row["description"],
                "matched_keywords": matched_keywords
            })

    return results


def lookup_cpt_codes(requested_procedure: str, csv_path: str = "app/data/cpt_codes.csv"):
    df = pd.read_csv(csv_path)
    results = []

    procedure_lower = requested_procedure.lower()

    for _, row in df.iterrows():
        keywords = str(row["keywords"]).lower().split(",")
        matched_keywords = [
            kw.strip()
            for kw in keywords
            if kw.strip() in procedure_lower
        ]

        if matched_keywords:
            results.append({
                "code": row["code"],
                "description": row["description"],
                "matched_keywords": matched_keywords
            })

    return results