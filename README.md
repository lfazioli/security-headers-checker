# Security Headers Checker (basic)

CI ↗

License ↗

Version ↗

A small, straightforward CLI that fetches a website’s HTTP response headers and highlights missing or weak security headers. It focuses on the essentials (CSP, HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, COOP/CORP/COEP) with simple, readable output.

What it does

- Sends a HEAD request (falls back to GET) to your URL(s).

- Lists all headers returned by the server.

- Flags missing security headers and suggests a safe baseline value.

- Flags weak values with a short suggestion.

- Optional JSON output for simple parsing.

Requirements

- Python 3.9+

- pip

Setuppython3 -m venv .venv

# macOS/Linux:

source .venv/bin/activate

# Windows (PowerShell):

.venv\Scripts\Activate.ps1

pip install -r requirements.txt

Runpython3 security_headers_checker.py https://www.mozilla.org

python3 security_headers_checker.py https://example.com https://badssl.com

python3 security_headers_checker.py https://www.wikipedia.org --json

python3 security_headers_checker.py https://httpbin.org --timeout 5

Releases and versioning

- Follows Semantic Versioning (SemVer): MAJOR.MINOR.PATCH.

- Latest release notes in CHANGELOG.md ↗.

- Current version in VERSION ↗.

- Tags correspond to releases (e.g., ‎`v0.1.0`).

Roadmap

See ROADMAP.md ↗.

Contributing and community

- Please read CONTRIBUTING.md ↗ and CODE_OF_CONDUCT.md ↗.

- Issues and PRs are welcome. Include example URLs and expected behavior.

- Commit style: ‎`feat: ...`, ‎`fix: ...`, ‎`docs: ...`, ‎`chore: ...`.

License

MIT License

Acknowledgments

Inspired by common best practices (OWASP) and public scanners. This basic version focuses on clarity and fast checks.
