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
- Pricing: `not-disclosed`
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

*Prepared by Alfred QIAN QIAN — [LinkedIn](https://www.linkedin.com/in/qqian/). Licensed under [CC BY-NC 4.0](LICENSE).*
