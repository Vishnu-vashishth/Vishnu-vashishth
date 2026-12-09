<a name="top"></a>
<p align="center">
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/" title="Click to play 3AM: HOLD THE LEDGER">
    <picture>
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/hero-narrow.svg" />
      <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/hero.svg" alt="Vishnu Vashishth — 3AM: HOLD THE LEDGER. Backend engineer working on payment infrastructure, distributed systems, microservices, gRPC, and AI chat infrastructure." width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="mailto:vishnuvashisth31273@gmail.com" title="vishnuvashisth31273@gmail.com"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/btn-email.svg" alt="Email me" height="30" /></a>
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/" title="Play 3AM: HOLD THE LEDGER"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/btn-play.svg" alt="Play game" height="30" /></a>
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/skyline/" title="Explore 3D Contribution Skyline"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/btn-3d.svg" alt="Open in 3D" height="30" /></a>
</p>

<p align="center">
  <a href="#about"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/nav-about.svg" alt="About" height="30" /></a>
  <a href="#systems"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/nav-systems.svg" alt="Systems" height="30" /></a>
  <a href="#arcade"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/nav-arcade.svg" alt="Arcade" height="30" /></a>
  <a href="#stack"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/nav-stack.svg" alt="Stack" height="30" /></a>
  <a href="#activity"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/nav-activity.svg" alt="3D Skyline" height="30" /></a>
  <a href="#contact"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/nav-contact.svg" alt="Contact" height="30" /></a>
</p>

<a name="about"></a>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-about-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-about.svg" alt="Player profile" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/about-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/about.svg" alt="Pixel art of a 3am backend workstation with dual monitors, coffee, and a server tower with a sleeping cat. Vishnu Vashishth builds payment infrastructure and AI chat plumbing across 3 microservices and 14 shared libraries." width="100%" />
  </picture>
</p>

<p align="center">
  <img alt="GitHub activity" width="100%" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/assets/stats.svg" />
</p>

<a name="systems"></a>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-systems-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-systems.svg" alt="Shipped systems" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/systems-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/systems.svg" alt="Six pillars: Payment Platform, Telemetry and Logging, LLM Infrastructure, Async Media Pipeline, Data Recovery, and Admin Platform." width="100%" />
  </picture>
</p>

<details>
<summary><b>📐 Expand Interactive Architecture Diagrams</b> · Payment Settlement &amp; Async Media Pipelines</summary>
<br />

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

```mermaid
flowchart LR
  Client -->|Turn Request| API[Chat Gateway]
  API -->|Streaming Tokens| LLM[Multi-Provider LLM Router]
  API -->|Enqueue Image Job| Redis[(Redis / BullMQ)]
  Redis --> Img[Image-Gen Service]
  Img --> S3[(S3 Asset Store)]
```

</details>

<a name="arcade"></a>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-arcade-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-arcade.svg" alt="Arcade: 3AM Hold The Ledger" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/arcade-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/arcade.svg" alt="3AM: HOLD THE LEDGER — 4-stage HTML5 Canvas + Web Audio platformer." width="100%" />
  </picture>
</p>

<p align="center">
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/" title="Play 3AM: HOLD THE LEDGER">
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/arcade/demo.svg" alt="Animated pixel gameplay preview of 3AM: Hold The Ledger" width="680" />
  </a>
</p>

<p align="center">
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/" title="Play 3AM: HOLD THE LEDGER"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/btn-play.svg" alt="Play game" height="30" /></a>
</p>

<details>
<summary><b>🚨 Or play right inside GitHub:</b> 3:00 AM On-Call Incident Simulator</summary>
<br />

#### Incident A — Duplicate Webhook Storm (`invoice.payment_succeeded` delivered 3×)
<details>
<summary>Option 1: Debounce webhooks in memory on the API node for 5 seconds</summary>

> ❌ **Ledger corrupted.** In-memory state dies on restart and misses horizontal pods.
</details>
<details>
<summary>Option 2: API Gateway → Lambda → SQS + idempotency key + stale-write version guard</summary>

> ✅ **Survived.** Duplicate deliveries settle once, stale updates are rejected, missed webhooks get recovered.
</details>

#### Incident B — RocksDB node restarted; `CURRENT` and `MANIFEST` are missing
<details>
<summary>Option 1: Wipe the data directory and wait for a full backfill</summary>

> ❌ **SLA breached.** Downstream reads fail for hours.
</details>
<details>
<summary>Option 2: Reconstruct `MANIFEST` and `CURRENT` from surviving SSTables &amp; WAL sequence numbers</summary>

> ✅ **Recovered.** Point-in-time reads restored with zero lost history.
</details>

#### Incident C — Groq fails with `stop sequences exceeded` while OpenAI succeeds
<details>
<summary>Option 1: Strip stop sequences globally across every provider</summary>

