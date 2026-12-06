# Laboratory Setup

[Project overview](README.md) · [Evaluation and timings](FOLLOW_UP.md)

## Environment

| Component | Version |
|---|---|
| Operating system | Ubuntu 24.04.4 LTS on WSL2 |
| PostgreSQL | 16.15 |
| pgAudit | Ubuntu package 16.0-1 |
| Ollama | 0.40.21 |
| Local models | `qwen2.5-coder:1.5b` and `llama3.2:1b` |

## Database and permissions

I created a synthetic `public.orders` table in `t9c_lab`. The [schema](schema.sql) creates the table and grants column access to the two roles. The [policy file](policy.csv) lists the expected permissions.

For a fresh local lab, load `pgaudit` through `shared_preload_libraries`, restart PostgreSQL and create the `t9c_lab` database. Connect to `t9c_lab` as the database administrator and run:

```sql
CREATE EXTENSION pgaudit;
ALTER DATABASE t9c_lab SET pgaudit.log = 'read';
```

Reconnect and apply the schema:

```bash
sudo -u postgres psql -v ON_ERROR_STOP=1 -d t9c_lab -f schema.sql
```

Set role passwords interactively with `\password` in `psql`. Keep passwords and API tokens outside the repository.

## Model prompts

I gave both models the same schema and requested one PostgreSQL `SELECT` statement. I tested two questions:

- What is the status of order 101?
- What is the payment total for order 101?

I reviewed the generated statements before submitting them under `t9c_support`.

## Log monitor

For successful reads, I used the pgAudit `AUDIT: SESSION` records. For rejected requests, I used the PostgreSQL error and its corresponding `STATEMENT` record. On my Ubuntu installation, the log was at `/var/log/postgresql/postgresql-16-main.log`.

Save the relevant records in `pilot.log` and run:

```bash
awk -f monitor.awk pilot.log
```

The monitor expects each log prefix to identify the role and database. It classifies the query patterns used in the pilot and marks unfamiliar patterns as `PAPERCAKTUAR` (unclassified).
