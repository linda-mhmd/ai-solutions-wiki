---
title: "Claude Design - Anthropic's Conversational Design Tool"
description: "Claude Design turns conversation into editable HTML and CSS prototypes, slides, and one-pagers. Since 14 December 2026 it lives only inside Claude conversations, as an artifact type on every plan, Free included; the standalone site has closed."
date: 2026-06-25
categories: [Tools]
tags: ["ai-ml", "claude", "claude-design", "design", "prototyping", "anthropic-labs"]
tool_category: "AI"
last_updated: 2026-12-31
lastmod: 2026-12-31
last_verified: 2026-12-31
---

<figure class="bz-figure">
  <img src="/img/shaping-ai/boardroom-wireframe-building-notext.png" alt="A red wireframe building model floating above a dark boardroom table, representing a design blueprint generated from a conversation." loading="lazy">
  <figcaption>Claude Design produces a working blueprint you can edit and ship, not a flat picture of one.</figcaption>
</figure>

Claude Design is Anthropic's tool for creating visual work by talking to Claude. It started in Anthropic Labs. You describe what you want and it produces designs, prototypes, slides, and one-pagers. The important distinction: the output is not a static image. It is an interactive prototype built from HTML and CSS that you refine through conversation, then export or hand to engineering. Claude Design was launched as a research preview on 17 April 2026, powered at launch by Claude Opus 4.7, then Anthropic's most capable vision model.

**Update, 16 September 2026:** Claude Design now also works inside ordinary Claude conversations, alongside two new beta companions, **Claude Docs** and **Claude Slides**; anything made with them lives at one shareable link and slides can be downloaded as PowerPoint or PDF. Anthropic said at the time that the standalone Claude Design kept working as before.

**Update, 31 December 2026:** Anthropic closed the standalone site at claude.ai/design on 14 December 2026. Its 1 December changelog post said "Claude Design now lives inside Claude as an artifact type on every plan." Project owners could choose "Move to Claude", which "can't be undone, and the original becomes read-only", or download a project as a ZIP; "Chats and comments aren't included either way." The post does not say what happens to projects that were neither moved nor downloaded; Anthropic's Help Center article on the move says "Anything left there is deleted some time after it closes", without a date. Claude Code 2.1.349 (16 December) removed its `/design-login`, `/design consent` and `/design revoke` commands, and `/design-sync` now publishes only to Design System artifacts.

## Where it lives

Claude Design runs inside [Claude](/tools/claude-anthropic/) conversations as an artifact type. Anthropic's product page says you can use it "in any conversation with Claude, including in Claude Code and the Artifacts tab". It started under the Anthropic Labs section of claude.ai, worked from within conversations from September 2026, and the separate site at claude.ai/design closed on 14 December 2026. There is nothing to install.

## What it is for

Claude Design targets the gap between a chat description and a shippable layout. It does three things a plain chat does not.

- **Generates interactive prototypes.** The result is live HTML and CSS you can click and test, not a screenshot. You refine it through conversation, inline comments, direct edits, or sliders.
- **Learns your design system.** Anthropic says Claude builds a design system for your team "by reading your codebase and design files", then applies it to new work.
- **Hands off to engineering.** A finished design can be passed to Claude Code for implementation or exported to PPTX, PDF, or HTML. Anthropic's product page says "Claude Design connects with Adobe, Canva, Gamma, Lovable, Miro, Replit, Vercel, and Wix."

<div class="bz-flow">
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 1</span><span class="bz-flow-step-name">Describe</span><span class="bz-flow-step-desc">You explain the screen, deck, or page you want, or point at a codebase or design files.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 2</span><span class="bz-flow-step-name">Generate</span><span class="bz-flow-step-desc">Claude builds an interactive HTML and CSS prototype from your description.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 3</span><span class="bz-flow-step-name">Refine</span><span class="bz-flow-step-desc">You adjust it through conversation, comments, direct edits, or sliders.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 4</span><span class="bz-flow-step-name">Ship</span><span class="bz-flow-step-desc">Export to PPTX, PDF, or HTML, use a connected app such as Canva, or hand it to Claude Code to build.</span></div>
</div>

## It is not image generation

