# Inventory Runouts

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Inventory Runouts

## Faithful Source Transcription

### Description

This metric tracks the number of Inventory runouts over a given period of time.

### How Is It Calculated?

Inventory Runout = Number of inventory runouts over a fix period of time

The source capitalization in “Inventory” and wording “fix period of time” are preserved above and normalized below.

## Source Calculation Classification

The displayed calculation is descriptive rather than fully computational.

It identifies Inventory Runouts as a count of inventory runout events during a defined period.

A normalized event-count formula is:

Inventory Runout Count = Number of Qualifying Inventory Runout Events During the Reporting Period

The source does not provide:

- a denominator;
- a percentage conversion;
- an item or ingredient definition;
- a location definition;
- a runout-event definition;
- a start event;
- an end event;
- a minimum runout duration;
- treatment of repeated runouts;
- treatment of substitutions;
- treatment of partial availability;
- treatment of operating versus closed hours;
- a reporting period;
- or an aggregation method across locations.

The displayed calculation therefore measures volume, not a rate.

A higher-volume restaurant or a restaurant with more active inventory items may naturally record more runout events than a smaller operation even when operational performance is similar.

## Cleaned Operational Interpretation

### Definition

Inventory Runouts represents the count of qualifying item-location inventory availability episodes in which an approved inventory item becomes unavailable for intended operational use during a defined reporting period.

### Normalized Calculation

Inventory Runout Count = Count of Distinct Qualifying Inventory Runout Episodes During the Reporting Period

At item-location level:

Inventory Runout Episode = One Continuous Period During Which a Qualifying Inventory Item at a Qualifying Location Does Not Meet the Approved Availability Threshold

The source does not specify whether the count should be based on ingredients, menu items, finished goods, packaging, beverages, supplies, or another inventory class.

### Result Type

The result is a nonnegative count.

For example:

- `0` indicates that no qualifying runout events were recorded during the reporting period;
- `5` indicates that five qualifying runout events were recorded; and
- a negative count ordinarily indicates incorrect adjustments, sign handling, or another data-quality problem.

The count has no natural upper bound.

The source does not specify decimal precision because event counts would ordinarily be reported as whole numbers.

### Runout Event Definition

A runout event requires an approved operational definition.

Possible definitions include:

- on-hand quantity reaches zero;
- available quantity reaches zero;
- available-to-promise quantity reaches zero;
- usable quantity falls below the minimum quantity required to fulfill one standard order;
- an item is marked unavailable in the point-of-sale system;
- a menu item is marked “86”;
- an ingredient cannot support additional production;
- an employee confirms physical unavailability;
- a customer order cannot be fulfilled because inventory is unavailable;
- or another approved condition.

These definitions are not interchangeable.

A system quantity of zero may not represent a physical runout if inventory exists but has not been received, transferred, counted, or recorded.

A positive system quantity may still represent a physical runout if inventory is damaged, expired, inaccessible, reserved, or incorrectly counted.

### Inventory Grain

The implementation should define the inventory object being counted.

Possible grains include:

- ingredient;
- recipe component;
- prepared component;
- menu item;
- finished good;
- beverage;
- packaging item;
- retail item;
- cleaning supply;
- operating supply;
- warehouse stock-keeping unit;
- commissary item;
- or another approved inventory unit.

The source does not define the grain.

Counting runouts at ingredient level can produce a different result from counting menu-item unavailability.

For example, one ingredient runout may make several menu items unavailable, while one menu-item runout may involve several ingredient constraints.

### Item-Location Grain

Inventory availability is ordinarily location-specific.

Possible location grains include:

- restaurant;
- kitchen;
- station;
- bar;
- storage area;
- warehouse;
- commissary;
- franchise group;
- market;
- or another approved operating unit.

A runout should ordinarily be counted at the lowest approved item-location grain.

The same item running out at three restaurants may represent three runout events, one enterprise issue, or both, depending on the reporting design.

### Start of a Runout Episode

The implementation should define the event that begins a runout.

Possible start events include:

