# Average Customer Dwell Time

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Average Customer Dwell Time

## Faithful Source Transcription

### Description

Customer Dwell Time Is the average amount of time a customer spends In the store.

### How Is It Calculated?

Average Customer Dwell Time = Average time customer spends in store

The source capitalization in “Is” and “In” is preserved above and normalized below.

## Source Calculation Classification

The displayed calculation is descriptive rather than computational.

It identifies the KPI as the average time a customer spends in the store but does not show:

- the visit-level duration calculation;
- a summation;
- a denominator;
- the number of customers or visits included;
- the event that starts dwell time;
- the event that ends dwell time;
- the unit of time;
- or the treatment of incomplete and exceptional visits.

A possible operational formula is:

Average Customer Dwell Time = Sum of Qualifying Customer-Visit Dwell Durations ÷ Number of Qualifying Customer Visits

This normalized formula is an implementation interpretation and is not shown verbatim in the source.

## Cleaned Operational Interpretation

### Definition

Average Customer Dwell Time represents the mean elapsed time that qualifying customers or customer visits remain within the defined restaurant or store experience boundary during a defined reporting period.

### Normalized Calculation

For each qualifying visit:

Customer-Visit Dwell Time = Approved Visit End Timestamp − Approved Visit Start Timestamp

For the reporting population:

Average Customer Dwell Time = Sum of Qualifying Customer-Visit Dwell Times ÷ Number of Qualifying Customer Visits

### Result Type

The result is a duration.

Possible reporting units include:

- seconds;
- minutes;
- hours;
- or another approved time unit.

The implementation should use one consistent unit and disclose any conversion or rounding method.

For example:

- `30 minutes` indicates that the arithmetic mean of qualifying visit durations is 30 minutes;
- `0 minutes` may indicate an instantaneous visit, invalid timestamps, excluded duration, or another exceptional condition; and
- a negative duration ordinarily indicates reversed timestamps, clock errors, incorrect event matching, or another data-quality problem.

### Mean Versus Other Duration Statistics

The source uses the word “average,” which commonly indicates an arithmetic mean, but it does not explicitly define the statistical method.

Possible duration measures include:

#### Arithmetic Mean

Average Customer Dwell Time = Sum of Qualifying Visit Durations ÷ Number of Qualifying Visits

#### Median

Median Customer Dwell Time = Middle Qualifying Visit Duration After Sorting

#### Percentile

A selected percentile, such as the 75th or 90th percentile, describes the duration below which the selected percentage of visits falls.

#### Trimmed Mean

A trimmed mean excludes an approved share of the shortest and longest visit durations before calculating the average.

These methods can produce materially different results when visit duration is skewed or contains outliers.

Only the arithmetic mean directly matches the normalized interpretation of the source wording.

### Customer Versus Visit

The source refers to a customer but does not define whether the measurement unit is:

- one unique person;
- one restaurant visit;
- one seated party;
- one check;
- one order;
- one transaction;
- one loyalty identity;
- one device;
- one reservation;
- one table session;
- one vehicle;
- or another approved unit.

A customer may complete several visits during the reporting period.

Possible calculation approaches include:

- average across visits;
- average across unique customers after first averaging each customer’s visits;
- average across parties;
- average across checks;
- average across tracked devices;
- or another approved method.

These approaches are not interchangeable.

The source wording “average amount of time a customer spends” does not establish whether repeat customers should receive equal customer weight or whether every visit should receive equal visit weight.

### Store Boundary

The source uses “in the store” but does not define the physical or operational boundary.

Possible boundaries include:

- restaurant entrance to exit;
- property entrance to exit;
- parking-lot arrival to departure;
- host check-in to check close;
- seating to table departure;
- order start to fulfillment;
- order placement to pickup;
- drive-thru entry to exit;
- curbside arrival to handoff;
- bar-tab open to close;
- digital check-in to completion;
- or another approved experience boundary.

The selected boundary materially affects the result.

A full property visit includes waiting, ordering, dining, payment, and departure time, while an order-processing interval may include only part of the customer experience.

### Start Event

The implementation should define the event that begins dwell time.

Possible start events include:

- geofence entry;
- door-sensor entry;
- camera-observed entry;
- Wi-Fi or beacon detection;
- reservation check-in;
- host check-in;
- waitlist registration;
- seating;
- table assignment;
- first order-entry action;
- order submission;
- transaction open;
- drive-thru queue entry;
- pickup arrival;
- curbside arrival notification;
- or another approved event.

The source does not select a start event.

