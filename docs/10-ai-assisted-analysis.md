# How AI was used in this analysis

I used Claude, an AI assistant, throughout this case study. This page says what for, how the output was checked, and what it found that changed the work.

## What AI was used for

| Task | How AI helped | How the output was checked |
|---|---|---|
| Drafting documents | First drafts of the scope, requirements, stories and UAT plan from my notes | Read line by line. Every requirement must have an ID, a source and a test. |
| Synthetic data | Sample clients, portfolios and prices with five planted defects | Tests prove each check finds its defect and nothing else |
| SQL checks and tests | Wrote the checks and the test suite | Tests run on every push in GitHub Actions |
| Reverse engineering | Read the finished SQL back against the requirements, as you would with an existing system you had not built | Each finding below was reproduced before it was acted on |

What AI did not decide: the price tolerance, whether a check blocks or warns, who approves, and anything to do with client data. Those are business decisions and are listed as open questions for the right owner.

## Review: does the code do what the requirements say?

This review treated the checks as an existing system and asked, for each one, "does it do what the requirement says, and what would it miss?"

| # | Finding | Requirement | Evidence | Action |
|---|---|---|---|---|
| 1 | The boundary of the price rule was untested. "No more than 3 days" means a price exactly 3 days old should pass. The SQL was right, but nothing proved it. | FR-03 | Read the `> 3` condition in DQ-01 | Added two tests: 3 days old passes, 4 days old fails |
| 2 | The exceptions list showed client names when the ID was enough | NFR-02 | DQ-05 returned `client_name` | Changed DQ-05 to return the client ID only |
| 3 | An RI preference stored as lowercase `y` (or `Yes`) skips the RI check without any error. That client would get an incomplete RI section, which is the exact problem this change is meant to fix. | FR-07 | Changed C003 to `y` and re-ran: DQ-03 returned nothing | Raised as Q5. Proposed a new check: RI preference must be Y or N, blocking. Not built until client records confirm the allowed values. |
| 4 | Price dates are compared as text. That works for dates in YYYY-MM-DD format only. A date like 30/09/2026 would be misread. | FR-03 | Read the SQL. SQLite stores these as text. | Raised as dependency D3. Proposed a date format check. |
| 5 | FR-01 says "every active client", but the client data has no active flag, so the checks run on every client | FR-01 | `clients.csv` has no status column | Raised as Q6 |

Findings 3 to 5 are the ones I would take to refinement, because each one needs a business answer before it can be built.

## Why this matters

AI makes the first draft fast. Without checks, it also makes it fast to be wrong. In this case study the controls were:

- Every requirement traced to a story and a test (doc 08).
- Every check proven by a test against planted defects.
- A review of the code against the requirements, with findings reproduced before acting on them.
- No client data given to the AI tool.
