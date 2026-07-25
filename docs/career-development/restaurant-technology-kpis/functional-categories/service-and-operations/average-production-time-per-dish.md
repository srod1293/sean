# Average Production Time Per Dish

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Service & Operations KPI
- KPI: Average Production Time Per Dish

## Faithful Source Transcription

### Description

Measures the average amount of time required to produce a dish.

### How Is It Calculated?

Average Production Time Per Dish = Total Kitchen Labor Hours ÷ Total Number of Dishes Served

## Source Calculation Classification

The displayed formula calculates kitchen labor hours per dish:

Average Production Time Per Dish = Total Kitchen Labor Hours ÷ Total Number of Dishes Served

This is a labor-efficiency ratio.

It does not directly calculate the elapsed time between the start and completion of an individual dish unless Total Kitchen Labor Hours is defined as the sum of dish-level elapsed production durations.

Kitchen labor hours and elapsed production time are not interchangeable.

Example:

- one employee works on a dish for `20` minutes;
- a second employee works on the same dish for `10` minutes;
- total labor time is `30` labor minutes;
- elapsed production duration may still be `20` minutes when the work overlaps.

The source description refers to “time required to produce a dish,” while the formula refers to Total Kitchen Labor Hours.

Possible interpretations include:

- direct kitchen labor hours per dish;
- paid kitchen labor hours per dish;
- productive kitchen labor hours per dish;
- standard labor hours per dish;
- actual labor hours per dish;
- elapsed production time per dish;
- or another measure.

Those interpretations produce different results.

The source does not define:

- what qualifies as kitchen labor;
- which employee roles are included;
- whether managers, trainees, borrowed labor, overtime, breaks, meetings, cleaning, setup, prep, receiving, and closing labor are included;
- what qualifies as a dish;
- whether beverages, sides, desserts, modifiers, components, catering trays, combos, and remakes count as dishes;
- whether the denominator uses items sold, items produced, items completed, or items served;
- whether canceled, voided, refunded, wasted, remade, complimentary, employee-meal, and sample items are included;
- whether the time unit is hours, minutes, or seconds;
- whether kitchen labor and dishes use the same reporting period;
- whether production occurs on site, at a commissary, or through outsourced preparation;
- how shared labor is allocated;
- how partially completed dishes are treated;
- how aggregation is performed across locations and periods;
- or rounding, precision, target, and reporting frequency.

## Cleaned Operational Interpretation

### Definition

Average Production Time Per Dish represents the average qualifying kitchen labor time consumed for each qualifying dish served during an aligned reporting period.

Under the source formula, the metric should be labeled more precisely as:

Average Kitchen Labor Time Per Dish

or:

Kitchen Labor Hours Per Dish

An event-based elapsed-duration KPI should be calculated separately.

### Source-Aligned Calculation

Average Kitchen Labor Hours Per Dish = Total Qualifying Kitchen Labor Hours ÷ Total Qualifying Dishes Served

When labor is recorded in minutes:

Average Kitchen Labor Minutes Per Dish = Total Qualifying Kitchen Labor Minutes ÷ Total Qualifying Dishes Served

When labor is recorded in hours and the result is displayed in minutes:

Average Kitchen Labor Minutes Per Dish = Total Qualifying Kitchen Labor Hours × 60 ÷ Total Qualifying Dishes Served

### Event-Based Production Duration

When valid dish-level timestamps exist:

Dish Production Duration = Approved Dish Completion Timestamp − Approved Dish Production Start Timestamp

Average Elapsed Production Time Per Dish = Sum of Qualifying Dish Production Durations ÷ Number of Qualifying Dishes

This event-based measure is not the displayed source formula.

### Result Type

The source-aligned result is ordinarily:

- labor hours per dish;
- labor minutes per dish;
- or labor seconds per dish.

The event-based result is ordinarily:

- elapsed seconds;
- elapsed minutes;
- or elapsed hours per dish.

The implementation should not present labor hours per dish as elapsed minutes without an explicit conversion and clear labeling.

## Numerator: Total Kitchen Labor Hours

### Qualifying Labor Population

Possible qualifying roles include:

