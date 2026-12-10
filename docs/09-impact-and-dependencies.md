# Impact, dependencies and data protection

What changes for each group, what this change depends on, and how client data is handled. The aim is to get these agreed before the build starts, not discover them in UAT.

## Impact by group

| Group | What changes for them | Impact | What they need before go-live |
|---|---|---|---|
| Clients | Reports should no longer carry stale prices or a half-empty RI section. Portal clients get an email when a report is ready. | Positive, low effort | Nothing to do. Client services need to answer questions about the new email. |
| Reporting operations | Spreadsheet checks are replaced by an exceptions list. They fix data at source and re-run, rather than editing copies. | High: new daily routine during the reporting window | Walkthrough of the exceptions list and the re-run steps. Updated procedure document. |
| Investment managers | Approval becomes a recorded step in a queue, not an email or a nod. | Medium: one extra step per client | Short guide. Agreement on who deputises when they are away (BR-03). |
| Data team and pricing | Stale or missing prices now stop a batch, so late feed fixes become visible and urgent. | Medium: more pressure in the reporting window | Agreed price tolerance per asset class (Q1). A named contact for the reporting window. |
| Compliance and risk | A complete record of checks and approvals per batch (FR-10). | Positive | Agreed retention period (Q4). Decision on overrides (Q2). |
| Client services | Fewer calls about wrong reports, some calls about the new email. | Low | Briefing and a short script before the first batch. |
| Engineering | New checks, release gate, approval queue and audit log to build and support. | Medium | Refined stories, test data, agreed non-functional targets. |

## Dependencies

| # | Dependency | Owner | Needed by | If it is late |
|---|---|---|---|---|
| D1 | Agreed price tolerance per asset class (Q1) | Investment risk | Before build of US-01 | Build with 3 days as a setting, change it before UAT |
| D2 | Decision on whether a blocking check can be overridden (Q2) | Compliance | Before refinement of US-05 | Go live with no override. Delay the batch instead. |
| D3 | Pricing feed delivers price dates in a consistent format | Data team | Before system test | Checks can misread dates. Add a format check (see doc 10, finding 4). |
| D4 | Client records hold a clean RI preference (Y or N only) | Client records owner | Before UAT | Some clients could miss their RI checks (see doc 10, finding 3) |
| D5 | Roles set up for operations, investment managers and compliance | IT access management | Before UAT | Testers cannot run UAT-03. UAT slips. |
| D6 | Document composition platform accepts a "do not compose" signal from the gate | Composition platform team | Before system test | Gate becomes a manual stop. Acceptable for one quarter only. |
| D7 | Retention period agreed (Q4) | Compliance | Before go-live | Keep everything until agreed. Never delete early. |

## Data protection

The exceptions list, the approval queue and the audit log all hold client data. UK GDPR applies.

| Topic | Position in this design |
|---|---|
| Personal data involved | Client ID, name, email, report channel, RI preference, holdings and values |
| Minimisation | The exceptions list shows the client ID, not the name. Operations can look the client up if they need to. DQ-05 was changed to return the ID only. |
| Access | Only roles that need the data can see it (NFR-02). Investment managers see their own clients only (UAT-03). |
| Retention | Check results and approvals are kept for the period compliance sets (NFR-04, Q4) and then deleted. |
| Test data | UAT uses synthetic or masked data, never live client records. All data in this repo is invented. |
| AI tools | No client data goes into an AI tool. Only requirements text, code and synthetic data (see doc 10). |
| To confirm | Whether a data protection impact assessment is needed. My view: probably not, as this changes checks on data the firm already holds for the same purpose, but the data protection officer should decide. |

## Operational readiness

These sit alongside the release readiness checklist in the UAT plan.

- The first live batch runs with the old spreadsheet checks in parallel, so results can be compared.
- Operations have a named contact in the data team and in engineering for the reporting window.
- The procedure document is updated and signed off by the operations lead.
- If the gate blocks on the night and the data cannot be fixed in time, the delay decision sits with the head of reporting operations, with compliance informed.
