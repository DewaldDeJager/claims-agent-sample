"""Made-up policies, and claims kept in memory until the process stops."""

from datetime import date
from uuid import UUID

from claims.models import Claim, Policy

POLICIES = {
    policy.number: policy
    for policy in (
        Policy(number="P-1001", start_date=date(2026, 1, 1), end_date=date(2026, 12, 31)),
        Policy(number="P-1002", start_date=date(2026, 7, 1), end_date=date(2027, 6, 30)),
        Policy(number="P-1003", start_date=date(2025, 1, 1), end_date=date(2025, 12, 31)),
    )
}


class ClaimStore:
    def __init__(self) -> None:
        self._claims: dict[UUID, Claim] = {}

    def add(self, claim: Claim) -> None:
        self._claims[claim.id] = claim

    def get(self, claim_id: UUID) -> Claim | None:
        return self._claims.get(claim_id)