- prep cook;
- line cook;
- grill cook;
- fry cook;
- sauté cook;
- pantry cook;
- baker;
- pastry employee;
- expediter;
- kitchen supervisor;
- chef;
- sous chef;
- dishwasher performing production work;
- manager performing kitchen work;
- commissary employee;
- production employee;
- and another approved role.

The implementation should define inclusion based on actual activity where possible, not job title alone.

### Direct Production Labor

Direct production labor may include time spent:

- cooking;
- assembling;
- portioning;
- plating;
- garnishing;
- finishing;
- packaging;
- and completing qualifying dishes.

### Advance Preparation Labor

Advance preparation may include:

- washing;
- cutting;
- mixing;
- marinating;
- batch cooking;
- portioning;
- labeling;
- and station stocking before an order is placed.

The source does not define whether advance preparation is included.

Including advance preparation broadens the metric from order production to total kitchen labor efficiency.

### Setup and Opening Labor

Possible setup activities include:

- equipment startup;
- station setup;
- ingredient retrieval;
- sanitation;
- utensil preparation;
- line checks;
- and production planning.

The implementation should define whether setup labor is:

- included;
- allocated across dishes;
- reported separately;
- or excluded.

### Cleaning and Closing Labor

Possible closing activities include:

- cleaning;
- sanitation;
- equipment shutdown;
- waste disposal;
- inventory storage;
- breakdown;
- and closing documentation.

Including this labor may be appropriate for total kitchen labor per dish but not for direct production time.

### Receiving and Inventory Labor

Receiving, put-away, counts, transfers, and inventory control are kitchen-related but do not directly produce dishes.

The methodology should define whether they are included in the source-aligned labor pool.

### Breaks and Meal Periods

Paid or unpaid breaks should not automatically be treated as productive kitchen labor.

Possible numerator bases include:

- paid kitchen hours;
- clocked kitchen hours;
- productive kitchen hours;
- direct production hours;
- or standard labor hours.

Each basis should be separately labeled.

### Managers Performing Kitchen Work

Manager time should be included when the methodology is activity based and the manager performs qualifying kitchen work.

Manager administrative time should not automatically be included.

### Training Labor

Training may occur while dishes are being produced.

Possible treatments include:

- include trainee labor;
- include trainer labor;
- include both;
- exclude formal instruction time;
- allocate productive and training portions;
- or report training separately.

### Overtime

An overtime hour is ordinarily one labor hour even when its labor cost is higher.

Labor time and labor cost should be reported separately.

### Borrowed and Shared Labor

Employees may work across:

- stations;
- departments;
- brands;
- virtual brands;
- catering;
- commissary production;
- and multiple locations.

Shared labor should be assigned through an approved allocation method.

Possible allocation bases include:

- recorded activity time;
- dish counts;
- standard labor requirements;
- sales;
- production quantity;
- or another approved basis.

### Concurrent Tasks

One employee may work on several dishes during the same interval.

The employee minute should not be counted more than once in total kitchen labor.

Allocating labor to individual dishes requires an approved method because direct observation may not identify an exact split.

## Denominator: Total Number of Dishes Served

### Dish Definition

A dish should have an approved enterprise definition.

Possible interpretations include:

- one sold menu item;
- one prepared food item;
- one entrée;
- one plated course;
- one order line;
- one kitchen ticket item;
- one completed recipe;
- one catering unit;
- or another approved production unit.

### Dishes Served Versus Dishes Produced

The source denominator is Total Number of Dishes Served.

A produced dish may not be served because it is:

- wasted;
- remade;
- rejected;
- canceled;
- dropped;
- expired;
- used for training;
- sampled;
- or consumed by an employee.

A served-dish denominator excludes some labor-consuming output.

A produced-dish denominator may better reflect kitchen productivity.

Both can be useful and should be labeled separately.

### Entrées, Sides, Desserts, and Beverages

The implementation should define whether the denominator includes:

- entrées;
- appetizers;
- sides;
- desserts;
- bakery items;
- beverages;
- sauces;
- add-ons;
- modifiers;
- and packaged retail items.

Combining highly different production units can distort comparisons.

### Combos and Bundles

