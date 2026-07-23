# Basket Popularity

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Product KPI
- KPI: Basket Popularity

## Faithful Source Transcription

### Description

Tracks the most popular Item combinations.

### How Is It Calculated?

Basket Popularity = Total number of time basket is ordered over give period of time

The source capitalization in “Item” and the wording “number of time” and “give period” are preserved above and normalized below.

## Source Calculation Classification

The displayed calculation is a count of how many times a basket is ordered during a defined period.

It does not include:

- a denominator;
- a percentage calculation;
- a time-normalized rate;
- a comparison with other baskets;
- a rank; or
- a minimum threshold for popularity.

A basket with the highest qualifying count may be described as the most popular within the approved comparison population, but that conclusion requires comparison across basket combinations. The displayed formula by itself returns only the count for one basket.

## Cleaned Operational Interpretation

### Definition

Basket Popularity represents the number of qualifying occurrences of a defined basket or item combination during an approved reporting period.

### Normalized Calculation

Basket Popularity Count = Total Number of Qualifying Orders Containing the Defined Basket Combination During the Reporting Period

The source does not define whether a basket means an entire order, an exact item combination, a recurring subset of items, a configured bundle, or another grouping.

### Result Type

The displayed result is a count.

A higher count indicates that the defined basket combination occurred more often during the approved reporting period. A lower count indicates fewer qualifying occurrences.

The result should not automatically be interpreted as:

- percentage of all baskets;
- orders per day;
- customer penetration;
- repeat-customer behavior;
- revenue contribution;
- profitability;
- statistical significance; or
- most-popular rank.

Those interpretations require additional calculations or definitions not supplied by the source.

### Required Definition Decisions

Before implementation, document:

1. what constitutes a basket;
2. how a basket combination is identified;
3. whether the combination must match exactly or may appear as a subset of a larger order;
4. whether item order, quantity, size, variant, modifiers, and substitutions affect combination identity;
5. what qualifies as an ordered basket;
6. which transaction and item statuses qualify;
7. how duplicate, cancelled, voided, refunded, remade, and partially fulfilled orders are treated;
8. the reporting period; and
9. the included locations, brands, menus, channels, service modes, customer groups, and currencies.

### Basket Definition Considerations

The source does not define Basket.

Possible implementations include:

- one customer order;
- one check or transaction;
- one paid or settled transaction;
- one fulfilled order;
- one exact combination of menu items;
- one recurring subset of items within a larger order;
- one predefined combo or bundle;
- one catering package;
- one customer-session purchase;
- one category-level combination; or
- another approved item grouping.

These definitions are not interchangeable.

A transaction-level basket treats every qualifying order as its own basket.

A combination-level basket groups orders containing the same defined set of items.

A predefined-offer basket tracks a configured combo, bundle, or package.

The selected definition should align with the intended use of “Item combinations.”

### Exact-Match Versus Contained-Combination Rules

A combination can be counted in different ways.

#### Exact Basket Match

The order qualifies only when its included items and quantities exactly match the defined basket combination.

#### Contained Combination

The order qualifies when it contains the defined combination, even when additional items are present.

#### Core Combination

The order qualifies when it contains required core items, while approved optional items may vary.

#### Category Combination

The order qualifies based on item categories rather than exact item identifiers.

These methods can produce materially different counts.

For example, a defined burger-and-fries combination may or may not count an order containing burger, fries, and a beverage depending on the matching rule.

### Item Order and Sequence

The source does not state whether item sequence matters.

For most customer-order analysis, the combination of Item A and Item B would ordinarily be treated the same as Item B and Item A. However, ordered sequences may be relevant when the source data reflects:

- purchasing sequence;
- course sequence;
- recommendation sequence;
- add-on sequence;
- digital-cart progression; or
- another approved behavioral model.

The implementation should explicitly define whether basket combinations are treated as unordered sets, ordered sequences, or another structure.

### Quantity Treatment

Repeated quantities can change basket identity.

Possible approaches include:

- ignore quantity and track only item presence;
- require exact quantities;
- group quantities into approved bands;
- track each quantity pattern separately;
- treat repeated units as separate item occurrences; or
- normalize quantities to a common basket definition.

