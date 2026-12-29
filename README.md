<picture>
  <source media="(prefers-color-scheme: dark)" srcset="summary-dark.svg">
  <img src="summary-light.svg" alt="Security contributions: 2 advisories accepted, 1 hardening fix merged, 2 pull requests open, 8 reports in private review" width="100%">
</picture>

**Advisories accepted** (publication pending)
- [authlib/joserfc](https://github.com/authlib/joserfc): JWS/JWE critical-header integrity bypass, High. Fixed in [1.8.0](https://github.com/authlib/joserfc/releases/tag/1.8.0)
- [authlib/joserfc](https://github.com/authlib/joserfc): JWT claim-validation bypass, Moderate. Fixed in [1.8.0](https://github.com/authlib/joserfc/releases/tag/1.8.0)

**Hardening from my reports** (no CVE)
- [latchset/jwcrypto#404](https://github.com/latchset/jwcrypto/pull/404): stricter JWT claim validation, merged Oct 2026

**Pull requests**
- [fossar/selfoss#1698](https://github.com/fossar/selfoss/pull/1698): SSRF protection for server-side URL fetches
- [cisco-ai-defense/mcp-scanner#430](https://github.com/cisco-ai-defense/mcp-scanner/pull/430): keep tool descriptions for readiness checks

Reports still in private review are counted but not named until the maintainers publish them.