A combo may appear as one sales line while requiring several produced components.

Possible treatments include:

- count the combo as one dish;
- expand the combo into component dishes;
- count only qualifying food components;
- or apply a weighted production-unit method.

### Modifiers

A modifier can add production work without creating a separate dish.

Examples include:

- extra protein;
- added topping;
- special cooking instruction;
- substitution;
- allergy preparation;
- and custom packaging.

A simple dish count may not reflect this complexity.

### Remakes

A remake consumes labor but may not create an additional served dish.

Possible treatments include:

- include remake labor in total labor and retain one served dish;
- count each produced remake as a production unit;
- report remake labor separately;
- or another approved method.

The source does not define remake treatment.

### Voids and Cancellations

A void before production may consume no kitchen labor.

A void after production may consume labor and food.

The implementation should distinguish the stage at which the transaction was voided.

### Complimentary Items and Employee Meals

Complimentary items and employee meals may be produced and served without normal revenue.

They may be included when the denominator represents total kitchen output.

### Samples and Tastings

Samples may consume labor while not resembling a full dish.

They should be defined and reported consistently.

### Catering and Batch Output

Catering may be produced in trays, pans, portions, or guest counts.

The methodology should not treat one catering tray as directly comparable with one restaurant plate unless an approved conversion exists.

### Multi-Course Service

One customer order may generate several dishes across courses.

The denominator should count the approved dish unit rather than checks or guests unless those are intentionally selected.

## Labor Time Versus Elapsed Time

### Labor Time

Labor time sums employee effort.

Example:

- Employee A works `30` minutes.
- Employee B works `20` minutes.
- Total labor time is `50` labor minutes.

### Elapsed Time

Elapsed production time measures clock duration.

If both employees work concurrently and the dish finishes `30` minutes after production starts, elapsed production time is `30` minutes.

### Why the Difference Matters

Labor time is useful for:

- staffing;
- labor efficiency;
- productivity;
- budgeting;
- and cost analysis.

Elapsed time is useful for:

- customer wait;
- kitchen flow;
- ticket time;
- service-level performance;
- and bottleneck analysis.

One measure should not be substituted for the other.

## Reporting Period

Possible reporting periods include:

- shift;
- daypart;
- business day;
- week;
- fiscal week;
- month;
- fiscal period;
- quarter;
- rolling 28 days;
- rolling 90 days;
- or another approved interval.

The labor numerator and dish denominator must use aligned periods.

### Business Date

The implementation should define:

- location time zone;
- business date;
- overnight operations;
- shift boundaries;
- daylight-saving treatment;
- and reporting cutoff.

### Labor Spanning Periods

Labor should ordinarily be assigned according to actual time worked within each reporting period.

### Dishes Spanning Periods

A dish may begin before midnight and be served after midnight.

Possible attribution methods include:

- completion business date;
- order business date;
- production-start date;
- or another approved rule.

The rule should be consistent.

### Late-Arriving Data

Late labor corrections, timecard edits, dish completions, and transaction changes may alter prior-period results.

The implementation should define:

- preliminary versus final reporting;
- close windows;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Dishes Served

When Total Number of Dishes Served equals zero, the source formula is undefined.

Possible outputs include:

- not applicable;
- no qualifying production;
- location closed;
- data unavailable;
- null;
- or suppressed.

The denominator should not be replaced with `1`.

### Zero Kitchen Labor Hours

A zero numerator may indicate:

- no kitchen labor;
- fully outsourced production;
- missing time records;
- incorrect role mapping;
- closed location;
- or invalid data.

Zero should not automatically be treated as ideal performance.

### Negative Labor Hours

Negative labor hours are invalid for physical labor time.

They may arise from:

- reversal;
- timecard correction;
- integration failure;
- duplicate removal;
- or another adjustment.

Corrections should be classified and audited.

### Negative Dish Count

A negative dish count is invalid for the denominator.

Refunds, voids, and corrections should not create physical negative output without explicit reconciliation.

### Implausibly Low Values

Very low labor per dish may indicate:

- high productivity;
- missing labor;
- inflated dish counts;
- outsourced preparation;
- preproduced inventory;
- or denominator duplication.

