"""The HTTP API. It checks input and calls the rules, and decides nothing itself."""

from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, status

from claims.models import Claim, ClaimRequest
from claims.rules import decide
from claims.store import POLICIES, ClaimStore


def create_app() -> FastAPI:
    """Create the API with an empty store, so that tests do not share claims."""
    app = FastAPI(title="Claims")
    store = ClaimStore()

    @app.post("/claims", status_code=status.HTTP_201_CREATED)
    def submit_claim(request: ClaimRequest) -> Claim:
        policy = POLICIES.get(request.policy_number)
        if policy is None:
            raise HTTPException(status_code=422, detail="Unknown policy number.")
        claim = Claim(**request.model_dump(), id=uuid4(), decision=decide(request, policy))
        store.add(claim)
        return claim

    @app.get("/claims/{claim_id}")
    def get_claim(claim_id: UUID) -> Claim:
        claim = store.get(claim_id)
        if claim is None:
            raise HTTPException(status_code=404, detail="Claim not found.")
        return claim

    return app
