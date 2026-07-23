# Customization Frequency

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Product KPI
- KPI: Customization Frequency

## Faithful Source Transcription

### Description

Measures the frequency customers order a customization when they order a specific item.

### How Is It Calculated?

Customization Frequency = Number of Customizations Requested ÷ Number of Item Orders

## Source Concept Difference

The description may be read as the frequency with which item orders are customized.

The displayed formula instead divides the number of customization requests by the number of item orders.

Those concepts can differ:

- one item order may have no customization requests;
- one item order may have one customization request; and
- one item order may have multiple customization requests.

Under the displayed formula, multiple customization requests on one item order increase the numerator separately. The result can therefore exceed `1` and should not automatically be interpreted as a percentage of item orders customized.

## Cleaned Operational Interpretation

### Source-Aligned Definition

Customization Frequency represents the average number of qualifying customization requests associated with each qualifying order of a specified item during a defined reporting period.

### Normalized Calculation

Customization Frequency = Number of Qualifying Customization Requests for the Specified Item ÷ Number of Qualifying Orders of the Specified Item

The source does not define whether “Item Orders” means item units, item lines, orders containing the item, or another counting unit.

### Alternative Customized-Item-Order Rate

When the intended business question is what proportion of item orders contain at least one customization, an alternative measure could be:

Customized Item Order Rate = Number of Qualifying Item Orders with at Least One Customization ÷ Total Number of Qualifying Item Orders

When presented as a percentage:

Customized Item Order Percentage = Customized Item Order Rate × 100

This is an implementation alternative rather than the displayed source formula. Average customization requests per item order and percentage of customized item orders should not be treated as interchangeable.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- Number of Customizations Requested should be a count of qualifying customization requests.
- Number of Item Orders should be a count using a consistently defined item-order unit.
- The result should be expressed as customization requests per item order.

These are mathematical implications of the source formula.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as a customization;
2. what identifies the specific item;
3. what qualifies as an item order;
4. whether multiple customizations on one item order are counted separately;
5. whether default selections and required choices count as customizations;
6. how additions, removals, substitutions, quantity changes, special instructions, and preparation preferences are treated;
7. which transaction and item statuses qualify;
8. the reporting period; and
9. the included locations, brands, menus, channels, and service modes.

### Possible Customization Types

The following are implementation options rather than source requirements:

- Ingredient additions
- Ingredient removals
- Ingredient substitutions
- Extra or light portions
- Preparation preferences
- Cooking-temperature selections
- Sauce, dressing, or condiment choices
- Side-item substitutions
- Size or portion changes
- Allergen-related requests
- Free-text special instructions
- Paid modifiers or add-ons
- No-cost modifiers
- Required configuration choices
- Another approved modification type

The approved definition should distinguish optional customer-requested changes from standard menu configuration where appropriate.

### Default and Required Choices

Some menu items require a customer to choose a size, side, flavor, temperature, sauce, or preparation option before the order can be submitted.

The source does not state whether those selections count as customizations.

Possible implementation approaches include:

- count all modifier selections;
- count only selections that differ from the default configuration;
- count only optional selections;
- exclude required configuration choices;
- count only operationally meaningful changes; or
- maintain separate measures for required choices and optional customizations.

The selected approach can materially change the result and should remain consistent across comparison periods.

### Counting Considerations

The source numerator is Number of Customizations Requested, so the counting level requires definition.

Possible counting approaches include:

- each modifier selection counts once;
- each changed ingredient counts once;
- each customization group counts once;
- each item order with any customization counts once;
- each free-text instruction counts once;
- each distinct operational action counts once; or
- each customized item unit counts once.

These approaches are not interchangeable.

For example, an item ordered with “no onions,” “extra cheese,” and “sauce on the side” could count as:

- three customization requests;
- one customized item order;
- one customization group; or
- another approved count.

### Operational Considerations

