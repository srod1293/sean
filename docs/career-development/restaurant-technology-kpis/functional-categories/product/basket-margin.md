# Basket Margin

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Product KPI
- KPI: Basket Margin

## Faithful Source Transcription

### Description

The Basket Margin measures the profitability of popular combinations.

### How Is It Calculated?

Basket Margin = (Price of Basket − Cost of Basket) ÷ Price of Basket

## Cleaned Operational Interpretation

### Definition

Basket Margin represents the proportion of an approved basket-price measure remaining after subtracting the approved basket-cost measure for a qualifying basket or item combination.

### Normalized Calculation

Basket Contribution Margin = Qualifying Basket Price − Qualifying Basket Cost

Basket Margin Ratio = Basket Contribution Margin ÷ Qualifying Basket Price

The source combines these calculations as:

Basket Margin = (Price of Basket − Cost of Basket) ÷ Price of Basket

When presented as a percentage:

Basket Margin Percentage = Basket Margin Ratio × 100

The source does not explicitly state whether the result should be displayed as a decimal ratio or percentage.

### Result Type

When Price of Basket and Cost of Basket use the same currency and basis, the displayed result is dimensionless.

When Basket Price is positive:

- a result of `0` indicates that basket price equals basket cost;
- a positive result indicates that basket price exceeds basket cost;
- a negative result indicates that basket cost exceeds basket price;
- a result of `1` indicates zero basket cost under the displayed formula; and
- a result greater than `1` would ordinarily require a negative basket-cost value or another exceptional input.

These are direct mathematical implications of the source formula.

### Margin Rate Versus Margin Amount

The displayed formula calculates a margin rate because it divides the basket’s price-minus-cost amount by basket price.

The monetary amount is:

Basket Contribution Margin = Price of Basket − Cost of Basket

The rate is:

Basket Margin = Basket Contribution Margin ÷ Price of Basket

These measures answer different questions and should not be treated as interchangeable.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- Price of Basket and Cost of Basket should use the same currency;
- both values should refer to the same basket definition;
- both values should use the same reporting and transaction basis;
- included and excluded taxes, fees, discounts, modifiers, and adjustments should be handled consistently; and
- Price of Basket should be nonzero.

These are mathematical implications of the source formula.

### Required Definition Decisions

Before implementation, document:

1. what constitutes a basket;
2. what constitutes a popular combination;
3. what Price of Basket means;
4. which cost components are included in Cost of Basket;
5. how discounts, promotions, loyalty value, modifiers, bundles, and fees are allocated;
6. whether the KPI is calculated by individual transaction, repeated combination, basket type, or aggregated basket population;
7. which transaction and item statuses qualify;
8. the reporting period; and
9. the included locations, brands, menus, channels, service modes, and currencies.

### Basket Definition Considerations

The source does not define Basket.

Possible implementations include:

- one completed customer order;
- one check or transaction;
- one fulfilled order;
- one paid or settled order;
- one recurring combination of menu items;
- one predefined bundle or combo;
- one market-basket pattern;
- one catering package;
- one customer-session purchase; or
- another approved group of items.

These approaches are not interchangeable.

A transaction-level basket measures the margin of each qualifying order.

A recurring-combination basket measures the margin of a defined combination across multiple orders.

A predefined bundle basket measures the economics of a configured offer.

The approved basket definition should align with the intended use of “popular combinations.”

### Popular-Combination Scope

The source states that Basket Margin measures the profitability of popular combinations but does not define popularity.

Possible implementation approaches include:

- a minimum number of qualifying basket occurrences;
- a minimum share of all qualifying baskets;
- a minimum share of orders containing the combination;
- the highest-frequency combinations;
- the highest-revenue combinations;
- a defined percentage of total basket volume;
- a fixed ranked list;
- a predefined strategic combination list; or
- another approved threshold.

The selected popularity method should be documented, reviewed periodically, and applied consistently across comparison periods.

A basket combination may be defined using:

- exact item identifiers;
- normalized item families;
- item categories;
- required core items with optional additions;
- unordered item sets;
- ordered item sequences;
- quantities;
- modifier configurations;
- channel-specific item mappings; or
- another approved combination rule.

Different combination definitions can materially change which baskets qualify as popular.

### Possible Basket-Price Definitions

