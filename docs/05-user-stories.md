# User stories

Each story has acceptance criteria in Given/When/Then form so a tester can run them as written.

## US-01 Block stale and missing prices

As a reporting operations analyst, I want holdings with stale or missing prices flagged before reports are composed, so that no client receives an out-of-date valuation.

Covers: FR-03

- Given a holding whose latest price is dated more than 3 days before period end, when the checks run, then the holding is listed as a blocking failure with its last price date.
- Given a holding with no price on or before period end, when the checks run, then the holding is listed as a blocking failure.
- Given a holding priced within 3 days of period end, when the checks run, then it is not listed.

## US-02 Block invalid quantities

As a data analyst, I want negative holding quantities flagged, so that valuations are not understated by a bad record.

Covers: FR-04

- Given a holding with a quantity below zero, when the checks run, then it is listed as a blocking failure with its quantity.
- Given a holding with a quantity of zero or more, when the checks run, then it is not listed.

## US-03 Stop the batch and say why

As a reporting operations analyst, I want the batch stopped when a blocking check fails, with a list of what failed, so that I know what to fix.

Covers: FR-05, NFR-03

- Given at least one blocking failure, when the checks finish, then the release decision is "blocked" and composition does not start.
- Given a blocked batch, when I open the exceptions list, then each row shows the check ID, the requirement ID and the failing record.
- Given the data has been fixed, when I re-run the checks, then the batch passes and no duplicate exceptions are created.
- Given only warnings and no blocking failures, when the checks finish, then the release decision is "OK to release".

## US-04 Complete RI section for clients who asked for it

As a client who asked for responsible investment information, I want every holding in my RI section to have a rating, so that the section is complete.

Covers: FR-07

- Given a client with RI preference yes who holds an instrument with no RI rating, when the checks run, then that holding is a blocking failure.
- Given a client with RI preference no who holds the same instrument, when the checks run, then nothing is flagged for that client.
- Given a client with RI preference no, when their report is composed, then it has no RI section.

## US-05 Investment manager approval

As an investment manager, I want to review and approve my clients' reports before release, so that I am confident in what my clients receive.

Covers: FR-06, BR-03

- Given a batch that has passed all blocking checks, when I open my approval queue, then I see only my own clients' reports.
- Given I approve a report, when the approval is saved, then my name and the date and time are recorded.
- Given a report has not been approved, when the batch is released, then that report is held back.

## US-06 Tell portal clients their report is ready

As a portal client, I want an email when my report is published, so that I do not have to keep checking.

Covers: FR-08, FR-09

- Given a portal client with an email address, when their report is published, then an email notice is sent to that address.
- Given a portal client with no email address, when the checks run, then the client is listed as a warning and the batch is not blocked.
- Given a postal client, when the batch is released, then their report goes to print and no email is sent.

## US-07 Evidence for compliance

As a compliance officer, I want a record of each batch's checks, results, approvals and release time, so that I can show the control worked.

Covers: FR-10, NFR-04

- Given a released batch, when I open its record, then I see each check with its result and run time.
- Given a released batch, when I open its record, then I see who approved each investment manager's reports and when.
- Given a batch that was blocked and re-run, when I open its record, then both runs are shown.

## US-08 Report content

As an investment manager, I want each holding line to show quantity, price, price date and value, so that the client and I can see how the valuation was reached.

Covers: FR-01, FR-02

- Given an active client, when the batch is composed, then a report exists for that client for the period end.
- Given a report, when I read a holding line, then it shows quantity, price, price date and value.
- Given a report, when I add up the holding values, then the total equals the portfolio valuation shown.
