# Claims agent sample

A small API for car insurance claims. It is the practice project of a proof of concept in which coding agents turn GitHub issues into pull requests, and a person reviews and merges them.

**All policies, claims and rules are made up.** Do not use this for real claims or real personal data.

## What it does today

| Request | Result |
|---|---|
| `POST /claims` | Stores a claim and decides it |
| `GET /claims/{id}` | Returns the claim with its decision |

There is one rule: a claim is rejected if the policy was not active on the date of the incident. Claims are kept in memory, and are lost when the API stops. There is no AI in it yet.

## Run it

You need [uv](https://docs.astral.sh/uv/).

```sh
uv sync --frozen
uv run uvicorn --factory claims.api:create_app
```

Then submit a claim, or open <http://127.0.0.1:8000/docs>:

```sh
curl http://127.0.0.1:8000/claims --json '{
  "policy_number": "P-1001",
  "incident_date": "2026-06-15",
  "description": "Another car hit my door.",
  "amount_cents": 1000000
}'
```

The commands for the tests and checks are in [AGENTS.md](AGENTS.md).

<!-- A test of the GitHub App for agents. Not to be merged. -->
