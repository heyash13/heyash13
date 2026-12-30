<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="headline-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="headline-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="headline-dark.svg">
  <img src="headline-light.svg" alt="17 contributions to 11 open-source projects: 6 merged or fixed, 3 open, 8 private reports in review" width="100%">
</picture>

#### Security fixes
- **[Authlib joserfc](https://github.com/authlib/joserfc/releases/tag/1.8.0)**: two advisories, a signed-header bypass (High) and a JWT claim-validation bypass (Moderate), fixed in 1.8.0
- **[jwcrypto](https://github.com/latchset/jwcrypto/pull/404)**: stricter JWT claim checks, merged after my report

#### Merged pull requests
<a href="https://github.com/quanliew28/baremetal.llm"><img align="right" width="150" src="https://raw.githubusercontent.com/quanliew28/baremetal.llm/main/docs/hardware/alioth-stage1-first-boot.jpg" alt="A POCO F3 phone showing the baremetal.llm kernel's first-boot screen"></a>

**[baremetal.llm](https://github.com/quanliew28/baremetal.llm)** boots a phone straight into a language model, with no Android, Linux or libc. A `no_std` Rust kernel loads into RAM over USB, starts all 8 ARM64 cores of a POCO F3, draws its own chat screen and runs GGUF models with NEON-optimised code. The project reports 26.5 tokens/s with Qwen3.5 0.8B.

I contributed to its host-side tools:
- **[#17](https://github.com/quanliew28/baremetal.llm/pull/17)** `bmllm info --json`: exports a model's metadata, tensor table and platform details as JSON
- **[#16](https://github.com/quanliew28/baremetal.llm/pull/16)** `benchcmp --fail-on-refusal`: makes CI fail when two benchmarks can't be validly compared
- **[#15](https://github.com/quanliew28/baremetal.llm/pull/15)** `benchcmp`: accepts `--flag=value` options

<br clear="right">

#### Open
- **[Microsoft PyRIT](https://github.com/microsoft/PyRIT/issues/5759)**: proposal for a new multi-turn AI attack technique
- **[Cisco mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner/pull/430)**: fix for false readiness warnings
- **[Shiori](https://github.com/go-shiori/shiori/pull/1234)**: protection against server-side request forgery (SSRF)

<sub>The joserfc advisories are awaiting publication. Private reports stay unnamed until published.</sub>