- available quantity reaches the approved threshold;
- physical count confirms no usable inventory;
- item is marked unavailable;
- first failed order attempt;
- first substitution request;
- manager records a runout;
- system generates an out-of-stock event;
- or another approved event.

The source does not select a start event.

The chosen event should be consistently available across included locations and inventory systems.

### End of a Runout Episode

The implementation should define the event that ends a runout.

Possible end events include:

- inventory receipt;
- stock transfer;
- production completion;
- approved substitute activation;
- physical count confirms restored availability;
- system quantity exceeds the approved threshold;
- item is re-enabled for sale;
- manager closes the runout event;
- or another approved event.

A receipt timestamp does not necessarily mean the inventory is immediately usable.

The implementation should define whether receiving, put-away, preparation, quality approval, thawing, or another readiness step is required before the runout ends.

### Continuous Episode and Sessionization

Repeated zero-quantity records during one continuous unavailable period should not automatically create several runout events.

The implementation should define sessionization rules such as:

- one runout episode continues until availability is restored;
- a new episode begins only after an approved minimum in-stock interval;
- repeated status updates within one episode are deduplicated;
- temporary quantity fluctuations are smoothed or reviewed;
- and system restarts do not create false new events.

Without sessionization, frequent system polling can multiply one physical runout into many records.

### Minimum Duration

A very brief zero-quantity condition may result from:

- transaction timing;
- delayed receiving;
- count synchronization;
- temporary reservation;
- system latency;
- or another transient condition.

Possible treatments include:

- count every runout regardless of duration;
- require a minimum unavailable duration;
- require at least one failed fulfillment attempt;
- require manager confirmation;
- or use another approved rule.

The source does not define a minimum duration.

### Availability Threshold

A runout may occur before quantity reaches exactly zero.

For example, an item may be effectively unavailable when remaining quantity cannot support:

- one standard portion;
- one complete recipe;
- one case;
- one batch;
- one customer order;
- a food-safety minimum;
- or another approved operational unit.

The implementation should define the threshold in the item’s authoritative unit of measure.

### On-Hand Versus Available Quantity

Possible inventory quantities include:

- on-hand quantity;
- usable quantity;
- available quantity;
- available-to-promise quantity;
- unrestricted quantity;
- projected quantity;
- committed quantity;
- reserved quantity;
- in-transit quantity;
- and expected quantity.

A practical availability calculation may be:

Available Quantity = Usable On-Hand Quantity − Reserved Quantity − Committed Quantity

This is an implementation example and is not shown in the source.

In-transit inventory should not ordinarily end a runout until it is received and operationally available.

### Physical Versus System Runout

A physical runout occurs when usable inventory is not available in operations.

A system runout occurs when the system indicates unavailability.

Possible mismatches include:

- system quantity is zero while stock is physically available;
- system quantity is positive while stock is physically unavailable;
- inventory is in the building but not at the required station;
- inventory is present but expired or damaged;
- inventory is reserved for another channel;
- or inventory is recorded under the wrong item identifier.

The implementation should distinguish physical runouts from record-accuracy problems when possible.

### Partial Runouts

Inventory can be partially unavailable.

Examples include:

- one size is unavailable;
- one flavor is unavailable;
- one modifier is unavailable;
- one location station is out while another has stock;
- dine-in inventory is available while delivery inventory is restricted;
- only part of a batch is usable;
- or a product is available in limited quantity.

Possible treatments include:

- count a runout only when all approved variants are unavailable;
- count each unavailable variant separately;
- count the item as partially unavailable;
- report severity tiers;
- or another approved method.

The source does not define partial-runout treatment.

### Ingredient Runout Versus Menu-Item Runout

An ingredient runout can affect several menu items.

A menu item can also be unavailable because of:

- ingredient shortage;
- packaging shortage;
- equipment failure;
- staffing limitation;
- menu configuration;
- delivery restriction;
- quality hold;
- or another cause.

Possible reporting approaches include:

- count ingredient runouts only;
- count menu-item runouts only;
- count both with separate labels;
- link menu-item unavailability to root-cause ingredients;
- or another approved method.