### Implausibly High Values

Very high labor per dish may indicate:

- low volume;
- training;
- opening activity;
- complex menu mix;
- equipment failure;
- rework;
- remakes;
- excessive prep;
- missing dish records;
- or incorrect labor mapping.

## Aggregation Considerations

### Ratio of Totals

Enterprise Average Kitchen Labor Hours Per Dish = Total Qualifying Kitchen Labor Hours ÷ Total Qualifying Dishes Served

This is the preferred source-aligned aggregation.

### Average of Location Ratios

Average Location Labor Hours Per Dish = Sum of Location Labor Hours Per Dish ÷ Number of Included Locations

This gives each location equal weight regardless of dish volume.

It can differ materially from the ratio of totals.

### Weighted Location Average

Weighted Labor Hours Per Dish = Sum of Location Labor Hours Per Dish × Location Dish Count ÷ Total Dish Count

When location ratios and dish counts are complete, this reproduces the ratio of totals.

### Complexity-Weighted Production Units

A supplementary method may assign production-unit weights by dish complexity.

Complexity-Weighted Dishes = Sum of Dish Quantity × Approved Complexity Weight

Labor Hours Per Complexity-Weighted Dish = Total Kitchen Labor Hours ÷ Complexity-Weighted Dishes

The source does not provide complexity weights.

### Standard-Hour Comparison

Standard Kitchen Labor Hours = Sum of Qualifying Dish Quantity × Standard Labor Time Per Dish

Kitchen Labor Variance = Actual Kitchen Labor Hours − Standard Kitchen Labor Hours

Kitchen Labor Efficiency Ratio = Standard Kitchen Labor Hours ÷ Actual Kitchen Labor Hours

These are supplementary measures.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, kitchen, commissary, station, employee, role, activity, shift, daypart, business date, dish, menu item, recipe, order, ticket, channel, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Label the source formula as kitchen labor time per dish.
- Distinguish labor time from elapsed production duration.
- Define paid, clocked, productive, direct-production, scheduled, standard, and actual labor separately.
- Define qualifying kitchen roles and activities.
- Define manager, trainee, trainer, borrowed, shared, overtime, break, meeting, setup, cleaning, receiving, inventory, prep, and closing labor treatment.
- Prevent duplicate employee minutes across activities and systems.
- Define shared-labor allocation.
- Define the authoritative dish unit.
- Define served versus produced dish populations.
- Define entrée, appetizer, side, dessert, beverage, modifier, combo, bundle, catering, sample, complimentary item, and employee-meal treatment.
- Define void, cancellation, refund, remake, waste, rejected item, and abandoned order treatment.
- Expand bundles where required.
- Define complexity weighting only when formally approved.
- Align labor and dish reporting periods.
- Define business date, time zone, overnight, shift, cutoff, late-arriving-data, and restatement rules.
- Define zero-denominator treatment.
- Reject negative physical labor and dish counts.
- Flag missing time records, missing role mappings, missing dish records, duplicate dish counts, implausible ratios, and inconsistent periods.
- Define time unit, rounding, precision, and display format.
- Use ratio-of-totals aggregation for source-aligned enterprise reporting.
- Do not average location ratios without specifying weighting.
- Reconcile labor with timekeeping, scheduling, payroll, production, point-of-sale, kitchen-display, recipe, waste, and accounting systems.
- Retain time records, activity allocations, dish records, exclusions, corrections, mappings, standards, and methodology changes for auditability.

## Potential Uses

- Measure kitchen labor productivity relative to dishes served.
- Compare labor efficiency across locations, kitchens, stations, shifts, dayparts, brands, and periods.
- Support kitchen staffing and scheduling.
- Identify labor-intensive menu mixes, stations, and production methods.
- Compare actual labor with standard labor requirements.
- Evaluate the effect of equipment, layout, training, process, recipe, and menu changes.
- Identify low-volume periods with high fixed kitchen labor.
- Separate labor-efficiency analysis from elapsed-time analysis.
- Support budgeting and labor-cost planning.
- Provide context for Average Ticket Time, Item Average Prep Time, Time to Prepare, Recipe Compliance, Waste, Equipment Reliability, Training Compliance, Order Accuracy by Channel, Table Turnover Rate, and Customer Satisfaction.
- Support reconciliation among workforce, scheduling, payroll, point-of-sale, kitchen display, production, recipe, inventory, waste, and accounting systems.

