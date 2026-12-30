<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="headline-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="headline-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="headline-dark.svg">
  <img src="headline-light.svg" alt="18 contributions to 12 open-source projects: 6 merged or fixed, 4 open, 8 private reports in review" width="100%">
</picture>

#### Security fixes
- **[Authlib joserfc](https://github.com/authlib/joserfc/releases/tag/1.8.0)**: two advisories, a signed-header bypass (High) and a JWT claim-validation bypass (Moderate), fixed in 1.8.0
- **[jwcrypto](https://github.com/latchset/jwcrypto/pull/404)**: stricter JWT claim checks, merged after my report (no CVE)

#### Merged pull requests
- **baremetal.llm**: JSON model manifest ([#17](https://github.com/quanliew28/baremetal.llm/pull/17)), CI flag for refused benchmarks ([#16](https://github.com/quanliew28/baremetal.llm/pull/16)), simpler option syntax ([#15](https://github.com/quanliew28/baremetal.llm/pull/15))

#### Open
- **[Microsoft PyRIT](https://github.com/microsoft/PyRIT/issues/5759)**: proposal for a new multi-turn AI attack technique
- **[Cisco mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner/pull/430)**: fix for false readiness warnings
- **[selfoss](https://github.com/fossar/selfoss/pull/1698)** and **[Shiori](https://github.com/go-shiori/shiori/pull/1234)**: protection against server-side request forgery (SSRF)

<sub>The joserfc advisories are awaiting publication. Private reports stay unnamed until published.</sub>
