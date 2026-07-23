# Item Price Variance

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Product KPI
- KPI: Item Price Variance

## Faithful Source Transcription

### Description

The Item price variance tracks changes In price over time.

### How Is It Calculated?

Item Price Variance = Item’s Highest Price − Item’s Lowest Price

The source capitalization in “Item” and “In” is preserved above and normalized below.

## Source Calculation Classification

Although the source calls the KPI Item Price Variance, the displayed formula calculates the range between the highest and lowest included item prices.

In statistical terminology, variance ordinarily requires comparison with a mean and squared deviations. The source does not provide that type of calculation.

The source-aligned operational interpretation therefore preserves the displayed highest-minus-lowest calculation and treats the result as a price range. It does not replace the source formula with a statistical-variance formula.

## Cleaned Operational Interpretation

### Definition

Item Price Variance represents the monetary difference between the highest and lowest qualifying prices observed for a specified item within an approved comparison population and reporting period.

### Normalized Calculation

Item Price Variance = Highest Qualifying Price of the Specified Item − Lowest Qualifying Price of the Specified Item

A clearer descriptive label for the same displayed calculation is:

Item Price Range = Highest Qualifying Item Price − Lowest Qualifying Item Price

The source title remains Item Price Variance.

### Result Type

When the highest and lowest prices use the same currency and item basis, the result is a monetary amount.

Under a valid maximum-minus-minimum calculation:

- a result of `0` indicates that all included qualifying prices are equal;
- a positive result indicates a difference between the highest and lowest included prices; and
- a negative result should not occur.

A negative result would indicate reversed inputs, inconsistent definitions, currency problems, or another data-quality issue.

### Source Description and Formula Difference

The description states that the KPI tracks changes in price over time.

The displayed formula does not directly measure:

- the number of price changes;
- the direction of each change;
- the sequence of changes;
- the duration at each price;
- the average or median price;
- the most common price;
- volatility around a mean;
- the difference from a standard price; or
- the financial effect of each change.

Two items can have the same highest and lowest prices while having very different price histories.

The formula should therefore be interpreted as the magnitude of the observed price range, not as a complete price-change history.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- the highest and lowest values should use the same currency;
- both values should refer to the same item definition;
- both values should use the same price basis;
- both values should come from the same approved comparison population; and
- taxes, fees, discounts, modifiers, and other components should be handled consistently.

These are mathematical implications of the source formula.

### Required Definition Decisions

Before implementation, document:

1. what identifies the specified item;
2. what qualifies as an item price;
3. whether price means listed, configured, ordered, realized, paid, or net price;
4. whether discounts, promotions, modifiers, taxes, fees, and refunds are included;
5. which observations belong to the highest-and-lowest comparison population;
6. whether locations, channels, service modes, menus, variants, and customer groups are combined;
7. how erroneous or exceptional prices are treated;
8. the reporting period; and
9. the currency and foreign-exchange rules.

### Possible Price Definitions

The source does not define Item Price. Possible implementation approaches include:

- published menu price;
- point-of-sale configured base price;
- channel-specific listed price;
- location-specific listed price;
- actual item selling price before discounts;
- actual item selling price after discounts;
- customer-paid item amount;
- net item revenue after refunds and adjustments;
- item price including modifier charges;
- item price excluding modifier charges;
- tax-inclusive price;
- tax-exclusive price; or
- another approved price measure.

These approaches are not interchangeable. The selected definition should be applied consistently to both the highest and lowest values.

### Listed Price Versus Realized Price

A listed-price range measures differences in configured or published prices.

A realized-price range measures differences in actual transaction prices and may reflect:

- discounts;
- promotions;
- coupons;
- loyalty value;
- employee or complimentary pricing;
- modifier charges;
- substitutions;
- order-level allocations;
- channel markups;
- refunds; or
- manual adjustments.

The source does not state which concept is intended.

When both concepts are important, they should be reported separately rather than combined without explanation.

### Comparison-Population Considerations

The source states that price changes are tracked over time but does not define the population from which the highest and lowest values are selected.

Possible comparison populations include:

- one item at one location over time;
- one item across multiple locations at one point in time;
- one item across locations and time;
- one item across sales channels;
- one item across service modes;
- one item across menu versions;
- one item across customer segments;
- one item across markets or regions; or
- an approved combination of these dimensions.

A range across locations measures geographic or operational price dispersion.

A range over time measures temporal price dispersion.

A range across channels measures channel price dispersion.

Those meanings should not be treated as interchangeable.

### Item-Identity Considerations

The implementation should define whether the compared observations represent the same:

