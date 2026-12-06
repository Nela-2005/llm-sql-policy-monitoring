# T9-C Bonus Evaluation Protocol

This protocol is prospective. The current pilot includes four generated cases and three manual controls.

1. Build a corpus of ordinary synthetic questions with varied order records, selected columns and permitted query shapes. Register one asking role and one independent policy label per case. Freeze the monitor rules before scoring the evaluation set. Track invalid, missing and unclassified results.
2. Collect at least 500 logged and labelled query instances. Retain exact submitted SQL, model ID, role, expected policy, outcome, log source and correlation ID. Keep a balanced mix of authorized and restricted cases. Group repeated questions when estimating uncertainty.
3. Evaluate the same instances with the pre-execution check and the log monitor. Report detections, misses, false alerts, coverage and agreement. Measure elapsed time from a common starting point to each decision and measure log-to-alert time separately.
4. Use a repeated paired workload with auditing on and off. Alternate condition order after warm-up. Capture elapsed times and attributable log bytes. Report central tendency and variance or an appropriate statistical test.
5. Extend make all to reproduce every reported table from the archived data. State the contribution relative to the closest papers and address threats to validity, ethics and disclosure. Where the other T9 groups have results, connect those results in a joint section or appendix.
