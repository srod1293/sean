# Item Average Prep Time

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Product KPI
- KPI: Item Average Prep Time

## Faithful Source Transcription

### Description

Tracks the prep time of high frequency entrees to Identify unexpected variance and opportunities to Improve efficiency.

### How Is It Calculated?

Average Prep Time = Total Time Spent Preparing Entree ÷ Number of Entrees Prepared

The source capitalization in “Identify” and “Improve” is preserved above and normalized below.

## Cleaned Operational Interpretation

### Definition

Item Average Prep Time represents the average elapsed preparation duration for qualifying entrées prepared during a defined reporting period.

### Normalized Calculation

Item Average Prep Time = Total Qualifying Entrée Preparation Duration ÷ Total Number of Qualifying Entrées Prepared

The source does not define the preparation start event, completion event, qualifying entrée population, or treatment of overlapping and batch preparation.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- Total Time Spent Preparing Entrée should be expressed in a consistent duration unit.
- Number of Entrées Prepared should be a count of qualifying entrée units.
- The result should therefore be expressed as time per prepared entrée.

These are mathematical implications of the source formula. The source does not specify seconds, minutes, or another duration unit.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as an entrée;
2. what qualifies as a high-frequency entrée;
3. the event that starts preparation time;
4. the event that ends preparation time;
5. whether time is measured by item, order, kitchen ticket, station, batch, or another unit;
6. which item and order statuses qualify;
7. how holds, pauses, remakes, cancellations, and refunds are treated;
8. the reporting period; and
9. the included locations, brands, kitchens, channels, and service modes.

### Possible Preparation Start Events

The following are implementation options rather than source requirements:

- Order submission
- Order acceptance
- Kitchen-ticket creation
- Kitchen-display-system appearance
- Item routing to a preparation station
- Employee acknowledgment
- First recorded production action
- Scheduled production-release time

Different start events produce different results and should not be treated as interchangeable.

### Possible Preparation End Events

The following are implementation options rather than source requirements:

- Item marked complete
- Item removed from the kitchen display
- Entrée placed in a completion area
- Order assembled
- Order marked ready
- Item handed to service or fulfillment staff
- Order handed to the customer or delivery provider

The selected end event should align with the intended meaning of preparation time rather than fulfillment or total order-cycle time.

### High-Frequency Entrée Scope

The source states that the KPI tracks high-frequency entrées but does not define the threshold.

Possible implementation approaches include:

- a fixed minimum unit-sales threshold;
- a minimum order-penetration threshold;
- the highest-volume items within each category;
- a defined percentage of total entrée sales;
- a fixed ranked list; or
- an approved operationally critical item list.

The selected approach should be documented, reviewed periodically, and applied consistently across comparison periods.

### Operational Considerations

- Maintain approved entrée identifiers, item hierarchies, recipes, menu versions, and kitchen-routing rules.
- Define whether sizes, variants, modifier configurations, substitutions, bundles, and combo components are treated as the same entrée or separate items.
- Establish mappings for equivalent entrées that use different identifiers across locations, brands, channels, menu versions, or systems.
- Define whether preparation time is elapsed wall-clock time, active labor time, station time, equipment time, or another measure.
- Do not treat elapsed duration and labor minutes as interchangeable.
- Define the system event used to start and stop the timer.
- Confirm that timestamps are recorded consistently across point-of-sale, order-management, kitchen-display, production, and fulfillment systems.
- Define treatment of orders entered in advance or scheduled for future preparation.
- Determine whether queue time before active preparation is included.
- Determine whether holding time after item completion is included.
- Define treatment of paused, suspended, recalled, reopened, bumped, and restored kitchen tickets.
- Establish rules for items routed to multiple preparation stations.
- Define whether parallel station work is counted once as elapsed time or summed as station time.
- Establish rules for batch preparation where several entrée units are prepared together.
- Determine whether batch duration is assigned equally, proportionally, or through another approved allocation method.
- Define treatment of partially pre-prepared, pre-portioned, par-cooked, or make-ahead components.
- Determine whether final assembly time is included.
- Define treatment of items prepared outside the primary kitchen or by a third party.
- Determine whether modifiers, add-ons, substitutions, special instructions, allergen procedures, and customizations create separate comparison groups.
- Define which order and item statuses qualify as prepared.
- Determine treatment of cancelled, voided, refunded, duplicated, fraudulent, test, employee, complimentary, and zero-price items.
- Define whether remade items are counted as additional prepared units.
- Define treatment of items rejected for quality, waste, spoilage, or production error.
- Determine whether abandoned or incomplete preparation records are excluded, estimated, or separately reported.
- Establish rules for missing, duplicate, out-of-sequence, delayed, or manually edited timestamps.
- Define how system outages and offline operations are handled.
- Use the same duration unit for all included records.
- Define the timestamp and business date used to assign preparation activity to the reporting period.
- Use consistent time-zone and business-date rules.
- Use consistent location, brand, kitchen, menu, channel, and service-mode scope.
- Prevent division by zero when no qualifying entrées are prepared.
- Reconcile entrée counts with point-of-sale, order-management, kitchen-display, production, and fulfillment records.
- Reconcile duration events with kitchen-display, production, labor, and equipment records where applicable.
- Apply the same entrée, frequency, event, timing, status, allocation, and scope rules across comparison periods.
- Retain item mappings, event definitions, routing rules, timestamp histories, exception rules, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Monitor average preparation duration for high-frequency entrées.
- Compare preparation performance across periods, locations, brands, kitchens, stations, channels, service modes, and menu items.
- Identify entrées with unusually high or variable preparation times.
- Support kitchen-process, staffing, equipment, recipe, layout, training, and production-planning decisions.
- Evaluate whether menu, recipe, routing, equipment, or process changes correspond with preparation-time changes.
- Support capacity planning and expected-ready-time calculations.
- Provide context for Item Popularity, Items Sales Velocity, Customization Frequency, Item Deliverability, and Item Quality.
- Identify unexpected changes requiring product, kitchen, labor, integration, or data-quality review.

