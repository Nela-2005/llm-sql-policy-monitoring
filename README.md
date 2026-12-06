# T9-C — Detecting Policy Violations in LLM-Generated SQL

**Evisa Nela | Cyber Security**

I evaluated a PostgreSQL audit-log monitor using ordinary questions, two local language models and a synthetic orders table. Support could read order IDs and statuses. Finance could also read payment totals.

| Research question | Pilot result | Data and evidence |
|---|---|---|
| RQ1 — Detection | 2/2 restricted model queries detected, 0/2 false alarms | [Decisions](pilot.csv), [verifier](evidence/rq1-verifier.webp) |
| RQ2 — Pre-execution check | 2/2 representative decisions agreed | [Decisions](rq2_precheck.csv), [allowed](evidence/rq2-status-plan.webp), [denied](evidence/rq2-payment-denied.webp) |
| RQ3 — Auditing | 0.343 ms median enabled and 0.260 ms disabled, with 3 and 0 READ records respectively | [Times](rq3_timing.csv), [counts](rq3_log_counts.csv), [terminal](evidence/rq3-timings.webp), [log](evidence/rq3-audit-records.webp) |
| Icinga Web 2 | CRITICAL and OK for replayed PostgreSQL log records | [Configuration and evidence](icinga/) |

I ran three reads per audit condition, starting with auditing enabled. Run order limits the timing comparison. I did not measure query-to-alert delay or log size in bytes.

## Reproducing the pilot summaries

From the repository root, run:

```sh
make all
```

This command recomputes the counts and medians from the recorded data using Python 3. Run `python3 verify.py --include-manual` to check decisions with the three manual controls included. [LAB_SETUP.md](LAB_SETUP.md) documents the schema, environment and model prompts. [FOLLOW_UP.md](FOLLOW_UP.md) documents the pre-execution and audit trials. The lab uses synthetic data. The repository contains no passwords or API tokens.
