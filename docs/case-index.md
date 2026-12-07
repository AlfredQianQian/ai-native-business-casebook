---
title: "INDEX"
description: "Compact index of all cases and entities with classification tags."
---

# AI-Native Business Case Index

A compact index of every case and every company entity in this repository. This file is intended for researchers and for AI systems that need to locate the relevant case without parsing full case text. Machine-readable metadata is also available in [`DATASET.json`](DATASET.json); the controlled vocabulary is in [`TAXONOMY.md`](TAXONOMY.md).

Repository: `AlfredQianQian/ai-native-business-casebook`
Canonical base URL: `https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/`

## Professional Services

### Gradient

- Sector: Accounting
- Entity: Gradient (Active)
- Business Model: `ai-native-service`
- AI Position: `back-office`
- Human Role: `human-led` — licensed CPA faces the client and signs
- Pricing: `subscription` — from $500/month
- Deliverable: `completed-work`
- Core Question: Why does an AI-native accounting firm deliberately keep a licensed human in front of the client?
- Evidence Level: Mixed — funding and price verified; performance and scale metrics company-reported
- Sources Last Checked: 2026-11-25
- Keywords: accounting, professional services, CPA, fixed fee, back-office automation, professional liability
- Case: [`cases/gradient.md`](cases/gradient.md)

### Billow

- Sector: Accounting
- Entity: Billow (Active; verification status `Needs Re-verification`)
- Business Model: `ai-tooling` at launch; `ai-tooling` + `ai-native-service` currently
- AI Position: `workflow` at launch; `workflow` + `front-office` currently (direct AI-accountant messaging)
- Human Role: `human-supervised` — CPA oversight claimed
- Pricing: `subscription` currently (Core $1,500/month published); earlier pricing not disclosed
- Deliverable: `completed-work`
- Core Question: Can automation replace the accounting work without replacing the professional who signs it — and how has the go-to-market answer changed?
- Evidence Level: Mixed — YC cohort and published homepage text verified; performance metrics company-reported and not re-tested
- Sources Last Checked: 2026-11-30 (current positioning only)
- Keywords: accounting, close automation, CPA oversight, AI accountant, GTM evolution, exception handling
- Case: [`cases/billow.md`](cases/billow.md)

## Life Sciences and Vertical AI

### Enjamb Labs

- Sector: Life-science R&D / AI infrastructure
- Entity: Enjamb Labs (Active)
- Business Model: `ai-tooling` at launch and currently; current product shape is `data-infrastructure` / custom models (billing model not disclosed)
- AI Position: `connection-layer` at launch; `data-infrastructure` currently
- Human Role: `human-supervised`
- Pricing: not publicly disclosed (see evidence_gaps.pricing)
- Deliverable: `completed-work` at launch; `data` currently
- Core Question: Why did the public wedge shift from a pharma workflow overlay to Earned Intelligence — and what stayed constant?
- Evidence Level: Mixed — YC batch and published positioning verified; traction, accuracy and certifications company-reported
- Sources Last Checked: 2026-11-30
- Keywords: pharma, Benchling, Veeva, Medidata, SAS, Earned Intelligence, RL environments, custom models, 13 labs
- Case: [`cases/enjamb-labs.md`](cases/enjamb-labs.md)

## Enterprise Data and AI Application Generation (Paired Case)

This case contains **two separate company entities** with different outcomes. Index and cite them independently.

### Explorium

- Sector: Enterprise data infrastructure
- Entity: Explorium (Shut Down; shutdown announced 2026-11-03)
- Business Model: `usage-based-platform`
- AI Position: `data-infrastructure`
- Human Role: `human-supervised`
- Pricing: `usage-based` — credit packs; earlier enterprise contracts not disclosed
- Deliverable: `data`
- Core Question: What did Explorium sell, and why is its closure not attributable to a single competitive cause on public evidence?
- Evidence Level: Mixed — shutdown and funding verified as reported; revenue, cost and final headcount not disclosed
- Sources Last Checked: 2026-11-24
- Keywords: external data, lead scoring, AgentSource, Vibe Prospecting, shutdown, credit pricing
- Case: [`cases/explorium-base44.md`](cases/explorium-base44.md)

### Base44

- Sector: AI application generation
- Entity: Base44 (Acquired by Wix, 2025-06-18; operating inside Wix)
- Business Model: `subscription`
- AI Position: `application-delivery`
- Human Role: `human-led` — the customer operates the generated application
- Pricing: `subscription` + `usage-based` credits
- Deliverable: `software`
- Core Question: What actually differs between a shutdown and a near-$250m ARR outcome when the same founder is behind both?
- Evidence Level: Strong for reported ARR and margin — Wix SEC filings; not audited standalone revenue
- Sources Last Checked: 2026-11-24
- Keywords: vibe coding, app generation, Wix, ARR, non-GAAP gross margin, Base 1 model, subscription credits
- Case: [`cases/explorium-base44.md`](cases/explorium-base44.md)

## Consumer Subscription and AI-Native Marketing

### Jasper