The chosen event should be available consistently across the included population.

### End Event

The implementation should define the event that ends dwell time.

Possible end events include:

- geofence exit;
- door-sensor exit;
- camera-observed exit;
- Wi-Fi or beacon departure;
- table departure;
- check close;
- payment completion;
- order fulfillment;
- pickup handoff;
- drive-thru exit;
- parking-lot departure;
- reservation checkout;
- or another approved event.

The source does not select an end event.

A check-close timestamp may occur before or after the customer physically leaves, so transaction closure should not be assumed to equal store departure without disclosure.

### Visit Matching

A valid visit duration requires a correctly matched start and end event.

The implementation should define:

- the identifier used to match events;
- the maximum allowed time between events;
- treatment of repeated entries and exits;
- treatment of temporary exits;
- treatment of missing start events;
- treatment of missing end events;
- treatment of overlapping sessions;
- treatment of duplicate events;
- and treatment of visits spanning business dates.

Possible matching identifiers include:

- anonymous device identifier;
- loyalty identifier;
- reservation identifier;
- table identifier;
- check identifier;
- order identifier;
- vehicle identifier;
- camera-generated session identifier;
- or another approved identifier.

The source does not define an event-matching method.

### Required Definition Decisions

Before implementation, document:

1. what constitutes a customer or qualifying visit;
2. the physical or operational store boundary;
3. the approved start event;
4. the approved end event;
5. the event-matching method;
6. the duration unit;
7. treatment of incomplete, duplicate, overlapping, and exceptional visits;
8. the statistical averaging method;
9. the reporting period; and
10. the included locations, brands, channels, service modes, customer populations, and ownership scope.

### Possible Data Sources

Potential source systems may include:

- reservation systems;
- waitlist systems;
- host systems;
- table-management systems;
- point-of-sale systems;
- payment systems;
- order-management systems;
- kitchen systems;
- drive-thru systems;
- pickup and curbside systems;
- first-party mobile applications;
- loyalty systems;
- Wi-Fi analytics;
- Bluetooth beacons;
- door sensors;
- people counters;
- camera analytics;
- geofencing systems;
- parking systems;
- delivery or marketplace systems;
- or another approved source.

The source does not designate an authoritative data source.

Different sources may measure different portions of the visit and may have different identity, coverage, precision, privacy, and reliability characteristics.

### Direct Observation Versus Proxy Measurement

Customer dwell time may be measured directly or approximated using proxy events.

#### Direct or Near-Direct Measurement

Examples include matched physical entry and exit observations.

#### Transaction Proxy

Examples include transaction-open to transaction-close or order-open to payment-complete.

#### Table Proxy

Examples include seating to table-clear or seating to guest-departure observation.

#### Digital Presence Proxy

Examples include Wi-Fi, beacon, mobile-app, or geofence presence.

A proxy should be labeled as such because it may not equal total physical time in the store.

For example, a check may remain open after a guest leaves, or a device may remain detectable after its owner departs.

### Party-Level Visits

In table service, several customers may visit as one party.

Possible approaches include:

- count one party as one visit;
- assign the same party duration to every guest in the party;
- weight the party duration by guest count;
- calculate a table-session duration;
- use individual customer tracking;
- or another approved method.

These approaches produce different denominators and weighting.

If a party of six remains for 60 minutes:

- party-level averaging contributes one 60-minute visit;
- guest-weighted averaging contributes six customer-visits of 60 minutes; and
- table-session averaging contributes one table session of 60 minutes.

The source does not define the intended method.

### Service-Mode Considerations

Customer dwell time differs by service mode.

Possible segments include:

- full-service dining;
- counter service;
- fast casual;
- drive-thru;
- walk-up;
- pickup;
- curbside;
- first-party delivery pickup;
- third-party delivery-driver pickup;
- bar service;
- catering pickup;
- room service;
- food hall;
- kiosk;
- mobile ordering;
- and another approved service mode.

Combining service modes can make the average difficult to interpret because a drive-thru visit and a seated dining visit have different operating expectations.

The implementation should segment or consistently define service modes.

### Dine-In Versus Off-Premise Visits

For dine-in visits, dwell time may include:

- waiting;
- seating;
- ordering;
- preparation;
- dining;
- payment;
- and departure.

For off-premise visits, dwell time may include only:

- arrival;
- waiting;
- handoff;
- and departure.

Digital ordering time before arrival should not be included in “in the store” dwell time unless the approved boundary intentionally includes it and the label is adjusted.

### Employees, Vendors, and Noncustomers

