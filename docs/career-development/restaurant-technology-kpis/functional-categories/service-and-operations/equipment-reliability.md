# Equipment Reliability

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Equipment Reliability

## Faithful Source Transcription

### Description

Tracks the reliability of equipment by monitoring failures and maintenance reports. Higher than normal equipment failure over different types of equipment may indicate electrical problems in the restaurant.

### How Is It Calculated?

Equipment Reliability = (Total Hours − Outage Hours) ÷ Total Hours

## Source Calculation Classification

The displayed formula calculates an availability ratio:

Equipment Reliability Ratio = (Total Hours − Outage Hours) ÷ Total Hours

An equivalent form is:

Equipment Reliability Ratio = Uptime Hours ÷ Total Hours

where:

Uptime Hours = Total Hours − Outage Hours

To express the result as a percentage:

Equipment Reliability Percentage = Equipment Reliability Ratio × 100

The multiplication by `100` is not shown in the source formula.

When the formula is applied consistently:

- `1.00` or `100%` indicates no qualifying outage hours during the included time;
- `0.95` or `95%` indicates qualifying equipment was available for `95%` of included time;
- `0.00` or `0%` indicates all included time was classified as outage time;
- a result above `1.00` or `100%` ordinarily indicates negative outage hours, duplicated denominator hours, incompatible aggregation, or another data-quality problem; and
- a result below `0.00` ordinarily indicates outage hours exceed total hours, overlapping outages were double counted, or another calculation problem.

The source labels the metric Equipment Reliability, but the displayed formula is more specifically an availability calculation because it measures the share of included time not classified as outage time.

Reliability can also refer to the frequency with which equipment fails over time. The source references failures and maintenance reports but does not provide a failure-frequency formula.

The displayed formula does not define:

- the equipment population;
- the asset grain;
- whether Total Hours means calendar hours, scheduled operating hours, required production hours, energized hours, or another time base;
- whether Outage Hours includes planned maintenance;
- whether partial loss of function counts as an outage;
- whether redundant equipment affects the calculation;
- outage start and end events;
- minimum outage duration;
- treatment of overlapping outages;
- treatment of repeated status updates;
- location, brand, equipment-type, or ownership scope;
- treatment of new, retired, replaced, or temporarily inactive equipment;
- reporting-period boundaries;
- aggregation across assets or locations;
- or treatment of zero Total Hours.

## Cleaned Operational Interpretation

### Definition

Equipment Reliability represents the proportion of approved equipment time during which qualifying restaurant equipment is capable of performing its required operational function, measured by subtracting qualifying outage time from the approved total-time basis.

### Normalized Calculation

Equipment Reliability Ratio = (Qualifying Total Equipment Hours − Qualifying Equipment Outage Hours) ÷ Qualifying Total Equipment Hours

Equipment Reliability Percentage = Equipment Reliability Ratio × 100

Equivalent form:

Equipment Reliability Percentage = Qualifying Uptime Hours ÷ Qualifying Total Equipment Hours × 100

where:

Qualifying Uptime Hours = Qualifying Total Equipment Hours − Qualifying Equipment Outage Hours

The numerator and denominator should use:

- the same equipment population;
- the same reporting period;
- the same location and organizational scope;
- the same time basis;
- the same operating-status rules;
- and the same data cutoff.

### Result Type

The result is ordinarily a ratio between `0.00` and `1.00`, or a percentage between `0%` and `100%`.

Examples:

- Total Hours `100`, Outage Hours `0` produces `1.00` or `100%`;
- Total Hours `100`, Outage Hours `5` produces `0.95` or `95%`;
- Total Hours `40`, Outage Hours `10` produces `0.75` or `75%`;
- Total Hours `24`, Outage Hours `24` produces `0.00` or `0%`.

The source does not specify rounding or decimal precision.

The implementation should define whether reporting uses:

- a decimal ratio;
- a whole-number percentage;
- a percentage with one decimal place;
- a percentage with two decimal places;
- or another approved presentation.

### Availability Versus Reliability

The displayed formula measures availability because it compares available time with total included time.

A separate failure-frequency concept may be measured using:

Mean Time Between Failures = Qualifying Operating Time ÷ Number of Qualifying Failures

or:

Failure Rate = Number of Qualifying Failures ÷ Qualifying Operating Time

Those formulas are supplementary and are not shown in the source.

An asset can have:

- high availability with frequent short failures;
- low availability with one long failure;
- few failures but long repair times;
- or many failures that are restored quickly.

Availability, failure frequency, and repair duration should therefore be labeled separately.

### Equipment Population

The implementation should define which equipment is included.

Possible equipment classes include:

- cooking equipment;
- ovens;
- fryers;
- grills;
- ranges;
- broilers;
- steamers;
- holding equipment;
- refrigeration;
- freezers;
- ice machines;
- dishwashing equipment;
- sinks and sanitation systems;
- beverage equipment;
- coffee equipment;
- point-of-sale terminals;
- payment devices;
- kiosks;
- kitchen display systems;
- printers;
- network equipment;
- internet connectivity equipment;
- power systems;
- electrical panels;
- generators;
- heating, ventilation, and air-conditioning systems;
- fire and life-safety systems;
- security systems;
- drive-thru equipment;
- delivery shelving or lockers;
- lighting;
- plumbing systems;
- water heaters;
- grease-management equipment;
- waste equipment;
- vehicles;
- warehouse equipment;
- commissary equipment;
- and another approved asset class.