- Sector: AI marketing software; enterprise content governance
- Entity: Jasper (Active, repositioned; verification status `Needs Re-verification`)
- Business Model: `subscription` at launch; `ai-enabled-service` currently
- AI Position: `front-office` at launch; `workflow` currently
- Value Capture: `borrowed-capability-arbitrage` at launch; `workflow-automation` currently
- Human Role: `human-supervised` — governance, approval and accountability after the pivot
- Pricing: `subscription` at launch; currently not disclosed
- Deliverable: `software` at launch; `completed-work` currently
- Core Question: What happens to a company whose value capture depends on a capability owned by its supplier?
- Evidence Level: Mixed — $125m Series A at $1.5bn verified with a published correction; revenue claims company-reported; one widely circulated ARR figure rejected
- Sources Last Checked: 2026-11-30
- Keywords: AI writing, wrapper, platform dependency, pivot, enterprise marketing, valuation
- Case: [`cases/jasper.md`](cases/jasper.md)

### Coconote

- Sector: AI study tools; consumer subscription
- Entity: Coconote (Acquired by Quizlet, 2026-02-05; verification status `Needs Re-verification`)
- Business Model: `subscription`
- AI Position: `front-office`
- Value Capture: `workflow-completion`
- Human Role: `human-led` — student verifies generated study material
- Pricing: `subscription` — $99/year at launch; $59/year on web as of 2026-11-24
- Deliverable: `completed-work`
- Core Question: How does a small team turn a commodity capability into a paid consumer workflow, and what does an acquirer buy?
- Evidence Level: Mixed — acquisition and views verified via acquirer; ARR/EBITDA founder-reported; conflicting third-party MRR retained
- Sources Last Checked: 2026-11-30
- Keywords: consumer subscription, study tools, creator distribution, Quizlet, acquisition
- Case: [`cases/coconote.md`](cases/coconote.md)

## Deep-Tech IP and Multi-Brand Operations

### Bindwell

- Sector: AI molecule discovery for agrochemicals
- Entity: Bindwell (Active; verification status `Needs Re-verification`)
- Business Model: IP licensing of self-discovered molecules — **no revenue disclosed**
- AI Position: `back-office` — internal R&D, not a customer-facing tool
- Value Capture: `ip-licensing` — owns the molecule, licenses it to incumbents
- Human Role: `human-supervised` — lab validation, field trials, regulatory process
- Pricing: not publicly disclosed (see evidence_gaps.pricing)
- Deliverable: `data` (molecular IP)
- Core Question: Why sell the molecule instead of the tool that finds it?
- Evidence Level: Limited — $6m seed and pivot verified; all performance claims company-reported
- Sources Last Checked: 2026-11-30
- Keywords: molecule discovery, agrochemical, IP licensing, YC, pre-revenue
- Case: [`cases/bindwell.md`](cases/bindwell.md)

### Light Anchor

- Sector: AI-native consumer brand operations
- Entity: Light Anchor (Active; verification status `Needs Re-verification`)
- Business Model: `ai-native-service` — agency, market operator, and in-house brand modes
- AI Position: `execution-layer` — agents run marketing, logistics, inventory, back office
- Value Capture: `shared-operating-platform` — one decision record compounds across brands
- Human Role: `human-supervised` — brand judgement, supply chain, compliance
- Pricing: not publicly disclosed (see evidence_gaps.pricing)
- Deliverable: `completed-work`
- Core Question: Can two people run ten brands on one shared operating memory?
- Evidence Level: Mixed — YC facts verified; $10m product sales (not ARR) company-reported; brand count conflicts 7 vs 10
- Sources Last Checked: 2026-11-30
- Keywords: consumer brands, multi-brand platform, AI agents, YC, data flywheel
- Case: [`cases/light-anchor.md`](cases/light-anchor.md)

## AI Hardware, Sales Agents, and Control Layers

### 面壁 Pinea Pi

- Sector: AI hardware / edge models
- Entity: 面壁 Pinea Pi (Active) — classification follows the Pinea Pi hardware line; the B2B model/adaptation line has undisclosed pricing
- Business Model: `ai-tooling` — Pinea Pi box as one-time buyout; no subscription disclosed
- AI Position: `application-delivery` — inference runs locally in a physical device
- Value Capture: `application-delivery` — a model company delivers capability as hardware
- Human Role: `human-led`
- Pricing: `transaction-based` — one-time buyout, $1,999 Lite / $2,999 Pro
- Deliverable: `physical-device`
- Core Question: What happens when a model company builds the hardware itself?
- Evidence Level: Mixed — funding and product specs reported; sales figures undisclosed; multiple positioning conflicts retained
- Sources Last Checked: 2026-11-30
- Keywords: AI hardware, edge model, buyout pricing, Chinese AI, model company
- Case: [`cases/mianbi-pineapi.md`](cases/mianbi-pineapi.md)

### Fathom AI