The source does not define which approach is intended.

### Substitutions

A substitution may preserve customer-facing availability even when the original inventory item runs out.

Possible treatments include:

- original item still counts as a runout;
- approved substitution prevents a menu-item runout;
- substitution is reported as a separate event;
- unapproved substitution counts as an accuracy issue;
- or another approved rule.

The implementation should distinguish:

- inventory runout;
- menu-item unavailability;
- approved substitution;
- emergency purchase;
- and customer-visible failure.

### Menu Availability and “86” Status

A restaurant may mark an item unavailable before physical quantity reaches zero to prevent overselling.

Possible triggers include:

- low remaining quantity;
- forecasted demand;
- ingredient shortage;
- kitchen capacity;
- equipment outage;
- staffing limitation;
- food-safety hold;
- or another operational constraint.

An “86” event is not always an inventory runout.

The implementation should define whether noninventory “86” events are excluded, classified separately, or included.

### Demand Requirement

A runout may exist even when no customer attempts to order the item.

Possible approaches include:

- count any inventory unavailability;
- count only unavailability during operating hours;
- count only unavailability when demand exists;
- count only customer-facing failed fulfillment;
- or report both availability runouts and demand-impacted runouts.

The source does not require a failed customer order.

### Attempted Demand

Potential demand-impact indicators include:

- attempted order;
- rejected order line;
- unavailable-item selection;
- substitution request;
- customer complaint;
- refund;
- cancelled item;
- abandoned cart;
- or another approved signal.

Not all systems capture attempted demand after an item is removed from sale.

A hidden unavailable item can reduce observed attempted demand, so the absence of failed orders does not prove that the runout had no customer impact.

### Operating Hours

The implementation should define whether runouts are counted:

- at all times;
- only during scheduled operating hours;
- only while the relevant service channel is open;
- only during production periods;
- or another approved interval.

A runout discovered after closing may be operationally important for the next day but may not affect current-period customers.

### Scheduled Unavailability

Some items may be intentionally unavailable because of:

- limited-time schedule;
- daypart menu;
- seasonal menu;
- planned menu removal;
- supplier transition;
- scheduled maintenance;
- product test;
- local restriction;
- or another approved reason.

Planned unavailability should not automatically be treated as an inventory runout.

The implementation should define planned-versus-unplanned classifications.

### Product Discontinuation

A discontinued item should ordinarily be removed from the active inventory and menu population.

Otherwise, it may appear as a permanent runout.

The implementation should maintain effective dates for:

- item activation;
- item discontinuation;
- menu activation;
- location eligibility;
- supplier changes;
- and replacement items.

### New Items and Limited-Time Offers

New items and limited-time offers may have:

- uncertain demand;
- limited allocation;
- restricted supply;
- temporary identifiers;
- launch inventory;
- and planned depletion.

The implementation should define whether planned sell-through at the end of a limited-time offer counts as a runout.

### Packaging and Nonfood Items

A restaurant may be unable to fulfill an order because packaging is unavailable even when food ingredients are in stock.

Examples include:

- cups;
- lids;
- bags;
- labels;
- utensils;
- containers;
- napkins;
- seals;
- and catering packaging.

The implementation should define whether packaging runouts are included and whether they are reported separately from food and beverage inventory.

### Warehouse and Commissary Runouts

A warehouse or commissary runout may not immediately create a restaurant runout if locations still have stock.

Possible event levels include:

- supplier runout;
- distribution-center runout;
- commissary runout;
- restaurant runout;
- station runout;
- and customer-facing menu-item runout.

These levels should not be combined without explicit rules.

### Emergency Purchases and Transfers

A location may avoid a customer-facing runout through:

- emergency local purchase;
- interlocation transfer;
- warehouse expedite;
- recipe substitution;
- batch production;
- or another recovery action.

Possible treatments include:

- count the underlying runout event;
- count only customer-facing unavailability;
- report avoided runouts separately;
- or another approved rule.

Recovery activity should not silently erase the fact that normal replenishment failed if the KPI is intended to measure operational inventory control.