For example, one burger and one beverage may be treated as different from two burgers and one beverage, or both may map to the same burger-and-beverage combination.

The source does not define quantity rules.

### Item Identity and Hierarchy

The implementation should define whether basket combinations use:

- exact menu-item identifiers;
- normalized item families;
- product categories;
- sizes;
- variants;
- recipes;
- stock-keeping units;
- modifier configurations;
- parent items;
- bundle components;
- channel-specific listings; or
- another approved hierarchy.

Equivalent items may use different identifiers across locations, brands, menu versions, channels, or systems. Mappings should be maintained when those items are intended to belong to the same combination.

### Modifier and Customization Treatment

Modifiers, substitutions, sizes, add-ons, and customizations may or may not create distinct basket combinations.

Possible approaches include:

- ignore all modifiers;
- include paid modifiers only;
- include all modifier selections;
- distinguish standard and customized item configurations;
- normalize modifiers into approved groups;
- treat substitutions as the ordered item;
- treat substitutions as the fulfilled item; or
- maintain separate parent-item and configuration-level combinations.

The selected method can materially change the number of distinct basket combinations and their counts.

### Bundle, Combo, and Package Treatment

Configured bundles, combos, meals, catering packages, and fixed-price offers may be represented as:

- one parent item;
- several component items;
- both a parent and components;
- a promotional construct;
- or another system-specific structure.

The implementation should define whether popularity is counted at the:

- parent-offer level;
- component-combination level;
- both levels with explicit separation; or
- another approved level.

Counting both parent and component representations without controls can duplicate occurrences.

### Order-Occurrence Counting

The source refers to the total number of times a basket is ordered.

Possible counting units include:

- qualifying orders;
- checks;
- transactions;
- paid transactions;
- fulfilled orders;
- customer sessions;
- order submissions;
- order versions;
- delivery occurrences; or
- another approved unit.

One customer order that is edited several times should ordinarily not create multiple qualifying basket occurrences unless version-level analysis is intentionally required.

The implementation should define the authoritative order identifier and deduplication rule.

### Transaction and Status Considerations

The implementation should define which status establishes that a basket was ordered, such as:

- submitted;
- accepted;
- confirmed;
- prepared;
- fulfilled;
- delivered;
- paid;
- settled; or
- another approved event.

It should also define treatment of:

- abandoned carts;
- rejected orders;
- cancelled orders;
- voided transactions;
- partially fulfilled baskets;
- refunded or partially refunded baskets;
- chargebacks;
- duplicated transactions;
- fraudulent transactions;
- test or training transactions;
- employee meals;
- complimentary baskets;
- zero-price baskets;
- remakes;
- redeliveries; and
- order corrections.

The source does not provide transaction-status rules.

### Reporting-Period Considerations

The source refers to a given period of time but does not define the period.

The implementation should document:

- reporting-period start and end;
- calendar versus business-date basis;
- time zone;
- whether partial days or weeks are included;
- whether periods have equal duration;
- treatment of store openings and closures;
- treatment of channel downtime;
- treatment of seasonal menus and limited-time offers; and
- the timestamp used to assign an occurrence to the reporting period.

Raw counts from periods of different length should not be compared without considering exposure time.

### Popularity Comparison Considerations

To identify the most popular basket combinations, the approved basket counts should be compared within a consistent population.

The comparison should use the same:

- basket definition;
- matching rule;
- item hierarchy;
- quantity rule;
- status rule;
- reporting period;
- location and channel scope; and
- treatment of modifiers, bundles, refunds, and duplicates.

Possible popularity outputs include:

- basket count;
- rank by basket count;
- top-N basket combinations;
- percentile position;
- share of all qualifying baskets;
- share of orders containing the combination; or
- another approved comparison measure.

Only the count is supplied by the source formula.

### Tie Handling

Two or more basket combinations may have the same count.

The implementation should define whether ties:

- share the same rank;
- are ordered by revenue;
- are ordered by margin;
- are ordered alphabetically or by identifier;
- are resolved using the most recent period;
- remain tied; or
- use another approved rule.

The source does not define tie handling.

### Long-Tail and Combination-Explosion Considerations

Large menus and detailed modifier structures can produce a very large number of distinct basket combinations.

Potential controls include:

- minimum occurrence thresholds;
- minimum order-share thresholds;
- normalized item families;
- exclusion of rare modifier configurations;
- top-N reporting;
- category-level analysis;
- maximum basket size;
- minimum support thresholds;
- approved combination dictionaries; or
- another documented aggregation rule.

These are implementation options rather than source requirements.

Thresholds should be applied consistently and should not be used selectively to favor particular results.

### Customer-Level Considerations

The source counts basket orders, not unique customers.

A small number of customers repeatedly ordering the same basket can produce the same popularity count as many customers ordering it once.

Supplementary customer measures may therefore distinguish:

- total basket occurrences;
- unique customers ordering the basket;
- average basket occurrences per customer;
- first-time basket customers;
- repeat basket customers; and
- customer-segment distribution.

These are not part of the displayed source formula.

### Operational Considerations

- Maintain approved basket, order, transaction, item, modifier, bundle, promotion, customer, location, and channel identifiers.
- Define the authoritative order or transaction identifier.
- Define whether basket occurrence is established at submission, acceptance, fulfillment, payment, settlement, or another event.
- Define whether the basket is an entire transaction, exact combination, contained combination, core combination, bundle, category mix, or another grouping.
- Establish item and combination mappings across locations, brands, menu versions, channels, and systems.
- Define whether basket combinations are unordered sets, ordered sequences, multisets with quantities, or another structure.
- Define whether quantity affects combination identity.
- Define whether item sizes, variants, recipes, and stock-keeping units are combined or separated.
- Define whether modifiers, substitutions, add-ons, special instructions, and customizations affect combination identity.
- Establish rules for parent bundles and component items.
- Prevent duplicate counting when parent and component records coexist.
- Define whether optional items may be ignored when matching a core combination.
- Define treatment of items added after initial order submission.
- Determine whether order edits create new occurrences or update the original occurrence.
- Deduplicate repeated messages, integrations, retries, and synchronized transaction records.
- Define which order, transaction, item, payment, and fulfillment statuses qualify.
- Determine treatment of abandoned, rejected, cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, remade, redelivered, partially fulfilled, and zero-price baskets.
- Define whether a successful remake or redelivery creates another basket occurrence.
- Define whether scheduled orders are assigned by order date, fulfillment date, or another timestamp.
- Define the reporting period, business date, time zone, and partial-period rules.
- Define treatment of store closures, channel outages, menu unavailability, and limited-time offers.
- Use consistent location, brand, menu, market, channel, service-mode, customer-segment, provider, and ownership scope.
- Establish minimum occurrence, support, or share thresholds where needed.
- Define top-N, rank, tie, and long-tail reporting rules.
- Prevent comparisons of raw counts across unequal time periods or materially different populations without disclosure.
- Reconcile basket occurrences with point-of-sale, order-management, marketplace, payment, kitchen, fulfillment, delivery-provider, and financial records.
- Reconcile item and combination mappings with menu-management, recipe, bundle, modifier, and promotion records.
- Apply the same basket, matching, item, quantity, modifier, bundle, status, deduplication, timing, threshold, and scope rules across comparison periods.
- Retain basket definitions, combination mappings, matching rules, item mappings, exclusions, thresholds, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Identify frequently ordered baskets and item combinations.
- Rank qualifying basket combinations by occurrence count.
- Compare basket popularity across periods, locations, brands, menus, markets, channels, service modes, and customer segments.
- Support menu engineering, merchandising, digital recommendations, upselling, cross-selling, combo design, promotion design, and product assortment.
- Identify combinations suitable for configured bundles or featured offers.
- Support purchasing, inventory, production, staffing, packaging, and fulfillment planning.
- Evaluate whether menu, price, promotion, placement, recommendation, or channel changes correspond with basket-count changes.
- Provide context for Basket Margin, Item Popularity, Item Sales Velocity, Item Relative Profitability, and Item Price Variance.
- Identify unexpected changes requiring product, marketing, operations, integration, or data-quality review.

## Interpretation Considerations

A higher Basket Popularity count indicates that the defined basket combination occurred more often during the approved reporting period.

A lower count indicates fewer qualifying occurrences.

The result may change because of:

- customer demand;
- menu composition;
- item availability;
- pricing and promotions;
- digital recommendations;
- merchandising;
- location and channel mix;
- reporting-period length;
- store operating time;
- combination-matching rules;
- quantity treatment;
- modifier treatment;
- bundle representation;
- transaction-status rules;
- deduplication;
- item mappings; or
- changes in the included comparison population.

A high count does not by itself establish:

- high margin;
- high revenue;
- broad customer appeal;
- repeat-customer loyalty;
- operational simplicity;
- item quality;
- strategic importance; or
- statistical significance.

A basket may have a high count because the reporting population is large, the period is long, the combination is broadly defined, or the items are included in many larger baskets.

A low count may reflect narrow matching rules, limited item availability, a newly introduced combination, seasonal constraints, channel restrictions, or incomplete data.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Supplementary Basket-Popularity Measures

Because the source description refers to the most popular combinations, operational analysis may also consider the following supplementary measures.

### Basket Share

Basket Share = Qualifying Occurrences of the Defined Basket ÷ Total Qualifying Basket Occurrences

When presented as a percentage:

Basket Share Percentage = Basket Share × 100

### Order Penetration

Basket Order Penetration = Qualifying Orders Containing the Defined Combination ÷ Total Qualifying Orders

### Basket Velocity

Basket Velocity = Qualifying Basket Occurrences ÷ Approved Time Duration

### Unique-Customer Penetration

Unique-Customer Basket Penetration = Unique Customers Ordering the Defined Basket ÷ Total Qualifying Customers

### Basket Rank

Basket Rank orders qualifying combinations from highest to lowest occurrence count under an approved tie-handling rule.

These are supplementary implementation options and are not part of the displayed source formula.

## Relationship to Basket Margin

Basket Margin measures the margin rate of a qualifying basket or popular item combination.

Basket Popularity measures the number of qualifying occurrences of the defined basket under the displayed formula.

A popular basket may have a low margin, while a less frequently ordered basket may have a high margin.

Reviewing both measures can help distinguish frequently selected combinations from economically strong combinations, but the source does not define a required combined score.

## Relationship to Item Popularity

Item Popularity measures the relative sales quantity or share of one specified item.

Basket Popularity measures the occurrence count of a multi-item basket or combination.

A popular item may appear in many different basket combinations. High item popularity does not establish that any one combination is popular.

## Relationship to Item Sales Velocity

Item Sales Velocity measures qualifying units of a specified item sold per approved unit of time.

Basket Popularity measures basket occurrences during a reporting period.

Raw basket counts are not time-normalized under the source formula. Basket Velocity would be required for a direct rate comparison across periods of different length.

## Relationship to Item Relative Profitability

Item Relative Profitability compares one item’s profitability with an approved average item benchmark.

Basket Popularity measures how frequently a combination occurs rather than its economic performance.

A frequently ordered basket may contain items with strong or weak relative profitability.

## Relationship to Item Price Variance

Item Price Variance measures the range between the highest and lowest qualifying prices of a specified item under the displayed source formula.

Price changes can affect demand for individual items and their associated basket combinations, but the source does not define a direct causal relationship or combined calculation.

## Source Notes and Limitations

The source defines Basket Popularity as the total number of times a basket is ordered over a given period and states that it tracks the most popular item combinations. It does not define:

- what constitutes a basket;
- whether a basket is an entire order, exact item combination, subset, core combination, bundle, or category mix;
- how basket combinations are identified;
- whether item order matters;
- whether quantity affects combination identity;
- treatment of sizes, variants, recipes, modifiers, substitutions, add-ons, bundles, combos, and catering packages;
- whether parent and component records are counted separately;
- what qualifies as ordered;
- the authoritative order identifier;
- treatment of order edits, retries, duplicates, and synchronized copies;
- treatment of abandoned, rejected, cancelled, voided, refunded, returned, fraudulent, test, employee, complimentary, remade, redelivered, partially fulfilled, or zero-price baskets;
- whether the result is only a count or should also be ranked, normalized, or presented as a percentage;
- the comparison population required to identify the most popular combination;
- minimum support or occurrence thresholds;
- tie handling;
- the reporting period;
- treatment of unequal periods, store closures, channel outages, and item unavailability;
- location, brand, menu, market, channel, service-mode, customer-segment, provider, or ownership scope;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
