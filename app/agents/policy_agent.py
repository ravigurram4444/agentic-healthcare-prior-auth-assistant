from app.mcp_tools.policy_tools import load_payer_policy, check_policy_match


def policy_agent(clinical_note: str):
    policy_text = load_payer_policy()
    policy_match = check_policy_match(clinical_note, policy_text)

    return {
        "policy_text": policy_text,
        "policy_match": policy_match
    }