### Unit of Measure

Inventory systems may store quantities in:

- each;
- case;
- pound;
- ounce;
- kilogram;
- liter;
- gallon;
- portion;
- batch;
- recipe unit;
- or another unit.

The implementation should define authoritative conversion factors.

Incorrect unit conversion can create false runouts or hide actual runouts.

### Inventory Adjustments

Inventory balances may change because of:

- receiving;
- production;
- sales depletion;
- waste;
- transfer;
- count adjustment;
- spoilage;
- theft;
- donation;
- employee meal;
- comp;
- return;
- vendor credit;
- or another transaction.

The implementation should define which transaction types affect available quantity and how backdated adjustments are handled.

### Negative Inventory

A system may permit negative inventory.

Negative quantity can indicate:

- overselling;
- delayed transaction posting;
- incorrect recipe depletion;
- missed receiving;
- unit-conversion error;
- duplicate depletion;
- or another issue.

Possible treatments include:

- one runout episode begins when quantity first reaches the threshold;
- negative values continue the same episode;
- each negative transaction is not counted as a new runout;
- or another approved rule.

### Inventory Counts and Reconciliation

Physical counts may reveal that a runout began earlier than the recorded timestamp.

Possible policies include:

- use detection time;
- estimate the start time;
- restate the event;
- use the last known positive balance;
- or another approved method.

The source does not define retrospective adjustment.

### Reporting Period

The source refers to a period of time but does not define it.

Possible reporting periods include:

- shift;
- day;
- business day;
- week;
- fiscal week;
- month;
- fiscal period;
- quarter;
- rolling 28 days;
- rolling 90 days;
- or another approved interval.

The implementation should define:

- business date;
- period start and end;
- location time zone;
- data cutoff;
- and treatment of episodes spanning periods.

### Episodes Spanning Reporting Periods

A runout may begin in one reporting period and end in another.

Possible count-attribution methods include:

- count the episode in the period in which it begins;
- count it in every period during which it remains active;
- count it in the period in which it ends;
- allocate duration across periods;
- or another approved rule.

For an event-count KPI, counting the episode once in the period of its start is often the clearest approach, but the source does not specify this.

### Late-Arriving Data

Inventory transactions, counts, transfers, and runout confirmations may arrive after the reporting cutoff.

Possible treatments include:

- restate prior periods;
- freeze historical results;
- report preliminary and final values;
- use an approved close window;
- or another policy.

The source does not define late-arriving data treatment.

### Data Sources

Potential source systems include:

- inventory-management system;
- point-of-sale system;
- order-management system;
- kitchen display system;
- menu-management system;
- recipe system;
- purchasing system;
- receiving system;
- warehouse-management system;
- commissary system;
- supplier portal;
- transfer system;
- waste system;
- customer-service system;
- delivery or marketplace platform;
- employee runout log;
- and another approved source.

The source does not designate an authoritative system.

### Duplicate Events Across Systems

The same runout may be recorded in several systems.

For example:

- an inventory system reaches zero;
- point of sale marks the item unavailable;
- a manager logs an “86” event;
- customer service receives a complaint;
- and a marketplace disables the item.

These records may represent one underlying runout episode.

The implementation should define cross-system linkage and deduplication rules.

### Root-Cause Classification

Possible runout root causes include:

- forecast error;
- ordering error;
- supplier shortage;
- delivery delay;
- receiving error;
- transfer failure;
- recipe-depletion error;
- unit-of-measure error;
- theft;
- waste;
- spoilage;
- quality hold;
- unexpected demand;
- promotion;
- menu change;
- production delay;
- equipment failure;
- storage issue;
- employee execution;
- system integration;
- or another cause.

The source does not define root-cause categories.

A runout count identifies event volume but does not by itself establish cause.

### Severity

Not all runouts have the same operational impact.

Possible severity factors include:

- duration;
- sales demand;
- number of affected menu items;
- customer attempts;
- lost sales;
- substitution availability;
- strategic importance;
- food-safety impact;
- channel coverage;
- and number of locations affected.