> ❌ **Silent regression.** Prompts bleed speaker tags across turns on OpenAI.
</details>
<details>
<summary>Option 2: Enforce stop-sequence limits per provider at the edge &amp; log resolved sampling settings</summary>

> ✅ **Clean recovery.** Provider quirks stay isolated at the edge.
</details>

</details>

<details>
<summary><b>🕹️ Or play on this README:</b> Humans vs. 3AM Chaos Monkey (Live GitHub Actions Tic-Tac-Toe)</summary>
<br />

> Click any empty `⬜` square to submit a move issue — GitHub Actions plays your `❌`, counters with Chaos Monkey (`👾`), and updates the board &amp; scoreboard in ~10s.

<!-- GAME:START -->
| | | |
| :---: | :---: | :---: |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A0&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+1%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A1&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+1%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A2&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+1%2C+col+3%21) |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A3&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+2%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A4&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+2%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A5&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+2%2C+col+3%21) |
| [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A6&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+3%2C+col+1%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A7&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+3%2C+col+2%21) | [⬜](https://github.com/Vishnu-vashishth/Vishnu-vashishth/issues/new?title=game%3Amove%3A8&body=Click+%22Submit+new+issue%22+to+play+your+move+at+row+3%2C+col+3%21) |

**Status:** Fresh board — Humans (`❌`) go first! · **Score:** Humans `0` — `0` Chaos Monkey (`0` draws)
<!-- GAME:END -->

</details>

<a name="stack"></a>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-stack-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-stack.svg" alt="Tech inventory" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/stack-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/stack.svg" alt="Languages: TypeScript, JavaScript, Python. Backend: NestJS, Node.js, gRPC, Protobuf, BullMQ. Data: MongoDB, Mongoose, Redis, Typesense. Cloud: AWS SQS, S3, KMS, Secrets Manager, Firehose, Lambda, API Gateway, Docker. Payments: Stripe, PayPal. Tooling: GitHub Actions, Jest, Axiom, GrowthBook." width="100%" />
  </picture>
</p>

<a name="activity"></a>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-activity-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-activity.svg" alt="3D Contribution Skyline" width="100%" />
  </picture>
</p>

<!-- skyline:start -->
<p align="center">
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/skyline/" title="Open in interactive 3D: orbit, zoom and inspect any date">
    <picture>
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-12-months-narrow.svg" />
      <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-12-months.svg" alt="1900 contributions in the last 12 months as a rotating 3D skyline" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://vishnu-vashishth.github.io/Vishnu-vashishth/skyline/" title="Open interactive 3D Skyline Explorer"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/btn-3d.svg" alt="Open in 3D" height="30" /></a>
</p>

<details name="skyline-range">
<summary><b>📅 Last 30 days</b> · 446 contributions</summary>
<br />
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-30-days-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-30-days.svg" alt="446 contributions in the last 30 days as a 3D skyline" width="100%" />
  </picture>
</p>
</details>

<details name="skyline-range">
<summary><b>📅 Last 90 days</b> · 831 contributions</summary>
<br />
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-90-days-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/last-90-days.svg" alt="831 contributions in the last 90 days as a 3D skyline" width="100%" />
  </picture>
</p>
</details>

<details name="skyline-range">
<summary><b>🗓️ Year by year</b> · 2021 to 2026</summary>
<br />
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2026-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/skyline/2026.svg" alt="1773 contributions in 2026 so far as a 3D skyline" width="100%" />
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
<summary><b>🐍 Click to watch a snake eat my contribution graph</b></summary>
<br />
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/output/github-snake.svg" />
    <img alt="Snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/output/github-snake.svg" />
  </picture>
</p>
</details>

<a name="contact"></a>
<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-contact-narrow.svg" />
    <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/title-contact.svg" alt="High scores and contact" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="mailto:vishnuvashisth31273@gmail.com" title="Ping me for backend architecture, payments, or anything that has to stay up">
    <picture>
      <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/contact-narrow.svg" />
      <img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/contact.svg" alt="High scores and email vishnuvashisth31273@gmail.com" width="100%" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="mailto:vishnuvashisth31273@gmail.com" title="vishnuvashisth31273@gmail.com"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/btn-email.svg" alt="Email me" height="30" /></a>
</p>

<p align="center">
  <a href="https://visitorbadge.io/status?path=github.com%2FVishnu-vashishth" title="Live visit stats"><img src="https://api.visitorbadge.io/api/visitors?path=github.com%2FVishnu-vashishth&label=PROFILE%20VIEWS&labelColor=%230B150E&countColor=%231F7A45&style=for-the-badge&labelStyle=upper" alt="Profile views" /></a>
</p>

<p align="center">
  <a href="#top" title="Back to top"><img src="https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main/art/pixel/btn-top.svg" alt="Back to top" height="30" /></a>
</p>
