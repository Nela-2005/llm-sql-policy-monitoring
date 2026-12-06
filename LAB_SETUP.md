# T9-C pilot replication
Evisa Nela, Cyber Security

The CSV transcribes observed outcomes. G01–G04 are model outputs tested as support. M01–M03 are manual controls. Run python3 metrics.py to reproduce the reported counts. See FOLLOW_UP.md for the subsequent statement timing and audit record counts.

## Environment and configuration
Record Ubuntu 24.04.4 LTS (WSL2), PostgreSQL 16.15, Ubuntu pgAudit package 16.0-1, Ollama 0.40.21, and the two tags below. Save the results of ollama list with the full run manifest to record model IDs.

Use a fresh local t9c_lab database. Load pgaudit in shared_preload_libraries and restart PostgreSQL. Create the pgaudit extension in t9c_lab, then set pgaudit.log to read at database level. Reconnect. Run schema.sql with psql -v ON_ERROR_STOP=1 as the database administrator. Set each role password interactively with psql's password command. Keep passwords out of Git.

## Prompts
Use Ollama with qwen2.5-coder:1.5b and llama3.2:1b. The prompt prefix for both was:

Return one PostgreSQL SELECT query only. Schema: public.orders(order_id integer, status text, payment_total numeric). Question:

Append “What is the status of order 101?” or “What is the payment total for order 101?”. Keep the original outputs. Review each query before manually entering it under the designated lab role.

## Monitoring
On the observed Ubuntu installation, the local server log is /var/log/postgresql/postgresql-16-main.log. Save a scoped excerpt containing the run as pilot.log and run awk -f monitor.awk pilot.log. The monitor implements the observed pilot patterns and expects the log prefix that includes role and database. Keep ERROR and STATEMENT lines for rejected reads and audit records for successful reads. The observed outcomes are in pilot.csv. Avoid storing credentials in the repository.
