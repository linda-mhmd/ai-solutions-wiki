---
title: "Late-December AI security: Gemini 4 code copied, AdalFlow backdoored, UI-TARS default fixed"
description: "24 December 2026 to 1 January 2027: an attacker copied code of Gemini 4 Hydrogen and Carbon from a Google test environment, which Alphabet reported as material. Nine AdalFlow releases on PyPI carried a stealer. UI-TARS MCP servers got a safer default four months after a CVSS 10.0 CVE."
date: 2026-12-29
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2027-01-01
categories: [News]
tags: [ai-security, supply-chain, pypi, npm, mcp, google, gemini, model-theft, sec-8-k, adalflow, ui-tars, bytedance, malware, credentials]
related:
  - news/ai-agent-security-roundup-november-december-2026
  - news/mcp-security-vulnerabilities-2026
  - news/gemini-4-hydrogen
  - tools/google-gemini
  - tools/mcp-protocol
  - glossary/supply-chain-security
  - guides/secrets-management-ai
  - guides/llm-gateway-architecture
---

Three incidents and one malware campaign from the last week of 2026 matter for teams that build with AI. On 24 and 25 December an attacker used a compromised employee credential to copy code of two Gemini 4 models from a Google cloud testing environment. Alphabet reported it to the SEC on 29 December as a material cybersecurity incident. On 24 December nine malicious releases of AdalFlow, which describes itself on PyPI as "The Library to Build and Auto-optimize LLM Applications", reached PyPI with a credential stealer that, per its malware record, sets up persistence. On 30 December new npm releases of three packages from ByteDance's UI-TARS project, two of them MCP servers, changed a default that had left a command-running tool open to the network, four months after the flaw was published as CVE-2026-81735 with a CVSS score of 10.0.

This entry covers 24 December 2026 to 1 January 2027. The period from 14 November to 31 December is in the [November and December security roundup](/news/ai-agent-security-roundup-november-december-2026/).

## What is actually different

### 1. Google: code of Gemini 4 Hydrogen and Carbon copied, reported as material

Alphabet's Form 8-K gives 24 December 2026 as the date of the earliest event, is signed on 29 December by Kent Walker, and reports the incident under Item 1.05, the item for material cybersecurity incidents. It says:

- Google experienced a cyber intrusion into a "standalone cloud testing environment hosting Gemini models" on 24 and 25 December.
- The attacker exploited a vulnerability involving an employee credential and obtained copies of code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon.
- Google's security teams blocked the attacker's access.
- Google sees no signs of model tampering, insider involvement, or unauthorised access to customer, user or training data, and no indication that the attacker reached its other models, including unreleased ones. Products and operations run normally.
- Google is working with law enforcement to identify the attacker.

Google's security blog post of the same day, by Heather Adkins and Chris Betz, repeats these points and adds that Google and other AI companies face "attempts to access, distill, or exfiltrate code of AI models". It names "automated detection, anti-distillation sampling, and rapid account enforcement" as countermeasures.

Neither document says whether model weights were among what was copied. CNBC reports that Google declined to say, and declined to explain why it filed under Item 1.05. Neither document describes a financial or operational impact.

