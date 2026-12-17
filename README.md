# mac-security-check

[![Tests](https://github.com/elaahekm/mac-security-check/actions/workflows/tests.yml/badge.svg)](https://github.com/elaahekm/mac-security-check/actions/workflows/tests.yml)

A small defensive tool that checks the security state of my own Mac.
It only reads system information and never changes anything.

## What it checks

- Firewall status
- FileVault (disk encryption) status
- SIP (System Integrity Protection) status
- Gatekeeper (app download protection) status
- Listening TCP ports, marked as:
  - `EXPOSED`: listening on all network interfaces (`*`)
  - `local`: listening only on this Mac (`127.0.0.1`)

## Usage

```
python3 -m venv venv
source venv/bin/activate
python report.py
```

## Running tests

```
pip install -r requirements.txt
pytest
```

The tests use fake command output, so they do not read your real system settings.

## Example output

```
=== Mac Security Report ===

Settings:
   OK   Firewall
   OK   FileVault
   OK   SIP
   OK   Gatekeeper

Listening ports:
   EXPOSED ControlCe *:7000
   local Ollama 127.0.0.1:49152
```

## Files

- `check_ports.py`: lists listening ports (uses `lsof`)
- `security_checks.py`: checks Firewall, FileVault, SIP and Gatekeeper
- `report.py`: combines both into one report
- `test_check_ports.py`: tests for `check_ports.py`
- `test_report.py`: tests for `report.py`
- `test_security_checks.py`: tests for `security_checks.py`

## Notes

- macOS only.
- Use it only on your own computer.