Different equipment types may require different availability windows and outage definitions.

The source does not specify whether technology equipment and facility systems are included with kitchen equipment.

### Asset Grain

The implementation should define the asset level at which reliability is measured.

Possible grains include:

- individual serialized asset;
- equipment unit;
- station;
- equipment group;
- system;
- subsystem;
- location;
- brand;
- market;
- or enterprise.

An individual fryer vat, complete fryer, cook line, or entire kitchen can each produce a different result.

The lowest practical grain is ordinarily an individual maintainable asset or approved functional unit.

The asset identifier should remain stable through maintenance, relocation, and reporting periods.

### Asset Hierarchy

Equipment may belong to a hierarchy such as:

- enterprise;
- brand;
- market;
- restaurant;
- area;
- station;
- system;
- asset;
- component.

The implementation should maintain approved parent-child relationships.

A component outage may or may not make the parent asset unavailable.

For example:

- one failed burner may reduce grill capacity without eliminating all grill function;
- one failed fryer vat may leave other vats operational;
- one failed point-of-sale terminal may leave the location able to transact;
- one failed refrigeration compressor may disable an entire walk-in cooler;
- and one failed network device may affect several dependent systems.

The relationship between component failure and functional outage should be defined.

### Total Hours

The denominator requires an approved definition of Total Hours.

Possible time bases include:

- calendar hours;
- scheduled restaurant operating hours;
- scheduled equipment-use hours;
- required production hours;
- energized hours;
- staffed hours;
- service-channel hours;
- maintenance-supported hours;
- or another approved basis.

These time bases are not interchangeable.

Using calendar hours may penalize assets for overnight outages even when the restaurant is closed.

Using scheduled operating hours may better reflect customer-facing availability but may exclude downtime that prevents opening or requires overnight repair.

The chosen time base should match the purpose of the KPI.

### Calendar-Hour Basis

Under a calendar-hour basis:

Total Hours = Number of Included Assets × Calendar Hours in the Reporting Period

For one asset over one seven-day week:

Total Hours = 1 Asset × 168 Calendar Hours

This approach provides a continuous availability view.

It may be inappropriate for equipment that is intentionally used only during limited hours.

### Scheduled-Operating-Hour Basis

Under a scheduled-operating-hour basis:

Total Hours = Sum of Scheduled Required Hours Across Included Assets

For one asset required for ten hours per day across seven days:

Total Hours = 70 Scheduled Required Hours

This basis focuses on time when the asset is expected to support operations.

The implementation should define whether pre-opening preparation, post-closing cleaning, and overnight production are included.

### Required-Function Basis

Some equipment is required only for specific:

- dayparts;
- menu items;
- service channels;
- production schedules;
- maintenance tests;
- or emergency conditions.

A required-function basis includes only approved periods when the asset is expected to perform its function.

The implementation should maintain effective-dated schedules by asset, location, daypart, and operational role.

### Outage Hours

Outage Hours should represent qualifying time during which included equipment cannot perform its approved required function.

A normalized calculation is:

Outage Duration = Qualifying Outage End Timestamp − Qualifying Outage Start Timestamp

Total Outage Hours = Sum of Deduplicated Qualifying Outage Durations

The implementation should define whether outage time begins when:

- the asset fails;
- an alarm occurs;
- an employee reports the problem;
- a maintenance request is created;
- the asset is marked out of service;
- operations stop using the asset;
- the first affected order occurs;
- or another approved event occurs.

The source does not select a start event.

### Outage End

The implementation should define whether outage time ends when:

- the equipment restarts;
- full function is restored;
- a technician completes repair;
- the asset passes testing;
- a manager accepts the repair;
- the maintenance request is closed;
- a replacement asset becomes operational;
- or another approved event occurs.

A work order closed before successful operational testing should not automatically end the outage.

A repaired asset awaiting sanitation, calibration, warm-up, cooldown, inspection, or regulatory approval may remain unavailable.

### Failure Detection Delay

The actual failure may occur before it is reported.

Possible timestamps include:

- failure occurrence;
- system alarm;
- employee detection;
- maintenance-request creation;
- technician dispatch;
- repair start;
- repair completion;
- validation;
- and return to service.

When occurrence time is unknown, the implementation should define whether outage duration starts at detection time or uses an approved estimate.

Detection-time measurement can understate downtime when failures are discovered late.

### Planned Versus Unplanned Outages

Outages may be:

- planned preventive maintenance;
- planned cleaning;
- planned calibration;
- planned inspection;
- planned replacement;
- scheduled facility shutdown;
- unplanned failure;
- emergency repair;
- supplier-service interruption;
- utility interruption;
- safety shutdown;
- or another approved category.

Possible KPI treatments include:

- include all outages;
- exclude approved planned maintenance;
- report planned and unplanned availability separately;
- include only customer-impacting outages;
- or another approved rule.

The source does not define planned-maintenance treatment.

Planned maintenance should not be silently excluded if it occurs during required operating time and disrupts service.

### Scheduled Maintenance Outside Required Hours

Maintenance completed outside the asset’s approved required window may create no qualifying outage hours under an operating-hour basis.

It may still be important for:

- maintenance workload;
- labor cost;
- parts cost;
- safety;
- or long-term reliability.

The implementation should report maintenance activity separately when it does not affect availability.

### Partial Outages

Equipment may remain partly functional.

Examples include:

- one fryer vat unavailable;
- one oven deck unavailable;
- reduced refrigeration capacity;
- intermittent temperature control;
- one point-of-sale terminal unavailable;
- degraded network speed;
- one drive-thru headset unavailable;
- reduced ventilation capacity;
- one beverage flavor unavailable;
- or another partial loss.

Possible treatments include:

- count the asset as fully unavailable;
- apply a capacity-loss percentage;
- classify the outage as degraded operation;
- count only the affected component;
- or another approved rule.

The source does not define partial-outage treatment.

### Capacity-Weighted Availability

When partial outages are material, a supplementary capacity-weighted formula may be used:

Capacity-Weighted Availability = Sum of Available Capacity Hours ÷ Sum of Total Capacity Hours × 100

For example, if one of four identical fryer vats is unavailable for two hours, the capacity loss may be two vat-hours rather than two full-fryer hours.

This method is supplementary and is not displayed in the source.

### Degraded Performance

Equipment can operate while failing to meet required performance.

Examples include:

- slow heat-up;
- unstable temperature;
- reduced throughput;
- intermittent restart;
- inaccurate calibration;
- excessive energy use;
- weak network performance;
- printer errors;
- incomplete cooking;
- or another degraded condition.

The implementation should define whether degraded performance counts as:

- available;
- unavailable;
- partially available;
- a separate degraded-state category;
- or another status.

A binary uptime calculation can hide significant operational degradation.

### Intermittent Failures

An asset may repeatedly fail and restart.

The implementation should define:

- minimum outage duration;
- minimum restored interval;
- whether repeated failures are separate events;
- whether one continuous problem is sessionized as one outage;
- and how status flapping is handled.

Without sessionization, automated monitoring may create many short outage records for one underlying incident.

### Minimum Outage Duration

Brief interruptions may result from:

- system polling;
- sensor noise;
- power fluctuation;
- restart;
- cleaning;
- normal cycling;
- operator error;
- or another temporary event.

Possible treatments include:

- count every interruption;
- require a minimum duration;
- require operational impact;
- require maintenance confirmation;
- or another approved rule.

The source does not define a minimum duration.

### Overlapping Outages

Several records may refer to the same asset outage.

Examples include:

- automated alarm;
- employee report;
- maintenance ticket;
- vendor ticket;
- manager log;
- and accounting repair record.

These records should not automatically create several outage durations.

The implementation should deduplicate overlapping records by:

- asset;
- location;
- time interval;
- failure code;
- work order;
- incident;
- and another approved key.

For one asset, overlapping outage intervals should ordinarily be unioned before total duration is calculated.

### Multiple Simultaneous Asset Outages

When several assets are unavailable at the same time, aggregation can be performed in different ways.

#### Asset-Hour Method

Total Hours = Sum of Included Hours Across Assets

Outage Hours = Sum of Qualifying Outage Hours Across Assets

Equipment Reliability = (Total Asset Hours − Total Asset Outage Hours) ÷ Total Asset Hours

This method weights every included asset-hour equally unless another weighting scheme is applied.

#### Location Functional-Availability Method

A location may be classified as unavailable only when the combined outages prevent an approved function.

This approach may avoid overstating impact when redundant assets remain available.

The source does not define which aggregation method is intended.

### Redundant Equipment

A location may have backup or redundant equipment.

Examples include:

- several fryers;
- several ovens;
- multiple point-of-sale terminals;
- backup internet;
- backup refrigeration;
- spare printers;
- generators;
- or another redundant configuration.

An individual asset can be unavailable while the required operational function remains available.

The implementation should distinguish:

- asset availability;
- functional-system availability;
- capacity availability;
- and location operating availability.

### Criticality

Not all equipment has equal operational importance.

Possible criticality levels include:

- critical;
- high;
- moderate;
- low;
- or another approved scale.

Criticality may reflect:

- food-safety impact;
- life-safety impact;
- sales impact;
- production dependency;
- service-channel dependency;
- legal or regulatory requirement;
- replacement availability;
- repair lead time;
- and redundancy.

The source does not apply criticality weighting.

A simple asset-hour average can allow many low-impact assets to obscure poor reliability among critical equipment.

### Criticality-Weighted Availability

A supplementary weighted calculation may be:

Weighted Equipment Reliability = Sum of Asset Reliability × Approved Asset Weight ÷ Sum of Approved Asset Weights

Possible weights include:

- criticality score;
- replacement value;
- expected sales impact;
- capacity;
- required operating hours;
- or another approved basis.

This is an implementation option and is not shown in the source.

### Maintenance Reports

The source states that Equipment Reliability tracks failures and maintenance reports.

Maintenance reports may include:

- preventive-maintenance work orders;
- corrective-maintenance work orders;
- emergency tickets;
- inspection findings;
- vendor service records;
- warranty claims;
- parts requests;
- calibration records;
- cleaning records;
- safety checks;
- and another approved maintenance record.

A maintenance report does not automatically represent an outage.

The implementation should define which report types:

- create an outage;
- confirm an outage;
- explain an outage;
- document preventive work;
- or provide supplementary context.

### Failure Event Definition

A qualifying equipment failure should require an approved definition.

Possible definitions include:

- unplanned inability to perform required function;
- alarm requiring intervention;
- repair work order;
- safety shutdown;
- repeated malfunction;
- performance below approved tolerance;
- replacement of a failed component;
- or another approved event.