The source does not define Price of Basket. Possible implementation approaches include:

- sum of published item prices;
- sum of point-of-sale configured prices;
- gross basket sales before discounts;
- basket selling price after item-level discounts;
- basket selling price after order-level discounts;
- customer-paid merchandise amount;
- net basket revenue after refunds and adjustments;
- tax-inclusive basket price;
- tax-exclusive basket price;
- basket price including modifier and add-on charges;
- basket price excluding delivery, service, or marketplace fees; or
- another approved revenue measure.

These approaches are not interchangeable. The selected measure should be applied consistently across numerator and denominator calculations.

### Possible Basket-Cost Definitions

The source uses the general term Cost of Basket without defining its components.

Possible implementation approaches may include:

- ingredient or food cost;
- packaging cost;
- direct item-level labor;
- basket-level preparation labor;
- delivery-provider commissions;
- marketplace commissions;
- payment-processing fees;
- fulfillment costs;
- promotional funding;
- loyalty redemptions;
- order-specific variable costs;
- allocated shared variable costs; or
- another approved cost measure.

These are implementation options rather than source requirements.

The approved cost definition should identify every included and excluded component and should use the same basket, time, channel, and currency basis as the basket-price measure.

### Discount and Promotion Allocation

Basket-level and item-level discounts can affect Basket Margin.

The implementation should define treatment of:

- item discounts;
- order discounts;
- coupons;
- promotional offers;
- loyalty rewards;
- gift-card promotions;
- employee meals;
- complimentary items;
- manager adjustments;
- delivery promotions;
- marketplace-funded discounts;
- restaurant-funded discounts;
- supplier-funded promotions; and
- refunds or post-transaction credits.

When a discount applies to the whole basket, an allocation method may be required to support item-level reconciliation.

Possible allocation methods include:

- proportional allocation by gross item price;
- proportional allocation by quantity;
- allocation to designated promotional items;
- allocation according to configured promotion rules;
- equal allocation across qualifying items; or
- another approved method.

The source does not provide an allocation rule.

### Bundle, Combo, and Package Treatment

A basket may contain configured bundles, combos, meals, catering packages, or fixed-price offers whose component prices are not directly observable.

Possible approaches include:

- treat the configured offer as one basket;
- allocate bundle revenue to components using standalone prices;
- allocate revenue using approved accounting weights;
- retain the full bundle price at the parent level;
- calculate component costs while retaining parent-level revenue;
- separate bundled and standalone occurrences; or
- use another approved allocation method.

These are implementation options rather than source requirements.

The selected method should prevent duplicate revenue or cost when parent and component records coexist.

### Modifier and Customization Treatment

Modifiers, substitutions, sizes, add-ons, and customizations can change both basket price and basket cost.

The implementation should define whether:

- modifier revenue is included;
- modifier cost is included;
- no-cost modifications change cost;
- substitutions are valued as the ordered item or fulfilled item;
- removed ingredients reduce cost;
- extra portions increase cost;
- customized and standard baskets are compared separately; and
- modifier configurations create distinct basket combinations.

The source does not define these rules.

### Transaction and Status Considerations

The implementation should define which basket events qualify, such as:

- ordered;
- submitted;
- accepted;
- prepared;
- fulfilled;
- delivered;
- paid;
- settled; or
- another approved status.

It should also define treatment of:

- cancelled orders;
- voided transactions;
- refunded or partially refunded baskets;
- returned items;
- chargebacks;
- duplicated transactions;
- fraudulent transactions;
- test or training transactions;
- employee meals;
- complimentary baskets;
- zero-price baskets;
- remakes;
- redeliveries; and
- partially fulfilled orders.

The source does not provide transaction-status rules.

### Zero and Negative Basket Price

Special handling is required when Price of Basket is zero or negative.

- If Price of Basket is zero, the displayed calculation is undefined.
- If Price of Basket is negative, ordinary margin-rate interpretation may be misleading.
- Refund, reversal, chargeback, or adjustment records may produce zero or negative basket-price values.
- Values near zero can produce unusually large positive or negative ratios.

The source does not provide exception rules for these cases.

### Aggregation Considerations

Basket Margin can be aggregated in different ways.

#### Ratio of Totals

Aggregate Basket Margin = (Total Qualifying Basket Price − Total Qualifying Basket Cost) ÷ Total Qualifying Basket Price