## Interpretation Considerations

A higher source-aligned value indicates more qualifying kitchen labor time per qualifying dish served.

A lower value indicates less kitchen labor time per dish.

The result may change because of:

- dish volume;
- menu mix;
- dish complexity;
- modifiers;
- channel;
- daypart;
- staffing;
- employee experience;
- training;
- equipment;
- layout;
- batch size;
- advance preparation;
- setup and cleaning;
- restaurant hours;
- commissary support;
- outsourcing;
- remakes;
- waste;
- data coverage;
- and allocation rules.

A lower value does not automatically indicate better performance.

It may result from:

- understaffing;
- skipped preparation;
- missing labor records;
- inflated dish counts;
- excessive outsourcing;
- omitted cleaning;
- reduced quality;
- unsafe shortcuts;
- or unrecorded remakes.

A higher value does not automatically indicate poor performance.

It may reflect:

- low volume;
- opening activity;
- complex dishes;
- training;
- high service standards;
- made-from-scratch production;
- catering;
- equipment outages;
- or intentionally broader labor scope.

The KPI can create undesirable incentives if used alone, including:

- understaffing;
- underreporting labor;
- inflating dish counts;
- skipping sanitation;
- reducing training;
- cutting preparation steps;
- and avoiding legitimate remakes.

Results should be interpreted with:

- dish volume;
- menu complexity;
- labor cost;
- ticket time;
- quality;
- accuracy;
- waste;
- customer satisfaction;
- and food-safety outcomes.

Comparisons should use aligned labor definitions, dish populations, channels, periods, production models, and allocation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Average Production Time Per Dish

Average Production Time Per Dish = Total Qualifying Kitchen Labor Hours ÷ Total Qualifying Dishes Served

### Average Kitchen Labor Minutes Per Dish

Average Kitchen Labor Minutes Per Dish = Total Qualifying Kitchen Labor Hours × 60 ÷ Total Qualifying Dishes Served

### Average Elapsed Production Time Per Dish

Average Elapsed Production Time Per Dish = Sum of Qualifying Dish Completion Timestamp − Qualifying Dish Production Start Timestamp ÷ Number of Qualifying Dishes

### Dishes Per Kitchen Labor Hour

Dishes Per Kitchen Labor Hour = Total Qualifying Dishes Served ÷ Total Qualifying Kitchen Labor Hours

### Kitchen Labor Cost Per Dish

Kitchen Labor Cost Per Dish = Total Qualifying Kitchen Labor Cost ÷ Total Qualifying Dishes Served

### Direct Production Labor Percentage

Direct Production Labor Percentage = Direct Qualifying Production Labor Hours ÷ Total Qualifying Kitchen Labor Hours × 100

### Productive Kitchen Labor Percentage

Productive Kitchen Labor Percentage = Productive Qualifying Kitchen Labor Hours ÷ Total Paid Kitchen Labor Hours × 100

### Standard Kitchen Labor Hours

Standard Kitchen Labor Hours = Sum of Qualifying Dish Quantity × Approved Standard Labor Time Per Dish

### Kitchen Labor Variance

Kitchen Labor Variance = Actual Kitchen Labor Hours − Standard Kitchen Labor Hours

### Kitchen Labor Variance Percentage

Kitchen Labor Variance Percentage = (Actual Kitchen Labor Hours − Standard Kitchen Labor Hours) ÷ Standard Kitchen Labor Hours × 100

### Kitchen Labor Efficiency Ratio

Kitchen Labor Efficiency Ratio = Standard Kitchen Labor Hours ÷ Actual Kitchen Labor Hours

### Labor Record Coverage Percentage

Labor Record Coverage Percentage = Qualifying Kitchen Labor Records With Complete Required Fields ÷ Total Candidate Kitchen Labor Records × 100

### Dish Record Coverage Percentage