Routine maintenance, cleaning, inspection, and planned replacement should not automatically be labeled failures.

### Failure Count

A supplementary failure-count measure may be:

Equipment Failure Count = Number of Distinct Qualifying Equipment Failure Events During the Reporting Period

The implementation should define event sessionization and deduplication.

A failure count measures event frequency, not outage duration.

### Mean Time Between Failures

A supplementary reliability measure is:

Mean Time Between Failures = Qualifying Equipment Operating Time ÷ Number of Qualifying Failures

The measure is undefined when there are no qualifying failures unless an approved censored-period convention is used.

Mean Time Between Failures is not shown in the source formula.

### Mean Time to Repair

A supplementary maintainability measure is:

Mean Time to Repair = Total Qualifying Corrective Repair Duration ÷ Number of Completed Qualifying Repairs

Repair duration may differ from outage duration because outage time can include:

- detection delay;
- technician response;
- waiting for parts;
- waiting for approval;
- testing;
- sanitation;
- and return-to-service delay.

The source does not provide a repair-time formula.

### Response and Resolution Components

Outage duration can be decomposed into:

- detection time;
- acknowledgment time;
- dispatch time;
- travel time;
- diagnosis time;
- waiting-for-parts time;
- repair time;
- testing time;
- sanitation or calibration time;
- approval time;
- and return-to-service time.

These components can help identify why availability is low.

They should not be added twice when intervals overlap.

### Waiting for Parts

An asset may remain unavailable while waiting for:

- parts;
- vendor approval;
- warranty authorization;
- replacement equipment;
- technician availability;
- regulatory inspection;
- utility service;
- or another dependency.

This time should ordinarily remain within outage duration when the asset is still unable to perform its required function.

The implementation may classify delay reasons separately.

### Temporary Workarounds

Operations may use:

- backup equipment;
- reduced menu;
- manual process;
- temporary rental;
- interlocation production;
- alternative station;
- mobile hotspot;
- or another workaround.

Possible treatments include:

- individual asset remains unavailable;
- functional service is considered restored;
- capacity is partially restored;
- or another approved status.

The implementation should distinguish asset repair from operational recovery.

### Replacement Equipment

When a failed asset is replaced, the implementation should define:

- whether the original asset’s outage ends when the replacement becomes functional;
- whether the replacement receives a new asset identifier;
- whether reliability history follows the asset or location function;
- and how temporary rentals are classified.

Asset-level reporting and functional-location reporting can answer different questions.

### Preventive Maintenance

Preventive maintenance may reduce future failures but can create planned downtime.

Possible supplementary measures include:

- preventive-maintenance completion rate;
- overdue preventive-maintenance count;
- preventive-to-corrective work-order ratio;
- and post-maintenance failure rate.

The source references maintenance reports but does not define preventive-maintenance measures.

### Corrective Maintenance

Corrective maintenance addresses detected failures or degradation.

The implementation should define:

- corrective work-order types;
- severity;
- priority;
- response target;
- resolution target;
- parts usage;
- labor time;
- vendor involvement;
- and closure requirements.

A closed corrective work order should be reconciled to the outage end and return-to-service status.

### Electrical-Problem Indicator

The source states that higher-than-normal equipment failure across different types of equipment may indicate electrical problems in the restaurant.

This is a diagnostic indicator, not proof of electrical causation.

A pattern across equipment types may also reflect:

- utility interruption;
- voltage instability;
- power-quality issues;
- network failure;
- environmental conditions;
- flooding;
- heat;
- maintenance backlog;
- common installation error;
- shared operator practices;
- reporting changes;
- aging assets;
- or another common cause.

Suspected electrical problems should be evaluated through approved safety and technical procedures.

The KPI should not be used to diagnose or authorize electrical work by unqualified personnel.

### Cross-Equipment Failure Pattern

A possible supplementary indicator is:

Locations With Cross-Equipment Failure Pattern = Count of Locations Meeting the Approved Multi-Equipment Failure Threshold

The implementation should define:

- number of distinct equipment types;
- failure count;
- time window;
- location scope;
- severity;
- and exclusions.

This is an implementation option and is not shown in the source.

### Root-Cause Classification

Possible root causes include:

- electrical supply;
- electrical component;
- mechanical wear;
- refrigeration failure;
- plumbing;
- network;
- software;
- firmware;
- operator error;
- cleaning or sanitation;
- misuse;
- installation;
- preventive-maintenance lapse;
- vendor defect;
- utility interruption;
- environmental condition;
- physical damage;
- parts shortage;
- normal end of life;
- unknown;
- or another approved category.

The source does not define root-cause categories.

Root cause should be assigned only when supported by maintenance or investigation evidence.

### Failure-Code Standardization

Different systems or vendors may use different failure descriptions.

The implementation should maintain mappings for:

- source failure code;
- normalized failure category;
- component;
- symptom;
- cause;
- remedy;
- severity;
- and operational impact.

Free-text maintenance notes should not be the only source of structured reporting when standardized codes are available.

### Asset Master Data

The implementation should maintain:

- asset identifier;
- serial number;
- manufacturer;
- model;
- equipment type;
- component hierarchy;
- location;
- station;
- installation date;
- acquisition date;
- in-service date;
- retirement date;
- warranty;
- ownership;
- lease status;
- maintenance vendor;
- criticality;
- expected operating schedule;
- and replacement asset.

Missing or duplicate asset identifiers can distort reliability calculations.

### New Equipment

New assets may have:

- installation testing;
- commissioning;
- early-life failures;
- incomplete schedules;
- warranty work;
- and limited reporting history.

The implementation should define when a new asset enters the denominator.

Possible rules include:

- installation completion;
- commissioning approval;
- first operational use;
- placed-in-service date;
- or another approved event.

### Retired Equipment

A retired asset should leave the denominator on its approved retirement date.

An asset awaiting disposal should not continue accumulating Total Hours unless it remains operationally required.

The implementation should distinguish:

- temporarily inactive;
- seasonal;
- stored;
- under long-term repair;
- replaced;
- and retired.

### Temporarily Inactive Equipment

Equipment may be intentionally inactive because of:

- seasonal closure;
- menu change;
- construction;
- remodel;
- low demand;
- temporary location closure;
- or another approved reason.

Possible treatments include:

- exclude inactive scheduled hours;
- retain calendar-hour measurement;
- report inactive status separately;
- or another approved rule.

The source does not define inactive-asset treatment.

### Location Closures

A closed restaurant may have equipment that is technically functional but not required.

The implementation should define treatment of:

- permanent closure;
- temporary closure;
- remodel;
- weather closure;
- utility closure;
- emergency closure;
- and scheduled seasonal closure.

If the closure is caused by equipment failure, excluding all closed hours could understate the operational impact.

### Utility Outages

Equipment can be unavailable because of:

- electricity outage;
- gas interruption;
- water interruption;
- internet outage;
- telecommunications failure;
- or another utility issue.

Possible treatments include:

- classify each dependent asset as unavailable;
- classify one shared utility-system outage;
- classify the location function as unavailable;
- or report both asset and common-cause impact.

Counting every dependent asset can materially increase asset-hour outage totals.

The methodology should disclose the chosen approach.

### Common-Cause Failures

One event may affect several equipment types.

Examples include:

- electrical-panel failure;
- network outage;
- water interruption;
- refrigeration-system failure;
- fire-suppression activation;
- flooding;
- or another shared cause.

The implementation should maintain an incident identifier linking related asset outages.

This supports both:

- asset-level availability; and
- common-cause incident analysis.

### Safety and Regulatory Shutdowns

Equipment may be removed from service because of:

- food-safety concern;
- fire-safety concern;
- employee-safety concern;
- inspection failure;
- recall;
- regulatory order;
- or another safety requirement.

Such time should ordinarily remain unavailable until approved return-to-service criteria are satisfied.

Safety-related outages should be classified and escalated separately.

### Data Sources

Potential source systems include:

- computerized maintenance-management system;
- work-order system;
- vendor-maintenance portal;
- equipment-monitoring platform;
- building-management system;
- internet or network monitoring;
- point-of-sale monitoring;
- kitchen display monitoring;
- refrigeration monitoring;
- utility records;
- asset-management system;
- facilities system;
- employee issue log;
- manager log;
- accounting system;
- purchasing system;
- warranty system;
- and another approved source.

The source does not designate an authoritative system.

### Maintenance-Report Completeness

Reliability can appear artificially high when failures are not reported.

The implementation should monitor:

- locations submitting maintenance reports;
- assets with monitoring coverage;
- unresolved work orders;
- missing outage timestamps;
- missing return-to-service timestamps;
- vendor-report delays;
- and unlinked work orders.

A low maintenance-report count does not necessarily indicate high reliability.

### Automated Versus Manual Monitoring

Automated monitoring may capture short interruptions that employees do not report.

Manual reports may capture operational problems not visible to sensors.

Possible discrepancies include:

- sensor reports outage while employees continue operating;
- employees report failure while sensor remains normal;
- maintenance ticket exists without an equipment identifier;
- automated alert is duplicated by several systems;
- or another mismatch.

The implementation should define reconciliation and validation rules.

### Missing Outage End Time

An outage record may lack a completion timestamp.

Possible treatments include:

- continue outage through reporting cutoff;
- estimate using work-order closure;
- use last-known unavailable status;
- suppress the asset result;
- or another approved rule.

Automatically assigning zero duration would understate downtime.

### Missing Total-Hour Schedule

An asset may lack an approved operating schedule.

Possible treatments include:

- use calendar hours;
- use location operating hours;
- apply equipment-type default schedule;
- suppress the KPI;
- or another approved rule.

The chosen fallback should be disclosed and monitored.

### Zero Total Hours

When Total Hours equals zero, the displayed formula is undefined.

Possible outputs include:

- not applicable;
- no qualifying scheduled time;
- inactive asset;
- null;
- suppressed;
- or another approved status.

A zero-hour asset should not receive `100%` reliability automatically.

### Negative Outage Hours

Negative outage duration may result from:

- reversed timestamps;
- time-zone mismatch;
- daylight-saving handling;
- correction logic;
- or another data problem.

Negative outage hours should be rejected or corrected before calculation.

### Outage Hours Exceeding Total Hours

Outage Hours may exceed Total Hours because of:

- overlapping records;
- duplicate tickets;
- incompatible time bases;
- outages outside the denominator window;
- multiple components counted against one asset;
- or another data-quality issue.

The implementation should:

- clip outage intervals to the denominator window;
- union overlapping intervals at the approved grain;
- investigate duplicated records;
- and flag remaining invalid results.

### Time Zones and Daylight Saving

The implementation should define:

- location time zone;
- storage time zone;
- conversion rules;
- daylight-saving transitions;
- overnight business dates;
- and reporting cutoffs.

