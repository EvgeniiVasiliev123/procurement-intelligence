# Roadmap

Planning baseline: approximately 91 hours, 6–7 weeks at 10–15 hours/week. Estimates are provisional; calendar dates are intentionally not fixed.

| Sprint | Focus | Estimate | Deliverable |
|---|---|---:|---|
| 1 | Foundation and data discovery | 12–15 h | Repo setup, anonymized data audit, schema, synthetic fixtures, baseline parser |
| 2 | Import and persistence | 12 h | Column mapping, SQLite models, import service |
| 3 | Normalization and extraction | 15 h | Name/unit normalization, adhesive parser, labeled pairs |
| 4 | Matching engine | 15 h | Candidate retrieval, compatibility checks, explanations, manual decisions |
| 5 | Price analytics | 10 h | Price/kg, conditional price/m², comparison, XLSX export |
| 6 | Streamlit UI | 15 h | Dashboard, import, matching, comparison and history screens |
| 7 | Quality and portfolio release | 12 h | Tests, 10k-row benchmark, Windows validation, docs and demo |

## Sprint 1 — current
- [ ] Inspect 2–3 anonymized supplier price lists.
- [ ] Document source columns and data quality in data_discovery.md.
- [ ] Validate whether tile adhesives are a useful first product family.
- [ ] Finalize attribute schema in product_schema.md.
- [ ] Prepare synthetic XLSX/CSV samples.
- [ ] Implement XLSX/CSV parsing and row validation.
- [ ] Add initial tests and verify Windows setup.

## Decision gates
- Confirm the first product family only after inspecting supplier data.
- If technical properties are absent from price lists, investigate technical datasheets as a separate source and preserve provenance.
- Build a manually labeled product-pair set before evaluating matching quality.
- Do not claim precision/recall targets until a representative labeled dataset exists.

## Release gates
Alpha: import two supplier files and inspect normalized records.
Matching demo: show candidate pairs, attribute-level conflicts/unknowns and human decisions.
MVP: complete local workflow, persistent decisions, comparable price calculations, export, tests and Windows instructions.
Portfolio release: synthetic sample data, architecture diagram, reproducible demo and measured evaluation results.
