# Procurement Intelligence

Local-first procurement analytics for comparing supplier price lists of construction dry mixes.

**Status:** MVP planning / Sprint 1  
**Platform:** Windows, launched locally in a browser  
**Initial category:** cement-based tile adhesives (a working hypothesis to validate against real supplier data)  
**Language:** Python

## Problem

Supplier price lists often use inconsistent product names, article formats, units, packaging and technical descriptions. Comparing rows by name or package price alone can produce misleading procurement decisions.

Procurement Intelligence imports supplier XLSX/CSV files, normalizes product data, suggests possible matches, surfaces technical conflicts and unknown attributes, compares normalized prices, and exports an auditable workbook.

## MVP workflow

1. Import two or more supplier price lists (XLSX/CSV).
2. Select a worksheet and map source columns to canonical fields.
3. Validate rows while preserving original source values.
4. Normalize names, package weights and units.
5. Extract product attributes for cement-based tile adhesives.
6. Retrieve and rank candidate matches using exact identifiers, RapidFuzz and TF-IDF.
7. Explain attribute-level `match`, `conflict` and `unknown` statuses.
8. Require a human to confirm or reject a proposed match.
9. Calculate comparable prices and export results to XLSX.

## MVP scope

### Included

- XLSX and CSV ingestion with preview and column mapping.
- Row-level validation; one malformed row must not abort the import.
- Separate raw and normalized product records.
- Attribute extraction and technical compatibility checks.
- Candidate retrieval and explainable ranking.
- Manual match confirmation and reusable supplier aliases.
- SQLite persistence and import history.
- Price per kilogram and conditional estimated material cost per square metre.
- XLSX export, automated tests and Windows setup instructions.

### Explicitly out of scope

- SaaS/cloud hosting and remote processing of supplier files.
- Web scraping and external paid APIs/LLM services.
- 1C, MoySklad or other ERP integrations.
- Email automation, purchase orders or autonomous procurement decisions.
- Automatic merging or declaring technical equivalence without human review.
- Mobile application and support for every construction-material category.

## Technical stack

- Python 3.12+
- Streamlit — local browser UI
- Pandas, OpenPyXL — tabular ingestion and export
- RapidFuzz — fuzzy candidate retrieval
- scikit-learn — TF-IDF character n-grams
- SQLite, SQLAlchemy — local persistence
- Pydantic — data validation
- Pytest, Ruff — tests and code quality

Business logic must remain independent from Streamlit UI code. No external API is required for the MVP.

## Technical matching principles

- Product-name similarity is a retrieval signal, not proof of equivalence.
- Critical technical attributes are evaluated separately.
- Attribute statuses are `match`, `conflict`, and `unknown`.
- Unknown values are never silently treated as matches.
- A ranking score is not a calibrated probability.
- Conflicts in critical attributes must be visible and prevent an equivalence recommendation.
- A human confirms every product match in the MVP.

Initial attribute candidates: binder/type, C1/C2 class, T/E/F properties, S1/S2 deformability, application, substrates, tile type, consumption (kg/m²), layer thickness, package mass, manufacturer and referenced standard/document. The exact schema must be validated against supplier data and product documentation.

## Price calculations

Price per kg:

`package_price / package_mass_kg`

Estimated material cost per m²:

`price_per_kg * consumption_kg_per_m2`

The per-m² estimate is shown only when consumption and application conditions are comparable (including layer thickness, substrate and application method). It is a material estimate, not installation cost. Currency, VAT status, price date, minimum order quantity and delivery conditions must remain visible.

## Project plan

The initial estimate is approximately **91 hours**, or **6–7 weeks** at 10–15 hours per week. This is a planning estimate, not a committed delivery date.

| Phase | Estimate | Outcome |
|---|---:|---|
| Discovery and architecture | 12 h | Supplier data audit, product schema, demo data |
| Import and validation | 12 h | XLSX/CSV ingestion |
| Normalization and parsing | 15 h | Canonical product attributes |
| Matching engine | 15 h | Candidate retrieval and human review |
| Price analytics | 10 h | Comparable price calculations |
| Streamlit UI | 15 h | End-to-end local workflow |
| Testing and release | 12 h | Windows demo, documentation, portfolio |

See [docs/ROADMAP.md](docs/ROADMAP.md) and [docs/PRODUCT_SPEC.md](docs/PRODUCT_SPEC.md).

## Sprint 1 — first week (12–15 hours)

- [ ] Create repository structure and development environment.
- [ ] Obtain 2–3 anonymized supplier price lists.
- [ ] Record real source columns, data quality and missing attributes in `docs/data_discovery.md`.
- [ ] Define the first product attribute schema in `docs/product_schema.md`.
- [ ] Prepare synthetic supplier samples; never commit confidential source files.
- [ ] Implement baseline XLSX/CSV parsing and validation with tests.

## Data privacy

Supplier price lists may contain commercially sensitive information. Do not commit raw supplier files, customer data or confidential prices to this public repository. Use synthetic fixtures in version control. Keep any real files local and anonymize them before sharing.

## Repository structure (target)

```text
procurement-intelligence/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── docs/
├── pages/
├── core/
├── database/
├── services/
├── sample_data/
└── tests/
```

## Current status

The repository starts with project documentation and planning artifacts. Implementation status will be updated as features and tests are completed. Do not interpret planned functionality as already implemented.


## Local Windows setup

1. Install Python 3.12 or newer.
2. Open PowerShell in the repository directory.
3. Create and activate a virtual environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Run the application:

```powershell
streamlit run app.py
```

Streamlit opens the local application in your browser. The current UI is a scaffold; feature implementation is tracked in GitHub Issues.

## Development checks

```powershell
pytest
ruff check .
```

## Demo data

Synthetic examples are stored in `sample_data/`. They are fabricated and must not be used as live supplier quotations.