Possible severity levels include:

- low;
- moderate;
- high;
- critical;
- or another approved scale.

The source does not weight events by severity.

### Count Versus Duration

Two locations can have the same number of runout events but very different total unavailable time.

Supplementary duration formula:

Total Runout Duration = Sum of Qualifying Runout Episode Durations

Average Runout Duration = Total Runout Duration ÷ Number of Qualifying Runout Episodes

These measures are not part of the displayed source calculation.

### Count Versus Exposure

A raw event count does not account for the number of active items, locations, or operating hours.

Possible exposure measures include:

- active item-location count;
- item-location-days;
- item-location-operating-hours;
- order lines;
- units sold;
- transactions;
- sales;
- or another approved denominator.

A normalized rate may improve comparison across differently sized operations.

### Zero-Exposure Periods

A rate calculation is undefined when the exposure denominator is zero.

For example, a location with no active item-location-days should not receive a `0%` runout rate as though it achieved perfect availability.

Possible outputs include:

- not applicable;
- no qualifying exposure;
- null;
- suppressed;
- or another approved status.

The source count itself does not require a denominator.

### Aggregation Considerations

Inventory Runouts can be aggregated in different ways.

#### Event-Count Sum

Aggregate Inventory Runouts = Sum of Qualifying Runout Events Across Included Locations

This approach preserves total event volume.

#### Average Runouts Per Location

Average Runouts Per Location = Total Qualifying Runout Events ÷ Number of Included Locations

This approach gives a per-location average but does not adjust for active item count or operating exposure.

#### Exposure-Normalized Rate

Runout Rate = Total Qualifying Runout Events ÷ Total Qualifying Exposure Units

This approach supports comparison when exposure is consistently defined.

These methods answer different questions.

The source defines only a count over time.

### Operational Considerations

- Maintain approved item, ingredient, recipe, menu-item, inventory-location, restaurant, warehouse, commissary, supplier, channel, and event identifiers.
- Define the inventory grain used for the KPI.
- Define the item-location grain.
- Define the approved availability threshold.
- Define whether the measure uses on-hand, usable, available, or available-to-promise quantity.
- Define the start and end events for a runout episode.
- Define minimum unavailable duration.
- Define sessionization and deduplication rules.
- Prevent repeated zero-balance records from creating duplicate runout events.
- Define treatment of negative inventory.
- Define treatment of partial availability and variants.
- Define treatment of ingredients versus menu items.
- Define treatment of packaging and operating supplies.
- Define treatment of warehouse, commissary, and restaurant runouts.
- Define treatment of planned unavailability, discontinued items, daypart items, seasonal items, and limited-time offers.
- Define treatment of “86” events caused by noninventory constraints.
- Define treatment of substitutions, emergency purchases, and interlocation transfers.
- Define treatment of reserved, committed, damaged, expired, quarantined, and in-transit inventory.
- Define the authoritative unit of measure and conversion factors.
- Define treatment of receiving, production, sales depletion, waste, transfers, adjustments, returns, and vendor credits.
- Define whether runouts are counted only during operating hours or across all time.
- Define whether demand or attempted demand is required.
- Define the reporting period, business date, time zone, and data cutoff.
- Define treatment of episodes spanning reporting periods.
- Define treatment of late-arriving data and historical restatement.
- Maintain effective-dated item, menu, location, recipe, supplier, and channel mappings.
- Prevent duplicate counting across inventory, point-of-sale, kitchen, menu, purchasing, receiving, warehouse, commissary, delivery, marketplace, and employee-log systems.
- Reconcile inventory balances with receipts, transfers, sales depletion, production, waste, counts, and adjustments.
- Reconcile menu-item unavailability with ingredient and packaging constraints.
- Define root-cause and severity classifications.
- Define whether enterprise reporting uses event-count sums, averages per location, exposure-normalized rates, or another approved method.
- Flag negative event counts and impossible timestamps.
- Monitor data latency, inventory-record accuracy, item activation, and source-system coverage.
- Apply the same item, location, threshold, event, timing, sessionization, substitution, status, and aggregation rules across comparison periods.
- Retain event definitions, source records, inventory balances, mappings, exclusions, overrides, root-cause decisions, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the number of qualifying inventory runout events during a reporting period.
- Compare runout volume across periods, locations, markets, brands, inventory classes, and service channels.
- Identify frequently unavailable ingredients, menu items, packaging, or supplies.
- Identify locations with repeated runout episodes.
- Support forecasting, purchasing, receiving, transfer, production, storage, and replenishment review.
- Distinguish supplier, distribution, commissary, restaurant, and customer-facing availability failures.
- Evaluate whether menu, promotion, pricing, recipe, supplier, technology, or process changes correspond with runout changes.
- Estimate customer impact using attempted demand, substitutions, cancelled items, complaints, and lost-sales measures.
- Analyze runout duration and severity in addition to event count.
- Provide context for Inventory Turnover Rate, Inventory to Sales, Inventory Usage Variance, Order Accuracy by Channel, Customer Satisfaction, Time to Prepare, Waste, and Equipment Reliability.
- Support reconciliation among inventory, point-of-sale, order-management, kitchen, menu, purchasing, receiving, warehouse, commissary, supplier, delivery, and marketplace systems.
- Identify changes requiring operations, procurement, supply chain, menu, training, technology, integration, or data-quality review.