- Maintain approved item identifiers, item hierarchies, menu versions, modifier groups, modifier options, and default configurations.
- Define whether the KPI is calculated at the menu-item, size, variant, recipe, stock-keeping unit, product-family, or category level.
- Establish mappings for equivalent items and modifiers that use different identifiers across locations, brands, channels, menu versions, and systems.
- Define what constitutes the specific item in the denominator.
- Determine whether repeated units of the same item within one transaction create separate item orders.
- Define whether quantity greater than one on one item line creates one item order or multiple item orders.
- Define whether the denominator uses item units, item lines, orders containing the item, checks containing the item, prepared units, fulfilled units, paid units, or another measure.
- Use a denominator that aligns with the intended interpretation of the numerator.
- Distinguish required selections from optional changes.
- Define whether selecting a nondefault option counts as a customization.
- Define whether reverting to a default option after another selection is recorded as a customization.
- Define treatment of modifier quantity, such as double, extra, light, half, side, or none.
- Determine whether paid and no-cost modifiers are both included.
- Define whether pricing changes are required for a modifier to qualify.
- Determine whether removed ingredients and substitutions count separately from additions.
- Define treatment of free-text special instructions.
- Determine whether free-text instructions containing multiple requests count once or multiple times.
- Define treatment of allergen, dietary, accessibility, and food-safety instructions.
- Determine whether kitchen-generated substitutions caused by stockouts count as customer-requested customizations.
- Define treatment of employee-entered corrections that do not reflect customer intent.
- Determine whether edits made after initial order submission are included.
- Define treatment of repeated, reversed, deleted, or overwritten modifier selections.
- Establish rules for bundles, combos, meals, catering packages, and fixed-price menus.
- Determine whether customizations to components within a bundle are attributed to the parent item, component item, or both.
- Define which order and item statuses qualify.
- Determine treatment of cancelled, voided, refunded, returned, duplicated, fraudulent, test, employee, complimentary, and zero-price items.
- Define whether customization requests attached to remade items are counted again.
- Determine whether substitutions or changes made during a remake are counted.
- Define whether partially fulfilled or rejected customizations remain in the numerator.
- Determine whether unavailable or unsupported customization requests are counted as requested, accepted, fulfilled, or excluded.
- Define the event and timestamp used to assign customization activity to the reporting period.
- Use consistent time-zone and business-date rules.
- Use consistent location, brand, menu, channel, service-mode, and ownership scope.
- Prevent division by zero when no qualifying item orders are recorded.
- Reconcile item-order counts with point-of-sale, order-management, kitchen, fulfillment, payment, and financial records.
- Reconcile customization counts with menu-management, modifier, order-detail, kitchen-instruction, and fulfillment records.
- Apply the same item, customization, count, status, timing, mapping, and scope rules across comparison periods.
- Retain item mappings, modifier mappings, default configurations, counting rules, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the average number of customization requests associated with a specified item.
- Compare customization activity across items, periods, locations, brands, menus, channels, service modes, and dayparts.
- Identify items with unusually high or low customization frequency.
- Support menu design, modifier configuration, recipe, pricing, packaging, production, training, and kitchen-routing decisions.
- Identify common requested additions, removals, substitutions, and preparation preferences.
- Evaluate whether menu, recipe, default, pricing, or modifier changes correspond with customization changes.
- Support analysis of operational complexity, ingredient demand, waste, accuracy, preparation time, and customer preference.
- Provide context for Item Average Prep Time, Item Sales Velocity, Item Deliverability, Item Quality, Item Price Variance, and Item Popularity.
- Identify unexpected changes requiring product, operational, integration, or data-quality review.

## Interpretation Considerations

A higher Customization Frequency under the displayed formula indicates more qualifying customization requests per qualifying item order. A lower value indicates fewer customization requests per item order.

A result of:

- `0` indicates no qualifying customization requests across the included item orders;
- `0.5` indicates one customization request for every two item orders on average;
- `1` indicates one customization request per item order on average; and
- a value greater than `1` indicates more than one customization request per item order on average.

These are direct mathematical implications of the displayed formula.

The result may change because of:

- menu and modifier design;
- default configurations;
- required selections;
- item mix;
- customer preferences;
- pricing and upcharges;
- promotion design;
- channel capabilities;
- employee ordering behavior;
- availability and substitutions;
- item mappings;
- modifier mappings; or
- changes in counting rules.

A higher result does not by itself indicate better or worse product performance. Customization may reflect customer engagement and flexibility, but it may also increase preparation complexity, error risk, ingredient variation, or fulfillment difficulty.

A low result may reflect strong default product design, limited customization options, poor modifier visibility, unavailable options, or incomplete data.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Item Average Prep Time

Item Average Prep Time measures average qualifying preparation duration.

Customization Frequency measures customization requests per item order under the displayed formula.

Higher customization frequency may increase preparation complexity or duration, but the source does not define a causal relationship or combined formula. Standard and customized item orders may require separate preparation-time analysis.

## Relationship to Item Sales Velocity

Item Sales Velocity measures qualifying item units sold per approved unit of time.

Customization Frequency measures customization requests relative to item orders.

An item can sell quickly with low customization frequency or slowly with high customization frequency. Sales rate and customization intensity are separate concepts.

## Relationship to Item Popularity

Item Popularity measures the specified item’s share of all included item sales.

Customization Frequency measures customization activity within orders of the specified item.

A popular item may have either high or low customization frequency. Popularity does not indicate how often the item is modified.

## Relationship to Item Deliverability

Item Deliverability may evaluate whether an item performs well in delivery channels.

Customizations can affect packaging, labeling, assembly, substitution, accuracy, holding, and transport requirements, but Customization Frequency does not directly measure delivery suitability or customer-received condition.

## Relationship to Item Quality

Item Quality may evaluate product outcomes or customer perceptions.

Customization can improve customer fit when fulfilled accurately, but it can also introduce production variation or error risk. The source does not define a direct calculation relationship between the KPIs.

## Relationship to Item Price Variance

Item Price Variance may compare actual item pricing with an approved price or benchmark.

Paid modifiers, upcharges, substitutions, and customization-specific discounts can affect the realized item price. The source does not state whether modifier prices are included in Item Price Variance.

## Source Notes and Limitations

The source defines Customization Frequency as Number of Customizations Requested divided by Number of Item Orders. It does not define:

- what qualifies as a customization;
- what identifies the specific item;
- whether Item Orders means item units, item lines, orders, checks, prepared units, fulfilled units, or paid units;
- whether multiple customizations on one item order are counted separately;
- whether the intended measure is requests per item order or percentage of item orders customized;
- treatment of default selections and required choices;
- treatment of additions, removals, substitutions, extra or light portions, preparation preferences, and free-text instructions;
- treatment of paid and no-cost modifiers;
- treatment of allergen, dietary, accessibility, and food-safety requests;
- treatment of customer-requested versus restaurant-generated substitutions;
- treatment of repeated, reversed, deleted, overwritten, unavailable, unsupported, or unfulfilled customization requests;
- treatment of variants, sizes, bundles, combos, catering packages, and component items;
- treatment of cancelled, voided, refunded, returned, duplicate, fraudulent, test, employee, complimentary, remade, or zero-price items;
- the reporting period;
- location, brand, menu, channel, service-mode, or ownership scope;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
