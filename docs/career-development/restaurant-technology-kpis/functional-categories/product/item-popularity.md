# Item Popularity

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Independent — From Survival to Stability
- Source Label: Independent Level Product KPI
- KPI: Item Popularity

## Faithful Source Transcription

### Description

The Item Popularity measures the number of sales of an Individual Item In comparison to the sales of all other Items.

### How Is It Calculated?

Item Popularity = Total Number of Specific Item Sold ÷ Total Number of Items Sold

The source capitalization in “Individual Item,” “In,” and “Items” is preserved above and normalized below.

## Source Concept Difference

The source description refers to the number of sales of an individual item, while the displayed calculation refers to the number of items sold.

Those concepts may differ:

- a sale may mean a transaction, check, order, or item-line occurrence;
- an item sold may mean unit quantity; and
- one sale may contain more than one unit of the same item.

The source does not identify which counting unit takes precedence.

## Cleaned Operational Interpretation

### Source-Aligned Definition

Item Popularity represents the share of all qualifying item units sold that is attributable to one specific qualifying item during a defined reporting period.

### Normalized Calculation

Item Popularity Ratio = Total Qualifying Units of the Specific Item Sold ÷ Total Qualifying Units of All Items Sold

When presented as a percentage:

Item Popularity Percentage = Item Popularity Ratio × 100

The source does not explicitly state whether the result should be displayed as a decimal ratio or percentage.

### Alternative Transaction-Based Interpretation

When the organization intends “number of sales” to mean orders containing the item, an alternative measure could be:

Item Order Penetration = Number of Qualifying Orders Containing the Specific Item ÷ Total Number of Qualifying Orders

This is an implementation option rather than the displayed source formula. Unit share and order penetration should not be treated as interchangeable.

### Denominator Alignment

For the displayed item-share calculation, the numerator should be a subset of the denominator under the same:

- reporting period;
- item-status rules;
- quantity definition;
- menu-item level;
- location, brand, channel, and service-mode scope; and
- treatment of modifiers, bundles, refunds, voids, and adjustments.

The denominator should include the specific item represented in the numerator unless an alternative comparison basis is intentionally documented.

### Required Definition Decisions

Before implementation, document:

1. whether popularity is based on unit quantity, item-line occurrences, orders containing the item, or another measure;
2. what identifies the specific item;
3. which items are included in the denominator;
4. how variants, sizes, modifiers, bundles, and combos are treated;
5. which transaction and item statuses qualify;
6. how refunds, voids, cancellations, complimentary items, and zero-price items are treated;
7. the reporting period; and
8. the included locations, brands, menus, channels, and service modes.

### Possible Counting Units

The following are implementation options rather than source requirements:

- Unit quantity sold
- Item-line occurrences
- Orders containing the item
- Checks containing the item
- Portions or servings
- Weight or volume
- Another approved unit of sale

The numerator and denominator should use the same counting unit.

### Operational Considerations

- Maintain approved menu-item identifiers and item hierarchies.
- Define whether the KPI is calculated at the menu-item, size, variant, modifier configuration, stock-keeping unit, recipe, or product-family level.
- Establish mappings for equivalent items that use different identifiers across locations, brands, channels, menu versions, or point-of-sale systems.
- Define whether child items, modifiers, add-ons, sides, substitutions, and removed ingredients are included as items sold.
- Determine whether an item sold as part of a bundle, combo, meal, catering package, or fixed-price menu counts separately.
- Establish allocation and counting rules for bundles containing multiple units of the same item.
- Define whether the denominator includes food, beverages, retail items, gift cards, fees, deposits, service charges, and other non-menu lines.
- Define which order, transaction, and item statuses qualify as sold.
- Determine treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, and zero-price items.
- Define whether a refunded item remains in the historical unit count or is removed or offset.
- Determine whether quantity reflects ordered, submitted, prepared, fulfilled, served, paid, or settled units.
- Define treatment of fractional quantities, weighted items, shared items, and split portions.
- Define how substitutions and out-of-stock replacements are attributed.
- Determine whether repeated units of the same item within one order count individually.
- Use the same reporting period for the numerator and denominator.
- Define the timestamp used to assign the item sale to the reporting period.
- Use consistent time-zone and business-date rules.
- Use consistent location, brand, menu, channel, service-mode, and ownership scope.
- Prevent division by zero when no qualifying items are sold.
- Reconcile item quantities with point-of-sale, order-management, kitchen, fulfillment, and financial records.
- Apply the same item, quantity, status, timing, mapping, and scope rules across comparison periods.
- Retain item mappings, menu versions, quantity rules, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the share of qualifying item units represented by a specific item.
- Compare item popularity across periods, locations, brands, menus, channels, service modes, and customer segments.
- Identify high- and low-volume menu items.
- Support menu design, product assortment, promotion, inventory, purchasing, production, and forecasting decisions.
- Evaluate whether pricing, placement, availability, promotion, or recipe changes correspond with popularity changes.
- Provide context for Contribution Margin, Item Relative Profitability, Items Sales Velocity, Item Deliverability, Item Quality, Item Price Variance, and Basket Popularity.
- Identify unexpected changes requiring product, operational, integration, or data-quality review.

## Interpretation Considerations

A higher Item Popularity result indicates that the specific item represents a greater share of the included item units sold. A lower result indicates a smaller share.

The result is a relative share rather than an absolute sales-volume measure. An item’s popularity ratio can decrease even when its unit sales increase if total item sales grow more quickly.

The result may change because of:

- item availability;
- menu placement;
- pricing;
- promotions;
- seasonality;
- location or channel mix;
- substitutions;
- product launches or retirements;
- changes in denominator scope;
- item-identifier mappings; or
- transaction-status and quantity rules.

Popularity does not by itself establish profitability, customer satisfaction, quality, operational ease, or strategic importance.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Contribution Margin

Item Popularity measures the relative sales quantity of an item under the displayed source formula.

Contribution Margin measures the difference between approved selling price and approved cost, or an average contribution margin across items sold under its displayed formula.

A popular item may have a low contribution margin, while a less popular item may have a high contribution margin. The source does not define a required method for combining these measures.

## Relationship to Items Sales Velocity

Item Popularity measures an item’s share of all included item units sold.

Items Sales Velocity may measure how quickly or how frequently an item sells over time.

An item can maintain the same popularity share while total sales velocity rises or falls. The source does not define Items Sales Velocity on this page.

## Relationship to Basket Popularity

Item Popularity evaluates one item relative to all included items sold.

Basket Popularity may evaluate combinations of items or order-level groupings.

An item may be popular individually without belonging to the most common basket combinations, and a popular basket may contain items with different individual popularity levels.

## Source Notes and Limitations

The source defines Item Popularity as the number of sales of an individual item compared with sales of all other items and calculates it as the number of a specific item sold divided by the total number of items sold. It does not define:

- whether the KPI counts units, item lines, orders, checks, portions, weight, or another measure;
- the difference between a sale and an item sold;
- whether the result is a ratio or percentage;
- what identifies the specific item;
- which items are included in the denominator;
- whether the denominator includes the specific item;
- the menu-item, variant, size, modifier, recipe, or product-family level;
- treatment of modifiers, add-ons, substitutions, bundles, combos, and catering packages;
- treatment of cancelled, voided, refunded, returned, duplicate, fraudulent, test, employee, complimentary, or zero-price items;
- treatment of fractional quantities or weighted items;
- item mappings across locations, brands, channels, menu versions, or systems;
- the reporting period;
- location, brand, menu, channel, service-mode, or ownership scope;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
