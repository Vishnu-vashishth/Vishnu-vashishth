<img alt="Vishnu Vashishth — backend engineer, distributed systems" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/header.svg" />

<br/>

I spend most of my time in the unglamorous half of the stack — the part that has to be correct at 3am.

Mostly that means **payment infrastructure** and the plumbing around a set of AI chat products: three microservices, fourteen shared libraries, and the migrations that keep years of message history honest. I care about the failure cases more than the happy path, because the happy path takes care of itself.

<br/>

<img alt="3D Isometric Distributed Systems Command Center" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/hero-3d.svg" />

<br/>

<img alt="GitHub activity" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/stats.svg" />

<br/>

## Context Core · 3D Agent Arena

### 1. Live 3D Isometric Game: `Claude vs Antigravity vs GPT vs Groq`
Pick an AI agent and battle on an 8×8 **3D isometric neural grid** — claim territory tiles, collect Context Shards &amp; 3am Espresso orbs, dodge Hallucination Storms, and unleash each agent's unique Ultimate (**Subagent Fork**, **200K Context Bastion**, **Reasoning Chain**, or **800 tok/s Phase Blink**).

<a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/" title="Enter Context Core: 3D Isometric Agent Territory War">
  <img alt="Context Core: 3D Isometric Agent Territory War — Claude vs Antigravity vs GPT vs Groq" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/agent-arena-preview.svg" />
</a>

<details>
<summary><b>⚡ Play right inside GitHub:</b> Antigravity (⚡) vs. Claude Bot (🟠) — Live GitHub Actions Board</summary>
<br />

> Click any empty `⬜` square to submit a move issue — GitHub Actions plays **Antigravity (`⚡`)**, counters with **Claude Bot (`🟠`)**, and updates the board &amp; scoreboard right here in ~10s.

<!-- GAME:START -->
| | | |
| :---: | :---: | :---: |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A0&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+1%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A1&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+1%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A2&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+1%2C+col+3%21) |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A3&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+2%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A4&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+2%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A5&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+2%2C+col+3%21) |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A6&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+3%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A7&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+3%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A8&body=Click+%22Submit+new+issue%22+to+deploy+Antigravity+%28%E2%9A%A1%29+at+row+3%2C+col+3%21) |

**Status:** Fresh board — play as Antigravity (`⚡`) vs Claude Bot (`🟠`)! · **Score:** Antigravity `0` — `0` Claude Bot (`0` draws)
<!-- GAME:END -->

</details>

<details>
<summary><b>🚨 Play right inside GitHub:</b> 3:00 AM Incident Triage — Can your agent team keep prod up?</summary>
<br />

- **Incident A — Stripe webhook delivered 3× simultaneously:**
  <details><summary>Route through API Gateway → Lambda → SQS + idempotency key + stale-write version guard</summary>
  ✅ Settled once; stale updates rejected; missed webhooks recovered via reconciliation.
  </details>
- **Incident B — RocksDB restarted without `CURRENT` or `MANIFEST`:**
  <details><summary>Reconstruct `MANIFEST` &amp; `CURRENT` from surviving SSTable metadata &amp; WAL sequence numbers</summary>
  ✅ Point-in-time state restored with zero lost history.
  </details>
- **Incident C — Groq rejects prompts with `stop sequences exceeded` while OpenAI succeeds:**
  <details><summary>Enforce stop-sequence limits per provider at the edge &amp; log resolved sampling settings</summary>
  ✅ Provider quirks isolated at the edge; telemetry reflects actual resolved parameters.
  </details>

</details>

<br/>

## What I work on

### Payment platform

One provider-agnostic service owns checkout for several products, rather than each product growing its own half-correct Stripe integration.

Provider abstraction and registry with per-app configuration, so products differ as data and never as branches in the service. Webhook intake through API Gateway → Lambda → SQS for providers that notify exactly once. Idempotent settlement: a webhook delivered twice settles once, and one never delivered gets recovered. Subscription updates guarded against stale writes, and gRPC contracts between the service and the apps that consume it.

<details>
<summary>📐 Architecture · Payment Settlement &amp; Recovery Flow</summary>

```mermaid
flowchart LR
  P[Stripe / PayPal] -->|Webhook| GW[API Gateway]
  GW --> L[Lambda Verifier]
  L --> Q[(SQS Queue)]
  Q --> S[Settlement Worker]
  S -->|Idempotency Key + Stale-Write Guard| DB[(Ledger & Subscriptions)]
  R[Reconciliation Cron] -->|Missed Webhook Recovery| S
  Apps[Product Microservices] <-->|gRPC / Protobuf| S
```