## Interpretation Considerations

A higher Inventory Runout count indicates that more qualifying runout episodes were recorded during the reporting period.

A lower count indicates fewer recorded episodes.

The result may change because of:

- demand volume;
- number of active items;
- number of locations;
- operating hours;
- menu complexity;
- promotions;
- seasonality;
- forecasting;
- purchasing;
- supplier performance;
- delivery timing;
- receiving;
- production;
- transfers;
- waste;
- spoilage;
- theft;
- equipment failure;
- recipe configuration;
- unit conversion;
- inventory-count accuracy;
- item activation;
- runout-detection method;
- sessionization;
- system coverage;
- and data quality.

A higher count does not by itself establish worse performance when the compared operation has more locations, more active items, or longer operating hours.

A lower count does not prove strong availability if runouts are not consistently detected or recorded.

One long critical runout may have more impact than several brief low-demand runouts.

The raw count should therefore be interpreted with duration, exposure, attempted demand, lost sales, substitutions, and severity.

A change in event-definition or item-location grain can change the count even when physical availability remains unchanged.

These interpretation statements are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Inventory Runout Rate per Active Item-Location-Day

Inventory Runout Rate = Number of Qualifying Runout Events ÷ Number of Qualifying Active Item-Location-Days

### Distinct Item Runout Rate

Distinct Item Runout Rate = Number of Distinct Qualifying Items With at Least One Runout ÷ Number of Active Qualifying Items × 100

### Location Runout Rate

Location Runout Rate = Number of Locations With at Least One Qualifying Runout ÷ Number of Included Operating Locations × 100

### Total Runout Duration

Total Runout Duration = Sum of Qualifying Runout Episode Durations

### Average Runout Duration

Average Runout Duration = Total Qualifying Runout Duration ÷ Number of Qualifying Runout Episodes

### Demand-Impacted Runout Rate

Demand-Impacted Runout Rate = Number of Qualifying Runout Episodes With Attempted Demand ÷ Number of Qualifying Runout Episodes × 100

### Substitution Recovery Rate

Substitution Recovery Rate = Number of Demand-Impacted Runout Events Resolved With an Approved Substitution ÷ Number of Demand-Impacted Runout Events × 100

### Runout-Related Lost-Sales Estimate

Runout-Related Lost-Sales Estimate = Sum of Approved Estimated Lost Sales Associated With Qualifying Runout Events

These are supplementary implementation options and are not part of the displayed source calculation.

## Relationship to Inventory Turnover Rate

Inventory Turnover Rate measures the rate at which inventory is sold, used, and replaced.

Inventory Runouts counts availability failures.

High turnover can coexist with frequent runouts when replenishment does not keep pace with demand.