An elapsed-hour calculation should use actual timestamps rather than assuming every local day has exactly 24 hours.

### Reporting Period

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
- year;
- or another approved interval.

The implementation should define:

- period start and end;
- location time zone;
- data cutoff;
- and treatment of outages spanning periods.

### Outages Spanning Reporting Periods

A single outage may cross period boundaries.

The outage duration should ordinarily be allocated to each period based on overlap with the period’s approved time window.

The failure event itself may be counted once in the period in which it begins.

Failure count and outage duration should therefore use separately documented attribution rules.

### Late-Arriving Maintenance Data

Maintenance and vendor records may arrive after a reporting period closes.

Possible treatments include:

- restate prior periods;
- freeze historical results;
- report preliminary and final values;
- use an approved close window;
- or another policy.

The source does not define late-arriving-data treatment.

### Aggregation Considerations

Equipment Reliability can be aggregated in different ways.

#### Ratio of Total Asset Hours

Aggregate Equipment Reliability = (Total Qualifying Asset Hours − Total Qualifying Asset Outage Hours) ÷ Total Qualifying Asset Hours

This approach weights assets by included hours.

#### Average of Asset Reliability Percentages

Average Asset Reliability = Sum of Asset Reliability Percentages ÷ Number of Included Assets

This approach gives each asset equal weight regardless of operating schedule or time exposure.

#### Ratio by Equipment Type

Equipment-Type Reliability = (Total Hours for Equipment Type − Total Outage Hours for Equipment Type) ÷ Total Hours for Equipment Type

This approach supports comparison among equipment classes.

#### Location Functional Availability

Location Functional Availability = Qualifying Time Required Function Was Available ÷ Qualifying Time Function Was Required

This approach may account for redundancy but requires functional-system rules.

#### Criticality-Weighted Average

Criticality-Weighted Reliability = Sum of Asset Reliability × Approved Criticality Weight ÷ Sum of Approved Criticality Weights

These methods can produce different results.

The source does not define an aggregation method.

### Operational Considerations

- Maintain approved enterprise, brand, market, location, station, system, asset, component, equipment-type, work-order, incident, vendor, and reporting-period identifiers.
- Define the equipment population.
- Define the asset and functional-system grain.
- Maintain an effective-dated asset hierarchy.
- Define the authoritative Total Hours time basis.
- Define required operating schedules by asset or equipment type.
- Define qualifying outage status.
- Define outage start and end events.
- Define minimum outage duration.
- Define restored-service criteria.
- Define treatment of detection delay.
- Define treatment of planned and unplanned maintenance.
- Define treatment of maintenance outside required operating hours.
- Define treatment of partial outages and degraded performance.
- Define capacity weighting where applicable.
- Define sessionization for intermittent failures.
- Union overlapping outage intervals at the approved grain.
- Prevent duplicate outage counting across automated alerts, employee reports, maintenance tickets, vendor records, and incident systems.
- Define treatment of simultaneous outages across several assets.
- Define treatment of redundant equipment and temporary workarounds.
- Define asset-level, system-level, and location-functional availability separately.
- Define equipment criticality and whether weighting is used.
- Define qualifying failure events.
- Define maintenance-report types and their relationship to outages.
- Define preventive, corrective, emergency, inspection, and calibration work orders.
- Define return-to-service testing, sanitation, calibration, and approval requirements.
- Define treatment of waiting-for-parts and vendor delays.
- Maintain effective-dated asset installation, activation, relocation, replacement, inactive, and retirement status.
- Define treatment of new, retired, seasonal, stored, and temporarily inactive assets.
- Define treatment of location closures and remodels.
- Define treatment of utility and common-cause outages.
- Link dependent asset outages to a common incident where possible.
- Define safety and regulatory outage classifications and escalation.
- Define normalized failure, cause, component, remedy, severity, and impact codes.
- Define authoritative source systems and reconciliation priorities.
- Monitor maintenance-report completeness and equipment-monitoring coverage.
- Define treatment of missing start times, end times, schedules, and asset identifiers.
- Prevent division by zero when Total Hours is zero.
- Reject or correct negative outage durations.
- Flag Outage Hours greater than Total Hours.
- Clip outages to the approved reporting and required-time windows.
- Define business date, time zone, daylight-saving, period cutoff, and late-arriving-data rules.
- Allocate spanning outage duration across reporting periods.
- Define whether results are shown as ratios, percentages, or both.
- Define rounding and decimal precision.
- Define whether enterprise aggregation uses ratio of asset hours, average asset percentage, equipment-type ratios, criticality weighting, functional availability, or another approved method.
- Reconcile work orders, incident records, alerts, asset status, vendor reports, repair completion, and return-to-service evidence.
- Reconcile electrical or common-cause patterns with approved maintenance and facilities investigation records.
- Apply the same asset, time-base, outage, schedule, maintenance, status, timing, scope, and aggregation rules across comparison periods.
- Retain asset definitions, schedules, outage intervals, work orders, incident links, failure codes, root-cause records, exclusions, corrections, overrides, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the percentage of qualifying equipment time not classified as outage time.
- Compare equipment availability across periods, locations, markets, brands, equipment types, systems, and vendors.
- Identify assets with frequent failures or extended downtime.
- Identify equipment types with unusually low availability.
- Monitor critical kitchen, refrigeration, technology, utility, and facility systems.
- Distinguish frequent short failures from infrequent long outages.
- Support preventive-maintenance, corrective-maintenance, repair, replacement, warranty, and capital-planning decisions.
- Identify waiting-for-parts, vendor-response, testing, sanitation, or approval delays.
- Identify cross-equipment failure patterns that may warrant investigation of a shared electrical, utility, network, environmental, installation, or maintenance cause.
- Evaluate whether maintenance, training, replacement, supplier, vendor, installation, technology, or facility changes correspond with reliability changes.
- Estimate operational impact using required hours, capacity loss, menu restrictions, service-channel interruption, lost sales, preparation delay, waste, and customer complaints.
- Provide context for Time to Prepare, Average Production Time Per Dish, Inventory Runouts, Waste, Customer Satisfaction, Order Accuracy by Channel, Open/Close Compliance, Table Turnover Rate, and Training Compliance.
- Support reconciliation among asset-management, maintenance, monitoring, facilities, vendor, inventory, point-of-sale, kitchen, network, utility, purchasing, warranty, and accounting systems.
- Identify changes requiring operations, facilities, maintenance, engineering, food safety, information technology, finance, procurement, training, vendor-management, integration, or data-quality review.

