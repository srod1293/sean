# Item Sales Velocity

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Product KPI
- KPI: Item Sales Velocity

## Faithful Source Transcription

### Description

Measures the rate at which an item is sold.

### How Is It Calculated?

Item Sales Velocity = Number of Items Sold ÷ Time Period

## Source Scope Ambiguity

The title and description refer to an individual item, while the displayed numerator says “Number of Items Sold.”

The source does not clarify whether the numerator means:

- units of one specified item;
- units across an item category;
- all item units sold; or
- item-line occurrences rather than unit quantity.

The operational interpretation below treats the KPI as the sales rate of one specified item because that most closely follows the source title and description. This is an interpretation rather than an explicit source clarification.

## Cleaned Operational Interpretation

### Definition

Item Sales Velocity represents the number of qualifying units of a specified item sold per approved unit of time during a defined reporting period.

### Normalized Calculation

Item Sales Velocity = Number of Qualifying Units of the Specified Item Sold ÷ Approved Time Duration

Examples of possible result units include:

- units per minute;
- units per hour;
- units per operating hour;
- units per day;
- units per week; or
- units per reporting period.

The source does not identify the required duration unit.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- Number of Items Sold should be a count using a consistently defined quantity unit.
- Time Period should be expressed in a consistently defined duration unit.
- The result should be expressed as item units per unit of time.

These are mathematical implications of the source formula.

### Required Definition Decisions

Before implementation, document:

1. which specific item or item population is measured;
2. what qualifies as an item sold;
3. whether quantity means units, item lines, orders containing the item, portions, weight, or another measure;
4. the approved unit of time;
5. whether the denominator uses calendar time, scheduled operating time, actual open time, available selling time, or another duration;
6. how stockouts, closures, outages, and unavailable periods are treated;
7. which transaction and item statuses qualify;
8. the reporting period; and
9. the included locations, brands, menus, channels, and service modes.

### Possible Quantity Definitions

The following are implementation options rather than source requirements:

- Unit quantity sold
- Item-line occurrences
- Orders containing the item
- Checks containing the item
- Portions or servings
- Weight or volume
- Fulfilled item units
- Paid or settled item units

The selected numerator should remain consistent across comparison periods.

### Possible Time Denominators

The following are implementation options rather than source requirements:

- Elapsed calendar time
- Scheduled restaurant operating time
- Actual restaurant open time
- Item-available selling time
- Menu-active time
- Channel-active time
- Kitchen-production time
- Daypart duration
- Another approved exposure period

These denominators are not interchangeable. An item available for only part of a day may appear to have a lower velocity when divided by the full day rather than by its actual available selling time.

### Operational Considerations

- Maintain approved item identifiers, item hierarchies, menu versions, and item-availability records.
- Define whether the KPI is calculated at the menu-item, size, variant, modifier configuration, stock-keeping unit, recipe, product-family, or category level.
- Establish mappings for equivalent items using different identifiers across locations, brands, channels, menu versions, and systems.
- Define whether variants and sizes are combined or reported separately.
- Define whether modifiers, add-ons, substitutions, sides, and combo components count as separate sold items.
- Establish counting rules for bundles, combos, meals, catering packages, and other multi-item offers.
- Determine whether repeated units of the same item within one order count individually.
- Define whether quantity reflects ordered, submitted, prepared, fulfilled, served, paid, or settled units.
- Define treatment of fractional quantities, weighted items, shared items, and split portions.
- Define which transaction and item statuses qualify as sold.
- Determine treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, and zero-price items.
- Define whether refunded items are removed, offset, or retained in historical quantity.
- Define the approved time unit and ensure all values use the same duration basis.
- Determine whether the denominator includes periods when the restaurant, channel, menu, or specific item was unavailable.
- Define treatment of stockouts, eighty-sixed items, temporary menu removals, kitchen closures, equipment outages, and system downtime.
- Determine whether planned closures, holidays, weather events, remodels, and emergency closures are excluded.
- Define treatment of scheduled orders and orders submitted before the measurement period but fulfilled within it.
- Define the transaction or fulfillment timestamp used to assign item units to the reporting period.
- Use consistent time-zone and business-date rules.
- Define how partial hours, partial days, opening periods, and closing periods are represented.
- Use consistent location, brand, menu, category, channel, service-mode, and ownership scope.
- Prevent division by zero when the approved time duration is zero.
- Reconcile item quantities with point-of-sale, order-management, kitchen, fulfillment, payment, and financial records.
- Reconcile item availability and operating-duration records with menu-management, store-hours, channel, and system-availability records.
- Apply the same item, quantity, status, time, availability, mapping, and scope rules across comparison periods.
- Retain item mappings, duration definitions, availability histories, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure how quickly a specified item sells.
- Compare item sales rates across periods, locations, brands, menus, categories, channels, service modes, and dayparts.
- Support demand forecasting, production planning, inventory replenishment, purchasing, labor planning, and capacity management.
- Identify fast- and slow-moving items.
- Evaluate whether pricing, promotion, placement, availability, recipe, or assortment changes correspond with velocity changes.
- Support stockout and waste analysis.
- Provide context for Item Popularity, Item Average Prep Time, Item Relative Profitability, Customization Frequency, Item Deliverability, and Item Quality.
- Identify unexpected changes requiring product, operational, integration, or data-quality review.

