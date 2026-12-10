# Traceability matrix

Every requirement traced to its story, its UAT scenario and, where there is one, the automated check and test.

| Requirement | Story | UAT | Check | Automated test |
|---|---|---|---|---|
| FR-01 | US-08 | UAT-01 | | |
| FR-02 | US-08 | UAT-02 | | |
| FR-03 | US-01 | UAT-05, UAT-06 | DQ-01, DQ-02 | test_stale_price_found, test_missing_price_found, test_price_exactly_three_days_old_passes, test_price_four_days_old_fails |
| FR-04 | US-02 | UAT-08 | DQ-04 | test_negative_quantity_found |
| FR-05 | US-03 | UAT-10 | Runner exit code | test_clean_data_passes, CI release gate step |
| FR-06 | US-05 | UAT-03, UAT-04 | | |
| FR-07 | US-04 | UAT-07 | DQ-03 | test_missing_ri_rating_only_for_clients_who_want_ri |
| FR-08 | US-06 | UAT-11 | | |
| FR-09 | US-06 | UAT-09, UAT-11 | DQ-05 | test_portal_client_without_email_is_warning |
| FR-10 | US-07 | UAT-12 | | |
| NFR-03 | US-03 | UAT-10 | | test_clean_data_passes |
| NFR-05 | | | Check headers in checks.sql | |

## Gaps

Stated plainly, because a matrix with no gaps is usually hiding some.

- NFR-01 (15 minutes) has no test. It needs a production-sized data set.
- NFR-02 (access) and NFR-04 (retention) are covered by UAT-03 and UAT-12 only in part. They need a security review as well. DQ-05 now returns the client ID only, so the exceptions list holds less client data.
- FR-01 and FR-07 depend on data the checks cannot yet trust: there is no active flag (Q6), and the RI preference is not validated (Q5). See doc 10.
- FR-06, FR-08 and FR-10 are requirements and UAT scenarios only. This repo does not build approval, delivery or the audit log.
