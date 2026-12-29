from typing import Any
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from claims.api import create_app

CLAIM: dict[str, Any] = {
    "policy_number": "P-1001",
    "incident_date": "2026-06-15",
    "description": "Another car hit my door.",
    "amount_cents": 1_000_000,
}


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app())


def test_submits_a_claim_and_reads_it_back(client: TestClient) -> None:
    submitted = client.post("/claims", json=CLAIM)

    assert submitted.status_code == 201
    claim = submitted.json()
    assert claim["decision"]["outcome"] == "accepted"
    assert client.get(f"/claims/{claim['id']}").json() == claim


def test_keeps_a_rejected_claim(client: TestClient) -> None:
    claim = client.post("/claims", json=CLAIM | {"incident_date": "2025-06-15"}).json()

    assert claim["decision"]["outcome"] == "rejected"
    assert client.get(f"/claims/{claim['id']}").status_code == 200


@pytest.mark.parametrize(
    "change",
    [
        {"policy_number": "P-9999"},
        {"amount_cents": 0},
        {"amount_cents": 10.5},
        {"description": ""},
        {"incident_date": "yesterday"},
        {"decision": {"outcome": "accepted", "reason": "I say so."}},
    ],
)
def test_refuses_invalid_input(client: TestClient, change: dict[str, Any]) -> None:
    assert client.post("/claims", json=CLAIM | change).status_code == 422


def test_unknown_claim_is_not_found(client: TestClient) -> None:
    assert client.get(f"/claims/{uuid4()}").status_code == 404