Physical tracking systems may observe individuals who are not customers.

Possible noncustomer populations include:

- employees;
- contractors;
- vendors;
- delivery drivers;
- maintenance workers;
- inspectors;
- job applicants;
- companions who do not purchase;
- passersby;
- and repeated device detections from fixed equipment.

The implementation should define exclusion rules where the data source permits reliable classification.

The source does not specify whether delivery drivers or nonpurchasing companions qualify as customers.

### Incomplete and Censored Visits

A visit may have a start event without an observed end event or an end event without an observed start event.

Possible treatments include:

- exclude incomplete visits;
- estimate missing timestamps;
- cap the duration at an approved maximum;
- carry the visit into the next reporting period;
- classify it as censored;
- report incomplete visits separately;
- or use another approved rule.

Excluding incomplete visits can bias the result when missingness is not random.

The source does not provide a rule.

### Visits Crossing Midnight or Business-Day Boundaries

A customer visit may begin on one calendar date and end on another.

The implementation should define whether the visit is assigned to:

- start date;
- end date;
- business date;
- the date containing most of the duration;
- each date proportionally;
- or another approved period.

Elapsed duration should use timestamps rather than simple clock-time subtraction when a visit crosses midnight.

### Time Zones and Clock Changes

For multi-unit reporting, timestamps may come from locations in different time zones.

The implementation should define:

- location time zone;
- daylight-saving-time handling;
- source-system time-zone conversion;
- clock synchronization;
- ambiguous repeated times;
- nonexistent local times;
- and reporting-time-zone rules.

Duration should ordinarily be calculated using a consistent elapsed-time basis before presentation in local reporting units.

### Outliers and Maximum Visit Duration

Very long visit durations may result from:

- genuine extended visits;
- open checks left unclosed;
- employee or device misclassification;
- missing exit events;
- repeated entry without session closure;
- overnight events;
- private events;
- catering;
- system outages;
- clock errors;
- or another exception.

Possible controls include:

- an approved maximum visit duration;
- percentile-based review;
- outlier flags;
- separate event categories;
- manual validation;
- or exclusion with audit records.

The source does not define an outlier rule.

Removing long visits can materially change the mean and should be disclosed.

### Very Short Visits

Very short observations may represent:

- true quick pickup;
- abandoned visits;
- doorway pass-through;
- false sensor detection;
- staff movement;
- delivery-driver activity;
- duplicate sessions;
- or another event.

The implementation should define a minimum duration or approved classification rule when appropriate.

### Queue and Wait Time

Customer dwell time may include queue or wait time depending on the selected start event.

Possible intervals include:

- arrival to seating;
- arrival to order placement;
- order placement to fulfillment;
- seating to payment;
- payment to departure;
- and total arrival-to-departure time.

A single total dwell-time measure does not identify which stage caused a change.

Supplementary stage-duration measures may therefore be required for diagnosis.

### Positive and Negative Interpretation

Longer dwell time may indicate:

- relaxed dining;
- strong engagement;
- larger parties;
- higher service intensity;
- longer preparation;
- queueing;
- delayed payment;
- slow table clearing;
- system issues;
- or another condition.

Shorter dwell time may indicate:

- efficient service;
- quick-service design;
- successful pickup;
- lower engagement;
- rushed guests;
- abandoned visits;
- reduced menu complexity;
- or another condition.

The source does not state whether higher or lower dwell time is preferable.

Interpretation depends on concept, service mode, customer expectation, daypart, and operating objective.

### Customer Experience Interpretation

Average Customer Dwell Time does not directly measure customer satisfaction.

A customer may remain longer because of:

- an enjoyable experience;
- a planned social occasion;
- slow service;
- waiting;
- a payment delay;
- crowding;
- or another reason.

Dwell time should therefore be reviewed with customer-satisfaction and operational measures rather than treated as a standalone quality judgment.

### Capacity and Revenue Interpretation

Longer dwell time may reduce available capacity in constrained dine-in environments, while it may also correspond with larger tickets, additional purchases, or a premium experience.

Shorter dwell time may support throughput but does not automatically improve revenue or satisfaction.

The source does not define an optimal dwell-time target or a direct financial relationship.

### Average-of-Averages Risk

Multi-unit reporting should not ordinarily calculate an enterprise average by taking a simple average of location averages unless equal location weighting is intended.

#### Ratio of Totals

Aggregate Average Customer Dwell Time = Total Qualifying Visit Duration Across Locations ÷ Total Qualifying Visits Across Locations