- menu item;
- item size;
- portion;
- variant;
- recipe;
- stock-keeping unit;
- modifier configuration;
- bundle component;
- channel listing; or
- product family.

Combining materially different configurations can create a large range that reflects product differences rather than price changes.

### Modifier and Customization Treatment

Modifiers and customizations may change the realized price of an item.

Possible approaches include:

- compare base item prices only;
- include all modifier and add-on charges;
- compare standardized configurations;
- separate standard and customized item orders;
- calculate ranges by modifier configuration; or
- allocate modifier value according to an approved rule.

The selected approach should align with the intended business question.

### Bundle and Combo Treatment

Items sold in bundles, combos, meals, catering packages, or fixed-price offers may not have an explicit standalone transaction price.

Possible approaches include:

- exclude bundled item occurrences;
- use the configured standalone price;
- allocate bundle revenue to components;
- use an approved accounting allocation;
- treat the bundle as a separate item; or
- report bundled and standalone prices separately.

These are implementation options rather than source requirements.

### Time and Effective-Date Considerations

The source states that the KPI tracks changes over time.

The implementation should define:

- the reporting-period start and end;
- the price-effective timestamp;
- whether prices are observed when configured, published, ordered, fulfilled, paid, or settled;
- how future-dated price changes are treated;
- how retroactive corrections are treated;
- how overlapping price records are resolved;
- how temporary promotions are handled;
- how partial days or periods are handled; and
- whether the highest and lowest prices must each have a minimum duration or transaction count.

A one-time erroneous or exceptional transaction can otherwise determine the entire range.

### Outlier and Data-Quality Considerations

Because the calculation uses only the maximum and minimum observations, it is highly sensitive to extreme values.

Potential exceptional observations include:

- zero-price items;
- complimentary items;
- employee meals;
- test transactions;
- training transactions;
- manual overrides;
- data-entry errors;
- placeholder prices;
- incorrectly allocated bundle prices;
- extreme modifier configurations;
- partial refunds;
- duplicate reversals;
- currency-conversion errors; and
- system-migration anomalies.

The source does not provide outlier or exception rules.

Any exclusion rule should be documented and applied consistently rather than used selectively to produce a preferred result.

### Operational Considerations

- Maintain approved item identifiers, item hierarchies, menu versions, price records, effective dates, and currency mappings.
- Define whether the KPI is calculated at the menu-item, size, variant, recipe, stock-keeping unit, product-family, or category level.
- Establish mappings for equivalent items using different identifiers across locations, brands, channels, menu versions, and systems.
- Confirm that the highest and lowest values refer to comparable item configurations.
- Define the authoritative price source when menu-management, point-of-sale, marketplace, order-management, payment, and financial systems disagree.
- Define whether configured, published, ordered, fulfilled, paid, or settled price controls.
- Define treatment of location-specific, channel-specific, daypart-specific, customer-specific, and service-mode-specific pricing.
- Define whether dynamic, demand-based, event-based, or personalized prices are included.
- Define treatment of limited-time offers and temporary promotions.
- Define whether discounts, coupons, loyalty value, gift-card value, employee meals, complimentary items, and manager adjustments affect the price measure.
- Define treatment of order-level discounts and their allocation to item lines.
- Define treatment of modifier charges, add-ons, substitutions, size changes, and customization-specific prices.
- Establish allocation rules for bundles, combos, meals, catering packages, and fixed-price menus.
- Define whether taxes, tips, service charges, delivery charges, marketplace fees, and other surcharges are included.
- Define treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, and zero-price items.
- Determine whether refunded prices are removed, offset, or retained in the observed population.
- Define treatment of negative item amounts and reversal transactions.
- Define minimum observation-count or duration requirements for a price to qualify as the highest or lowest.
- Establish rules for outliers, manual overrides, data-entry errors, and system anomalies.
- Record all excluded observations and exclusion reasons.
- Define the timestamp used to assign each price observation to the reporting period.
- Use consistent time-zone and business-date rules.
- Use consistent location, brand, menu, category, channel, service-mode, market, customer-segment, and ownership scope.
- Use consistent currency and foreign-exchange rules.
- Determine whether foreign-currency values are converted using transaction-date, settlement-date, period-average, period-end, or another approved exchange rate.
- Prevent comparison of nominal prices across long periods without documenting whether inflation or major currency changes affect interpretation.
- Verify that Highest Price is greater than or equal to Lowest Price.
- Reconcile configured prices with menu-management and point-of-sale records.
- Reconcile realized prices with order, payment, refund, marketplace, and financial records.
- Apply the same item, price, discount, allocation, timing, exception, currency, and scope rules across comparison periods.
- Retain item mappings, price histories, effective dates, promotion records, allocations, exclusions, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the observed price range of a specified item.
- Compare price dispersion across periods, locations, brands, menus, markets, channels, and service modes.
- Identify items with unusually large or small price ranges.
- Support pricing-governance, menu-management, channel-pricing, promotion, franchise, and market-positioning reviews.
- Identify unexpected configured or realized prices requiring investigation.
- Evaluate whether pricing, promotion, channel, location, or menu changes correspond with changes in the observed range.
- Support reconciliation of price records across menu-management, point-of-sale, marketplace, order-management, and payment systems.
- Provide context for Contribution Margin, Item Relative Profitability, Item Sales Velocity, Item Popularity, and Customization Frequency.
- Identify data-quality issues involving item mappings, price overrides, bundle allocations, discounts, refunds, or currencies.