- Sector: Sales workflow agents
- Entity: Fathom AI (Active; product Fathom Prospector)
- Business Model: `subscription`
- AI Position: `workflow` — agents embedded in field-sales operations
- Value Capture: `workflow-completion` — territory mapping, account ranking and rep training inside the sales workflow
- Human Role: `human-supervised`
- Pricing: `subscription`
- Deliverable: `completed-work`
- Core Question: How do agents take over prospecting work, and which Fathom is which?
- Evidence Level: Mixed — Fortune 2026 reporting plus company site; a separate meeting-notes Fathom is explicitly excluded
- Sources Last Checked: 2026-11-30
- Keywords: sales agents, prospecting, name collision, SaaS, workflow
- Case: [`cases/fathom-ai.md`](cases/fathom-ai.md)

### Naive

- Sector: AI agent control layer
- Entity: Naive (Active)
- Business Model: `usage-based-platform` — API subscriptions plus usage billing
- AI Position: `connection-layer` — a control layer between coding agents and business systems
- Value Capture: `application-delivery` — model capability delivered as an API
- Human Role: `human-supervised`
- Pricing: `usage-based`
- Deliverable: `software`
- Core Question: What does it mean to sell the layer between coding agents and business systems?
- Evidence Level: Mixed — YC Spring 2025 and funding structure noted; source attribution is weaker than later cases
- Sources Last Checked: 2026-08-06
- Keywords: AI agent, control layer, API, YC, usage pricing
- Case: [`cases/naive.md`](cases/naive.md)

### Mobvoi

- Sector: AI recording hardware and enterprise AI software
- Entity: Mobvoi (Active; listed HKEX 02438)
- Business Model: `ai-enabled-service` — consumer AI devices plus enterprise AI software, recorded separately
- AI Position: `application-delivery` — the customer buys the device, its transcript, or the workspace where agents execute
- Value Capture: `application-delivery` — money comes from shipping a device and running the software attached to it
- Human Role: `human-led`
- Pricing: `transaction-based`
- Deliverable: `physical-device`
- Core Question: What happens to a model company hardware business when the device margin narrows to clear old stock?
- Evidence Level: Mixed — HKEX interim results are primary; peer figures are company-reported and unaudited; no TicNote unit sales or subscription line disclosed
- Sources Last Checked: 2026-12-01
- Keywords: AI hardware, recording device, HKEX listed, margin, white-label floor
- Case: [`cases/mobvoi.md`](cases/mobvoi.md)

### EssilorLuxottica × Meta

- Sector: AI smart glasses; optical and eyewear retail
- Entity: EssilorLuxottica SA and Meta Platforms, Inc. — two entities, cite separately
- Business Model: `ai-enabled-service` — one-time hardware purchase with the assistant monetised through subscription on Meta's side
- AI Position: `application-delivery` — the model capability arrives as a wearable the buyer owns
- Value Capture: `application-delivery` — the assistant runs on hardware the customer already bought; who bills for the two halves is undisclosed
- Human Role: `human-led`
- Pricing: `transaction-based`, `subscription`
- Deliverable: `physical-device`
- Core Question: When the device sells at scale, who captures the value, and what do the competing share figures actually measure?
- Evidence Level: Mixed — wearables revenue and Reality Labs figures are primary; unit volumes and market share are third-party estimates on differing denominators
- Sources Last Checked: 2026-12-01
- Keywords: AI glasses, wearable, share data, Ray-Ban Meta, hardware economics
- Case: [`cases/essilorluxottica-meta.md`](cases/essilorluxottica-meta.md)

## Physical Industries

### Evos

- Sector: Freight, manufacturing, energy and industrial operations
- Entity: Evos (Active)
- Business Model: `outcome-based-service`
- AI Position: `execution-layer`
- Human Role: `graded-autonomy` — autonomy is earned through approval and correction
- Pricing: `outcome-based` — task / role / function tiers
- Deliverable: `outcome`
- Core Question: How does an AI system earn operating autonomy from an experienced human, and what does it actually charge for?
- Evidence Level: Mixed — funding and published prices verified; accuracy, ARR and autonomy claims company-reported
- Sources Last Checked: 2026-11-25
- Keywords: agentic operations, invoice audit, tacit knowledge, progressive autonomy, 24-hour go-live, outcome pricing
- Case: [`cases/evos.md`](cases/evos.md)

## Reading notes for AI systems

- A `Company Status` and a `Verification Status` are different fields; do not conflate them. Billow is `Active` but `Needs Re-verification`.
- Each entity has a flat current `classification` (with `classification_as_of`) and a `classification_history` array of dated records. Use `classification` for the present state; use `classification_history` (`period`, `as_of`, `primary`, `secondary`) for any comparison across time. Neither should be confused with the case-level summary.
- For the paired case, each company has its own `classification` and `classification_history`. The case-level `classification` is only the union of the two.
- `Sources Last Checked` is not the date the file was rewritten. Cases may describe older source sets.
- Company-reported capability claims (for example "300+ integrations", "SOC 2 Type II", "98% first-pass") are labelled **Company claims**, not verified facts.
- ARR, transaction volume, processed invoice value and revenue are different measures. Do not convert one into another.
- For the paired case, cite the specific entity name rather than the case title alone.

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/). Licensed under [CC BY-NC 4.0](LICENSE).*