## Interpretation Considerations

A higher Item Average Prep Time indicates a longer average qualifying preparation duration. A lower value indicates a shorter average duration.

The average may change because of:

- order volume and kitchen congestion;
- staffing levels and experience;
- equipment capacity or outages;
- recipe complexity;
- modifier and customization frequency;
- batch size;
- item and channel mix;
- scheduled-order handling;
- kitchen-routing changes;
- missing or inaccurate timestamps; or
- changes in the high-frequency entrée population.

A lower average is not automatically better. Preparation time should be considered alongside food quality, accuracy, safety, waste, customer experience, and fulfillment outcomes.

The arithmetic mean may also conceal variation. Two locations can have the same average while having different distributions, outliers, and consistency. The source refers to identifying unexpected variance but does not provide a variance formula or statistical method.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Variance and Distribution Considerations

The source states that the KPI can help identify unexpected variance.

Operational analysis may therefore include measures such as:

- median preparation time;
- percentile preparation times;
- standard deviation;
- range;
- percentage completed within a target;
- outlier frequency; and
- preparation-time distribution by item, location, station, channel, or daypart.

These are supplementary implementation options rather than calculations supplied by the source.

## Relationship to Item Popularity

Item Popularity measures the relative sales quantity of a specific item.

Item Average Prep Time measures average qualifying preparation duration.

A highly popular item with a long preparation time may have a larger operational effect than a low-volume item with the same preparation time. The source does not define a required method for combining these measures.

## Relationship to Items Sales Velocity

Items Sales Velocity may measure how quickly or frequently an item sells over time.

Item Average Prep Time measures how long qualifying preparation takes.

Higher sales velocity can affect queueing, batching, workload, and congestion, but the source does not define a causal relationship or combined formula.

## Relationship to Customization Frequency

Customization Frequency may indicate how often an item is modified.

Customizations can affect preparation time, but the source does not state that customized and standard items should be combined or separated. An implementation may need comparison groups for standard and customized configurations.

## Relationship to Item Deliverability

Item Deliverability may evaluate whether an item is suitable for delivery or maintains expected performance through fulfillment.

Preparation time can affect ready times and total delivery duration, but it does not measure transport, pickup, handoff, or customer-received condition.

## Relationship to Item Quality

Item Quality may evaluate product outcomes or customer perceptions.

Preparation speed and quality may interact, but a shorter preparation time does not by itself establish better quality, and a longer preparation time does not necessarily indicate poor performance.

## Source Notes and Limitations

The source defines Average Prep Time as Total Time Spent Preparing Entrée divided by Number of Entrées Prepared and states that it tracks high-frequency entrées to identify variance and efficiency opportunities. It does not define:

- what qualifies as an entrée;
- what qualifies as a high-frequency entrée;
- the frequency threshold or ranking method;
- the preparation start event;
- the preparation end event;
- whether queue, active preparation, assembly, holding, or fulfillment time is included;
- whether duration is elapsed time, labor time, station time, or equipment time;
- treatment of parallel or multi-station preparation;
- treatment of batch preparation;
- allocation of batch time across entrée units;
- treatment of pre-prepared or make-ahead components;
- treatment of scheduled orders;
- treatment of holds, pauses, recalled tickets, remakes, or reopened items;
- treatment of cancelled, voided, refunded, duplicate, fraudulent, test, employee, complimentary, or incomplete items;
- treatment of modifiers, substitutions, special instructions, or customizations;
- treatment of missing, delayed, duplicate, or manually edited timestamps;
- the duration unit;
- the reporting period;
- location, brand, kitchen, menu, channel, or service-mode scope;
- a variance calculation or statistical method;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