This is the most common confusion, so it is worth stating plainly. Claude Design makes interface and document layouts as code. It does not generate photographs, illustrations, or artwork. Claude has no native text-to-image model. If you need pixels, use [ChatGPT](/comparisons/claude-vs-chatgpt/) or a dedicated diffusion model such as [Stable Diffusion](/tools/stable-diffusion/). The full distinction is covered in [Claude vs ChatGPT](/comparisons/claude-vs-chatgpt/).

## Which subscription you need

Anthropic's product page says "Claude Design, Claude Slides, Claude Docs, Claude Whiteboards, and Claude Sheets come with every plan, Free included." Usage counts toward your plan's limits, and a full design or deck uses more of the limit than a typical message.

- **Free**: included. The 1 December 2026 changelog post puts the artifact type "on every plan".
- **Pro** (about 19 EUR per month, listed at 20 US dollars), **Max** (about 92 EUR, listed at 100 US dollars) and **Ultra** (about 185 EUR, listed at 200 US dollars; the plan called Max 20x until 30 October 2026): included.
- **Team**: available to members.
- **Enterprise**: on by default. Anthropic says "Claude Design, Claude Slides, Claude Docs, and Claude Data are on by default today", except in organizations that are HIPAA-enabled, use organization-wide zero data retention or use customer-managed encryption keys, where nothing turns on by default.

## The Claude product family

Claude Design is one of several products built on the same models. They differ mainly in where they run and what they produce.

| | Where it lives | What it is for | Plan needed |
|---|---|---|---|
| **[Claude Code](/tools/claude-code/)** | Terminal and IDEs | Editing, running, and shipping code | Pro, Max, Ultra, Team Premium, or API |
| **[Claude Design](/tools/claude-design/)** | Inside Claude conversations, as an artifact type (the standalone claude.ai/design site closed on 14 December 2026) | Designing UI and documents as HTML | Every plan, Free included |
| **[Claude Cowork](/tools/claude-cowork/)** | Claude app (desktop, and since September 2026 web and mobile) | Autonomous multi-step knowledge work | Paid plans (Pro and Max first for the merged app) |
| **[Claude apps and API](/tools/claude-anthropic/)** | Web, mobile, desktop, API | Chat, analysis, building on the model | Free and up |

## When not to use it

- **You need a photograph or artwork.** Claude Design makes layouts, not pixels. Use [ChatGPT](/comparisons/claude-vs-chatgpt/) or [Stable Diffusion](/tools/stable-diffusion/).
- **You want production-grade code from day one.** Claude Design produces a prototype; pass it to [Claude Code](/tools/claude-code/) for a real implementation.
- **You only need a quick mockup sketch.** A plain [Claude chat](/tools/claude-anthropic/) with an artifact may be enough without the full design surface.

## Further reading

- [Claude Code](/tools/claude-code/): the coding agent that turns a Claude Design prototype into shipped code
- [Claude Cowork](/tools/claude-cowork/): the same agent engine for everyday knowledge work
- [Claude by Anthropic](/tools/claude-anthropic/): the models and apps underneath all of these products
- [Claude vs ChatGPT](/comparisons/claude-vs-chatgpt/): why Claude Design is not the same as image generation
- [Stable Diffusion](/tools/stable-diffusion/): an open-weight model for generating actual images
- [Introducing Claude Design (Anthropic Labs)](https://www.anthropic.com/news/claude-design-anthropic-labs): the official launch announcement and feature list
- [Claude blog, 16 September 2026, "Claude Cowork and chat are now one Claude"](https://claude.com/blog/cowork-is-now-claude): Claude Design inside conversations; Claude Docs and Slides in beta
- [Claude Design product page](https://claude.com/product/claude-design) (fetched 31 December 2026): plan availability, Enterprise defaults, exports and the closed standalone site
- [Claude changelog, 1 December 2026, "Claude Design has moved into Claude"](https://claude.com/changelog/claude-design-has-moved-into-claude): the move to an artifact type, the 14 December closing date and how projects could be moved or downloaded
- [Claude changelog, 14 December 2026, "Claude Design is now built into Claude"](https://claude.com/changelog/claude-design-built-into-claude) (fetched 1 January 2027): the standalone site closed and now opens Claude
- [Move from standalone Claude Design to Claude (Anthropic Help Center, fetched 1 January 2027)](https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude): moving or downloading old projects, and their deletion
- [Claude Code CHANGELOG, 2.1.349 (published to npm on 16 December 2026)](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md): the removed `/design-login`, `/design consent` and `/design revoke` commands