## Interpretation Considerations

A higher Item Sales Velocity indicates that more qualifying units were sold per approved unit of time. A lower value indicates fewer qualifying units per unit of time.

The result may change because of:

- customer demand;
- item availability;
- operating hours;
- channel availability;
- menu placement;
- pricing and promotions;
- seasonality and daypart;
- location mix;
- product launches or retirements;
- stockouts;
- transaction-status rules;
- item mappings; or
- changes in the time denominator.

Velocity is an absolute rate rather than a share of total item sales. An item’s sales velocity can increase while its Item Popularity declines if the overall menu sells faster.

High sales velocity does not by itself establish profitability, quality, deliverability, customer satisfaction, or strategic importance.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Item Popularity

Item Popularity measures the specified item’s share of all included item units sold.

Item Sales Velocity measures units of the specified item sold per approved unit of time.

Popularity is relative to the total item population, while velocity is relative to time. The measures can move in different directions.

## Relationship to Item Average Prep Time

Item Average Prep Time measures average qualifying preparation duration.

Item Sales Velocity measures how quickly qualifying units sell.

High velocity combined with long preparation time may increase queueing, batching, kitchen workload, and capacity pressure. The source does not define a combined formula or causal relationship.

## Relationship to Item Relative Profitability

Item Relative Profitability compares item profitability with an approved average benchmark.

Item Sales Velocity measures sales rate rather than profitability.

An item may sell quickly but have below-average profitability, or sell slowly but have above-average profitability.

## Relationship to Customization Frequency

Customization Frequency may measure how often the item is modified.

High customization frequency may affect production complexity and preparation time, but it does not directly determine sales velocity.

## Relationship to Item Deliverability

Item Deliverability may evaluate suitability or performance in delivery channels.

Delivery-channel availability can affect Item Sales Velocity, but velocity does not measure transport durability, fulfillment quality, or customer-received condition.

## Relationship to Item Quality

Item Quality may evaluate product outcomes or customer perceptions.

Quality may influence future demand and velocity, but the source does not define a direct relationship between the measures.

## Source Notes and Limitations

The source defines Item Sales Velocity as Number of Items Sold divided by Time Period and describes it as the rate at which an item is sold. It does not define:

- whether the numerator represents one specified item or all items;
- what identifies the item;
- whether quantity means units, item lines, orders, checks, portions, weight, or another measure;
- whether quantity reflects ordered, prepared, fulfilled, paid, or settled items;
- treatment of variants, sizes, modifiers, substitutions, bundles, combos, and catering packages;
- treatment of cancelled, voided, refunded, returned, duplicate, fraudulent, test, employee, complimentary, or zero-price items;
- treatment of fractional or weighted quantities;
- the duration unit;
- whether Time Period means calendar, operating, open, available, menu-active, or channel-active time;
- treatment of stockouts, closures, outages, and unavailable periods;
- treatment of partial periods;
- the reporting period;
- location, brand, menu, category, channel, service-mode, or ownership scope;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
