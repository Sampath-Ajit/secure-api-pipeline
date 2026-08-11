# secure-api-pipeline

A working example of **security built into the software delivery lifecycle** — not bolted on at the end.

This repository shows two things at once:

1. **Secure coding practice** — `app/main.py` is a small command-line service written to
   demonstrate command-injection-safe process execution in Python.
2. **DevSecOps automation** — every push to `main` triggers a CI pipeline that runs
   secret scanning, static analysis, and dependency auditing before the code can ship.

[![DevSecOps Security Pipeline](https://github.com/Sampath-Ajit/secure-api-pipeline/actions/workflows/devsecops.yml/badge.svg)](https://github.com/Sampath-Ajit/secure-api-pipeline/actions/workflows/devsecops.yml)

## Why this exists

Most security bugs enter code the moment it is written — and are found months later, at
$10x to $100x the cost, by a pentester or (worse) an attacker.

The fix is **shifting security left**: run automated security checks on every change, at
the same speed as the build. This repo is a minimal, readable implementation of that
idea. It is small on purpose — every line is meant to be understood.

## The pipeline

`.github/workflows/devsecops.yml` runs on every push to `main`:

| Stage | Tool | What it catches |
|-------|------|-----------------|
| Secret scanning | **gitleaks** | API keys, passwords, tokens accidentally committed |
| Static analysis (SAST) | **bandit** | Injection, insecure deserialization, weak crypto, unsafe file access |
| Dependency audit (SCA) | **pip-audit** | Known-vulnerable packages in `requirements.txt` |

### The code lesson: command injection

`app/main.py` accepts a hostname from the user and pings it. The naive way to do this
looks like:

```python
# VULNERABLE — do not do this
subprocess.run(f"ping -c 1 {user_input}", shell=True)
```

With `shell=True`, `user_input` is executed by a shell. An attacker passing
`127.0.0.1; cat /etc/shadow` does not ping — they run a second command.

The safe pattern, used in this repo:

```python
# SAFE — argument is data, never a command
subprocess.run(["ping", "-c", "1", user_input], shell=False)
```

Passing the command as a **list with `shell=False`** means the argument can never be
interpreted as shell syntax. This is the difference between "input as data" and "input
as code" — the root of most injection classes.

## Run it yourself

```bash
# Clone and run the service
git clone https://github.com/Sampath-Ajit/secure-api-pipeline.git
cd secure-api-pipeline
python3 app/main.py localhost
python3 app/main.py "localhost; id"   # safely treated as a hostname, not executed

# Replay the security scans locally
pip install bandit pip-audit gitleaks
bandit -r ./app -ll
pip-audit -r requirements.txt
gitleaks git --path . --verbose
```

## Known limitations

Honesty over hype — this is what this repo is **not**:

- Not a production web API. It is a CLI demonstration of the *patterns* (secure coding +
  CI security gates) that a production API pipeline needs.
- Not a complete security program. Real pipelines add image scanning, IaC scanning,
  DAST, and runtime monitoring.
- `main.py` does not yet validate the hostname input (e.g. against a blocklist or
  regex) — defense in depth would add that on top of `shell=False`.

## License

MIT — use it, learn from it, break it, fix it.
