Changelog

All notable changes to this project will be documented in this file.

[0.1.0] - 2025-11-22

Added

- Initial CLI to check security headers (HEAD/GET, human-readable report, JSON output).

- Basic checks for CSP, HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, COOP/CORP/COEP.

Notes

- Heuristics are minimal; CSP validation is baseline.
