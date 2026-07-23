# Item Quality

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Product KPI
- KPI: Item Quality

## Faithful Source Transcription

### Description

Measures how frequently Item Is delivered with acceptable quality.

### How Is It Calculated?

Item Quality = Number of Times Product Is Delivered with Acceptable Quality ÷ Total Number of Times Product Is Delivered

The source capitalization in “Item Is” and “Product Is” is preserved above and normalized below.

## Source Terminology Difference

The KPI title and description use “Item,” while the displayed formula uses “Product.”

The source does not clarify whether Item and Product refer to:

- the same menu item;
- an item unit;
- an item line;
- an entire order;
- a product category; or
- another quality-assessment unit.

The operational interpretation below treats Product as the specified item represented by the KPI title. This is an interpretation rather than an explicit source clarification.

## Cleaned Operational Interpretation

### Definition

Item Quality represents the proportion of qualifying delivered occurrences of a specified item that satisfy the approved acceptable-quality standard during a defined reporting period.

### Normalized Calculation

Item Quality Ratio = Number of Qualifying Deliveries of the Specified Item Meeting the Acceptable-Quality Standard ÷ Total Number of Qualifying Deliveries of the Specified Item

When presented as a percentage:

Item Quality Percentage = Item Quality Ratio × 100

The source does not explicitly state whether the result should be displayed as a decimal ratio or percentage.

### Denominator Alignment

For the displayed calculation, the numerator should be a subset of the denominator under the same:

- item definition;
- delivery-occurrence definition;
- reporting period;
- delivery-status rules;
- quality-assessment method;
- location, brand, channel, provider, and service-mode scope; and
- treatment of substitutions, remakes, refunds, partial deliveries, and missing items.

A delivered item classified as acceptable quality should not appear in the numerator unless the same delivery occurrence is also included in the denominator.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- the numerator should be a count of qualifying delivered item occurrences meeting the quality standard;
- the denominator should be a count of all qualifying delivered item occurrences; and
- both counts should use the same item, delivery, and assessment unit.

The resulting ratio is dimensionless.

### Required Definition Decisions

Before implementation, document:

1. what identifies the specified item;
2. what qualifies as delivered;
3. what qualifies as acceptable quality;
4. who or what evaluates quality;
5. when quality is assessed;
6. whether the measure is based on item units, item lines, orders containing the item, or delivery events;
7. how missing, damaged, incorrect, incomplete, substituted, refunded, remade, and redelivered items are treated;
8. the reporting period; and
9. the included locations, brands, menus, channels, delivery providers, and service modes.

### Possible Quality Dimensions

The source does not define acceptable quality. An approved quality standard may consider dimensions such as:

- correct item;
- correct ingredients and configuration;
- fulfillment of requested customizations;
- completeness;
- portion or quantity;
- appearance;
- texture;
- taste;
- temperature;
- freshness;
- packaging integrity;
- spill or leak prevention;
- labeling;
- food-safety condition;
- suitability after holding or transport;
- absence of damage or contamination;
- adherence to recipe or product specification; or
- another approved product-quality criterion.

These dimensions are implementation options rather than source requirements.

### Composite Versus Single-Dimension Standards

An organization may define acceptable quality using:

- one mandatory criterion;
- all mandatory criteria;
- a minimum score across several dimensions;
- a pass-or-fail checklist;
- a weighted quality score;
- a customer-reported acceptance outcome;
- an employee inspection;
- a third-party audit;
- a complaint or defect classification; or
- another approved assessment method.

Different approaches can produce materially different results.

The implementation should document whether one failed dimension causes the entire delivered item to fail and whether some defects are considered more severe than others.

### Possible Quality Assessment Sources

Quality may be assessed through:

- customer surveys;
- customer ratings or reviews;
- complaint and support records;
- refund or remake reasons;
- delivery-provider issue codes;
- restaurant employee inspection;
- kitchen quality checks;
- manager audits;
- mystery-shopper observations;
- product tests;
- temperature or sensor records;
- photographs;
- automated exception detection; or
- another approved evidence source.

The source does not identify an authoritative assessment source.

Assessment-source coverage should be documented because only a subset of delivered items may receive direct quality observations.

### Assessment-Coverage Considerations

The displayed denominator is Total Number of Times Product Is Delivered, not the number of deliveries that receive a quality assessment.

This creates an implementation decision when quality is observed for only some delivered items.

Possible approaches include:

1. classify every qualifying delivery using complete operational evidence;
2. use only assessed deliveries in both numerator and denominator;
3. treat unassessed deliveries as unknown and report assessment coverage separately;
4. infer acceptable quality from the absence of a reported issue; or
5. use a statistically designed sample.

These approaches are not interchangeable.

Treating the absence of a complaint as proof of acceptable quality is an inference and should not be applied without an explicit rule.

### Possible Delivery Events

The source does not define when an item is considered delivered.

Possible implementation events include:

- item handed to the customer;
- order handed to the customer;
- delivery provider marks the order delivered;
- proof-of-delivery event is recorded;
- customer pickup is completed;
- curbside handoff is completed;
- drive-thru handoff is completed;
- locker or cubby retrieval is confirmed;
- catering delivery is accepted; or
- another approved fulfillment event occurs.

A restaurant handoff to a delivery provider measures a different stage from final receipt by the customer. The selected event should align with the point at which quality is intended to be evaluated.

### Counting-Level Considerations

The source refers to the number of times a product is delivered.

Possible counting units include:

- delivered item units;
- delivered item lines;
- orders containing the specified item;
- customer handoffs;
- delivery stops; or
- completed fulfillment events.

For example, one order containing three units of the specified item may count as:

- three item-quality occurrences;
- one item-line occurrence;
- one order occurrence; or
- one delivery occurrence.

The approved counting level should be used consistently in both the numerator and denominator.

### Timing of Quality Assessment

Quality can change between preparation, handoff, transport, and customer consumption.

The implementation should define whether quality is assessed:

- at kitchen completion;
- after packaging;
- at restaurant handoff;
- at provider pickup;
- at customer delivery;
- at customer opening;
- within a defined period after receipt; or
- at another approved point.

Quality assessed before transport should not automatically be treated as customer-received quality.

### Operational Considerations

- Maintain approved item identifiers, item hierarchies, recipes, menu versions, order identifiers, delivery identifiers, provider mappings, and quality-reason codes.
- Define whether the KPI is calculated at the menu-item, size, variant, recipe, stock-keeping unit, product-family, or category level.
- Establish mappings for equivalent items using different identifiers across locations, brands, channels, menu versions, providers, and systems.
- Define whether variants, sizes, modifiers, substitutions, add-ons, bundle components, and combo components are included with the parent item or measured separately.
- Maintain a documented and version-controlled acceptable-quality standard.
- Define mandatory, optional, and severity-weighted quality criteria.
- Determine whether a single failure causes the entire item occurrence to fail.
- Define whether quality is binary, scored, graded, or categorized.
- When a score is used, define the threshold required for acceptable quality.
- Define who is authorized to assess or override quality classifications.
- Identify the authoritative assessment source when multiple systems disagree.
- Define how customer, employee, provider, sensor, audit, and automated assessments are reconciled.
- Determine whether the absence of a complaint or refund is treated as acceptable quality, unknown quality, or excluded from assessment.
- Report assessment coverage when only part of the delivered population receives a quality observation.
- Define minimum sample or coverage requirements where applicable.
- Define the event that establishes delivery.
- Define the time allowed for a customer or employee to report a quality issue after delivery.
- Determine whether later complaints can revise previously classified quality outcomes.
- Define treatment of duplicate complaints, repeated contacts, reopened cases, and multiple defect codes for one item.
- Determine whether one delivered item with several defects counts once or multiple times in the numerator or supporting defect measures.
- Define treatment of missing items. A missing item may be undelivered rather than delivered with unacceptable quality.
- Define treatment of incorrect items, incomplete items, short quantities, and unfulfilled customizations.
- Determine whether an approved substitute is assessed as the original item, the substitute item, or a separate fulfillment outcome.
- Define treatment of damaged, spilled, leaking, crushed, stale, cold, overheated, undercooked, overcooked, contaminated, or otherwise compromised items.
- Define whether packaging defects are part of item quality, fulfillment quality, or a separate measure.
- Define whether order accuracy and item quality are separate classifications.
- Define treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, and zero-price items.
- Determine whether refunded items remain in the denominator and how refund reason affects quality classification.
- Define whether remade items and redeliveries create additional quality occurrences.
- Determine whether the original failed item remains in the denominator when a replacement is successful.
- Define treatment of partial and split deliveries.
- Determine whether each split delivery is evaluated separately.
- Define whether quality criteria differ by channel, service mode, delivery duration, market, provider, or item type.
- Define whether pickup, curbside, drive-thru, first-party delivery, third-party delivery, catering, locker, and other fulfillment modes can be combined.
- Determine whether transport-specific criteria apply only to delivery channels.
- Define the timestamp used to assign the quality occurrence to the reporting period, such as order, preparation, handoff, delivery, complaint, inspection, or case-resolution time.
- Use consistent time-zone and business-date rules.
- Use consistent location, brand, menu, provider, market, channel, service-mode, and ownership scope.
- Prevent division by zero when no qualifying delivered item occurrences are recorded.
- Reconcile item and delivery counts with point-of-sale, order-management, kitchen, fulfillment, dispatch, delivery-provider, customer-service, refund, payment, and financial records.
- Reconcile quality classifications with survey, complaint, inspection, audit, sensor, remake, refund, and provider records.
- Apply the same item, delivery, quality, assessment, timing, status, exception, provider, and scope rules across comparison periods.
- Retain item mappings, quality standards, assessment rules, reason-code mappings, source records, overrides, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the proportion of qualifying delivered occurrences of a specified item that meet the approved quality standard.
- Compare item quality across periods, locations, brands, menus, channels, providers, markets, and service modes.
- Identify items, packaging methods, fulfillment paths, or providers with unusually high or low acceptable-quality rates.
- Support recipe, preparation, packaging, holding, staging, transport, supplier, training, and menu-availability decisions.
- Evaluate whether recipe, ingredient, portion, equipment, packaging, process, provider, or service-area changes correspond with quality changes.
- Identify common defect dimensions and high-impact quality failures.
- Compare high-volume items with their quality performance.
- Provide context for Item Average Prep Time, Item Sales Velocity, Customization Frequency, Item Deliverability, and Item Popularity.
- Identify unexpected changes requiring product, kitchen, fulfillment, provider, customer-experience, integration, or data-quality review.

