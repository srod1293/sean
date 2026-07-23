# Item Relative Profitability

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Product KPI
- KPI: Item Relative Profitability

## Faithful Source Transcription

### Description

This metric measures the profitability of an Individual Item In comparison to average profitability of all Items.

### How Is It Calculated?

Item Relative Profitability = Item Profitability ÷ (Total Profitability ÷ Total Number of Items)

The source capitalization in “Individual Item,” “In,” and “Items” is preserved above and normalized below.

## Cleaned Operational Interpretation

### Definition

Item Relative Profitability represents the profitability of one qualifying item divided by the average profitability of the qualifying comparison-item population.

### Normalized Calculation

Average Item Profitability = Total Profitability of Included Items ÷ Total Number of Included Items

Item Relative Profitability Index = Profitability of the Specific Item ÷ Average Item Profitability

The source combines these two calculations as:

Item Relative Profitability = Item Profitability ÷ (Total Profitability ÷ Total Number of Items)

### Result Type

The displayed result is dimensionless when Item Profitability and Average Item Profitability use the same monetary or profitability unit.

The source does not state whether the result should be presented as:

- a decimal index;
- a multiple of average;
- a percentage of average; or
- another representation.

When presented as a percentage of average, an implementation could use:

Item Relative Profitability Percentage of Average = Item Relative Profitability Index × 100

This percentage presentation is an implementation option rather than part of the displayed source formula.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- Item Profitability and Total Profitability should use compatible profitability definitions and units.
- Total Number of Items should be a count of the included comparison items.
- The specific item should be evaluated against the same item population and reporting basis used to calculate the average.
- The numerator and denominator should use the same currency, time period, cost basis, and aggregation level.

These are mathematical implications of the source formula. The source does not define the profitability unit.

### Required Definition Decisions

Before implementation, document:

1. what Item Profitability means;
2. what Total Profitability means;
3. which items belong to the comparison population;
4. whether profitability is measured per unit, per item line, per order, or as total profitability during the period;
5. whether each unique item receives equal weight;
6. whether items with no sales are included;
7. how zero and negative profitability are treated;
8. the reporting period; and
9. the included locations, brands, menus, channels, service modes, and currencies.

### Possible Profitability Definitions

The source does not define profitability. Possible implementation approaches may include:

- unit contribution margin;
- total contribution margin;
- gross profit;
- margin-adjusted item revenue;
- item revenue less approved variable costs;
- item-level operating profit; or
- another approved economic measure.

These approaches are not interchangeable. The selected profitability definition should identify all included and excluded revenue and cost components.

### Comparison-Population Considerations

The source refers to the average profitability of all items but does not define “all items.”

Possible comparison populations include:

- all active menu items;
- all items sold during the reporting period;
- all items within the same category;
- all items within the same brand or menu;
- all items at the same location;
- all items offered through the same channel;
- all comparable variants or sizes; or
- an approved peer group.

The selected comparison population can materially change the result and should remain consistent across comparison periods.

### Weighting Considerations

The displayed formula divides Total Profitability by Total Number of Items. This suggests a simple average across the included item population.

A simple average gives each included item one place in the denominator regardless of sales volume, unless Total Profitability and Item Profitability are defined in a way that introduces volume weighting.

Alternative weighted measures could use unit sales, revenue, orders, or another factor, but those would be implementation alternatives rather than the displayed source formula.

### Zero and Negative Average Profitability

Special handling is required when Average Item Profitability is zero or negative.

- If Average Item Profitability is zero, the displayed calculation is undefined.
- If Average Item Profitability is negative, a positive item-profitability value produces a negative index.
- If both the item and average profitability are negative, the index can be positive even though both values indicate negative profitability.
- Values near zero can produce unusually large positive or negative indexes.

The source does not provide exception rules for these cases.

### Operational Considerations

