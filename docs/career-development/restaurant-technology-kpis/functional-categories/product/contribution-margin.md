# Contribution Margin

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Independent — From Survival to Stability
- Source Label: Independent Level Product KPI
- KPI: Contribution Margin

## Faithful Source Transcription

### Description

The Contribution Margin Is the menu price minus the cost.

### How Is It Calculated?

Contribution Margin = Total Contribution Margin ÷ Total Number of Items Sold

The source capitalization in “Is” is preserved above and normalized below.

## Source Concept Difference

The source description and displayed calculation represent related but distinct measures.

### Description-Based Measure

Unit Contribution Margin = Menu Price − Cost

This represents the contribution margin associated with one menu item under the source description.

### Displayed Calculation

Average Contribution Margin per Item Sold = Total Contribution Margin ÷ Total Number of Items Sold

This represents an average contribution margin across the qualifying items sold.

The source labels both measures “Contribution Margin” and does not explain which should be treated as the primary KPI.

## Cleaned Operational Interpretation

### Source-Aligned Definition

Contribution Margin represents the amount remaining after subtracting the approved item cost from the approved menu price or selling-price measure.

When the displayed source calculation is used, the result represents average contribution margin per qualifying item sold during a defined reporting period.

### Normalized Calculations

Unit Contribution Margin = Approved Selling Price per Item − Approved Cost per Item

Average Contribution Margin per Item Sold = Total Contribution Margin for Qualifying Items Sold ÷ Total Number of Qualifying Items Sold

One possible implementation of Total Contribution Margin is:

Total Contribution Margin = Sum of Unit Contribution Margin × Quantity Sold

This total calculation is an implementation option rather than a formula explicitly supplied by the source.

### Unit Compatibility Requirement

For the subtraction and division to be mathematically meaningful:

- Menu Price and Cost should use the same currency and unit basis.
- Total Contribution Margin should be a monetary amount.
- Total Number of Items Sold should be a unit count.
- The displayed average should therefore produce currency per item sold.

These are mathematical implications of the source statements. The source does not explicitly define the units.

### Required Definition Decisions

Before implementation, document:

1. whether the KPI reports unit contribution margin, average contribution margin per item sold, or both;
2. what qualifies as Menu Price;
3. which costs are included;
4. what qualifies as an item sold;
5. how discounts, promotions, modifiers, substitutions, bundles, and combos are treated;
6. how refunds, voids, cancellations, and waste are treated;
7. the reporting period; and
8. the included locations, brands, channels, service modes, and currencies.

### Possible Price Definitions

The following are implementation options rather than source requirements:

- Published menu price
- Point-of-sale base price
- Actual selling price before discounts
- Actual selling price after discounts
- Customer-paid item revenue
- Net item revenue after refunds and adjustments
- Channel-specific selling price

Different price definitions produce different contribution-margin results and should not be treated as interchangeable.

### Possible Cost Definitions

The source uses the general term “cost” without defining its components. Possible implementations may include:

- Food or ingredient cost
- Packaging cost
- Direct item-level labor
- Channel commissions
- Payment-processing fees
- Delivery or fulfillment cost
- Promotional funding
- Other approved variable costs

These are implementation options rather than source requirements. The approved measure should identify each included and excluded cost component.

### Operational Considerations