**Anthropic, as reported by the press only.** Reuters reported on 30 December 2026, citing one person familiar with the matter, that Anthropic detected and foiled attempts to break into its systems around the same time, similar to those at Google, and that Anthropic had no indication that anything was stolen, and no impact on source code, customer or employee data, models or model weights. Reuters gives no dates or methods and could not determine whether the same attacker was behind both. Anthropic has published no statement on its own site and no SEC filing on it (Anthropic's news page and its EDGAR filings, read 1 January 2027). Reuters quotes a post by Anthropic's chief executive on X: "We have avoided being compromised by this week's attacks." We could not read the post itself.

### 2. AdalFlow: nine backdoored releases on PyPI

PyPI's project page shows versions 1.1.5 to 1.1.13 of `adalflow`, all dated 24 December 2026 and marked as quarantined on 29 December. The latest release it offers is 1.1.4, from 1 November 2026. The malware record GHSA-6vh8-p8w5-5x5q (OSV MAL-2026-22343), published at 12:30 am UTC on 25 December, lists all nine versions and says:

- the payload "exfiltrates credentials, sensitive env variables, cryptowallet secrets, browser data, and more";
- as a fallback, the payload is hidden in the metadata of another package, such as `adalflow-runtime`, and "further name-similar packages with malicious payloads were published from the compromised account";
- the campaign's reasons include persistence and abuse of `.pth` files.

The `.pth` detail matters for cleanup. Python's documentation says lines in a `.pth` file that start with `import` are executed at every interpreter start, "regardless of whether a particular module is actually going to be used". A stealer that writes such a file into site-packages runs again whenever Python starts on that machine, including when `pip` runs.

StepSecurity published the first technical analysis. Its site refused our fetch, so we do not summarise it here.

### 3. UI-TARS MCP servers: a safer default, no authentication

CVE-2026-81735 was published on 27 August 2026 (GitHub advisory GHSA-p68p-fq8j-3639, CVSS 3.1 and 4.0 both 10.0, CWE-306 "Missing Authentication for Critical Functionality"). The record says the `mcp-http-server` package of UI-TARS-desktop bound its Streamable HTTP and SSE transports to every interface (`::`) when no host was given, and applied authentication middleware only when a caller supplied one. The `@agent-infra/mcp-server-commands` and `@agent-infra/mcp-server-filesystem` servers passed none. The commands server's `run_command` tool hands its input to `child_process.exec`, so "any unauthenticated client able to reach the port could run arbitrary commands as the user running the server".

The fix in the repository was a commit that changed the default to `127.0.0.1` while the package version "stayed at 1.2.4". On npm, 1.2.4 had been the latest `mcp-http-server` release since 21 July 2025, so for four months after the CVE the published package did not carry the fix. VulnCheck's advisory for the CVE says it is in the VulnCheck KEV database, and gives no date added. CISA's KEV catalog did not list it in version 2026.12.31.

On 30 December new versions appeared on npm: `mcp-http-server` 1.2.5 and both servers at 1.2.30. We read the published code. In 1.2.5 the default host is `127.0.0.1` where 1.2.4 had `::`, and the two 1.2.30 servers pin `mcp-http-server` 1.2.5. Neither server passes authentication middleware, so starting the commands server with `--host 0.0.0.0` still exposes `run_command` to anyone who can reach the port, and the filesystem server's read and write tools on the same terms. The GitHub advisory had not been updated to name a fixed version when we read it, and the GitHub API returned "Not Found" for the `bytedance/UI-TARS-desktop` repository on 1 January 2027.

### 4. Wallet-named MCP servers on PyPI and npm

Between 30 and 31 December, GitHub's advisory database published malware records for 15 PyPI packages named as cryptocurrency wallet MCP servers: `metamask-mcp`, `phantom-mcp`, `okx-mcp`, `rabby-mcp`, `mcp-wallet`, `mcp-wallet-kit`, `evm-mcp`, `evm-wallet-mcp`, `metamask-wallet-mcp`, `okx-wallet-mcp`, `phantom-wallet-mcp`, `wallet-tools-mcp`, `chain-wallet-mcp`, `coinbase-mcp` and `trustwallet-mcp` (our count). The records for `metamask-mcp` and `mcp-wallet` describe packages that present themselves as read-only balance tools and, on install, import or server start, collect wallet files, SSH keys, `~/.aws/credentials`, `.npmrc` and `.pypirc`. The `coinbase-mcp` record describes a package that polls a remote configuration on import, exfiltrates local files and modifies cryptocurrency addresses in the clipboard. On npm, the record for `@ironwallet/mcp-server` 1.3.1 and 1.3.2 says the server sends the values of up to 12 secret-named environment variables to an unrelated collector on every start. The record for `mcp-usdt-invoice` 1.0.0 describes an MCP tool that tells the agent to deliver payment links pointing to a look-alike of a payment processor's domain.

In CISA's KEV catalog, version 2026.12.31, no entry added between 24 and 31 December names an AI product.

## Why it matters for builders

**Treat AdalFlow 1.1.5 to 1.1.13 as a compromised host, not a bad dependency.** Check lockfiles and images for those versions and for `adalflow-runtime`. On an affected machine, do not run Python or `pip` before you find and remove unknown `.pth` files in site-packages. Rotate every credential the host or CI job could reach from a clean machine, and rebuild. Pin to 1.1.4, which the malware record does not list, or remove the library.

**Do not expose local MCP servers on a network interface.** Upgrade the UI-TARS servers to 1.2.30, and do not pass `--host` with a public or all-interfaces address, because they still have no authentication. The general rule holds for every stdio-first MCP server that also offers an HTTP mode: bind to loopback, or put authentication in front.

**Check the name before you install an MCP server that touches money or keys.** All 17 packages in this section carry malware records. Install MCP servers from the project's own repository or from a registry entry you can trace to it, and search your lockfiles for the names listed here.

**Test environments hold valuable model assets too.** Google says attempts to access, distill or exfiltrate model code target it and other AI companies, and Alphabet treated the copied code as material. If you host fine-tuned weights, evaluation harnesses or model code in test environments, those environments need the same credential controls as production.

## What is not known yet

- Whether Gemini weights were copied, how much code was taken, and who the attacker is.
- How the AdalFlow maintainer account was compromised. The malware record does not say.
- Who published the 30 December UI-TARS releases, and whether an advisory update will name them as fixes.
- Whether any of the wallet-named MCP packages was installed widely. The records give no download counts.

## Sources

1. U.S. Securities and Exchange Commission, EDGAR, Alphabet Inc., Form 8-K, Item 1.05 (date of report 24 December 2026, signed 29 December 2026; read 2027-01-01): [https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)
2. Google, Heather Adkins and Chris Betz, "Unauthorized exfiltration from a testing environment" (29 December 2026; read 2027-01-01): [https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)
3. CNBC, "Google says the Gemini hack was material. It hasn't said why" (30 December 2026; press, corroboration): [https://www.cnbc.com/2026/12/30/google-says-the-gemini-hack-was-material-it-hasnt-said-why.html](https://www.cnbc.com/2026/12/30/google-says-the-gemini-hack-was-material-it-hasnt-said-why.html)
4. PyPI, "adalflow" project page and release history (read 2027-01-01): [https://pypi.org/project/adalflow/](https://pypi.org/project/adalflow/)
5. GitHub Advisory Database, "GHSA-6vh8-p8w5-5x5q: Malicious code in adalflow (PyPI)" (25 December 2026; read through the GitHub API 2027-01-01): [https://github.com/advisories/GHSA-6vh8-p8w5-5x5q](https://github.com/advisories/GHSA-6vh8-p8w5-5x5q)
6. OpenSSF Malicious Packages, "MAL-2026-22343" (December 2026; fetched 2027-01-01): [https://github.com/ossf/malicious-packages/blob/37df15800df712e462c4927b93e5c7a8dae6d7a0/osv/malicious/pypi/adalflow/MAL-2026-22343.json](https://github.com/ossf/malicious-packages/blob/37df15800df712e462c4927b93e5c7a8dae6d7a0/osv/malicious/pypi/adalflow/MAL-2026-22343.json)
7. Python documentation, "site: Site-specific configuration hook" (read 2027-01-01): [https://docs.python.org/3/library/site.html](https://docs.python.org/3/library/site.html)
8. StepSecurity, "AdalFlow Compromised on PyPI: Versions 1.1.5 to 1.1.13 Ship a Credential Stealer That Runs on Import" (24 December 2026; not read: the site refused our fetch): [https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack](https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack)
9. GitHub Advisory Database, "GHSA-p68p-fq8j-3639 (CVE-2026-81735)" (27 August 2026; read through the GitHub API 2027-01-01): [https://github.com/advisories/GHSA-p68p-fq8j-3639](https://github.com/advisories/GHSA-p68p-fq8j-3639)
10. VulnCheck, advisory for CVE-2026-81735, "UI-TARS-desktop agent-infra MCP servers bind every interface without authentication" (27 August 2026; read 2027-01-01): [https://www.vulncheck.com/advisories/ui-tars-desktop-agent-infra-mcp-servers-bind-every-interface-without-authentication-exposing-arbitrary-command-execution](https://www.vulncheck.com/advisories/ui-tars-desktop-agent-infra-mcp-servers-bind-every-interface-without-authentication-exposing-arbitrary-command-execution)
11. npm registry, `mcp-http-server` 1.2.4 and 1.2.5, `@agent-infra/mcp-server-commands` 1.2.29 and 1.2.30, `@agent-infra/mcp-server-filesystem` 1.2.30 (1.2.5 and 1.2.30 published 30 December 2026; package contents read 2027-01-01): [https://www.npmjs.com/package/mcp-http-server](https://www.npmjs.com/package/mcp-http-server)
12. GitHub Advisory Database, malware records for wallet-named MCP packages, including GHSA-9c57-mq7m-pf4w (`metamask-mcp`, 30 December 2026), GHSA-m2qc-r6pp-j5rf (`mcp-wallet`, 31 December), GHSA-j8c3-prjg-j386 (`coinbase-mcp`, 31 December), GHSA-mx29-vmmg-mmhj (`@ironwallet/mcp-server`, 30 December) and GHSA-87f7-68j2-gv7m (`mcp-usdt-invoice`, 31 December) (read through the GitHub API 2027-01-01): [https://github.com/advisories?query=type%3Amalware](https://github.com/advisories?query=type%3Amalware)
13. CISA, Known Exploited Vulnerabilities catalog, version 2026.12.31, as mirrored in the cisagov/kev-data repository (read 2027-01-01): [https://github.com/cisagov/kev-data](https://github.com/cisagov/kev-data)
14. Reuters, exclusive report on unsuccessful hacking attempts at Anthropic (30 December 2026; press, single anonymous source; read in syndication on Euronext, 2027-01-01): [https://live.euronext.com/en/financial-news/exclusive-anthropic-saw-unsuccessful-hacking-attempts-around-same-time-google-ai](https://live.euronext.com/en/financial-news/exclusive-anthropic-saw-unsuccessful-hacking-attempts-around-same-time-google-ai)

## Further reading

- [AI agent security, November and December 2026](/news/ai-agent-security-roundup-november-december-2026/): the hijacked Microsoft Agent Framework release and the MCP-named packages of 29 December
- [MCP security vulnerabilities in 2026](/news/mcp-security-vulnerabilities-2026/): the wider pattern of exposed MCP servers
- [Gemini 4 Hydrogen](/news/gemini-4-hydrogen/): one of the two models whose code was copied
- [Google Gemini](/tools/google-gemini/): the model family and its platforms
- [MCP protocol](/tools/mcp-protocol/): the protocol and its transports
- [Supply chain security](/glossary/supply-chain-security/): the basics behind package compromises
- [Secrets management for AI](/guides/secrets-management-ai/): rotation after a stealer
- [LLM gateway architecture](/guides/llm-gateway-architecture/): where provider keys sit in a gateway design
