# Security Headers Checker (basic)

[![CI](https://img.shields.io/github/actions/workflow/status/TUO-UTENTE/security-headers-checker/ci.yml?branch=main)](https://github.com/TUO-UTENTE/security-headers-checker/actions)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.1.0-green.svg)](CHANGELOG.md)

A small, straightforward CLI that fetches a website’s HTTP response headers and highlights missing or weak security headers. It focuses on the essentials (CSP, HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, COOP/CORP/COEP) with simple, readable output.

## Table of contents
- Overview
- Features
- Requirements
- Installation
- Usage
- Examples
- CLI options
- What it checks
- Notes
- Troubleshooting
- Releases & versioning
- Roadmap
- Contributing
- Code of Conduct
- License
- Acknowledgments

## Overview
This tool performs a quick security-hardening check on HTTP response headers. It lists what the server returns, points out missing protections, and suggests safer baseline values.

## Features
- Quick checks for one or multiple URLs (uses HEAD, falls back to GET, follows redirects).
- Human-readable report and optional JSON output for automation.
- Flags missing headers and weak configurations with actionable suggestions.
- Minimal dependencies and easy to run locally.

## Requirements
- Python 3.9+
- pip

## Installation

Option A: clone the repository
```bash
git clone https://github.com/TUO-UTENTE/security-headers-checker.git
cd security-headers-checker
```

Option B: download only the script
- Place `security_headers_checker.py` in an empty folder.
- Create `requirements.txt` with:
```
requests==2.32.3
```

Set up a virtual environment (recommended)
```bash
python3 -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Usage
Basic commands:
```bash
# Single site
python3 security_headers_checker.py https://www.mozilla.org

# Multiple sites
python3 security_headers_checker.py https://example.com https://badssl.com

# JSON output (for CI/automation)
python3 security_headers_checker.py https://www.wikipedia.org --json

# Custom timeout (seconds)
python3 security_headers_checker.py https://httpbin.org --timeout 5
```

## Examples

Console output (human-readable):
```
=== Security Headers Report for: https://www.mozilla.org ===

Present headers:
- x-content-type-options: nosniff
- strict-transport-security: max-age=31536000
- content-security-policy: default-src 'self' ...

Missing (add these):
- Permissions-Policy [severity: low]
  Why: Limits browser features (camera, geolocation, etc.).
  Suggested: geolocation=(), microphone=(), camera=()

Weak or suboptimal (improve these):
- Content-Security-Policy
  Current: default-src * 'unsafe-inline'
  Suggested: default-src 'self'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'
  Note: Avoid wildcards and unsafe-inline/unsafe-eval
```

JSON output:
```json
[
  {
    "url": "https://example.com",
    "present": { "Content-Type": "text/html" },
    "missing": [
      {
        "header": "Strict-Transport-Security",
        "severity": "high",
        "why": "Forces HTTPS (HSTS).",
        "suggested": "max-age=31536000; includeSubDomains; preload"
      }
    ],
    "weak": []
  }
]
```

## CLI options
- `--json` prints the report as JSON (array of results).
- `--timeout <seconds>` sets the request timeout (default: 10).

## What it checks
- Content-Security-Policy (CSP)
- Strict-Transport-Security (HSTS)
- X-Content-Type-Options
- X-Frame-Options
- Referrer-Policy
- Permissions-Policy
- Cross-Origin-Opener-Policy (COOP)
- Cross-Origin-Resource-Policy (CORP)
- Cross-Origin-Embedder-Policy (COEP)

For each header:
- Missing: shown with a short explanation and a recommended baseline value.
- Weak: shown with a safer suggestion and notes (e.g., avoid wildcards, unsafe-inline).

## Notes
- Standard HEAD/GET requests with redirects; no exploits or aggressive scanning.
- Some endpoints (APIs/CDNs/proxies) may return fewer headers than HTML pages—try main pages for fuller results.
- CSP is complex; suggestions here are baseline guidance, not full validation.

## Troubleshooting
- “Module not found: requests”
  - Activate the virtual environment and run `pip install -r requirements.txt`.
- “Permission denied” on macOS/Linux
  - Use `python3` and check directory permissions.
- Sparse or unexpected headers
  - Scan the main HTML page (e.g., `https://www.mozilla.org`) rather than API endpoints.
- Pip version notice
  - You can update with `pip install --upgrade pip` (optional).

## Releases & versioning
- Semantic Versioning (SemVer): MAJOR.MINOR.PATCH.
- Latest release notes: [CHANGELOG.md](CHANGELOG.md)
- Current version: [VERSION](VERSION)
- CI workflow: [.github/workflows/ci.yml](.github/workflows/ci.yml)
- Roadmap: [ROADMAP.md](ROADMAP.md)

Create a release and tag:
```bash
echo "0.1.0" > VERSION
git add VERSION CHANGELOG.md
git commit -m "chore(release): 0.1.0"
git tag v0.1.0
git push && git push --tags
```
## Demo

[![Guarda la demo su YouTube](https://img.youtube.com/vi/HXNa_gLr_H0/hqdefault.jpg)](https://www.youtube.com/watch?v=HXNa_gLr_H0)

## Roadmap
See [ROADMAP.md](ROADMAP.md) for upcoming features (cookie checks, report files, remediation templates, CI enhancements).

## Contributing
Please read [CONTRIBUTING.md](CONTRIBUTING.md). Issues and PRs are welcome—include example URLs and expected behavior.
- Commit style: `feat: ...`, `fix: ...`, `docs: ...`, `chore: ...`.

## Code of Conduct
See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Be respectful and inclusive.

## License
[LICENSE](LICENSE) (MIT)

## Acknowledgments
Inspired by common best practices (OWASP) and public scanners. This basic version focuses on clarity and fast checks for everyday development.
