<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="summary-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="summary-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="summary-dark.svg">
  <img src="summary-light.svg" alt="18 open-source and security contributions across 12 projects: 6 merged or fixed, 8 in private review, 4 open in public" width="100%">
</picture>

**Advisories accepted** (publication pending)
- [authlib/joserfc](https://github.com/authlib/joserfc): JWS/JWE critical-header integrity bypass, High. Fixed in [1.8.0](https://github.com/authlib/joserfc/releases/tag/1.8.0)
- [authlib/joserfc](https://github.com/authlib/joserfc): JWT claim-validation bypass, Moderate. Fixed in [1.8.0](https://github.com/authlib/joserfc/releases/tag/1.8.0)

**Hardening from my reports** (no CVE)
- [latchset/jwcrypto#404](https://github.com/latchset/jwcrypto/pull/404): stricter JWT claim validation, merged Oct 2026

**Merged pull requests**
- [quanliew28/baremetal.llm#17](https://github.com/quanliew28/baremetal.llm/pull/17): machine-readable JSON manifest for models, merged Dec 2026
- [quanliew28/baremetal.llm#16](https://github.com/quanliew28/baremetal.llm/pull/16): `--fail-on-refusal` flag so CI can catch refused benchmark comparisons, merged Dec 2026
- [quanliew28/baremetal.llm#15](https://github.com/quanliew28/baremetal.llm/pull/15): `--flag=value` options in the benchmark comparison tool, merged Dec 2026

**Open pull requests and proposals**
- [fossar/selfoss#1698](https://github.com/fossar/selfoss/pull/1698): SSRF protection for server-side URL fetches
- [go-shiori/shiori#1234](https://github.com/go-shiori/shiori/pull/1234): SSRF guard for the bookmark downloader
- [cisco-ai-defense/mcp-scanner#430](https://github.com/cisco-ai-defense/mcp-scanner/pull/430): keep tool descriptions for readiness checks
- [microsoft/PyRIT#5759](https://github.com/microsoft/PyRIT/issues/5759): proposal to add Deceptive Delight as a multi-turn attack technique

<sub>Reports in private review are counted but not named until the maintainers publish them. Reports closed without a fix are not counted. Logos belong to their respective projects, which I contribute to independently.</sub>
