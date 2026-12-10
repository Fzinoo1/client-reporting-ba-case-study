# Client reporting: a business analysis case study

A worked business analysis example for a quarterly client reporting change at a wealth manager. It goes from a problem statement to requirements, user stories, a UAT plan and a small set of working data-quality checks, with every requirement traced through to a test.

The firm, the people and all figures are invented. "Harbour & Vane Wealth" does not exist. I built this to show how I approach analysis work in a regulated setting, using a domain (client reporting) I wanted to learn.

## The scenario

Harbour & Vane sends each client a quarterly valuation report. Last quarter, some reports went out with stale prices and a few clients who had asked for responsible investment (RI) information got a section with gaps in it. Checks are manual, done on spreadsheets, and nobody can show afterwards which checks were run on which batch.

The change: add automated data checks before reports are composed, block the batch when a blocking check fails, and record who approved what.

## What is in here

| File | What it is |
|---|---|
| [docs/01-problem-and-scope.md](docs/01-problem-and-scope.md) | Problem, stakeholders, scope, assumptions, open questions |
| [docs/02-process-maps.md](docs/02-process-maps.md) | As-is and to-be process maps |
| [docs/03-client-journey-map.md](docs/03-client-journey-map.md) | The client's side of receiving a report |
| [docs/04-requirements.md](docs/04-requirements.md) | Functional and non-functional requirements |
| [docs/05-user-stories.md](docs/05-user-stories.md) | User stories with Given/When/Then acceptance criteria |
| [docs/06-data-flow.md](docs/06-data-flow.md) | Where the data comes from and where each check sits |
| [docs/07-uat-plan.md](docs/07-uat-plan.md) | UAT scenarios, entry and exit criteria, defect triage |
| [docs/08-traceability-matrix.md](docs/08-traceability-matrix.md) | Requirement to story to test, in one table |
| [docs/09-impact-and-dependencies.md](docs/09-impact-and-dependencies.md) | Impact by group, dependencies, data protection, operational readiness |
| [docs/10-ai-assisted-analysis.md](docs/10-ai-assisted-analysis.md) | How AI was used, how its output was checked, and a review of the code against the requirements |
| [artefacts/jira-import.csv](artefacts/jira-import.csv) | The stories as a CSV that imports into Jira |
| [dq/](dq/) | Five SQL checks, a runner, sample data and tests |

## Run the checks

Python 3.10 or later. No database to install, the runner uses SQLite in memory.

```bash
python dq/run_checks.py --period-end 2026-09-30
```

The sample data has five defects planted in it, so the output is a blocked batch:

```
DQ-01  FAIL  blocking  FR-03   Holding priced more than 3 days before period end
DQ-02  FAIL  blocking  FR-03   Holding has no price at all
DQ-03  FAIL  blocking  FR-07   Client wants the responsible investment section but a holding has no RI rating
DQ-04  FAIL  blocking  FR-04   Negative holding quantity
DQ-05  FAIL  warning   FR-09   Portal client has no email address for the "report ready" notice

Release decision: BLOCKED, fix data and re-run
```

Run the tests:

```bash
pip install pytest
pytest -q dq/tests
```

Eight tests. Five prove each check finds its planted defect and nothing else. One fixes the data and proves the batch then passes. Two test the edge of the price rule: a price exactly 3 days old passes, 4 days old fails. GitHub Actions runs them on every push.

## Method

1. Write the problem down in one paragraph and list who is affected.
2. Map the current process and mark where things go wrong.
3. Write requirements, each one testable, each with an ID.
4. Turn them into user stories with acceptance criteria a tester could run.
5. Write the checks in SQL so the acceptance criteria are executable.
6. Build the traceability matrix last and list the gaps it shows.
7. Read the code back against the requirements, as if it were a system someone else built, and raise what it would miss.

Built with Claude as an AI assistant for drafting the documents and the code. [Doc 10](docs/10-ai-assisted-analysis.md) sets out what AI was used for, how its output was checked, and five findings from reviewing the code against the requirements.

## What I would do next on a real project

- Walk the as-is map through with the operations team. A map drawn without them is a guess.
- Agree the 3-day price tolerance with investment risk. I picked it as a placeholder.
- Size the batch properly before committing to NFR-01.
