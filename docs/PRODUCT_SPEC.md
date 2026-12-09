# MVP Product Specification

## Product hypothesis
Build a local-first Windows application that helps a construction procurement specialist manage the workflow from a material request to a reasoned comparison of supplier offers.

The first interview (one respondent) indicates that the most painful recurring task is finding suppliers and collecting offers, not processing a large number of price-list rows. The respondent compares at least three offers, may contact 5–10 suppliers for unfamiliar materials, and may wait 2–3 days for replies. These are qualitative observations from one interview, not market-wide facts.

## Primary user
Procurement specialist / supply manager at a construction company.

## Core workflow
1. Register a material request: requested product, required technical properties, quantity, unit, required date and notes.
2. Maintain a manually curated supplier shortlist: supplier, categories, region, website/source URL, contact details and notes.
3. Track outreach: request date, channel, status (planned/sent/replied/no response/declined), response date and follow-up notes.
4. Capture supplier offers by XLSX/CSV import or manual entry.
5. Link product and technical-document URLs to an offer; record source and review status.
6. Normalize commercial fields and units without overwriting raw values.
7. Compare product fit, technical attributes, price, availability, lead time, delivery, VAT, payment terms and minimum order quantity.
8. Show 3–5 ranked comparison candidates with reasons, conflicts and unknowns. Ranking is a sorting aid, not an automatic award.
9. Export an auditable XLSX comparison.

## MVP scope

### Supplier and sourcing workflow
- Manual supplier directory with source URL, product categories, region and contact notes.
- Material request record with quantity, unit, required properties and target date.
- Outreach tracker with status and timestamps.
- Reusable request-for-quotation text template; user copies/sends it manually.
- No automatic supplier discovery, scraping or email sending in MVP.

### Offer intake
- XLSX and CSV import, worksheet selection, column mapping and preview.
- Manual entry for small offers.
- Row-level validation; invalid rows do not abort the whole import.
- Preserve source filename, supplier, import timestamp and raw values.
- Attach technical-document URLs and provenance; do not assume a URL proves a product attribute.

### Product normalization and comparison
- Common fields: source product name, article, manufacturer, category, package quantity/unit, offer price, currency, VAT status, price date, stock/availability, lead time, minimum order quantity, delivery cost, payment terms and source reference.
- Category-specific technical attributes are configurable and must be defined only after selecting the first product family.
- Attribute statuses: match, conflict, unknown. Unknown is never treated as match.
- Candidate ranking may use identifiers, aliases and text similarity; technical compatibility is evaluated separately.
- Critical conflicts prevent an equivalence recommendation.
- Human review is mandatory; no automatic canonical-product merge or supplier selection.

### Commercial comparison
- Normalize prices only when units and package quantities are known.
- Show delivery and other charges separately; calculate total offer cost only when the required inputs are available and comparable.
- Preserve currency, VAT, date, minimum quantity and payment terms.
- Do not silently convert missing values to zero.
- Compare 3–5 offers where available; do not require a fixed number to use the application.

### Persistence and export
SQLite local database. Track requests, suppliers, outreach events, offers, source documents, product records, attributes, comparison decisions and offer history.
Export a reviewable XLSX report with assumptions and missing data visible.

## Non-functional requirements
- Windows-first local execution with Streamlit browser UI.
- Supplier files remain on the user's machine.
- No paid APIs, external LLM services or mandatory network processing.
- Business logic independent of Streamlit.
- Unit and integration tests.
- Public repository contains synthetic fixtures only.

## Out of scope
- SaaS/cloud hosting and remote processing of confidential supplier files.
- Web scraping or automated supplier discovery.
- Automated email sending, inbox integration or follow-up sending.
- ERP integrations, purchase orders and autonomous procurement decisions.
- Automatic technical equivalence decisions.
- Mobile app and support for every construction-material category at once.
- ML models before representative manually labeled data exists.

## Open product questions
1. Which material category has the most frequent and painful sourcing/offer-comparison workflow?
2. Which supplier-discovery steps can be supported without scraping or paid APIs?
3. Which formats are actually received (email text, PDF, XLSX, CSV, web links)?
4. Are delivery costs, VAT, payment terms and lead times consistently available?
5. Does a manual supplier/outreach tracker save enough time to be useful?
6. Which technical attributes require a datasheet or PТО/engineer review?

## Acceptance criteria for the first usable prototype
- User can create a material request.
- User can add suppliers and track request/response status.
- User can import at least two differently structured synthetic offers or enter them manually.
- User can attach source and technical-document URLs.
- User sees normalized commercial fields and explicit missing values.
- Comparison shows price, delivery, terms and technical match/conflict/unknown explanations.
- User retains final decision and can export the comparison to XLSX.
- Data persists locally across app restarts.
- README documents Windows setup and local launch.
