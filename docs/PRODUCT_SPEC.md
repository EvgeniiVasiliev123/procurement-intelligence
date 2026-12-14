# MVP Product Specification

## Product hypothesis
Build a local-first Windows application that helps a construction procurement specialist move from a material request to a reasoned comparison of supplier offers. The MVP accepts three document roles: procurement request/specification, supplier commercial offer, and technical passport/datasheet. It extracts structured data, preserves evidence and asks the user to review uncertain fields.

Evidence currently comes from one interview: weekly procurement work, broad material categories, and supplier search/offer collection named as the main pain. This is a qualitative hypothesis, not market validation.

## Primary user
Procurement specialist / supply manager at a construction company.

## Core workflow
1. Create a procurement case and upload a request/specification (XLSX, CSV, text-based PDF or DOCX).
2. Review extracted requested items, quantities, units, delivery requirements and technical requirements; correct and confirm them.
3. Maintain a manually curated supplier shortlist and track outreach statuses.
4. Upload supplier commercial offers (XLSX, CSV, text-based PDF or DOCX) or enter them manually.
5. Upload technical passports/datasheets (text-based PDF or DOCX) or attach supplier URLs. Link each document to a supplier, offer or product only after user confirmation.
6. Extract candidate commercial and technical fields with provenance: document, page/table/paragraph or URL, extraction method and review status.
7. Normalize commercial fields and units without overwriting raw values.
8. Compare each offer against the request: technical match/conflict/unknown, price basis, package, availability, lead time, delivery, VAT, payment terms and minimum order.
9. Show comparison candidates and explain missing/conflicting evidence. The user makes the final decision.
10. Export an auditable XLSX comparison.

## MVP scope

### Document intake
- Supported first-release formats: XLSX, CSV, text-based PDF and DOCX.
- Three document roles: request/specification, supplier offer, technical passport/datasheet.
- User selects or confirms document role; automatic classification is not required initially.
- XLSX worksheet selection, CSV delimiter/encoding handling, table/text extraction for PDF and text/table extraction for DOCX.
- Show extracted content and candidate fields before saving.
- Preserve original file, filename, checksum, upload time, raw extracted text/table and parsing status locally.
- Every extracted field stores source document and locator (sheet/cell or table/row, PDF page, DOCX paragraph/table where available).
- Unsupported, encrypted, corrupted or image-only files receive clear status and actionable error; they must not silently produce empty records.
- Scanned PDF/OCR, legacy DOC, image files and complex layout reconstruction are deferred.

### Supplier and sourcing workflow
- Manual supplier directory with source URL, product categories, region and contact notes.
- Material request record with quantity, unit, required properties and target date.
- Outreach tracker with status and timestamps.
- Reusable request-for-quotation text template; user copies/sends it manually.
- No automatic supplier discovery, scraping or email sending in MVP.

### Extraction, review and normalization
- Extract candidate fields, not final truth. User confirms or edits before they become accepted business data.
- Keep raw values and normalized values separately.
- Field review states: extracted_unreviewed, confirmed, corrected, rejected, unknown.
- Store extraction method and evidence locator for each extracted value.
- Technical-document URLs are references only; URL presence does not mean content was fetched or reviewed.
- No external LLM/API. Parsing and extraction are local and deterministic in MVP.

### Product normalization and comparison
- Common commercial fields: source product name, article, manufacturer, category, package quantity/unit, offer price, currency, VAT status, price date, stock/availability, lead time, minimum order quantity, delivery cost, payment terms and source reference.
- Category-specific technical attributes are configurable and must be defined only after selecting the first product family.
- Attribute comparison statuses: match, conflict, unknown. Unknown is never treated as match.
- Candidate ranking may use identifiers, aliases and text similarity; technical compatibility is evaluated separately.
- Critical conflicts prevent an equivalence recommendation.
- Human review is mandatory; no automatic canonical-product merge or supplier selection.

### Commercial comparison
- Normalize prices only when units and package quantities are known.
- Show delivery and other charges separately; calculate total offer cost only when required inputs are available and comparable.
- Preserve currency, VAT, date, minimum quantity and payment terms.
- Do not silently convert missing values to zero.

### Persistence and export
SQLite local database. Track procurement cases, material requests, suppliers, outreach events, offers, offer items, source documents, extracted fields, product attributes, comparison decisions and offer history.
Export a reviewable XLSX report with assumptions, evidence links/locators and missing data visible.

## Non-functional requirements
- Windows-first local execution with Streamlit browser UI.
- Source documents and supplier files remain on the user's machine.
- No paid APIs, external LLM services or mandatory network processing.
- Business logic independent of Streamlit.
- Unit and integration tests using synthetic fixtures.
- Public repository contains synthetic fixtures only.

## Out of scope
- SaaS/cloud hosting and remote processing of confidential files.
- Web scraping or automated supplier discovery.
- Automated email sending, inbox integration or follow-up sending.
- OCR for scanned/image-only PDFs in the first release.
- Legacy .doc, images, CAD/BIM and password-protected document processing.
- ERP integrations, purchase orders and autonomous procurement decisions.
- Automatic technical equivalence decisions.
- Mobile app and support for every construction-material category at once.
- ML models before representative manually labeled data exists.

## Open product questions
1. Which material category has the most frequent and painful sourcing/offer-comparison workflow?
2. Which document layouts occur in real requests, offers and datasheets?
3. Are PDF offers predominantly text-based or scanned?
4. Which fields can be reliably extracted and which need manual confirmation?
5. Are delivery costs, VAT, payment terms and lead times consistently available?
6. Which technical attributes require a datasheet or engineer review?

## Acceptance criteria for the document-intake prototype
- User can upload one request, one or more supplier offers and one or more technical documents in supported formats.
- User can choose document role and associate documents with the procurement case.
- Text/tables are extracted locally from XLSX, CSV, text-based PDF and DOCX.
- User sees extracted candidate fields and their source locations before confirmation.
- Corrected/confirmed values are stored separately from raw extracted content.
- Unsupported or image-only PDFs are clearly flagged, not silently accepted.
- The user can link a technical document to an offer/product and inspect its source.
- The workflow can compare offers against the request and expose match/conflict/unknown.
- Data persists locally and can be exported to XLSX.
