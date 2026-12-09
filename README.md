<img alt="Vishnu Vashishth — backend engineer, distributed systems" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/header.svg" />

<br/>

I spend most of my time in the unglamorous half of the stack — the part that has to be correct at 3am.

Mostly that means **payment infrastructure** and the plumbing around a set of AI chat products: three microservices, fourteen shared libraries, and the migrations that keep years of message history honest. I care about the failure cases more than the happy path, because the happy path takes care of itself.

<br/>

<img alt="3D Isometric 3AM Backend Command Center" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/3d-setup.svg" />

<br/>

<img alt="GitHub activity" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/stats.svg" />

<br/>

## 🎮 Interactive Lab

### 1. Playable Mini-Game: 3:00 AM On-Call Incident Simulator
> *Click a branch below to debug production right here — no page reload needed.*

<details>
<summary><b>🚨 PagerDuty Alert (03:04 UTC):</b> Duplicate Stripe webhooks + missing RocksDB MANIFEST + Groq 400s. <b>Click to respond →</b></summary>

<br/>

#### Incident A — Duplicate Webhook Storm (`invoice.payment_succeeded` delivered 3×)
Which fix keeps the ledger honest?

<details>
<summary>Option 1: Debounce webhooks in memory on the API node for 5 seconds</summary>

> ❌ **Ledger corrupted.** In-memory state vanishes on restart and doesn't span horizontal pods — two replicas still credit the user twice.
</details>

<details>
<summary>Option 2: API Gateway → Lambda → SQS + idempotency key on settlement + stale-write version guard</summary>

> ✅ **Survived.** Duplicate deliveries settle once, stale subscription updates are rejected, and missed webhooks are recovered by reconciliation.
</details>

---

#### Incident B — RocksDB restarted after disk hiccup; `CURRENT` and `MANIFEST` are missing
<details>
<summary>Option 1: Wipe the directory and wait for a full cluster backfill</summary>

> ❌ **SLA breached.** Backfill takes hours while downstream reads fail.
</details>

<details>
<summary>Option 2: Rebuild `MANIFEST` and `CURRENT` from surviving SSTable metadata &amp; WAL sequence numbers</summary>

> ✅ **Recovered.** SSTables are intact; reconstructing the manifest restores point-in-time reads without data loss.
</details>

---

#### Incident C — Groq requests fail with `stop sequences exceeded` while OpenAI succeeds
<details>
<summary>Option 1: Strip stop sequences globally across every LLM provider</summary>

> ❌ **Silent regression.** Prompts leak speaker tags and bleed across turns on OpenAI.
</details>

<details>
<summary>Option 2: Enforce stop-sequence limits per provider at the edge &amp; log resolved sampling settings</summary>

> ✅ **Clean recovery.** Provider quirks stay isolated at the edge, and telemetry captures the *actual* resolved parameters on failure.
</details>

</details>

---

### 2. Live Repo Game: Humans vs. 3AM Chaos Monkey (Tic-Tac-Toe)
> Click any empty `⬜` square to submit a move issue — a GitHub Action plays your `❌`, counters with Chaos Monkey (`👾`), and updates the live board &amp; scoreboard below in ~10s.

<!-- GAME:START -->
| | | |
| :---: | :---: | :---: |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A0&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+1%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A1&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+1%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A2&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+1%2C+col+3%21) |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A3&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+2%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A4&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+2%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A5&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+2%2C+col+3%21) |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A6&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+3%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A7&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+3%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A8&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+3%2C+col+3%21) |

**Status:** Fresh board — Humans (`❌`) go first! · **Score:** Humans `0` — `0` Chaos Monkey (`0` draws)
<!-- GAME:END -->

<br/>

## What I work on

### Payment platform

One provider-agnostic service owns checkout for several products, rather than each product growing its own half-correct Stripe integration.

Provider abstraction and registry with per-app configuration, so products differ as data and never as branches in the service. Webhook intake through API Gateway → Lambda → SQS for providers that notify exactly once. Idempotent settlement: a webhook delivered twice settles once, and one never delivered gets recovered. Subscription updates guarded against stale writes, and gRPC contracts between the service and the apps that consume it.

<details>
<summary>📐 Expand interactive architecture: Payment Settlement &amp; Recovery Flow</summary>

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
<summary>📐 Expand interactive architecture: Async Media &amp; Chat Generation</summary>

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

<img alt="3D Isometric Stack Matrix" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/3d-stack.svg" />

<br/>

|  |  |
| :-- | :-- |
| **Languages** | TypeScript · JavaScript · Python |
| **Backend** | NestJS · Node.js · gRPC · Protocol Buffers · BullMQ |
| **Data** | MongoDB · Mongoose · Redis · Typesense |
| **Cloud** | AWS — SQS, S3, KMS, Secrets Manager, Firehose, Lambda, API Gateway · Docker |
| **Payments** | Stripe · PayPal |
| **Tooling** | GitHub Actions · Jest · Axiom · GrowthBook |

<br/>

<!-- Contribution graphs — hidden until private contributions are enabled.
     Turn on Settings → Public profile → "Include private contributions on my profile",
     run the "3D Contribution Skyline" / "Refresh profile" actions, then uncomment below.

## 🏙️ 3D Contribution Skyline

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/profile-3d-contrib/profile-night-green.svg" />
  <img alt="3D GitHub Contribution Skyline" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/profile-3d-contrib/profile-green-animate.svg" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/output/github-snake-dark.svg" />
  <img alt="Contribution graph" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/output/github-snake.svg" width="100%" />
</picture>

-->

---

<sub>
Open to conversations about backend architecture, payments, or anything that has to stay up —
<a href="mailto:vishnuvashisth31273@gmail.com">vishnuvashisth31273@gmail.com</a>
<!-- LinkedIn: paste your URL and uncomment → · <a href="https://www.linkedin.com/in/YOUR-HANDLE/">LinkedIn</a> -->
</sub>