## Interpretation Considerations

A higher Item Price Variance result under the displayed formula indicates a larger difference between the highest and lowest qualifying included prices.

A lower result indicates a smaller difference.

A result of `0` indicates no observed difference among qualifying prices, but it does not prove that the price has never changed outside the selected period or comparison population.

The result may change because of:

- permanent price changes;
- temporary promotions;
- discounts and coupons;
- location or market differences;
- channel markups;
- modifier configurations;
- bundle allocations;
- menu-version changes;
- customer-specific pricing;
- refunds and adjustments;
- currency conversion;
- outliers;
- item mappings; or
- changes in the included comparison population.

A large range does not indicate whether prices generally increased or decreased.

A small range does not indicate that the current price is appropriate, profitable, competitive, or correctly configured.

The range uses only two observations and does not indicate how frequently each price occurred. A price seen once can determine the same range as a price used for most transactions.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Supplementary Price-Change Measures

Because the source description refers to changes over time, operational analysis may also consider:

- current price minus prior price;
- percentage price change;
- number of price changes;
- average realized price;
- median realized price;
- most common price;
- time spent at each price;
- transaction volume at each price;
- standard deviation of price;
- price difference from an approved standard;
- price difference across locations or channels; and
- revenue or margin effect of price changes.

These are supplementary implementation options and are not part of the displayed source formula.

## Relationship to Contribution Margin

Contribution Margin compares an approved selling-price measure with an approved item-cost measure.

Item Price Variance measures the range between the highest and lowest qualifying item prices under the displayed formula.

Price changes can affect contribution margin when costs and other factors remain unchanged, but the source does not define a direct combined formula.

## Relationship to Item Relative Profitability

Item Relative Profitability compares an item’s profitability with the average profitability of an approved item population.

Item Price Variance measures price dispersion rather than profitability.

A large price range may affect profitability, but the outcome also depends on sales volume, discounts, costs, product mix, and the frequency with which each price occurs.

## Relationship to Item Sales Velocity

Item Sales Velocity measures qualifying item units sold per approved unit of time.

Item Price Variance measures the difference between the highest and lowest included prices.

Reviewing price history alongside sales velocity may help evaluate whether demand changed after pricing changes, but the range alone does not identify the timing or direction of those changes.

## Relationship to Item Popularity

Item Popularity measures the specified item’s share of included item sales.

Item Price Variance measures the observed price range.

Popularity may change after a price change, but the source does not define a causal relationship or combined calculation.

## Relationship to Customization Frequency

Customization Frequency measures customization requests per qualifying item order under the displayed source formula.

Paid modifiers, substitutions, sizes, and add-ons can increase the realized item price and widen its observed range.

The implementation should distinguish base-price changes from configuration-driven price differences when that distinction is important.

## Source Notes and Limitations

The source defines Item Price Variance as Item’s Highest Price minus Item’s Lowest Price and states that it tracks changes in price over time. It does not define:

- what identifies the item;
- what qualifies as Item Price;
- whether price is listed, configured, ordered, realized, paid, settled, gross, or net;
- whether the formula is intended as a range rather than statistical variance;
- the comparison population used to select the highest and lowest values;
- whether the comparison is over time, across locations, across channels, or across another dimension;
- treatment of sizes, variants, recipes, modifiers, substitutions, add-ons, bundles, combos, and catering packages;
- treatment of discounts, promotions, coupons, loyalty value, taxes, tips, fees, and surcharges;
- treatment of cancelled, voided, refunded, returned, duplicate, fraudulent, test, employee, complimentary, or zero-price items;
- treatment of manual overrides, erroneous prices, outliers, or exceptional transactions;
- minimum observation-count or duration requirements;
- whether temporary promotional prices are included;
- whether the result should be reported in currency or another form;
- the reporting period;
- location, brand, menu, market, channel, service-mode, customer-segment, or ownership scope;
- currency and foreign-exchange rules;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
