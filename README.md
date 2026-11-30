# AI-Native Business Casebook

> **Status: v0.1.0 — opening set of five cases.** One evidence standard, one case template, five researched cases. Cross-case pattern analysis is deliberately deferred until the sample is large enough to support it.

### Evidence-led research on AI-native startups, AI-enabled professional services, and small-team business models

This is the **research layer** behind [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence), an open-source Agent Skill for evidence-driven business and investment analysis.

- **The Skill** answers *how to think* — workflow, evidence standard, output structure.
- **This Casebook** answers *what to think about* — real companies, real economics, real failure modes.
- **Xiaohongshu @做战略的Ray** is *how it is communicated* to a broader audience.

The casebook exists because methodology without cases degenerates into a template, and cases without methodology degenerate into marketing copy.

## Evidence standard

Material facts, company-reported metrics, and analytical conclusions are explicitly distinguished. Key claims are traceable to their sources, and important limitations are recorded rather than silently resolved.

| Category | Meaning | Treatment |
|---|---|---|
| **Verified facts** | Confirmable from primary or reputable public sources — filings, published interviews, regulator disclosures; or the fact that a company page says something on a given date | Stated as fact, with source and as-of date |
| **Company claims** | Capabilities, certifications, metrics, or plans reported by the company, founders, or their investors | Labelled as a claim; never silently upgraded to fact |
| **Analytical hypotheses** | Our inference from public information | Labelled as inference; supported or falsified rather than asserted |

**The verification boundary matters.** Confirming that a company website states "300+ integrations" verifies the *statement*, not the *capability*. Unless an integration, certification, or service level has been independently demonstrated, it is recorded as a company claim. The same applies to SOC 2 / ISO status and published efficiency figures.

Operational rules that apply across all cases:

- **Processing volume is never revenue.** Transaction volume reconciled, invoices processed, registrations, and ARR are four different things. ARR is a run rate, not audited revenue.
- **Conflicting sources are shown side by side.** Where a founding year, metric definition, or price differs between sources, the conflict is recorded rather than averaged or reconciled by guesswork.
- **A meaningful number without a denominator is not a result.** Accuracy, retention, and efficiency claims are quoted with the company's definition, or explicitly marked "definition not disclosed".
- **Group-level figures are not unit-level figures.** Parent-company margin, cash flow, or losses are never attributed to the subsidiary being studied.
- **Every case includes a falsifiability check** — `What Would Change My Assessment?` — so the research judgement can be revised rather than defended.
- **Public and internal sources are labelled separately.** References to the author's working notes are marked "not publicly distributed". They document provenance but are not evidence a reader can inspect.

## Case structure

Each case follows ten modules plus a falsifiability check, a post-launch watch note, and a source register:

1. **Company Profile** — entity, founders, stage, funding, team, status
2. **Problem & Market** — the actual job to be done, with the buyer's context
3. **Business Model** — what is sold, to whom, how it is priced and delivered
4. **AI Architecture (Division of Labor)** — where AI sits relative to the client and the human
5. **Human Capital** — who carries judgement, liability, and relationships
6. **Unit Economics** — what is known, what is not, and what must be verified
7. **Competitive Landscape** — alternatives compared on delivery model, not buzzwords
8. **Risks** — each tied to a basis and a level, with inference marked as such
9. **Strategic Insights** — the transferable judgement, stated narrowly
10. **Evidence Standard + Sources** — classification table, dated source list, conflicts

### Dates and status fields

| Field | Meaning |
|---|---|
| `case_created` | When research on the company first began |
| `case_updated` | When this case file was last substantively revised |
| `sources_last_checked` | When the cited public sources were last actually re-checked — **not** the rewrite date |
| `company_status` | Operating status: `Active` / `Acquired` / `Shut Down` / `Pivoted` / `Unknown` |
| `verification_status` | Research freshness: `Current` / `Needs Re-verification` / `Historical Snapshot` |

Keeping content-editing dates separate from source-checking dates avoids treating a rewrite as a new fact check. Where a company has two entities with different outcomes, both statuses are recorded explicitly rather than merged.

## Case index

| Case | Sector | Core question | Company status | Verification status | Sources last checked |
|---|---|---|---|---|---|
| [Gradient](cases/gradient.md) | AI-native accounting services | Why put AI in the back office and a licensed CPA in front? | Active | Current | 2026-11-25 |
| [Billow](cases/billow.md) | AI-native accounting services | Can automation replace the work but not the signature? | Active | Needs Re-verification | 2026-11-30 (current positioning only) |
| [Enjamb Labs](cases/enjamb-labs.md) | Life-science R&D infrastructure | Why did the wedge shift from pharma workflows to Earned Intelligence? | Active | Current | 2026-11-30 |
| [Explorium × Base44](cases/explorium-base44.md) | Enterprise data / AI app generation | What actually differs between a shutdown and a near-$250m ARR? | Explorium: Shut Down / Base44: Acquired | Historical Snapshot | 2026-11-24 |
| [Evos](cases/evos.md) | AI operators for physical industries | How does an AI system earn autonomy from an experienced operator? | Active | Current | 2026-11-25 |

Two cases make an intentional pairing. **Gradient** and **Billow** operate in the same industry but place AI on opposite sides of the client relationship: Gradient keeps the human in front and automates the back office; Billow sells automation directly to accounting firms. The comparison is more informative than either case alone.

A note on provenance: the Billow case was reconstructed from the author's dated research logs and published note rather than from a standalone final draft. It is included because the underlying sources were captured at the time, but it carries a re-verification flag. This is stated in the case itself.

## How to use this repository

- Read a case for the **evidence classification**, not only the conclusion. The classification is the durable part; the funding number is not.
- Use `CASE_TEMPLATE.md` when adding a case. Keep the module order so cases remain comparable.
- When a source contradicts a case, update the source register and the `sources_last_checked` date rather than silently changing a sentence.
- New cases should be added only when there is enough public evidence to support at least three *Verified facts* and a clearly labelled set of claims.

## Scope and boundaries

- This is independent research for study and internal decision support. It is **not investment advice, a product recommendation, or a due diligence report**.
- The cases rely on public information. No non-public or confidential material is included.
- Companies evolve quickly. A case describes a company at its `sources_last_checked` date, not at the time you read it; `Post-Launch Developments` records known changes after that.
- The author has no known commercial relationship with the companies covered. Where a source is a paid or sponsored article, the case says so.
- The research text is licensed under [CC BY-NC 4.0](LICENSE). **Commercial reuse is not permitted.** Third-party names, logos, screenshots, and quoted media remain the property of their owners and are not covered by this licence.

## Relationship to the Skill

The casebook supplies the empirical material that the [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence) skill analyses. Cases are written using the same evidence discipline the skill teaches: disclosed facts, derived figures, and assumptions are separated; conclusions are traceable; and an analytical judgement is stated in a form that can be wrong.

In practical terms: use the skill to structure your own analysis of a company, and use the casebook to see how that structure behaves on real businesses — including where the evidence runs out.

## Citation

A machine-readable [`CITATION.cff`](CITATION.cff) is included. If you reference a case in a paper or report, cite the specific case file together with its `sources_last_checked` date.

## Author

Alfred QIAN QIAN — [LinkedIn](https://www.linkedin.com/in/qqian/)

Released under [CC BY-NC 4.0](LICENSE). Attribution required; commercial use reserved by the author.