This approach weights locations by visit volume.

#### Average of Location Averages

Average of Location Dwell Times = Sum of Location Average Dwell Times ÷ Number of Included Locations

This approach gives each location equal weight regardless of visit volume.

These methods can produce different results.

The source does not define an aggregation method.

### Coverage and Representativeness

Some tracking methods observe only a subset of customers.

Examples include:

- loyalty members;
- mobile-app users;
- customers who connect to Wi-Fi;
- reservations;
- seated table-service guests;
- card-paying customers;
- vehicles detected by a specific system;
- or customers within camera coverage.

The implementation should disclose:

- measured population;
- estimated coverage rate;
- excluded channels;
- locations without compatible systems;
- changes in sensor coverage;
- and material identity or matching limitations.

A measured subset should not be presented as all customers without qualification.

### Privacy and Data Governance

Some dwell-time methods may involve device, location, reservation, loyalty, or video-derived data.

The implementation should use approved privacy, security, retention, access, consent, and de-identification controls.

The source does not address privacy or data-governance requirements.

Operational reporting should use the minimum identity detail necessary for the approved purpose.

### Operational Considerations

- Maintain approved customer, visit, party, table, check, order, location, device, sensor, channel, and service-mode identifiers.
- Define whether the measurement unit is a customer, visit, party, table session, check, order, device session, or another approved unit.
- Define the physical or operational store boundary.
- Define the authoritative start and end events.
- Define the event-matching identifier and sessionization rules.
- Define treatment of repeated entries, temporary exits, overlapping visits, and split sessions.
- Define treatment of missing start and end events.
- Define treatment of visits that cross midnight or business-date boundaries.
- Define the authoritative time zone and daylight-saving-time rules.
- Synchronize clocks across contributing systems.
- Define the duration unit, rounding, and decimal precision.
- Define minimum and maximum qualifying duration.
- Flag negative, zero, implausibly short, and implausibly long durations.
- Define treatment of customers, parties, companions, children, delivery drivers, vendors, employees, and other noncustomer traffic.
- Define treatment of dine-in, drive-thru, pickup, curbside, bar, catering, delivery-driver, kiosk, and mobile-order visits.
- Segment service modes when their duration expectations differ.
- Define treatment of cancelled, abandoned, no-show, refunded, complimentary, employee, test, duplicate, and partially completed visits or transactions.
- Define whether transaction timestamps are direct measures or proxies.
- Document source-system and sensor coverage.
- Prevent duplicate counting across reservation, waitlist, table, point-of-sale, payment, mobile, Wi-Fi, beacon, camera, and geofence systems.
- Define the reporting period, business date, and data cutoff.
- Define whether aggregation uses a ratio of totals, average of group averages, guest weighting, party weighting, or another method.
- Reconcile measured visits with reservation, seating, order, transaction, payment, people-count, and traffic records.
- Monitor changes in coverage, sensor placement, application adoption, identity matching, and event logic.
- Apply the same visit, boundary, timestamp, matching, duration, status, channel, outlier, and aggregation rules across comparison periods.
- Retain event definitions, matching logic, exclusions, overrides, source records, privacy controls, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the average elapsed time of qualifying customer visits.
- Compare dwell time across periods, locations, brands, dayparts, channels, and service modes.
- Identify locations or periods with unexpectedly long or short visits.
- Support capacity, seating, queue, staffing, service-flow, pickup, drive-thru, and layout decisions.
- Evaluate whether menu, process, staffing, technology, layout, or service-model changes correspond with dwell-time changes.
- Segment total visit time into waiting, ordering, preparation, dining, payment, and departure stages when supporting events are available.
- Provide context for Customer Retention, Customer Satisfaction, Table Turnover Rate, Table Turnover Rate by Server, Occupancy By Day Part, Time to Prepare, and Average Ticket Time.
- Support reconciliation among reservation, waitlist, seating, point-of-sale, payment, sensor, and traffic systems.
- Identify changes requiring operations, staffing, facilities, technology, customer-experience, integration, privacy, or data-quality review.

## Interpretation Considerations

A higher Average Customer Dwell Time indicates a longer mean duration for the included customer or visit population.

A lower result indicates a shorter mean duration.

The result may change because of:

- service mode;
- daypart;
- party size;
- menu mix;
- customer occasion;
- seating availability;
- queue length;
- staffing;
- preparation time;
- payment time;
- table-clearing time;
- operating hours;
- promotions;
- events;
- weather;
- location layout;
- technology;
- tracking coverage;
- session-matching rules;
- outlier treatment;
- and data quality.

