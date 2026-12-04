# Initial Product Schema — Cement Tile Adhesives

Draft schema. Validate names, units and allowed values against actual supplier data and authoritative product documentation before treating it as final.

| Field | Type | Unit / values | Notes |
|---|---|---|---|
| source_product_name | string | raw | Exact source text |
| normalized_name | string | text | Derived; raw value remains unchanged |
| supplier_article | string | identifier | Preserve formatting |
| manufacturer | string | text | Nullable |
| binder_type | string | cement-based / other / unknown | Do not infer if absent |
| adhesive_class | string | C1 / C2 / unknown | Interpret with applicable standard |
| property_T/E/F | boolean/unknown | present / absent / unknown | Source required |
| deformability | string | S1 / S2 / unknown | Source required |
| application | string/list | text | Keep source phrase |
| substrate | string/list | text | Keep source phrase |
| covering_type | string/list | text | Keep source phrase |
| consumption_min/max | decimal | kg/m² | Store conditions and source |
| layer_thickness | decimal/range | mm | Optional |
| package_mass | decimal | source unit | Raw value |
| package_mass_kg | decimal | kg | Normalized value |
| package_price | decimal | currency | Price date and VAT status required |
| currency | string | ISO code where possible | Never assume |
| vat_status | enum | included / excluded / unknown | Unknown is not equivalent to included |
| price_date | date | ISO date | Preserve source date |
| technical_document | string/URL | reference | Provenance |

## Attribute provenance
Every extracted attribute should carry raw value, normalized value, source type (product name, price-list column, technical document, manual), source reference, extraction method and status (known, unknown, needs_review).

## Compatibility statuses
- match: both values are known and compatible under documented rules.
- conflict: both values are known and incompatible.
- unknown: one or both values are missing, ambiguous or not safely interpretable.

Unknown must never be silently converted into match. Product equivalence may require additional attributes and expert review; this schema is not a substitute for technical certification.
