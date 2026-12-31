# korea-erp-utils (Python & Node.js)

Zero-dependency utilities for integrating global ERPs (**NetSuite, SAP Business One, Odoo, Dynamics 365, Shopify Plus**) with South Korean statutory systems:

- **`validate_brn` / `validateBRN`**: Official Korean National Tax Service (NTS) 10-digit Business Registration Number (사업자등록번호) checksum validator.
- **`parse_gs1_udi` / `parseGS1UDI`**: Korean MFDS UDI GS1-128 parser (`(01)` GTIN, `(17)` Expiry, `(10)` Lot, `(21)` Serial).
- **`etax_deadline`**: Korean VAT Act e-Tax Invoice (전자세금계산서) statutory 10th-of-following-month deadline calculator.
- **`calculate_severance_krw`**: South Korea Labor Standards Act statutory severance pay (퇴직금) estimator.

## Architecture Guides & Pricing Benchmarks
- **24 Global ERP × Korea Integration Blueprints**: https://en.anyeong-soft.com/integrations/
- **79-Quote South Korea Custom ERP & WMS Open Pricing Dataset (CSV/JSON)**: https://en.anyeong-soft.com/datasets/korea-erp-pricing-2026
- **3-Year ERP/WMS ROI & CFO/Ringi Brief Calculator**: https://en.anyeong-soft.com/tools/erp-wms-roi-calculator

Maintained by **Anyeong Soft** (Songdo, Incheon, South Korea · MIT License).
