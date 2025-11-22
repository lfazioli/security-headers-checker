# Security Headers Checker (basic)

A small, straightforward CLI that fetches a website’s HTTP response headers and highlights missing or weak security headers. It focuses on the essentials (CSP, HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, COOP/CORP/COEP) with simple, readable output.

## What it does (basic)

- Sends a HEAD request (falls back to GET) to your URL(s).
- Lists all headers returned by the server.
- Flags missing security headers and suggests a safe baseline value.
- Flags weak values with a short suggestion.
- Optional JSON output for simple parsing.

## Requirements

- Python 3.9+
- pip

## Setup

```bash
# Clone or place the files in a folder
# If cloned:
# git clone https://github.com/USER/security-headers-checker.git
# cd security-headers-checker

# Create a virtual environment (recommended)
python3 -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

requirements.txt

```
requests==2.32.3
```

## Run (basic usage)

```bash
# Single site
python3 security_headers_checker.py https://www.mozilla.org

# Multiple sites
python3 security_headers_checker.py https://example.com https://badssl.com

# JSON output
python3 security_headers_checker.py https://www.wikipedia.org --json

# Custom timeout (seconds)
python3 security_headers_checker.py https://httpbin.org --timeout 5
```

## Example (console)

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

## CLI options (current basic version)

- `--json` print results as JSON (array).
- `--timeout <seconds>` set request timeout (default: 10).

## Notes

- Standard HEAD/GET requests with redirects; no exploits or aggressive scanning.
- Some endpoints (CDNs, APIs) may show fewer headers than main HTML pages.
- CSP is complex: suggestions here are baseline guidance, not full validation.

## License

MIT License

## Credits

Inspired by common best practices (OWASP) and public scanners. This basic version focuses on clarity and fast checks.