## Interpretation Considerations

A higher Item Quality result indicates that a greater proportion of qualifying delivered item occurrences met the approved acceptable-quality standard. A lower result indicates a smaller proportion.

When the numerator is a valid subset of the denominator, the ratio should fall between `0` and `1`, or between `0%` and `100%` when presented as a percentage.

The result may change because of:

- ingredient or supplier changes;
- recipe and portion execution;
- preparation duration;
- holding time;
- packaging;
- transport duration and conditions;
- customization complexity;
- employee training;
- equipment performance;
- item and channel mix;
- assessment coverage;
- customer-reporting behavior;
- quality-threshold changes;
- defect-code mappings;
- provider mappings; or
- missing or inconsistent evidence.

A high quality result does not by itself establish on-time delivery, profitability, popularity, order accuracy, or customer satisfaction.

A low result does not identify which stage caused the quality failure. Ingredient, preparation, assembly, packaging, staging, transport, delivery, or assessment processes may require separate analysis.

Results based on complaints or surveys may reflect reporting behavior and assessment coverage as well as actual item performance.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Item Deliverability

Item Deliverability measures whether qualifying item deliveries meet an approved on-time standard.

Item Quality measures whether qualifying delivered item occurrences meet an approved quality standard.

An item can arrive on time with unacceptable quality or arrive late with acceptable quality. Timeliness and quality should not be treated as interchangeable.

## Relationship to Item Average Prep Time

Item Average Prep Time measures average qualifying preparation duration.

Item Quality measures acceptable-quality outcomes for delivered items.

Shorter preparation time does not automatically indicate better quality, and longer preparation time does not necessarily indicate poor quality. The measures should be reviewed together when process speed may affect product outcomes.

## Relationship to Customization Frequency

Customization Frequency measures customization requests per item order under the displayed source formula.

Customizations can affect recipe execution, labeling, completeness, accuracy, preparation, and packaging. Item Quality does not identify whether a quality failure was related to customization unless supporting reason codes are retained.

## Relationship to Item Sales Velocity

Item Sales Velocity measures qualifying item units sold per approved unit of time.

Item Quality measures the proportion of delivered occurrences meeting the quality standard.

High sales velocity may increase production and fulfillment pressure, but a fast-selling item may still have strong or weak quality performance.

## Relationship to Item Popularity

Item Popularity measures the specified item’s share of included item sales.

Item Quality measures acceptable-quality performance for delivered occurrences.

A popular item can have either high or low quality performance. Reviewing both measures can help identify high-volume items whose quality outcomes have a larger customer and operational effect.

## Source Notes and Limitations

The source defines Item Quality as Number of Times Product Is Delivered with Acceptable Quality divided by Total Number of Times Product Is Delivered. It does not define:

- whether Item and Product refer to the same entity;
- what identifies the item or product;
- what qualifies as delivered;
- the authoritative delivery event;
- what qualifies as acceptable quality;
- the quality dimensions, standards, thresholds, or severity levels;
- who or what evaluates quality;
- the authoritative assessment source;
- whether quality is assessed at preparation, handoff, delivery, opening, or consumption;
- treatment of unassessed delivered items;
- whether absence of a complaint implies acceptable quality;
- whether the KPI counts item units, item lines, orders, handoffs, stops, or delivery events;
- treatment of multiple units of the item in one order;
- treatment of missing, incorrect, incomplete, substituted, damaged, spilled, temperature-compromised, or contaminated items;
- treatment of partial, split, failed, or redelivered orders;
- treatment of cancelled, voided, refunded, returned, duplicate, fraudulent, test, employee, complimentary, remade, or zero-price items;
- treatment of pickup, curbside, drive-thru, locker, first-party delivery, third-party delivery, catering, and other service modes;
- treatment of duplicate complaints, multiple defect codes, overrides, or late-reported issues;
- whether the result is a ratio or percentage;
- the reporting period;
- location, brand, menu, provider, market, channel, service-mode, or ownership scope;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
