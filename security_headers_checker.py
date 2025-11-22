# security_headers_checker.py
# Controlla gli header di sicurezza di un sito e suggerisce correzioni.

import sys
import json
import argparse
import requests
from urllib.parse import urlparse

RECOMMENDED_HEADERS = {
    "Content-Security-Policy": {
        "description": "Mitiga XSS e injection definendo da dove possono essere caricati contenuti.",
        "example": "default-src 'self'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'",
        "severity": "high",
    },
    "Strict-Transport-Security": {
        "description": "Forza l'uso di HTTPS (HSTS).",
        "example": "max-age=31536000; includeSubDomains; preload",
        "severity": "high",
    },
    "X-Content-Type-Options": {
        "description": "Previene MIME sniffing.",
        "example": "nosniff",
        "severity": "medium",
    },
    "X-Frame-Options": {
        "description": "Previene clickjacking. Meglio usare 'frame-ancestors' in CSP.",
        "example": "DENY",
        "severity": "medium",
    },
    "Referrer-Policy": {
        "description": "Controlla quali info del referrer vengono inviate.",
        "example": "no-referrer",
        "severity": "low",
    },
    "Permissions-Policy": {
        "description": "Limita API/feature del browser (camera, geolocation, ecc.).",
        "example": "geolocation=(), microphone=(), camera=()",
        "severity": "low",
    },
    "Cross-Origin-Opener-Policy": {
        "description": "Isola il browsing context per mitigare attacchi cross-origin (Spectre).",
        "example": "same-origin",
        "severity": "medium",
    },
    "Cross-Origin-Resource-Policy": {
        "description": "Controlla da dove risorse possono essere caricate.",
        "example": "same-origin",
        "severity": "medium",
    },
    "Cross-Origin-Embedder-Policy": {
        "description": "Richiede isolamento per alcune API (SharedArrayBuffer).",
        "example": "require-corp",
        "severity": "low",
    },
}

def normalize_url(target: str) -> str:
    parsed = urlparse(target)
    if not parsed.scheme:
        return f"https://{target}"
    return target

def fetch_headers(url: str, timeout: int = 10) -> dict:
    try:
        resp = requests.head(url, allow_redirects=True, timeout=timeout)
        headers = dict(resp.headers)
        if not headers or len(headers) < 3:
            resp = requests.get(url, allow_redirects=True, timeout=timeout)
            headers = dict(resp.headers)
        return headers
    except requests.exceptions.SSLError as e:
        if url.startswith("https://"):
            try:
                resp = requests.head("http://" + url[len("https://"):], allow_redirects=True, timeout=timeout)
                return dict(resp.headers)
            except Exception:
                raise e
        raise e
    except requests.RequestException as e:
        raise e

def evaluate_headers(headers: dict) -> dict:
    present = {k: headers.get(k) for k in headers.keys()}
    missing = []
    weak = []

    for h, info in RECOMMENDED_HEADERS.items():
        val = headers.get(h)
        if val is None:
            missing.append({"header": h, "severity": info["severity"], "why": info["description"], "suggested": info["example"]})
        else:
            v = val.lower()
            if h == "Strict-Transport-Security":
                if "max-age" not in v or "includesubdomains" not in v or "preload" not in v:
                    weak.append({"header": h, "current": val, "suggested": info["example"], "note": "Usa max-age >= 1 anno, includeSubDomains, preload"})
            elif h == "X-Content-Type-Options":
                if v.strip() != "nosniff":
                    weak.append({"header": h, "current": val, "suggested": "nosniff"})
            elif h == "X-Frame-Options":
                if "deny" not in v and "sameorigin" not in v:
                    weak.append({"header": h, "current": val, "suggested": "DENY"})
            elif h == "Referrer-Policy":
                good = {"no-referrer", "strict-origin-when-cross-origin", "same-origin"}
                if v.strip() not in good:
                    weak.append({"header": h, "current": val, "suggested": "no-referrer"})
            elif h == "Content-Security-Policy":
                if "'unsafe-inline'" in v or "'unsafe-eval'" in v or "*" in v:
                    weak.append({"header": h, "current": val, "suggested": RECOMMENDED_HEADERS[h]["example"], "note": "Evita wildcard e unsafe-inline/unsafe-eval"})
            elif h == "Permissions-Policy":
                if "camera" not in v or "geolocation" not in v or "microphone" not in v:
                    weak.append({"header": h, "current": val, "suggested": RECOMMENDED_HEADERS[h]["example"]})

    return {"present": present, "missing": missing, "weak": weak}

def print_human_report(url: str, result: dict) -> None:
    print(f"\n=== Security Headers Report for: {url} ===")
    print("\nPresent headers:")
    for k, v in sorted(result["present"].items()):
        print(f"- {k}: {v}")

    if result["missing"]:
        print("\nMissing (add these):")
        for item in result["missing"]:
            print(f"- {item['header']} [severity: {item['severity']}]")
            print(f"  Why: {item['why']}")
            print(f"  Suggested: {item['suggested']}")

    if result["weak"]:
        print("\nWeak or suboptimal (improve these):")
        for item in result["weak"]:
            print(f"- {item['header']}")
            print(f"  Current: {item['current']}")
            print(f"  Suggested: {item.get('suggested')}")
            if "note" in item:
                print(f"  Note: {item['note']}")

    if not result["missing"] and not result["weak"]:
        print("\nGood job! Security headers look solid.")

def main() -> None:
    parser = argparse.ArgumentParser(description="Controlla gli header di sicurezza di uno o più URL.")
    parser.add_argument("targets", nargs="+", help="URL o domini (es: example.com o https://example.com)")
    parser.add_argument("--json", action="store_true", help="Output in JSON invece che testo.")
    parser.add_argument("--timeout", type=int, default=10, help="Timeout in secondi (default: 10)")
    args = parser.parse_args()

    results = []
    for t in args.targets:
        url = normalize_url(t)
        try:
            headers = fetch_headers(url, timeout=args.timeout)
            eval_result = evaluate_headers(headers)
            entry = {"url": url, **eval_result}
            results.append(entry)
            if not args.json:
                print_human_report(url, eval_result)
        except Exception as e:
            err = {"url": url, "error": str(e)}
            results.append(err)
            if not args.json:
                print(f"\n=== Error for {url} ===\n{e}")

    if args.json:
        print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
