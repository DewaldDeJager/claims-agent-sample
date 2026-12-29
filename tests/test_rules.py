from datetime import date

import pytest

from claims.models import ClaimRequest, Outcome, Policy
from claims.rules import decide

POLICY = Policy(number="P-1", start_date=date(2026, 1, 1), end_date=date(2026, 12, 31))


def claim_on(incident_date: date) -> ClaimRequest:
    return ClaimRequest(
        policy_number=POLICY.number,
        incident_date=incident_date,
        description="Another car hit my door.",
        amount_cents=1_000_000,
    )


@pytest.mark.parametrize("day", [date(2026, 1, 1), date(2026, 6, 15), date(2026, 12, 31)])
def test_accepts_an_incident_while_the_policy_was_active(day: date) -> None:
    assert decide(claim_on(day), POLICY).outcome is Outcome.ACCEPTED


@pytest.mark.parametrize("day", [date(2025, 12, 31), date(2027, 1, 1)])
def test_rejects_an_incident_outside_the_policy(day: date) -> None:
    decision = decide(claim_on(day), POLICY)

    assert decision.outcome is Outcome.REJECTED
    assert decision.reason == "The policy was not active on the date of the incident."
