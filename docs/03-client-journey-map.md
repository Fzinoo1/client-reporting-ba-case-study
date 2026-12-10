# Client journey map

The persona is a portal client who has asked for responsible investment information. Scores are 1 (poor) to 5 (good) and describe the current experience in the scenario.

```mermaid
journey
    title Receiving a quarterly report today
    section Waiting
      Quarter ends, expects a report: 3: Client
      No notice that it is ready: 2: Client
    section Reading
      Logs in to the portal to look for it: 2: Client
      Opens the report: 4: Client
      Sees a valuation that looks out of date: 1: Client
      RI section has blank ratings: 1: Client
    section Resolving
      Calls client services: 2: Client, Client services
      Waits for a corrected report: 1: Client, Operations
      Receives the reissued report: 3: Client
```

## What the journey tells us

| Moment | Client is thinking | Cause | What the change does |
|---|---|---|---|
| No notice | "Is it there yet?" | No notification step | Email notice when published (FR-09) |
| Out-of-date valuation | "Can I trust any of this?" | Stale price not caught | Price freshness check on every holding (FR-03) |
| Blank RI ratings | "I asked for this specifically" | No completeness check | RI rating check for clients who opted in (FR-07) |
| Waiting for a reissue | "Why wasn't this checked?" | Errors found after release | Release gate before composition (FR-05) |

The journey is why FR-07 only applies to clients who asked for the RI section. A missing rating matters to this client and does not affect a client whose report has no RI section.