- Maintain approved item, recipe, menu, and cost identifiers.
- Define the item level used for reporting, such as menu item, size, variant, modifier configuration, bundle, or stock-keeping unit.
- Define whether Menu Price is standard, location-specific, channel-specific, time-specific, or transaction-specific.
- Determine whether taxes, tips, service charges, delivery charges, and other fees are included in price or revenue.
- Define treatment of discounts, coupons, promotions, loyalty value, employee meals, complimentary items, and manager adjustments.
- Define how modifiers, add-ons, substitutions, upcharges, and removed ingredients affect price and cost.
- Establish allocation rules for bundles, combos, meals, catering packages, and other multi-item offers.
- Define how shared ingredients, yield, trim, waste, spoilage, and recipe variance affect item cost.
- Determine whether cost uses standard, theoretical, latest, weighted-average, actual, or another approved costing method.
- Define the effective date used for price and cost records.
- Determine how price or cost changes during the reporting period are treated.
- Define which transaction and item statuses qualify as sold.
- Define treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, and zero-price items.
- Determine whether quantities are counted by item line, unit quantity, portion, serving, weight, or another approved unit.
- Prevent division by zero when no qualifying items are sold.
- Use consistent currency and foreign-exchange rules.
- Reconcile item quantities and selling values with point-of-sale and order-management records.
- Reconcile item costs with recipe, inventory, procurement, production, and financial records.
- Apply the same price, cost, quantity, timing, item, and scope rules across comparison periods.
- Retain price histories, cost histories, item mappings, allocation rules, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Estimate the amount contributed by menu-item sales after approved item costs.
- Compare margin performance across items, categories, locations, brands, channels, service modes, and periods.
- Support menu engineering, pricing, promotion, recipe, portion, sourcing, and product-mix decisions.
- Identify items with unusually high or low unit or average contribution margin.
- Evaluate whether price or cost changes correspond with contribution-margin changes.
- Provide context for Item Popularity, Item Relative Profitability, Items Sales Velocity, Item Price Variance, Basket Margin, and Food Cost Variance.
- Support investigation of unexpected price, cost, quantity, or margin changes.

## Interpretation Considerations

For an item-level calculation, a higher Contribution Margin indicates a larger difference between the approved selling price and approved cost. A lower value indicates a smaller difference.

For the displayed source calculation, a higher result indicates greater average contribution margin per qualifying item sold.

The average can change because of:

- item-level price changes;
- item-level cost changes;
- discounts or promotions;
- product-mix shifts;
- channel mix;
- modifier and bundle treatment;
- transaction adjustments; or
- changes in the included item population.

A positive contribution margin does not by itself establish overall profitability because the source does not include fixed costs, overhead, corporate expenses, or every possible operating cost.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Item Popularity

Item Popularity may indicate how frequently or broadly an item is selected.

Contribution Margin indicates the monetary amount remaining after approved item costs.

A popular item may have a low contribution margin, while a less popular item may have a high contribution margin. The source does not define how the KPIs should be combined.

## Relationship to Item Relative Profitability

Item Relative Profitability may compare an item’s economic performance with other items or a benchmark.

Contribution Margin can provide an input to that comparison, but the source does not define Item Relative Profitability on this page or state that Contribution Margin is its required basis.

## Relationship to Basket Margin

Basket Margin may evaluate margin at the order or basket level.

Contribution Margin evaluates an item-level difference or an average across items sold. Basket-level calculations may require allocation rules for discounts, fees, bundles, and shared costs that are not defined by the source.

## Relationship to Food Cost Variance

Food Cost Variance may compare actual or observed food cost with an approved standard or expectation.

Contribution Margin uses an approved cost value but does not identify whether that value should be standard, theoretical, or actual. Cost variance can therefore affect contribution-margin interpretation when actual and standard costs differ.

## Source Notes and Limitations

The source defines Contribution Margin as menu price minus cost and also calculates it as Total Contribution Margin divided by Total Number of Items Sold. It does not define:

- whether the primary KPI is unit contribution margin or average contribution margin per item sold;
- Menu Price;
- Cost;
- Total Contribution Margin;
- what qualifies as an item sold;
- the item, variant, modifier, bundle, or category level;
- standard versus actual selling price;
- standard, theoretical, latest, average, or actual cost;
- included ingredient, packaging, labor, commission, payment, fulfillment, or other cost components;
- treatment of discounts, promotions, loyalty value, taxes, tips, fees, or surcharges;
- treatment of modifiers, substitutions, add-ons, bundles, or combos;
- treatment of cancelled, voided, refunded, returned, test, duplicate, fraudulent, employee, complimentary, or zero-price items;
- quantity-measurement rules;
- the reporting period;
- location, brand, channel, service-mode, or currency scope;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