- Maintain approved item identifiers, item hierarchies, recipes, menu versions, price records, and cost records.
- Define whether the KPI is calculated at the menu-item, size, variant, modifier configuration, stock-keeping unit, recipe, or product-family level.
- Establish mappings for comparable items that use different identifiers across locations, brands, channels, menu versions, or systems.
- Define the exact profitability measure used in both the numerator and denominator.
- Ensure Item Profitability is included within Total Profitability when the specific item belongs to the comparison population.
- Define whether profitability is calculated per unit or as a total for the reporting period.
- Do not compare a per-unit numerator with a total-profit denominator average unless the units are intentionally aligned.
- Define whether the comparison population includes active items, sold items, discontinued items, unavailable items, seasonal items, test items, and limited-time offers.
- Define treatment of items with no qualifying sales during the reporting period.
- Define treatment of new items with incomplete history.
- Determine whether variants, sizes, modifiers, add-ons, substitutions, bundles, combos, and catering packages are separate items or components of a parent item.
- Establish allocation rules for revenue, discounts, costs, and profitability associated with bundles and combinations.
- Define the selling-price measure and treatment of discounts, coupons, promotions, loyalty value, employee meals, complimentary items, and manager adjustments.
- Define included cost components, such as ingredients, packaging, direct labor, commissions, payment fees, delivery costs, promotional funding, and other approved variable costs.
- Determine whether costs use standard, theoretical, latest, weighted-average, actual, or another approved method.
- Define treatment of waste, spoilage, yield, recipe variance, substitutions, and portion variance.
- Define treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, and zero-price items.
- Determine whether refunded or reversed profitability is removed, offset, or retained in historical values.
- Define the timestamp and business date used to assign item activity to the reporting period.
- Use consistent time-zone and business-date rules.
- Use consistent location, brand, menu, category, channel, service-mode, ownership, and currency scope.
- Establish foreign-exchange rules where multiple currencies are included.
- Prevent division by zero when no items belong to the comparison population.
- Prevent or separately flag calculations when Average Item Profitability is zero or near zero.
- Define interpretation and exception rules for negative item or average profitability.
- Reconcile item sales with point-of-sale and order-management records.
- Reconcile item profitability inputs with recipe, inventory, procurement, production, payment, and financial records.
- Apply the same item, profitability, cost, weighting, timing, mapping, and scope rules across comparison periods.
- Retain item mappings, profitability definitions, price and cost histories, comparison populations, exception rules, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Compare the profitability of one item with the average profitability of an approved item population.
- Identify items performing above or below the approved profitability benchmark.
- Compare relative profitability across periods, locations, brands, menus, categories, channels, and service modes.
- Support menu engineering, product assortment, pricing, promotion, recipe, sourcing, and cost-management decisions.
- Evaluate whether price, recipe, portion, supplier, discount, or channel changes correspond with changes in relative profitability.
- Provide context for Contribution Margin, Item Popularity, Items Sales Velocity, Item Price Variance, Basket Margin, and Food Cost Variance.
- Identify unusual results requiring product, finance, operational, integration, or data-quality review.

## Interpretation Considerations

When the average profitability denominator is positive:

- an index of `1` indicates that the item equals the average profitability of the included items;
- an index greater than `1` indicates that the item is more profitable than the average;
- an index between `0` and `1` indicates that the item is profitable but below the positive average; and
- a negative index indicates that the item profitability and average profitability have opposite signs.

These statements are direct mathematical implications of the source formula when the denominator is positive and nonzero.

Interpretation becomes less intuitive when the average profitability is zero, near zero, or negative. Those cases should be separately identified rather than evaluated using ordinary above-average and below-average labels.

The result may change because of:

- item-level price or cost changes;
- discounts and promotions;
- product-mix changes;
- comparison-population changes;
- new or discontinued items;
- category or channel scope;
- costing-method changes;
- item mappings;
- refunds and adjustments; or
- changes in profitability definitions.

Relative profitability does not show absolute sales volume. An item can have high relative profitability but low unit sales and limited total financial contribution.

These interpretation statements beyond the displayed formula are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Contribution Margin

Contribution Margin may provide the profitability measure used in the numerator and denominator when the organization adopts that definition.

The source does not explicitly state that Contribution Margin is the required basis for Item Relative Profitability.

If Contribution Margin is used, the implementation should specify whether it uses unit contribution margin or total contribution margin for each item.

## Relationship to Item Popularity

Item Popularity measures the relative sales quantity of an item.

Item Relative Profitability compares the item’s profitability with an average profitability benchmark.

An item may be highly popular but below average in profitability, or relatively unpopular but above average in profitability. Reviewing both measures can provide product-mix context, but the source does not define a required combined score.

## Relationship to Items Sales Velocity

Items Sales Velocity may measure how quickly or frequently an item sells.

Item Relative Profitability measures economic performance relative to an item benchmark.

High sales velocity can increase total profitability even when per-unit profitability is below average. The source does not define whether sales velocity should affect the average or weighting.

## Relationship to Item Price Variance

Item Price Variance may measure differences between actual and expected item prices.

Price variance can affect item profitability, but the source does not define a direct calculation relationship between the KPIs.

## Relationship to Basket Margin

Basket Margin may measure profitability at the order or basket level.

Item Relative Profitability evaluates an individual item against an item-level average. Basket profitability may also depend on item combinations, order-level discounts, fees, and shared-cost allocations.

## Relationship to Food Cost Variance

Food Cost Variance may compare actual or observed food costs with an approved standard.

Changes in food cost can affect Item Profitability and therefore the relative index. The source does not define which food-cost basis should be used.

## Source Notes and Limitations

The source defines Item Relative Profitability as Item Profitability divided by Total Profitability divided by Total Number of Items. It does not define:

- Item Profitability;
- Total Profitability;
- the revenue, cost, margin, or profit components included;
- whether profitability is measured per unit or as a total;
- the comparison-item population;
- whether the specific item is included in Total Profitability and Total Number of Items;
- whether inactive or unsold items are included;
- whether each item is equally weighted;
- treatment of items with zero sales;
- treatment of zero, near-zero, or negative average profitability;
- treatment of negative item profitability;
- the item, category, size, variant, modifier, recipe, or product-family level;
- treatment of bundles, combos, modifiers, substitutions, and add-ons;
- treatment of discounts, promotions, loyalty value, refunds, taxes, tips, fees, and surcharges;
- treatment of cancelled, voided, returned, duplicate, fraudulent, test, employee, complimentary, or zero-price items;
- standard, theoretical, weighted-average, or actual cost treatment;
- the reporting period;
- location, brand, menu, category, channel, service-mode, ownership, or currency scope;
- whether the result is an index, multiple, or percentage of average;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
