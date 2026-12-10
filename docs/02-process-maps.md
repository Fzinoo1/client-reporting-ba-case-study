# Process maps

## As-is

Pain points are marked in the steps.

```mermaid
flowchart TD
    A[Period end] --> B[Data team extracts holdings and prices to spreadsheets]
    B --> C[Operations checks a sample by eye]
    C --> D{Looks right?}
    D -- No --> E[Email data team, wait for fix]
    E --> B
    D -- Yes --> F[Reports composed for all clients]
    F --> G[Investment manager spot-checks a few reports]
    G --> H[Batch released to portal and print]
    H --> I[Client finds an error and calls]
    I --> J[Report corrected and reissued]

    C -.- P1[Pain: sample only, stale prices missed]
    G -.- P2[Pain: approval by email, no record]
    H -.- P3[Pain: no notice to portal clients]
```

What goes wrong:

1. Checks cover a sample, so a stale price on one fund can reach every client who holds it.
2. Errors are found after composition, or by the client.
3. Approval happens in email, so there is no audit trail.
4. Portal clients are not told their report is ready.

## To-be

```mermaid
flowchart TD
    A[Period end] --> B[Holdings, prices and client data loaded]
    B --> C[Automated data checks run on every holding]
    C --> D{Any blocking failure?}
    D -- Yes --> E[Exceptions list sent to operations]
    E --> F[Data fixed at source]
    F --> C
    D -- No --> G[Reports composed]
    G --> H[Investment manager reviews and approves own clients]
    H --> I{Approved?}
    I -- No --> E
    I -- Yes --> J[Batch released]
    J --> K[Portal: report published, email notice sent]
    J --> L[Post: report printed and mailed]
    C --> M[(Audit log: checks, results, approvals, release)]
    H --> M
    J --> M
```

What changes:

| Step | As-is | To-be | Requirement |
|---|---|---|---|
| Data checks | Sample, by eye | Every holding, automated | FR-03, FR-04 |
| Failed check | Email back and forth | Batch blocked, exceptions list | FR-05 |
| Approval | Email | Recorded with name and time | FR-06 |
| RI section | Composed with gaps | Blocked until ratings are complete | FR-07 |
| Portal delivery | No notice | Email notice | FR-09 |
| Evidence | None | Audit log per batch | FR-10 |