Low turnover can coexist with runouts when inventory is imbalanced across items, locations, or units of measure.

The measures are related but not interchangeable.

## Relationship to Inventory to Sales

Inventory to Sales may compare inventory value or quantity with sales over a defined period.

Inventory Runouts counts unavailability episodes.

A low inventory-to-sales position may increase runout risk, but high aggregate inventory does not prevent item-level runouts when stock is concentrated in the wrong products or locations.

The source does not define a combined formula.

## Relationship to Inventory Usage Variance

Inventory Usage Variance may compare actual inventory usage with expected or theoretical usage.

Unexpected usage variance can contribute to runouts through waste, overportioning, theft, recipe errors, or inaccurate depletion.

A runout can also reveal that the inventory record did not reflect actual usage.

The measures should be reconciled at aligned item, location, and time grains.

## Relationship to Order Accuracy by Channel

Order Accuracy by Channel measures complaint-associated order accuracy within each approved channel.

Inventory runouts can lead to missing items, unapproved substitutions, cancelled lines, or menu mismatches that generate wrong-order complaints.

Approved substitutions and communicated menu changes should be distinguished from inaccurate fulfillment.

## Relationship to Customer Satisfaction

Customer Satisfaction measures customers’ reported perceptions of the experience.

Runouts can reduce satisfaction through unavailable products, substitutions, delays, or cancelled orders.

The effect depends on customer expectation, communication, alternatives, and service recovery.

A runout count does not directly measure customer impact.

## Relationship to Time to Prepare

Time to Prepare may measure production duration.

A runout can increase preparation time when employees search for stock, produce an emergency batch, obtain a transfer, or create a substitute.

Long preparation time may also delay replenishment and extend a runout episode.

The source does not define a direct calculation relationship.

## Relationship to Waste

Waste measures discarded, spoiled, damaged, expired, overproduced, or otherwise unusable inventory under its approved definition.

Waste can contribute to runouts by reducing usable quantity.

Efforts to minimize runouts through excess inventory can also increase waste.

The measures should be balanced rather than optimized independently.

## Relationship to Equipment Reliability

Equipment Reliability may measure the availability or dependable operation of restaurant equipment.

Equipment failure can create an effective inventory runout when stored inventory becomes unusable or production cannot convert ingredients into sellable items.

The underlying issue should be classified as equipment-related rather than silently attributed only to purchasing or replenishment.

## Source Notes and Limitations

The source states that Inventory Runouts tracks the number of Inventory runouts over a given period of time and displays Inventory Runout as the number of inventory runouts over a fix period of time.

It does not define:

- a complete computational formula;
- what qualifies as inventory;
- whether the grain is ingredient, menu item, finished good, packaging, supply, or another item;
- the item-location grain;
- the runout-event definition;
- the availability threshold;
- whether on-hand, usable, available, or available-to-promise quantity is used;
- the start event;
- the end event;
- minimum duration;
- sessionization;
- duplicate-event treatment;
- treatment of repeated zero-balance records;
- treatment of negative inventory;
- treatment of partial runouts;
- treatment of variants;
- treatment of ingredient versus menu-item unavailability;
- treatment of substitutions;
- treatment of planned unavailability;
- treatment of discontinued, seasonal, daypart, and limited-time items;
- treatment of packaging and nonfood supplies;
- treatment of warehouse, commissary, and restaurant runouts;
- treatment of reserved, committed, damaged, expired, quarantined, and in-transit inventory;
- treatment of emergency purchases and transfers;
- whether demand or attempted demand is required;
- treatment of operating versus closed hours;
- treatment of “86” events caused by noninventory constraints;
- unit-of-measure rules;
- treatment of inventory adjustments;
- root-cause classification;
- severity;
- event duration;
- exposure denominator;
- aggregation across items, locations, brands, channels, or periods;
- treatment of episodes spanning reporting periods;
- late-arriving data and restatement;
- the reporting period;
- location, brand, inventory-class, channel, service-mode, or ownership scope;
- source-system requirements;
- minimum data-quality requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
