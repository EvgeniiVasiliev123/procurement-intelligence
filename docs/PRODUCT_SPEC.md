# MVP Product Specification

## Goal
Build a local Windows tool that helps procurement specialists compare supplier price lists for dry construction mixes without confusing similar names with technical equivalence.

## Primary user
Procurement specialist or analyst at a small construction company, distributor or building-materials retailer.

## First product family
Working hypothesis: cement-based tile adhesives. Validate this focus against 2–3 real anonymized supplier price lists before investing in category-specific parsing. Other dry mixes are outside the first MVP.

## User stories
1. Import supplier XLSX and CSV files and preview contents.
2. Select a worksheet and map source columns to canonical fields.
3. Inspect invalid rows without losing the rest of the import.
4. See normalized names and package mass while retaining original values.
5. Inspect suggested candidate matches and why they were suggested.
6. See technical attributes marked match, conflict or unknown.
7. Manually confirm or reject a candidate match.
8. Compare prices per kg and, when conditions permit, estimated material cost per m².
9. Export a reviewable XLSX report.

## Functional requirements
### Import
- Accept .xlsx and .csv.
- Excel worksheet selection and column mapping.
- Preserve source filename, supplier, import timestamp and raw values.
- Row-level errors; one malformed row must not abort valid rows.

### Normalization
- Normalize whitespace, case, punctuation and known abbreviations.
- Normalize package mass to kg while retaining source unit/value.
- Never overwrite raw source fields.

### Technical attributes
Candidate attributes: binder/product type, C1/C2 class, T/E/F properties, S1/S2 deformability, application, substrates, tile type, consumption kg/m², layer thickness, package mass, manufacturer and referenced standard/document. Store provenance for each attribute. Do not infer missing properties.

### Matching
- Retrieval by exact article, saved alias, exact normalized name, RapidFuzz and optional TF-IDF char n-grams.
- Attribute comparison uses match, conflict and unknown.
- Critical conflicts prevent an equivalence recommendation.
- Candidate score is a ranking signal, not a probability.
- Human confirmation is mandatory; no automatic canonical-product merge.

### Pricing
- Price/kg = package price / package mass in kg.
- Estimated material cost/m² = price/kg × consumption kg/m².
- Show the m² estimate only when consumption and application conditions are comparable.
- Preserve currency, VAT status, price date, minimum order quantity and delivery notes.
- Unknown values remain unknown; never coerce them to zero.

### Persistence and export
SQLite local database. Track suppliers, import batches, raw products, canonical products, attributes, aliases, matches and price history. Export comparisons and explanation fields to XLSX.

## Non-functional requirements
- Windows-first local execution.
- Supplier files remain on the user's machine.
- No mandatory network calls, paid APIs or LLM services.
- Business logic independent of Streamlit.
- Unit and integration tests.
- Benchmark target: 10,000 rows; record actual timings rather than promising a fixed SLA.

## Out of scope
Cloud SaaS, web scraping, ERP integrations, automated purchase orders, email, mobile app, automatic equivalence decisions and support for every construction-material category.

## Acceptance criteria
- Two differently structured supplier files can be imported.
- Original values remain accessible after normalization.
- Attribute extraction reports unknowns rather than guessing.
- Matching explanations expose technical conflicts.
- User decisions persist across app restarts.
- Price calculations validate units and required inputs.
- XLSX export opens correctly in Excel.
- README documents Windows setup and local launch.
