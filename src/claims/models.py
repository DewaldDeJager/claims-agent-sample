"""The data that the API, the rules and the store share."""

from datetime import date
from enum import StrEnum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Policy(BaseModel):
    """A car insurance policy. Both dates are included in the cover."""

    model_config = ConfigDict(frozen=True)

    number: str
    start_date: date
    end_date: date


class ClaimRequest(BaseModel):
    """What a customer submits."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    policy_number: str
    incident_date: date
    description: str = Field(min_length=1, max_length=2000)
    amount_cents: int = Field(gt=0, strict=True)


class Outcome(StrEnum):
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class Decision(BaseModel):
    """The outcome, with a reason that a customer can understand."""

    model_config = ConfigDict(frozen=True)

    outcome: Outcome
    reason: str


class Claim(ClaimRequest):
    """A submitted claim with its decision."""

    id: UUID
    decision: Decision
