# Architecture

## Guiding principles
- Local-first: source offers and supplier data are processed/stored on the Windows machine.
- Explainable: comparisons show why offers are candidates and which fields conflict or are unknown.
- Conservative: no automatic product equivalence, canonical merge or supplier award.
- Layered: Streamlit is a UI adapter; business rules live in testable Python modules.
- Auditable: retain raw input, normalized values, provenance and user decisions.
- Discovery-led: keep the first product category open until interviews and sample cases justify a choice.

## Logical workflow
Material request → supplier shortlist (manual) → outreach tracking → offer capture (manual/XLSX/CSV) → row validation → normalization → source/document references → commercial comparison → category-specific technical checks → human review → SQLite history → XLSX export.

## Target modules
- core/file_parser.py: read XLSX/CSV without losing source values.
- core/data_validator.py: schema and row-level validation.
- core/normalizer.py: names, text, package quantities and supported units.
- core/unit_converter.py: explicit, tested unit conversions.
- core/offer_comparator.py: compare commercial fields and expose missing values.
- core/matching_engine.py: candidate retrieval, attribute comparison and ranking after category selection.
- core/price_calculator.py: comparable unit prices and total offer cost when inputs permit.
- database/: SQLAlchemy models, SQLite connection and repositories.
- services/: orchestration for requests, suppliers, outreach, offers, comparison and export.
- pages/: Streamlit UI pages for requests, suppliers, outreach, offers and comparison.

## Initial persistence entities
material_requests, suppliers, outreach_events, offers, offer_items, source_documents, product_attributes, comparison_decisions and offer_history.

## Data provenance
Every imported or manually entered value should retain its source type and source reference. Technical-document URLs are references only; attributes extracted from them require review status and traceable provenance.

## Matching evaluation
Start with deterministic rules and RapidFuzz after a product category is selected. Add TF-IDF character n-grams as a retrieval baseline if it improves candidate discovery. Manually label product pairs before comparing methods. Evaluate candidate retrieval separately from human-confirmed final decisions. Consider supervised models only when the labeled dataset is large and representative enough.

## Security boundary
Never upload real supplier price lists or offers to external APIs. Public fixtures must be synthetic or based on permitted public sources. Local database and exports are ignored by Git. No web scraping or automated email sending in the MVP.
