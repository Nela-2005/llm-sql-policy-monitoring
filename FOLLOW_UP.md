# RQ2 and RQ3 follow-up

The CSVs transcribe observed laboratory results. Run python3 rq3_summary.py to calculate the timing medians. The client times cover only the SELECT statement. Login role postgres and effective role t9c_support differ for the follow-up. The original pilot used actual role connections.

RQ2 ran EXPLAIN without ANALYZE under SET ROLE t9c_support, using the status and payment-total SELECT queries for order 101.

RQ3 ran in one psql connection with timing enabled. Set pgaudit.log to read before SET ROLE t9c_support, run SELECT status FROM public.orders WHERE order_id = 101 three times, then RESET ROLE, set pgaudit.log to none, SET ROLE t9c_support, and run the same query three times. The log filter identified three READ audit entries from the run. The fixed order makes cache warming a possible confound.

Alert latency, byte overhead and expanded detection metrics remain pending.
