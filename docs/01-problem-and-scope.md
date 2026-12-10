# Problem and scope

## Problem statement

Quarterly client reports are checked by hand on spreadsheets. Last quarter, reports reached clients with prices that were several days old, and some clients who asked for responsible investment (RI) information received an incomplete RI section. The firm cannot show afterwards which checks were run on a batch or who approved it.

## Who is affected

| Stakeholder | What they need | How I would involve them |
|---|---|---|
| Clients | A correct report, on time, through the channel they chose | Complaint themes and portal feedback, via client services |
| Investment managers | Confidence that their clients' reports are right before release | Interview two or three, then review the to-be map with them |
| Reporting operations | Fewer manual checks, a clear list of what to fix | Workshop on the as-is process, UAT testers |
| Data team | Clear rules for what "good data" means | Agree check definitions and tolerances |
| Compliance and risk | Evidence of control: what was checked, who approved | Review the audit requirements (FR-06, FR-10) |
| Client services | Fewer calls about wrong or missing reports | Supply call and complaint data |
| Engineering | Requirements they can build and test | Backlog refinement, three-amigos sessions on each story |

## In scope

- Automated data checks before report composition
- A release gate that blocks the batch on blocking failures
- An exceptions list for operations
- Investment manager approval, recorded
- Email notice to portal clients when a report is ready

## Out of scope

- Redesigning the report layout
- Changing the portfolio accounting system or the pricing feeds
- Ad hoc reports outside the quarterly cycle

## Assumptions

- A1: Prices arrive daily from the existing feed and are stored with their date.
- A2: Each client has one preferred channel, portal or post.
- A3: The RI preference is already recorded on the client record.
- A4: A price more than 3 days older than period end is too old. This number is a placeholder to agree with investment risk.

## Open questions

| # | Question | Owner |
|---|---|---|
| Q1 | Is 3 days the right price tolerance for every asset class? Property funds price less often. | Investment risk |
| Q2 | Can an investment manager override a blocking check, and if so who signs it off? | Compliance |
| Q3 | Should a missing email for a portal client block the report or only warn? I have assumed warn. | Client services |
| Q4 | How long must check results and approvals be kept? | Compliance |
| Q5 | What values can the RI preference hold? A lowercase "y" currently skips the RI check (doc 10, finding 3). | Client records owner |
| Q6 | How is an "active" client defined, and where is it recorded? The client data has no status field (doc 10, finding 5). | Operations |

## How we would know it worked

These are measures to agree with the business, with baselines taken before go-live. I have not invented results for them.

- Reports reissued because of data errors, per quarter
- Hours spent on manual checks per batch
- Share of batches with a complete record of checks and approvals
- Calls to client services about report errors in the two weeks after release