## Interpretation Considerations

A higher Equipment Reliability result indicates that qualifying equipment was available for a greater share of approved Total Hours.

A lower result indicates more qualifying outage time relative to Total Hours.

The result may change because of:

- failure frequency;
- repair duration;
- detection delay;
- technician response;
- parts availability;
- vendor performance;
- preventive maintenance;
- asset age;
- equipment type;
- operating schedule;
- usage intensity;
- cleaning practices;
- operator practices;
- installation quality;
- environmental conditions;
- utility reliability;
- electrical conditions;
- network conditions;
- redundancy;
- temporary workarounds;
- asset population;
- outage definition;
- planned-maintenance treatment;
- monitoring coverage;
- report completeness;
- period length;
- and data quality.

A high availability percentage does not prove that failures are rare if failures are repaired quickly.

A low availability percentage does not prove frequent failures if one long outage dominates the period.

A high location average can hide low reliability among critical assets.

A low asset-level result may have limited customer impact when redundant capacity remains available.

A cross-equipment failure pattern may indicate a common electrical problem, as stated by the source, but it does not establish electrical causation without investigation.

A low maintenance-report count does not prove high reliability when reporting is incomplete.

Changing from calendar hours to scheduled operating hours can materially change the result even when outage records are unchanged.

Comparisons should use aligned equipment populations, time bases, outage rules, reporting periods, and aggregation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Equipment Reliability Percentage

Equipment Reliability Percentage = (Total Hours − Outage Hours) ÷ Total Hours × 100

### Equipment Downtime Percentage

Equipment Downtime Percentage = Outage Hours ÷ Total Hours × 100

### Equipment Failure Count

Equipment Failure Count = Number of Distinct Qualifying Equipment Failure Events

### Failure Rate

Equipment Failure Rate = Number of Qualifying Failures ÷ Qualifying Operating Hours

### Mean Time Between Failures

Mean Time Between Failures = Qualifying Operating Hours ÷ Number of Qualifying Failures

### Mean Time to Repair

Mean Time to Repair = Total Qualifying Corrective Repair Duration ÷ Number of Completed Qualifying Repairs

### Mean Time to Restore Service

Mean Time to Restore Service = Total Qualifying Outage Duration ÷ Number of Restored Qualifying Outages

### Planned Downtime Percentage

Planned Downtime Percentage = Qualifying Planned Outage Hours ÷ Qualifying Total Hours × 100

### Unplanned Downtime Percentage

Unplanned Downtime Percentage = Qualifying Unplanned Outage Hours ÷ Qualifying Total Hours × 100

### Critical Equipment Reliability

Critical Equipment Reliability = (Critical Equipment Hours − Critical Equipment Outage Hours) ÷ Critical Equipment Hours × 100

### Preventive-Maintenance Completion Rate

Preventive-Maintenance Completion Rate = Number of Qualifying Preventive-Maintenance Tasks Completed on Time ÷ Number of Qualifying Preventive-Maintenance Tasks Due × 100

### Repeat-Failure Rate

Repeat-Failure Rate = Number of Qualifying Failure Events Meeting the Approved Repeat-Failure Definition ÷ Number of Qualifying Failure Events × 100

### Capacity-Weighted Availability

Capacity-Weighted Availability = Available Capacity Hours ÷ Total Required Capacity Hours × 100

### Maintenance-Report Completeness Rate

Maintenance-Report Completeness Rate = Number of Qualifying Outage Events With Complete Required Maintenance Data ÷ Number of Qualifying Outage Events × 100

These are supplementary implementation options and are not part of the displayed source calculation unless explicitly adopted.

## Relationship to Time to Prepare

Time to Prepare may measure the duration required to prepare qualifying orders or products.

Equipment outages or degraded performance can increase preparation time by:

- reducing production capacity;
- requiring alternate equipment;
- increasing movement between stations;
- requiring manual workarounds;
- delaying batches;
- or restricting menu items.

A high Equipment Reliability result does not guarantee fast preparation when staffing, process, demand, recipe, or layout constraints are present.

## Relationship to Average Production Time Per Dish

Average Production Time Per Dish may measure production duration at enterprise maturity.

Equipment availability can influence production time, particularly when critical cooking, holding, refrigeration, dishwashing, network, or kitchen-display equipment is unavailable.

