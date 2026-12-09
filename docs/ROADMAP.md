# Roadmap

Planning baseline: re-estimate after discovery. Previous 91-hour estimate was based on a price-list comparison MVP and is no longer reliable after the interview-driven change. Keep the 10–15 hours/week constraint; do not commit calendar dates yet.

## Product evidence so far
- One interview with a construction procurement/logistics specialist.
- Procurement tasks occur weekly.
- Respondent works across blocks/bricks/wall materials, finishing materials, dry mixes, insulation/waterproofing, equipment and other categories.
- Main stated pain: finding suppliers and collecting offers.
- For unfamiliar materials, 5–10 supplier inquiries may be sent; replies can take 2–3 days.
- At least three offers are normally compared; wants 3–5 options with explanations, not an automatic supplier decision.
- Technical datasheets are available as supplier links only; respondent cannot share company price lists.
- This is qualitative evidence from one respondent, not market validation.

## Phase 0 — Discovery reset (next)
- [ ] Conduct 2–3 additional interviews with procurement specialists from other construction companies.
- [ ] Ask for a walkthrough of one recent sourcing case from request to supplier selection.
- [ ] Record the documents and formats used at each step (request, inquiry, quotation, datasheet, comparison).
- [ ] Identify what takes time: finding suppliers, composing requests, follow-ups, parsing offers, technical review or logistics.
- [ ] Find a category with repeated sourcing cases and enough public/synthetic examples.
- [ ] Create a sample case using public product pages/datasheet links or fully synthetic offers; do not use confidential company data.
- [ ] Decide whether the first prototype is primarily a sourcing tracker or an offer-comparison tool.

## Phase 1 — Domain model and fixtures
- [ ] Define common entities: material requests, suppliers, outreach events, offers, offer items, source documents and comparison decisions.
- [ ] Define common commercial fields and provenance.
- [ ] Keep technical attributes category-specific and postpone the final category schema.
- [ ] Create synthetic XLSX/CSV offers with different layouts, units, missing values and delivery terms.
- [ ] Keep real/confidential supplier files out of the public repository.

## Phase 2 — Local workflow foundation
- [ ] Add SQLite models and repositories.
- [ ] Build request and supplier CRUD.
- [ ] Track outreach statuses and response dates.
- [ ] Add a reusable RFQ text template for manual sending.
- [ ] Preserve audit history and local-only data handling.

## Phase 3 — Offer intake and normalization
- [ ] Harden XLSX/CSV parser, worksheet selection and column mapping.
- [ ] Add manual offer entry.
- [ ] Validate rows and preserve raw values.
- [ ] Normalize supported units, package quantities, currencies and VAT status without guessing.
- [ ] Store source URLs and technical-document references with provenance.

## Phase 4 — Comparison and explainability
- [ ] Compare commercial fields and show missing data.
- [ ] Implement category-specific attribute extraction only after category selection.
- [ ] Retrieve candidate products using identifiers, aliases and text similarity.
- [ ] Compare technical attributes as match/conflict/unknown.
- [ ] Require human review; no automatic supplier award or product merge.
- [ ] Calculate total offer cost only when delivery and other required inputs are comparable.

## Phase 5 — UI, export and evaluation
- [ ] Build Streamlit screens for requests, suppliers, outreach, offers and comparison.
- [ ] Export comparison to XLSX.
- [ ] Test end-to-end workflow on synthetic examples.
- [ ] Measure time saved on a realistic sample case; do not claim improvements without measurement.
- [ ] Document limitations, privacy and Windows setup.

## Decision gates
- Do not select the first product family based on one interview.
- Do not build web scraping or email automation into the MVP.
- Do not train an ML model before collecting representative manually labeled pairs.
- Treat technical document links as references, not verified evidence until their content is reviewed.
- If follow-up interviews show that sourcing is not the common pain, revisit the product hypothesis before expanding implementation.

## Release gates
Prototype: create a request, register suppliers, track outreach and manually enter offers.
Alpha: import differently structured offers and produce a transparent comparison.
MVP: complete local workflow with persistence, reviewable comparison, XLSX export, tests and Windows instructions.
Portfolio release: synthetic end-to-end case, architecture diagram, measured evaluation and clearly documented limitations.
