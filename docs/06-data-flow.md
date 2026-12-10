# Data flow

Where the data comes from, and where each check sits. Knowing this is what lets a requirement say which system has to change.

```mermaid
flowchart LR
    PAS[(Portfolio accounting: holdings)] --> STG[Reporting staging area]
    PRC[(Pricing feed: prices)] --> STG
    CRM[(Client records: channel, email, RI preference)] --> STG
    REF[(Instrument reference: asset class, RI rating)] --> STG

    STG --> DQ{Data checks DQ-01 to DQ-05}
    DQ -- blocking failure --> EX[Exceptions list to operations]
    EX -. fix at source .-> PAS
    EX -. fix at source .-> PRC
    EX -. fix at source .-> REF
    DQ -- pass --> CMP[Document composition]
    CMP --> APP[Investment manager approval]
    APP --> PORTAL[Client portal + email notice]
    APP --> PRINT[Print and post]
    DQ --> LOG[(Audit log)]
    APP --> LOG
```

## Data used by each check

| Check | Tables | Fields | Fix belongs to |
|---|---|---|---|
| DQ-01 stale price | holdings, prices | price_date | Pricing feed |
| DQ-02 missing price | holdings, prices | instrument_id | Pricing feed |
| DQ-03 missing RI rating | clients, portfolios, holdings, instruments | ri_preference, ri_rating | Instrument reference |
| DQ-04 negative quantity | holdings | quantity | Portfolio accounting |
| DQ-05 portal client, no email | clients | report_channel, email | Client records |

## Points to raise with engineering

- Fixes go to the source system, never to the staging copy. Otherwise the same error returns next quarter.
- The checks read from staging only. They do not write to any source system.
- The exceptions list contains client data, so access follows NFR-02.
