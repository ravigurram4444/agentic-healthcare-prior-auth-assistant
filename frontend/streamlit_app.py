import streamlit as st
import requests

st.set_page_config(
    page_title="Agentic AI Prior Authorization Assistant",
    layout="wide"
)

st.title("Agentic AI Prior Authorization & Medical Coding Assistant")

st.write(
    "Upload or paste a clinical note, enter the requested procedure, "
    "and generate a prior authorization package with ICD-10/CPT suggestions."
)

clinical_note = st.text_area(
    "Clinical Note",
    height=220,
    value="""Patient is a 54-year-old male with chronic lower back pain for 8 months.
Pain radiates to the right leg with numbness and difficulty walking.
Patient completed NSAIDs, activity modification, and 6 weeks of physical therapy.
Provider is requesting MRI lumbar spine without contrast for further evaluation."""
)

requested_procedure = st.text_input(
    "Requested Procedure",
    value="MRI lumbar spine without contrast"
)

if st.button("Generate Prior Authorization Package"):
    payload = {
        "clinical_note": clinical_note,
        "requested_procedure": requested_procedure
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/prior-auth",
            json=payload,
            timeout=60
        )

        if response.status_code == 200:
            result = response.json()

            st.success("Prior authorization package generated successfully.")

            st.subheader("1. Clinical Summary")
            st.write(result["clinical_summary"])

            st.subheader("2. Suggested ICD-10 Codes")
            st.json(result["icd10_codes"])

            st.subheader("3. Suggested CPT Codes")
            st.json(result["cpt_codes"])

            st.subheader("4. Payer Policy Match")
            st.json(result["policy_match"])

            st.subheader("5. Missing Information")
            if result["missing_information"]:
                for item in result["missing_information"]:
                    st.warning(item)
            else:
                st.success("No missing information detected.")

            st.subheader("6. Generated Prior Authorization Letter")
            st.text_area(
                "Letter",
                value=result["prior_authorization_letter"],
                height=350
            )

            st.subheader("7. Confidence & Compliance Check")
            st.json(result["confidence_score"])

            st.subheader("8. Human Review")
            col1, col2, col3 = st.columns(3)

            with col1:
                st.button("Approve")
            with col2:
                st.button("Edit")
            with col3:
                st.button("Reject")

        else:
            st.error(f"API error: {response.status_code}")
            st.write(response.text)

    except Exception as e:
        st.error(f"Could not connect to FastAPI backend: {e}")