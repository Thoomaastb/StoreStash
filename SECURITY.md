# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 0.12.x  | ✅ Yes    |
| < 0.12  | ❌ No     |

## Reporting a Vulnerability

**Please do NOT report security vulnerabilities through public GitHub Issues.**

### Preferred: GitHub Security Advisory

1. Go to the [Security tab](https://github.com/Thoomaastb/StoreStash/security/advisories/new)
2. Click "Report a vulnerability"
3. Describe the issue in detail

### Alternative: Email

Send an email to **mail@storestash.app** with:

- Description and potential impact
- Steps to reproduce (PoC if possible)
- Affected version(s) and component (Backend, Frontend, Auth, API)
- Suggested fix (if any)

## Response Time

| Severity | Acknowledge | Fix Target |
|----------|-------------|------------|
| Critical | 72 hours    | 7 days     |
| High     | 1 week      | 30 days    |
| Medium   | 2 weeks     | 60 days    |
| Low      | 1 month     | Next release |

## Disclosure Process

1. You report privately
2. We acknowledge within the timeframes above
3. We develop a fix and coordinate release timing with you
4. We publish a Security Advisory with credits (optional)
5. Please wait until the fix is released before going public (typically 90 days)

## Out of Scope

- Social engineering or physical attacks
- DoS/DDoS without a specific software vulnerability
- Automated scanner output without manual verification
- Vulnerabilities in third-party dependencies (report to them directly)

## Security Practices

- **Argon2id** password hashing (OWASP recommended: 64MB, t=3, p=4)
- **HTTP-Only, SameSite=Strict** session cookies
- **Rate limiting** on login (5/username/15min, 20/IP/15min)
- **Self-hosted fonts** — zero external requests (GDPR compliant)
- **Nginx** blocks `/docs`, `/redoc`, `/openapi.json` in production
- Regular security audits per OWASP ASVS (see `docs/SECURITY_AUDIT_v0.11.2.md`)

## Known Limitations

- No MFA/TOTP in v0.12.x (planned for v1.0.0)
- No CSRF tokens (mitigated by SameSite=Strict, planned for v1.0.0)
- Single-worker rate limiting (Redis-based planned for v1.0.0)