The measures should be aligned by location, equipment dependency, daypart, and reporting period before relationships are interpreted.

## Relationship to Inventory Runouts

Inventory Runouts counts qualifying inventory-unavailability episodes.

Equipment failure can create effective inventory runouts when:

- refrigeration loss makes inventory unusable;
- cooking equipment cannot convert ingredients into sellable products;
- beverage equipment cannot dispense available product;
- network or menu systems prevent items from being sold;
- or production interruption exhausts prepared stock.

The underlying cause should be classified so equipment-related unavailability is not attributed only to purchasing or replenishment.

## Relationship to Inventory Usage Variance

Inventory Usage Variance compares theoretical usage with actual depletion.

Equipment problems can increase variance through:

- failed batches;
- spoilage;
- temperature loss;
- repeated preparation;
- remakes;
- cook loss;
- emergency substitutions;
- and unrecorded disposal.

A reliability issue may therefore create actual usage not explained by ordinary sales and recipes.

## Relationship to Waste

Waste measures discarded, spoiled, damaged, expired, overproduced, or otherwise unusable inventory under its approved definition.

Equipment outages can increase waste through:

- refrigeration failure;
- temperature-control failure;
- failed cooking;
- interrupted holding;
- sanitation failure;
- production restart;
- and damaged packaging or product.

Waste records can help quantify the operational impact of equipment downtime.

## Relationship to Customer Satisfaction

Customer Satisfaction measures customers’ reported perceptions of the dining experience.

Equipment problems can affect satisfaction through:

- unavailable menu items;
- longer waits;
- order changes;
- reduced product quality;
- payment interruptions;
- uncomfortable dining conditions;
- or service recovery.

Equipment Reliability does not directly measure customer perception.

## Relationship to Order Accuracy by Channel

Order Accuracy by Channel measures complaint-associated order accuracy within approved channels.

Equipment failures can contribute to:

- missing items;
- incorrect substitutions;
- printer failures;
- kitchen-display failures;
- payment or order-routing errors;
- and remakes.

The measures can provide context for one another but are not interchangeable.

## Relationship to Open/Close Compliance

Open/Close Compliance may measure completion of required opening and closing activities.

Equipment checks, test cycles, temperature checks, network checks, sanitation, and maintenance reporting may be part of opening or closing procedures.

A missed check can delay failure detection, while a detected failure can prevent compliant opening.

The source does not define a direct calculation relationship.

## Relationship to Table Turnover Rate

Table Turnover Rate may measure how often tables are reused during an operating period.

Equipment outages can slow production, payment, dishwashing, or service flow and therefore reduce turnover.

A high turnover rate does not prove strong equipment reliability, and low turnover can have causes unrelated to equipment.

## Relationship to Training Compliance

Training Compliance measures whether employees satisfy approved training and operational requirements.

Training may support:

- correct equipment operation;
- cleaning;
- preventive checks;
- failure reporting;
- safe shutdown;
- basic troubleshooting;
- and escalation.

Training compliance does not prove equipment will be reliable because asset age, design, installation, utilities, parts, and vendor performance also matter.

## Source Notes and Limitations

The source states that Equipment Reliability tracks equipment reliability by monitoring failures and maintenance reports. It states that higher-than-normal equipment failure across different equipment types may indicate electrical problems in the restaurant.

The source defines Equipment Reliability as Total Hours minus Outage Hours, divided by Total Hours.

It does not define:

- whether the result is shown as a decimal or percentage;
- whether multiplication by `100` is required;
- whether the metric is intended as availability, failure frequency, or both;
- the equipment population;
- equipment classes included;
- the asset or component grain;
- asset hierarchy;
- whether Total Hours means calendar, scheduled operating, required-function, energized, staffed, or another hour basis;
- outage start;
- outage end;
- minimum outage duration;
- restored-service criteria;
- treatment of detection delay;
- treatment of planned maintenance;
- treatment of maintenance outside operating hours;
- treatment of partial outages;
- treatment of degraded performance;
- treatment of intermittent failures;
- sessionization;
- overlapping-outage deduplication;
- treatment of simultaneous outages across assets;
- treatment of redundancy and backup equipment;
- treatment of temporary workarounds;
- criticality;
- weighting;
- maintenance-report types;
- qualifying failure definition;
- preventive-versus-corrective maintenance treatment;
- waiting-for-parts treatment;
- response, repair, test, sanitation, calibration, and approval intervals;
- replacement-equipment treatment;
- new, retired, inactive, seasonal, relocated, or stored equipment treatment;
- location-closure treatment;
- utility and common-cause outage treatment;
- electrical-problem threshold or diagnostic procedure;
- root-cause categories;
- failure-code mappings;
- safety and regulatory shutdown treatment;
- authoritative data source;
- automated-versus-manual monitoring;
- missing timestamp treatment;
- missing schedule treatment;
- zero Total Hours treatment;
- negative outage-hour treatment;
- outage hours exceeding Total Hours;
- reporting period;
- business-date, time-zone, daylight-saving, and cutoff rules;
- outage allocation across reporting periods;
- late-arriving data and restatement;
- location, brand, market, legal-entity, ownership, equipment-type, or vendor scope;
- aggregation across assets, systems, locations, or equipment types;
- rounding or decimal precision;
- source-system coverage requirements;
- maintenance-report completeness requirements;
- reconciliation requirements;
- minimum data-quality requirements;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
