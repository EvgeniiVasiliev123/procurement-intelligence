# Architecture

## Guiding principles
- Local-first: source price lists are processed on the Windows machine.
- Explainable: candidate matches show why they were retrieved and which attributes conflict or are unknown.
- Conservative: no automatic product equivalence or canonical merge.
- Layered: Streamlit is a UI adapter; business rules live in testable Python modules.
- Auditable: retain raw input, normalized values, provenance and user decisions.

## Logical flow
Supplier XLSX/CSV → parser → column mapping → row validation → raw records → normalization and attribute extraction → candidate retrieval → technical compatibility → explainable ranking → human review → SQLite → price comparison → XLSX export.

## Target modules
- core/file_parser.py: read XLSX/CSV without losing source values.
- core/data_validator.py: schema and row-level validation.
- core/normalizer.py: names and text normalization.
- core/adhesive_parser.py: category-specific attribute extraction.
- core/unit_converter.py: package mass and supported units.
- core/matching_engine.py: retrieval, attribute comparison and ranking.
- core/price_calculator.py: price/kg and conditional price/m².
- database/: SQLAlchemy models, SQLite connection and repositories.
- services/: orchestration for import, matching, comparison and export.
- pages/: Streamlit UI pages.

## Initial persistence entities
suppliers, import_batches, raw_products, canonical_products, product_attributes, supplier_product_aliases, product_matches and price_history.

## Matching evaluation
Start with deterministic rules and RapidFuzz. Add TF-IDF character n-grams as a retrieval baseline. Manually label product pairs before comparing methods. Evaluate candidate retrieval (e.g. precision/recall at k) separately from the human-confirmed final decision. Consider supervised models only when the labeled dataset is large and representative enough.

## Security boundary
Never upload real supplier price lists to external APIs. Public fixtures must be synthetic. Local database and exports are ignored by Git.
