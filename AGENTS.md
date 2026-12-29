# Working in this repository

A small API for made-up car insurance claims. Coding agents extend it, one issue at a time.

## Commands

```sh
uv sync --frozen                # Install
uv run ruff format .            # Format
uv run ruff check .             # Lint
uv run mypy                     # Types
uv run pytest                   # Tests
```

All of them must pass before you open a pull request. `ruff format --check .` runs on GitHub.

## Where things go

| File | Holds |
|---|---|
| `src/claims/models.py` | The data that the other files share |
| `src/claims/rules.py` | Every rule that decides a claim, as plain functions |
| `src/claims/store.py` | Made-up policies, and claims in memory |
| `src/claims/api.py` | HTTP only: check the input, call the rules, return the result |

## Rules

- **Do only what the issue asks.** If it is unclear or contradicts the code, say so in the pull request.
- **Code decides a claim, never a model.** Every decision has a reason that a customer can understand.
- **Test every rule in `tests/test_rules.py`,** including its limits, such as the first and last day. Test what the API does with it in `tests/test_api.py`.
- **Tests need no network, AWS account or model.**
- **Money is a whole number of cents,** in a field that ends in `_cents`. Never use a float.
- **Use only made-up data.** This repository is public. Never commit a secret.
- **Add a package only if the issue asks for it.**
- **Do not change** `.github/`, or weaken a test or check to make it pass.