This approach weights baskets by price.

#### Average of Individual Basket Margins

Average Basket Margin = Sum of Individual Qualifying Basket Margin Ratios ÷ Number of Qualifying Baskets

This approach gives each basket equal weight regardless of basket price.

These methods can produce different results.

The source does not state whether Basket Margin should be calculated as a ratio of totals, an average of basket-level ratios, or a margin for each defined popular combination.

### Operational Considerations

- Maintain approved basket, order, check, transaction, item, modifier, bundle, promotion, and cost identifiers.
- Define whether the KPI is calculated by individual transaction, exact item combination, normalized combination, bundle, category mix, or another basket level.
- Establish mappings for equivalent items and combinations across locations, brands, channels, menu versions, and systems.
- Define whether item order matters when identifying a combination.
- Define whether repeated quantities create a different basket combination.
- Define whether modifiers, sizes, substitutions, and add-ons create distinct combinations.
- Define whether optional items can be ignored when matching a core popular combination.
- Establish minimum occurrence, volume, revenue, or share thresholds for popular combinations.
- Define the time period over which popularity is evaluated.
- Prevent look-ahead bias when historical popularity classifications are used for trend reporting.
- Define the exact basket-price measure.
- Define the exact basket-cost measure.
- Ensure price and cost use the same currency and basket population.
- Define whether taxes, tips, service charges, delivery charges, marketplace fees, deposits, and surcharges are included.
- Define treatment of item-level and order-level discounts.
- Establish allocation rules for promotions, refunds, loyalty value, fees, and shared costs.
- Establish revenue and cost allocation rules for bundles, combos, catering packages, and fixed-price offers.
- Prevent duplicate revenue and cost when both parent and component records are present.
- Define treatment of modifiers, substitutions, removed ingredients, extra portions, and customizations.
- Determine whether cost uses standard, theoretical, latest, weighted-average, actual, or another approved method.
- Define treatment of yield, trim, waste, spoilage, recipe variance, and portion variance.
- Define treatment of shared ingredients and preparation batches.
- Define whether direct labor, packaging, commissions, payment fees, and fulfillment costs are included.
- Identify the authoritative price and cost source when point-of-sale, order-management, recipe, inventory, procurement, marketplace, payment, and financial systems disagree.
- Define which transaction, item, and fulfillment statuses qualify.
- Determine treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, remade, redelivered, partially fulfilled, and zero-price baskets.
- Determine whether successful replacements create additional basket occurrences.
- Define the timestamp and business date used to assign the basket to the reporting period.
- Use consistent time-zone and business-date rules.
- Use consistent location, brand, menu, market, channel, service-mode, customer-segment, provider, ownership, and currency scope.
- Establish foreign-exchange rules where multiple currencies are included.
- Prevent division by zero when basket price is zero.
- Flag or separately classify negative and near-zero basket prices.
- Define whether aggregation uses a ratio of totals, average of ratios, or combination-level margin.
- Reconcile basket prices with point-of-sale, order-management, marketplace, payment, refund, and financial records.
- Reconcile basket costs with recipe, inventory, procurement, production, labor, packaging, provider, and financial records.
- Apply the same basket, popularity, price, cost, allocation, status, timing, currency, aggregation, and scope rules across comparison periods.
- Retain basket definitions, item mappings, combination mappings, popularity thresholds, price and cost histories, allocations, exclusions, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the margin rate of qualifying baskets or popular item combinations.
- Compare basket profitability across periods, locations, brands, menus, markets, channels, service modes, customer segments, and delivery providers.
- Identify popular combinations with unusually high or low margin rates.
- Support menu engineering, bundle design, pricing, promotion, merchandising, recommendation, upsell, and product-assortment decisions.
- Evaluate whether price, recipe, portion, sourcing, packaging, promotion, commission, or channel changes correspond with basket-margin changes.
- Identify combinations that are popular but economically weak.
- Support basket-level revenue and cost reconciliation.
- Provide context for Contribution Margin, Item Popularity, Item Relative Profitability, Item Sales Velocity, Item Price Variance, Basket Popularity, and Food Cost Variance.
- Identify unexpected changes requiring product, finance, operations, integration, or data-quality review.

## Interpretation Considerations

A higher Basket Margin indicates that a larger share of the approved basket-price measure remains after the approved basket-cost measure.

