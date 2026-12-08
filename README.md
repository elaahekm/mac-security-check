# mac-security-check

A small defensive tool that checks the security state of my own Mac.
It only reads system information and never changes anything.

## What it checks

- Firewall status
- FileVault (disk encryption) status
- SIP (System Integrity Protection) status
- Listening TCP ports, marked as:
  - `EXPOSED`: listening on all network interfaces (`*`)
  - `local`: listening only on this Mac (`127.0.0.1`)

## Usage

```
python3 -m venv venv
source venv/bin/activate
python report.py
```

## Example output

```
=== Mac Security Report ===

Settings:
   OK   Firewall
   OK   FileVault
   OK   SIP

Listening ports:
   EXPOSED ControlCe *:7000
   local Ollama 127.0.0.1:49152
```

## Files

- `check_ports.py`: lists listening ports (uses `lsof`)
- `security_checks.py`: checks Firewall, FileVault and SIP
- `report.py`: combines both into one report

## Notes

- macOS only.
- Use it only on your own computer.