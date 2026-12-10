# Requirements

Priority uses MoSCoW: Must, Should, Could.

## Functional requirements

| ID | Requirement | Priority | Source |
|---|---|---|---|
| FR-01 | The system shall produce a quarterly report for every active client for the period end date. | Must | Operations |
| FR-02 | Each report shall show the portfolio valuation and a line per holding with quantity, price, price date and value. | Must | Investment managers |
| FR-03 | Every holding shall be valued using a price dated no more than 3 days before period end. A holding with an older price, or no price, is a blocking failure. | Must | Complaint themes, investment risk |
| FR-04 | A holding with a negative quantity is a blocking failure. | Must | Data team |
| FR-05 | The batch shall not be composed or released while any blocking check is failing. The system shall produce an exceptions list showing each failing record and the check it failed. | Must | Compliance |
| FR-06 | An investment manager shall approve their own clients' reports before release. The system shall record who approved and when. | Must | Compliance |
| FR-07 | The RI section shall appear only for clients whose RI preference is yes. For those clients, a holding with no RI rating is a blocking failure. | Must | Client journey |
| FR-08 | Each report shall be delivered through the client's chosen channel, portal or post. | Must | Client services |
| FR-09 | When a report is published to the portal, the client shall receive an email notice. A portal client with no email address is flagged as a warning and does not block the batch. | Should | Client journey |
| FR-10 | For each batch the system shall keep a record of the checks run, their results, approvals and the release time. | Must | Compliance |

## Non-functional requirements

| ID | Requirement | Priority | Note |
|---|---|---|---|
| NFR-01 | Data checks shall finish within 15 minutes for a full batch. | Should | Batch size to confirm before committing |
| NFR-02 | Exceptions lists and reports shall be visible only to staff with a role that needs them. | Must | Client data |
| NFR-03 | Checks shall be safe to re-run. Running them twice on the same data gives the same result and creates no duplicates. | Must | Supports the fix and re-run loop |
| NFR-04 | Check results and approvals shall be kept for the period compliance sets. | Must | See open question Q4 |
| NFR-05 | Each check shall carry the ID of the requirement it tests. | Should | Keeps traceability in the code |

## Business rules

| ID | Rule |
|---|---|
| BR-01 | Price tolerance is 3 days before period end (placeholder, see Q1). |
| BR-02 | Blocking failures stop the batch. Warnings are listed and do not stop it. |
| BR-03 | Only the client's own investment manager, or their named deputy, can approve. |