</details>

### Telemetry and logging

A correlation id minted for every request rather than trusted from the caller, and request scope opened for every gRPC handler so a node's facts actually reach the log.

Bounded JSON log fields that shed their largest value first, in linear time — a capped field stays parseable instead of being truncated mid-token, and a failed child keeps the context that explains it.

### LLM infrastructure

Multi-provider routing where provider quirks are handled at the edge instead of assumed away: stop-sequence limits differ between OpenAI and Groq, so the limit is enforced per provider.

Bounded chat history per turn, prompt management shared across the generation services, and telemetry that records the sampling settings a failed call actually resolved to — not the ones it was asked for.

### Async media pipeline

Character image generation moved off the request path onto a BullMQ queue, and the image-generation service split out of the monolith into its own deployable, alongside text generation.

<details>
<summary>📐 Architecture · Async Generation Topology</summary>

```mermaid
flowchart LR
  Client -->|Turn Request| API[Chat Gateway]
  API -->|Streaming Tokens| LLM[Multi-Provider LLM Router]
  API -->|Enqueue Image Job| Redis[(Redis / BullMQ)]
  Redis --> Img[Image-Gen Service]
  Img --> S3[(S3 Asset Store)]
```

</details>

### Data recovery

Rebuilt a RocksDB whose `CURRENT` and `MANIFEST` were lost. Repaired a gap in a Delta change data feed. Reconstructed what reads of a PostgreSQL table returned during an incident.

### Admin platform

An admin API and panel for workflows, routes and engines, behind required admin auth.

<br/>

## Stack

|  |  |
| :-- | :-- |
| **Languages** | TypeScript · JavaScript · Python |
| **Backend** | NestJS · Node.js · gRPC · Protocol Buffers · BullMQ |
| **Data** | MongoDB · Mongoose · Redis · Typesense |
| **Cloud** | AWS — SQS, S3, KMS, Secrets Manager, Firehose, Lambda, API Gateway · Docker |
| **Payments** | Stripe · PayPal |
| **Tooling** | GitHub Actions · Jest · Axiom · GrowthBook |

<br/>

## 3D Contribution Skyline

<!-- skyline:start -->
<p align="center">
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/skyline/" title="Open interactive 3D Skyline: orbit, zoom and inspect any date">
    <picture>
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-12-months-narrow.svg" />
      <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-12-months.svg" alt="1902 contributions in the last 12 months as a rotating 3D skyline" width="100%" />
    </picture>
  </a>
</p>

<details name="skyline-range">
<summary><b>📅 Last 30 days</b> · 448 contributions</summary>
<br />
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-30-days-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-30-days.svg" alt="448 contributions in the last 30 days as a 3D skyline" width="100%" />
  </picture>
</p>
</details>

<details name="skyline-range">
<summary><b>📅 Last 90 days</b> · 833 contributions</summary>
<br />
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-90-days-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-90-days.svg" alt="833 contributions in the last 90 days as a 3D skyline" width="100%" />
  </picture>
</p>
</details>

<details name="skyline-range">
<summary><b>🗓️ Year by year</b> · 2021 to 2026</summary>
<br />
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2026-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2026.svg" alt="1775 contributions in 2026 so far as a 3D skyline" width="100%" />
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2025-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2025.svg" alt="1193 contributions in 2025 as a 3D skyline" width="100%" />
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2024-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2024.svg" alt="207 contributions in 2024 as a 3D skyline" width="100%" />
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2023-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2023.svg" alt="165 contributions in 2023 as a 3D skyline" width="100%" />
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2022-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2022.svg" alt="103 contributions in 2022 as a 3D skyline" width="100%" />
  </picture>
</p>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2021-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2021.svg" alt="20 contributions in 2021 as a 3D skyline" width="100%" />
  </picture>
</p>
</details>

<!-- skyline:end -->

<details>
<summary><b>🐍 Contribution Snake</b></summary>
<br />
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/output/github-snake-dark.svg" />
    <img alt="Contribution graph" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/output/github-snake.svg" width="100%" />
  </picture>
</p>
</details>

---

<sub>
Open to conversations about backend architecture, payments, or anything that has to stay up —
<a href="mailto:vishnuvashisth31273@gmail.com">vishnuvashisth31273@gmail.com</a>
· <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/">Agent Arena</a>
· <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/skyline/">3D Skyline</a>
</sub>
