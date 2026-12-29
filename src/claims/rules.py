"""The rules that decide a claim. Plain functions, without a model, the API or the store."""

from claims.models import ClaimRequest, Decision, Outcome, Policy


def decide(claim: ClaimRequest, policy: Policy) -> Decision:
    """Decide a claim against the policy it was made on."""
    if not policy.start_date <= claim.incident_date <= policy.end_date:
        return Decision(
            outcome=Outcome.REJECTED,
            reason="The policy was not active on the date of the incident.",
        )
    return Decision(
        outcome=Outcome.ACCEPTED,
        reason="The policy was active on the date of the incident.",
    )