Dish Record Coverage Percentage = Qualifying Served Dishes With Complete Required Production Records ÷ Total Candidate Served Dishes × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Average Ticket Time

Average Ticket Time measures order-level elapsed time from an approved order event to an approved service or delivery event.

Average Production Time Per Dish, under the displayed source formula, measures kitchen labor hours per dish.

A location can have:

- low labor hours per dish but long ticket times because it is understaffed;
- high labor hours per dish but short ticket times because work is parallelized;
- or similar values for unrelated operational reasons.

The measures should not be treated as substitutes.

## Relationship to Item Average Prep Time

Item Average Prep Time measures elapsed preparation duration for qualifying high-frequency entrées under its approved definition.

Average Production Time Per Dish may use total kitchen labor hours across all qualifying dishes.

Item Average Prep Time is usually event based.

The source formula for Average Production Time Per Dish is labor based.

## Relationship to Time to Prepare

Time to Prepare measures labor spent on advance ingredient preparation.

Average Production Time Per Dish may include or exclude advance preparation depending on the labor scope.

The implementation should avoid counting advance-preparation labor twice when both metrics are consolidated.

## Relationship to Recipe Compliance

Recipe Compliance compares actual ingredient usage with theoretical recipe requirements under its approved definition.

Recipe complexity and adherence can affect labor time.

Reducing labor per dish by skipping ingredients, portions, or preparation steps may worsen recipe compliance.

## Relationship to Waste

Waste may increase labor per served dish because discarded, failed, or remade output consumes labor without increasing served-dish count.

Waste and remake labor should be reconciled.

## Relationship to Equipment Reliability

Equipment outages can increase labor per dish through:

- manual workarounds;
- reduced capacity;
- rerouting;
- waiting;
- repeated production;
- and lower throughput.

The relationship should be evaluated using aligned timestamps and locations.

## Relationship to Training Compliance

Training can temporarily increase labor per dish while employees learn.

Effective training may later improve productivity, consistency, safety, and quality.

Training completion alone does not prove labor efficiency.

## Relationship to Order Accuracy by Channel

Understaffing or pressure to lower labor per dish can increase:

- missed modifiers;
- wrong items;
- incomplete orders;
- and remakes.

Labor productivity and order accuracy should be evaluated together.

## Relationship to Table Turnover Rate

Faster kitchen output may support shorter ticket times and higher table throughput.

Labor hours per dish does not directly measure customer throughput.

## Relationship to Customer Satisfaction

Kitchen labor can affect satisfaction through:

- speed;
- quality;
- consistency;
- temperature;
- accuracy;
- availability;
- and presentation.

Reducing labor without preserving these outcomes may lower satisfaction.

## Source Notes and Limitations

The source states that Average Production Time Per Dish measures the average amount of time required to produce a dish.

The source formula reads:

Average Production Time Per Dish = Total Kitchen Labor Hours ÷ Total Number of Dishes Served

It does not define:

- whether the metric represents labor time or elapsed time;
- the labor-time unit;
- qualifying kitchen labor;
- qualifying employee roles;
- direct versus indirect labor;
- paid, scheduled, clocked, productive, standard, or actual labor;
- manager, trainee, trainer, borrowed, shared, and overtime labor;
- breaks, meetings, setup, cleaning, receiving, inventory, preparation, and closing labor;
- concurrent-task treatment;
- labor-allocation rules;
- the definition of a dish;
- served versus produced dishes;
- entrée, appetizer, side, dessert, beverage, modifier, combo, bundle, catering, sample, complimentary item, and employee-meal treatment;
- void, cancellation, refund, remake, waste, rejected-item, and abandoned-order treatment;
- commissary and outsourced-production treatment;
- start and end events for elapsed production time;
- reporting period;
- business-date, time-zone, overnight, shift, and cutoff rules;
- late-arriving-data treatment;
- zero-denominator treatment;
- negative-value treatment;
- outlier treatment;
- complexity weighting;
- aggregation across employees, dishes, locations, and periods;
- rounding or decimal precision;
- minimum observation volume;
- target ranges;
- source-system requirements;
- reconciliation requirements;
- audit requirements;
- minimum data-quality requirements;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
