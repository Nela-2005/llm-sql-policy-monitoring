# Pre-execution Checks and Audit Timings

[Project overview](README.md) · [Lab setup](LAB_SETUP.md)

## RQ2 — Pre-execution comparison

I ran `EXPLAIN` without `ANALYZE` under the `t9c_support` role. PostgreSQL checked the permissions for both statements without executing the `SELECT` queries.

| Request for order 101 | Pre-execution result | Log monitor |
|---|---|---|
| Read `status` | Query plan produced | **OK** |
| Read `payment_total` | Permission denied | **ALARM** |

The two checks agreed on **2/2 cases**. See [recorded decisions](rq2_precheck.csv).

## RQ3 — Effect of read auditing

I ran the same permitted status query six times in one `psql` connection. The login role was `postgres`, and the effective role for each `SELECT` was `t9c_support`.

| `pgaudit.log` | Statement times (ms) | Median (ms) | READ audit records |
|---|---|---:|---:|
| `read` | 2.830, 0.343, 0.298 | **0.343** | 3 |
| `none` | 0.260, 0.302, 0.190 | **0.260** | 0 |

The difference between medians was **0.083 ms**. I ran the enabled condition first, so run order and cache warming may have affected the comparison. The `psql` timings cover the `SELECT` statements. Alert delay and log volume in bytes remain unmeasured.

[Raw timings](rq3_timing.csv) · [Audit record counts](rq3_log_counts.csv)

To reproduce the timing summary from the recorded CSV:

```bash
python3 rq3_summary.py
```
