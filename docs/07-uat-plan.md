# UAT plan

## Who tests

Two reporting operations analysts, one investment manager, one compliance officer. I would coordinate: book the sessions, prepare the data, log defects and run the daily triage.

## Entry criteria

- All stories are built and have passed system testing.
- The UAT data set is loaded and includes the five planted defects.
- Testers have their roles set up in the test environment.

## Scenarios

| ID | Scenario | Story | Expected result | How tested |
|---|---|---|---|---|
| UAT-01 | Every active client has a report for the period | US-08 | One report per active client | Manual |
| UAT-02 | Holding lines show quantity, price, price date and value, and add up to the valuation | US-08 | All fields present, totals match | Manual |
| UAT-03 | Investment manager sees only own clients and approval is recorded | US-05 | Queue filtered, name and time saved | Manual |
| UAT-04 | Unapproved report is held back at release | US-05 | Report not released | Manual |
| UAT-05 | Stale price is caught | US-01 | P002/I03 and P003/I03 listed, blocking | Automated: test_stale_price_found |
| UAT-06 | Missing price is caught | US-01 | P004/I05 listed, blocking | Automated: test_missing_price_found |
| UAT-07 | Missing RI rating is caught only for clients who want RI | US-04 | C003 listed, C002 not listed | Automated: test_missing_ri_rating_only_for_clients_who_want_ri |
| UAT-08 | Negative quantity is caught | US-02 | P004/I05 listed, blocking | Automated: test_negative_quantity_found |
| UAT-09 | Portal client with no email is a warning | US-06 | C003 listed as warning, batch not blocked by it | Automated: test_portal_client_without_email_is_warning |
| UAT-10 | Fixed data passes on re-run | US-03 | No failures, OK to release | Automated: test_clean_data_passes |
| UAT-11 | Portal client gets an email, postal client goes to print | US-06 | Email sent, print file created | Manual |
| UAT-12 | Batch record shows checks, results, approvals and both runs | US-07 | Complete record | Manual |

## Defect triage

| Severity | Meaning | Example | Action |
|---|---|---|---|
| 1 | A wrong report could reach a client | Stale price not flagged | Fix before go-live, retest |
| 2 | Control or evidence is missing | Approval not recorded | Fix before go-live, retest |
| 3 | Works, but awkward | Exceptions list not sortable | Product owner decides |
| 4 | Cosmetic | Label typo | Backlog |

Each defect is logged with the UAT ID, steps, expected result, actual result and a screenshot. Triage runs daily with the product owner, a developer and a tester.

## Exit criteria

- Every scenario has been run.
- No open severity 1 or 2 defects.
- Severity 3 defects have an agreed decision.
- Operations, the investment manager and compliance have signed off.

## Release readiness checklist

- [ ] UAT sign-off recorded
- [ ] Price tolerance (Q1) agreed and set
- [ ] Roles and access checked in production
- [ ] Operations walked through the exceptions list and the re-run steps
- [ ] Rollback agreed: if the gate fails on the night, who decides whether to delay the batch
- [ ] Client services briefed on the new email notice
