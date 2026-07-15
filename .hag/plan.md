# Night Build Plan — repo-hygiene-report

The hygiene MVP is complete. One terminal-safety edge remains: argparse usage errors can render raw unknown arguments before report quoting takes effect.

## 1. Build a dependency-free repository hygiene MVP — complete

Implemented in commit `c48bc6c`.

## 2. Sanitize invalid CLI invocation diagnostics — complete

- JSON-quote argparse errors under a fixed program label.
- Add a control-bearing unknown-argument regression.
- Preserve usage and exit status 2.

**Verification:** unit tests and compile checks.