A longer result does not by itself establish a better or worse customer experience.

A shorter result does not by itself establish greater efficiency.

The arithmetic mean may be strongly influenced by a small number of long visits.

Changes in customer or channel mix can change the average even when duration within each segment remains stable.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Median Customer Dwell Time

Median Customer Dwell Time = Median of Qualifying Customer-Visit Dwell Durations

### Dwell-Time Percentile

Dwell-Time Percentile = Selected Percentile of Qualifying Customer-Visit Dwell Durations

### Average Wait Time

Average Wait Time = Sum of Qualifying Arrival-to-Service-Start Durations ÷ Number of Qualifying Visits

### Average Seated Time

Average Seated Time = Sum of Qualifying Seating-to-Departure Durations ÷ Number of Qualifying Seated Visits

### Average Pickup Dwell Time

Average Pickup Dwell Time = Sum of Qualifying Arrival-to-Handoff Durations ÷ Number of Qualifying Pickup Visits

### Visits Exceeding Target Rate

Visits Exceeding Target Rate = Number of Qualifying Visits Above the Approved Dwell-Time Target ÷ Total Number of Qualifying Visits × 100

These are supplementary implementation options and are not part of the displayed source calculation.

## Relationship to Customer Retention

Customer Retention may measure whether customers return over time.

Average Customer Dwell Time measures visit duration.

Longer or shorter visits may influence future behavior, but the source does not define a direct causal relationship or combined calculation.

The measures should be segmented by customer, occasion, and service mode before interpretation.

## Relationship to Customer Satisfaction

Customer Satisfaction may measure customer perceptions or reported experience.

Average Customer Dwell Time measures elapsed time.

A customer may report high satisfaction during a long planned meal or low satisfaction during a long delay.

The measures are related but not interchangeable.

## Relationship to Table Turnover Rate

Table Turnover Rate may measure how often tables are reused during an operating period.

Longer seated dwell time can reduce table-turn opportunities when capacity is constrained, but the relationship depends on operating hours, table availability, party size, cleaning time, and demand.

The source does not define a combined formula.

## Relationship to Table Turnover Rate by Server

Table Turnover Rate by Server may attribute table-use cycles to an employee or service team.

Average Customer Dwell Time can provide context for server-level turnover, but employee comparisons should account for party size, section, daypart, menu mix, service style, and guest preference.

Dwell time should not be treated as proof of individual employee performance without supporting review.

## Relationship to Occupancy By Day Part

Occupancy By Day Part may measure the share or level of available capacity in use during defined periods.

Dwell time affects how long capacity remains occupied, while occupancy also depends on arrival volume and available capacity.

The measures answer related but different questions.

## Relationship to Time to Prepare

Time to Prepare may measure production duration.

Longer preparation can increase total customer dwell time, but dwell time also includes waiting, ordering, dining, payment, and departure stages.

The source does not define a direct calculation relationship.

## Relationship to Average Ticket Time

Average Ticket Time may measure order-processing, production, service, or check duration depending on its approved definition.

Average Customer Dwell Time measures the broader customer-visit duration when the store boundary includes more than the ticket interval.

The measures may overlap but should not be treated as interchangeable without aligned start and end events.

## Source Notes and Limitations

The source states that Customer Dwell Time is the average amount of time a customer spends in the store and displays Average Customer Dwell Time as the average time a customer spends in the store.

It does not define:

- a computational averaging formula;
- whether the unit is a customer, visit, party, table, check, order, transaction, device, vehicle, or another unit;
- the store or experience boundary;
- the visit start event;
- the visit end event;
- event-matching or sessionization rules;
- the time unit;
- rounding or decimal precision;
- whether the statistic is a mean, median, percentile, or another average;
- treatment of repeat customers;
- treatment of parties and guest-count weighting;
- treatment of employees, vendors, delivery drivers, companions, and other noncustomer traffic;
- treatment of dine-in, drive-thru, pickup, curbside, bar, catering, kiosk, mobile, or delivery-related visits;
- treatment of missing, duplicate, overlapping, incomplete, or censored visits;
- treatment of visits crossing midnight or business dates;
- treatment of time zones and clock changes;
- minimum or maximum duration;
- outlier treatment;
- data-source requirements;
- tracking coverage and representativeness;
- privacy and data-governance requirements;
- aggregation across locations, dayparts, channels, or service modes;
- the reporting period;
- location, brand, customer-population, channel, service-mode, or ownership scope; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
