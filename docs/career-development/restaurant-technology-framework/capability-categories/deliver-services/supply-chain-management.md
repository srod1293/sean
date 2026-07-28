# Supply Chain Management

[Restaurant Technology Framework](../../README.md) / [Deliver Services](README.md)

## Framework Position

- Capability Category: Deliver Services
- Capability: Supply Chain Management

## Faithful Source Transcription

### Capability Description

Back Office Functionality that also overlaps human capitol, physical goods as well as managing resources and assets.

### Associated Tools & Processes

- Forecasting
- Setting up cash and taking cash from night before
- Setting up inventory for both shift & week
- Ordering for next day and week
- Establishing and reconciling credits
- Returns and transfers
- Recording waste
- Setting up inventory
- Menu mix
- Ingredient mix
- Prep set up
- Setting up stores
- Setting up catalog per distributor

The source uses “human capitol.” This is preserved above and normalized to “human capital” below.

## Cleaned Operational Summary

### Purpose

Manage the back-office supply-chain activities that support service delivery and overlap human capital, physical products, resource management, and asset management.

### Operational Activities

- Forecast operational demand and supply requirements.
- Set up cash and account for cash retained from the previous night.
- Establish inventory requirements for each shift and week.
- Place orders for the next day and upcoming week.
- Establish and reconcile supplier or inventory credits.
- Manage returns and transfers.
- Record and analyze waste.
- Set up and maintain inventory records.
- Analyze and manage menu mix.
- Analyze and manage ingredient mix.
- Complete preparation setup activities.
- Configure stores for operational use.
- Set up and maintain distributor-specific catalogs.

## Enterprise Product Mapping: PAR OPS

### Faithful Source Transcription

Source: [PAR OPS™ Back Office](https://partech.com/solutions/back-office-solutions/) (PAR Technology), retrieved 2026-07-27.

#### Inventory Management

"Increase margins and reduce waste by managing inventory, recipes, and food costs across all locations. PAR OPS Inventory restaurant inventory management software equips you to:

- Reduce inventory counts to under 15 minutes per day
- Spend less on food with actual vs. theoretical food costing
- Produce fresher and safer food more quickly"

#### Premium Add-Ons

- "Scan Assist — Scan paper invoices for instant EDI receipts creation."
- "Prep Label Printing — Enhance inventory checks with scannable food expiration labels."

The source capitalizes "PAR OPS™." That form is preserved above.

### Cleaned Product-to-Capability Mapping

| Capability Operational Activity | PAR OPS Coverage |
| --- | --- |
| Setting up inventory for both shift & week | PAR OPS Inventory — daily inventory counts reduced to under 15 minutes |
| Ordering for next day and week / Establishing and reconciling credits | Scan Assist add-on — paper invoice scanning generates instant EDI receipts, supporting reconciliation |
| Recording waste | PAR OPS Inventory — actual vs. theoretical food costing surfaces waste and shrink |
| Prep set up | Prep Label Printing add-on — scannable expiration labels support food-safety prep workflows |
| Menu mix / Ingredient mix | PAR OPS Inventory — recipe- and food-cost management (page does not explicitly name "menu mix" or "ingredient mix" reporting; likely lives in the Reporting & Analytics module, which is outside this capability's current scope) |
| Setting up catalog per distributor | No direct feature identified on the source page — see gap below |

### Capability Gaps & Solution Opportunities

- **Distributor catalog setup**: not evidenced on the PAR OPS Back Office page. Confirm with product/engineering whether this is handled natively, through the 200+ partner-ecosystem integrations mentioned in the FAQ, or represents real whitespace.
- **Loss prevention / delivery revenue recovery**: the PAR OPS FAQ states the platform includes "loss prevention" and "delivery revenue recovery" capabilities, but neither appears in this capability's current Associated Tools & Processes list — candidate additions to the framework if in scope for Supply Chain Management.
- **Menu mix / ingredient mix reporting**: worth validating against the PAR OPS Reporting & Analytics module directly rather than inferring from the Inventory module description above.