A lower Basket Margin indicates that a smaller share remains.

A negative Basket Margin indicates that the approved basket cost exceeds the approved basket price.

The result may change because of:

- item mix;
- basket composition;
- price changes;
- discounts and promotions;
- modifier and customization patterns;
- ingredient and packaging costs;
- labor or fulfillment costs;
- delivery and marketplace commissions;
- channel mix;
- location mix;
- bundle allocations;
- refund and adjustment treatment;
- popularity thresholds;
- basket-matching rules;
- cost-method changes; or
- changes in the included basket population.

A high margin rate does not by itself indicate high total contribution. A high-margin basket may occur infrequently or have a low selling price.

A lower margin rate may still generate substantial total contribution when the basket is popular, high-priced, or sold at large volume.

Basket Margin does not by itself establish customer satisfaction, quality, preparation efficiency, strategic value, or overall company profitability.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Contribution Margin

Contribution Margin in the source may represent a unit-level price-minus-cost amount or an average contribution amount per item sold.

Basket Margin uses a basket-level price-minus-cost amount and divides it by basket price.

The measures therefore differ in both aggregation level and result type:

- Contribution Margin may be expressed as a monetary amount; and
- Basket Margin is expressed as a ratio or percentage under the displayed source formula.

An implementation should not compare the values directly without aligning units and definitions.

## Relationship to Basket Popularity

Basket Popularity may measure how frequently a basket or item combination occurs.

Basket Margin measures the margin rate of a qualifying basket or combination.

A popular basket may have a low margin, while a less popular basket may have a high margin.

Reviewing both measures can help distinguish frequently selected combinations from economically strong combinations, but the source does not define a required combined score.

## Relationship to Item Popularity

Item Popularity measures the relative sales quantity of a specified item.

Basket Margin measures the margin rate of a multi-item basket or combination.

A popular item may appear in both high-margin and low-margin baskets. Item-level popularity does not establish basket-level profitability.

## Relationship to Item Relative Profitability

Item Relative Profitability compares one item’s profitability with an average item benchmark.

Basket Margin evaluates the economics of an entire basket or combination.

Basket-level outcomes may differ from item-level outcomes because of discounts, bundles, shared fees, modifier charges, and the mix of items purchased together.

## Relationship to Item Price Variance

Item Price Variance measures the range between the highest and lowest qualifying prices of a specified item under the displayed source formula.

Price variation can affect Basket Margin, especially when basket composition and costs remain unchanged.

The source does not define a direct calculation relationship, and the basket result may also depend on discounts, bundle allocations, modifiers, and channel-specific pricing.

## Relationship to Food Cost Variance

Food Cost Variance may compare observed food cost with an approved standard or expectation.

Changes in food cost can affect Cost of Basket and therefore Basket Margin.

The source does not define whether Basket Margin should use standard, theoretical, or actual cost, so the selected cost basis should be documented.

## Source Notes and Limitations

The source defines Basket Margin as Price of Basket minus Cost of Basket divided by Price of Basket and states that it measures the profitability of popular combinations. It does not define:

- what constitutes a basket;
- what constitutes a popular combination;
- whether popularity is based on frequency, volume, revenue, share, or another threshold;
- whether baskets are individual transactions, repeated item combinations, bundles, or another unit;
- whether item order, quantity, modifiers, or optional additions affect combination identity;
- Price of Basket;
- Cost of Basket;
- included revenue, discount, tax, fee, commission, labor, packaging, fulfillment, and other cost components;
- treatment of modifiers, substitutions, add-ons, bundles, combos, catering packages, and fixed-price offers;
- allocation of basket-level discounts, promotions, refunds, fees, revenue, or shared costs;
- treatment of cancelled, voided, refunded, returned, duplicate, fraudulent, test, employee, complimentary, remade, redelivered, partially fulfilled, or zero-price baskets;
- treatment of zero, near-zero, or negative basket prices;
- whether the result is a ratio or percentage;
- whether aggregation uses a ratio of totals, average of basket-level ratios, or combination-level calculation;
- whether cost is standard, theoretical, weighted-average, latest, or actual;
- the reporting period;
- location, brand, menu, market, channel, service-mode, customer-segment, provider, ownership, or currency scope;
- foreign-exchange rules;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
