# Supplier Data Discovery

## Purpose
Determine whether real supplier price lists contain enough information to support reliable normalization, technical attribute extraction and price comparison.

## Sources
Use anonymized samples from 2–3 suppliers. Record neutral supplier key (A/B/C), file format, worksheet count, row count and price-list date. Do not commit raw confidential files.

## Audit checklist
- [ ] Product name and article/part number.
- [ ] Manufacturer / brand.
- [ ] Price, currency, VAT inclusion/exclusion and effective date.
- [ ] Package mass and unit.
- [ ] Minimum order quantity and delivery terms.
- [ ] Adhesive class and T/E/F/S properties, if present.
- [ ] Application, substrates, consumption and layer thickness.
- [ ] Technical datasheet references.
- [ ] Duplicate rows and duplicate articles.
- [ ] Missing values, merged cells, unusual headers and inconsistent units.

## Supplier comparison
| Field | Supplier A | Supplier B | Supplier C |
|---|---|---|---|
| Format / worksheets | Pending | Pending | Pending |
| Approx. row count | Pending | Pending | Pending |
| Product name column | Pending | Pending | Pending |
| Article column | Pending | Pending | Pending |
| Price / currency / VAT | Pending | Pending | Pending |
| Package mass / unit | Pending | Pending | Pending |
| Technical properties | Pending | Pending | Pending |
| Consumption / application | Pending | Pending | Pending |
| Datasheet reference | Pending | Pending | Pending |
| Data quality notes | Pending | Pending | Pending |

## Decision questions
1. Are cement-based tile adhesives common enough in the supplied price lists?
2. Are technical attributes present in price lists or only in product names?
3. Which attributes require technical datasheets?
4. Which package units and naming variants occur most often?
5. Can we create a representative labeled set of same/equivalent, not-equivalent and uncertain pairs?

## Privacy
Real supplier files stay local and private. The public repository contains only synthetic data. Remove supplier/customer identifiers and commercially sensitive price details before sharing any sample.
