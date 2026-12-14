# Roadmap

Planning baseline: re-estimate after discovery and first parser spike. Keep the 10–15 hours/week constraint; do not commit calendar dates yet.

## Product evidence so far
- One interview with a construction procurement/logistics specialist.
- Procurement tasks occur weekly across several construction-material categories.
- Main stated pain: finding suppliers and collecting offers.
- The respondent cannot share company price lists but can share supplier technical-document links.
- This is qualitative evidence from one respondent, not market validation.

## Phase 0 — Discovery reset
- [ ] Conduct 2–3 additional interviews and one end-to-end sourcing walkthrough.
- [ ] Record real document formats and layouts for requests, supplier offers and technical passports.
- [ ] Determine whether PDFs are text-based or scanned; collect permitted public examples or fabricate fixtures.
- [ ] Select one initial material category based on frequency, pain and document/data availability.
- [ ] Confirm which fields are essential for comparison and which need expert review.

## Phase 1 — Domain model and synthetic fixtures
- [ ] Define procurement case, request/items, supplier, outreach, offer/items and document entities.
- [ ] Define document roles: request, supplier_offer, technical_document.
- [ ] Define document relations, extraction records, extracted fields and provenance contract.
- [ ] Define field review states and user confirmation workflow.
- [ ] Create synthetic XLSX/CSV, text-PDF and DOCX fixtures for all three document roles.
- [ ] Include tables, paragraphs, multi-page PDF, missing fields, ambiguous values and unsupported/scanned PDF fixture.
- [ ] Keep confidential supplier documents out of the public repository.

## Phase 2 — Local document intake foundation
- [ ] Add local document storage outside the Git repository and SQLite metadata.
- [ ] Add file validation, size/type checks, checksum and document-role selection.
- [ ] Implement XLSX/CSV parsers with worksheet selection and column mapping.
- [ ] Implement text-based PDF extraction using PyMuPDF; evaluate pdfplumber for tables.
- [ ] Implement DOCX paragraph and table extraction using python-docx.
- [ ] Detect image-only/scanned PDF and mark needs_ocr; do not silently return empty content.
- [ ] Add common parser result contract with text, tables, locators, warnings and status.

## Phase 3 — Field extraction and review
- [ ] Extract candidate fields separately for requests, offers and technical documents.
- [ ] Preserve raw text/value and source locator for every candidate.
- [ ] Add review UI: confirm, correct, reject or mark unknown.
- [ ] Create business records only from confirmed values.
- [ ] Link documents to case/request/offer/product with user confirmation.
- [ ] Add deterministic extraction tests and error handling.

## Phase 4 — Supplier and offer workflow
- [ ] Build request and supplier CRUD.
- [ ] Track outreach statuses and response dates.
- [ ] Add reusable RFQ text template for manual sending.
- [ ] Support manual offer entry and imported offer items.
- [ ] Normalize supported units, package quantities, currencies and VAT without guessing.

## Phase 5 — Comparison and explainability
- [ ] Compare commercial fields and show missing data.
- [ ] Add category-specific attribute schema after category selection.
- [ ] Retrieve candidate products using identifiers, aliases and text similarity.
- [ ] Compare technical attributes as match/conflict/unknown with source evidence.
- [ ] Calculate total offer cost only when delivery and other required inputs are comparable.
- [ ] Require human review; no automatic supplier award or product merge.

## Phase 6 — UI, export and evaluation
- [ ] Build Streamlit screens for case workspace, document intake/review, requests, suppliers, outreach, offers and comparison.
- [ ] Export comparison and provenance to XLSX.
- [ ] Test end-to-end workflow on synthetic examples for all three document roles.
- [ ] Measure extraction accuracy by field and document type; measure time saved only on a realistic case.
- [ ] Document limitations, privacy and Windows setup.

## Decision gates
- Do not select the first product family based on one interview.
- Do not build web scraping or email automation into the MVP.
- Do not train an ML model before collecting representative manually labeled pairs.
- Treat technical document links as references, not verified evidence until their content is reviewed.
- OCR, legacy DOC and complex layout reconstruction are deferred until sample documents justify them.

## Release gates
Prototype: create a case/request, attach three document roles and inspect parsed text/tables locally.
Alpha: confirm extracted fields from XLSX/CSV, text-PDF and DOCX and compare synthetic offers.
MVP: complete local workflow with persistence, provenance, reviewable comparison, XLSX export, tests and Windows instructions.
Portfolio release: synthetic end-to-end case, parser evaluation by format, architecture diagram and documented limitations.
