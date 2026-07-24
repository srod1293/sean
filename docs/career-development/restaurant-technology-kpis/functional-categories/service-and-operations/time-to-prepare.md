# Time to Prepare

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Time to Prepare

## Faithful Source Transcription

### Description

This metric measures the amount of time required to prepare ingredients prior to food being ordered by a customer.

### How Is It Calculated?

Time to Prepare = Labor spent preparing ingredients in advance of food orders

## Source Calculation Classification

The displayed calculation identifies Time to Prepare with the amount of labor spent preparing ingredients before customer orders are placed:

Time to Prepare = Labor Spent Preparing Ingredients in Advance of Food Orders

The displayed calculation is not a ratio, percentage, average, or rate.

It does not include:

- a denominator;
- a quantity of ingredients;
- a quantity of menu items;
- a quantity of orders;
- a quantity of batches;
- a sales amount;
- or a reporting-period normalization factor.

The result therefore depends entirely on how “Labor spent” is defined.

Possible interpretations include:

- direct labor minutes;
- direct labor hours;
- scheduled prep labor hours;
- clocked prep labor hours;
- elapsed preparation duration;
- productive labor time;
- standard labor time;
- actual labor time;
- labor cost;
- or another approved measure.

Those interpretations are not interchangeable.

The description refers to “the amount of time required,” while the displayed calculation refers to “Labor spent.” Required time and actual labor spent can differ.

For example:

- one employee working for two hours represents two labor hours;
- two employees working concurrently for two hours represent four labor hours;
- the elapsed duration in both cases may be two hours;
- standard required labor may differ from actual labor used;
- and labor cost may differ even when labor hours are identical.

The source does not define whether Time to Prepare means:

- actual labor time;
- standard labor time;
- scheduled labor time;
- elapsed clock time;
- paid labor time;
- productive labor time;
- or labor cost.

The source also does not define:

- what qualifies as an ingredient;
- what qualifies as advance preparation;
- the preparation start event;
- the preparation end event;
- whether setup and cleanup are included;
- whether receiving, storage, thawing, washing, cutting, mixing, cooking, cooling, portioning, labeling, or staging are included;
- whether final order production is excluded;
- whether batch preparation is included;
- how shared labor is allocated;
- how simultaneous tasks are treated;
- the employee-role population;
- the recipe, item, batch, shift, daypart, location, or reporting-period grain;
- treatment of rework, waste, spoilage, remakes, and discarded prep;
- treatment of training, meetings, breaks, and interruptions;
- treatment of automated equipment time;
- treatment of outsourced or commissary preparation;
- treatment of zero advance-preparation activity;
- or aggregation across employees, batches, locations, and periods.

## Cleaned Operational Interpretation

### Definition

Time to Prepare represents the qualifying labor time used to complete approved ingredient-preparation activities before customer orders trigger final production or assembly.

The implementation should distinguish:

- actual labor time;
- standard labor requirement;
- elapsed duration;
- and labor cost.

The headline KPI should use one clearly identified unit.

### Source-Aligned Calculation

Source-Aligned Time to Prepare = Qualifying Labor Time Spent on Advance Ingredient Preparation

A normalized implementation may calculate:

Actual Advance-Preparation Labor Hours = Sum of Qualifying Employee Labor Time Assigned to Advance-Preparation Activities

When labor records are stored in minutes:

Actual Advance-Preparation Labor Hours = Total Qualifying Advance-Preparation Labor Minutes ÷ 60

This conversion is an implementation detail and is not shown in the source.

### Result Type

The result is ordinarily a nonnegative quantity of labor time.

Possible presentation units include:

- labor minutes;
- labor hours;
- labor seconds;
- elapsed minutes;
- elapsed hours;
- standard labor hours;
- actual labor hours;
- or another approved unit.

The source does not specify:

- unit;
- rounding;
- decimal precision;
- target range;
- reporting frequency;
- minimum activity threshold;
- or whether the result is reported as an absolute amount or normalized measure.

### Labor Time Versus Elapsed Time

Labor time and elapsed time answer different questions.

#### Labor Time

Labor time sums employee effort.

Example:

- Employee A prepares ingredients for `90` minutes.
- Employee B prepares ingredients for `60` minutes.
- Total labor time is `150` labor minutes.

#### Elapsed Time

Elapsed time measures clock duration from the start of preparation to the end.

If both employees work at the same time for `60` minutes and Employee A continues for another `30` minutes, elapsed time is `90` minutes.

The source wording “Labor spent” more directly suggests labor time than elapsed duration, but the source description refers generally to the amount of time required.

The implementation should not use labor time and elapsed time interchangeably.

### Actual Versus Required Time

The source description refers to time required, while the calculation refers to labor spent.

Possible measures include:

- Standard Time to Prepare;
- Scheduled Time to Prepare;
- Actual Time to Prepare;
- Variance to Standard;
- and Labor Cost of Preparation.

A standard requirement may be based on:

- recipe standards;
- engineered labor standards;
- historical averages;
- expected batch size;
- production forecast;
- or another approved method.

Actual labor spent may differ because of:

- employee experience;
- equipment;
- batch size;
- ingredient condition;
- interruptions;
- waste;
- rework;
- demand changes;
- and data quality.

The implementation should label actual and standard measures separately.

## Advance Ingredient Preparation

### Advance-Preparation Boundary

Advance ingredient preparation should occur before a specific customer order triggers final item production.

Possible qualifying activities include:

- thawing;
- washing;
- rinsing;
- peeling;
- trimming;
- cutting;
- slicing;
- dicing;
- chopping;
- grinding;
- marinating;
- mixing;
- blending;
- seasoning;
- portioning;
- weighing;
- measuring;
- par-cooking;
- batch cooking;
- baking;
- cooling;
- holding;
- labeling;
- dating;
- packaging;
- staging;
- stocking a station;
- preparing sauces;
- preparing dough;
- preparing batters;
- preparing garnishes;
- and another approved make-ahead activity.

The source does not identify which activities qualify.

### Excluded Order-Triggered Work

The implementation should define the boundary between advance preparation and final order production.

Possible order-triggered activities include:

- cooking an ordered entrée;
- assembling an ordered sandwich;
- plating;
- garnishing a specific order;
- packaging a specific order;
- preparing an order-specific beverage;
- applying customer-requested modifiers;
- and another task initiated by a customer order.

These activities may belong to Item Average Prep Time, Time to Prepare an Order, Average Ticket Time, or Average Production Time Per Dish rather than advance Time to Prepare.

### Setup

Possible setup activities include:

- retrieving tools;
- sanitizing surfaces;
- assembling equipment;
- calibrating equipment;
- gathering ingredients;
- preparing containers;
- printing labels;
- and reviewing production plans.

The implementation should define whether setup is:

- included in Time to Prepare;
- allocated across batches;
- reported separately;
- or excluded.

### Cleanup

Possible cleanup activities include:

- washing tools;
- sanitizing surfaces;
- disposing of waste;
- returning ingredients to storage;
- breaking down equipment;
- recording production;
- and closing the prep station.

Cleanup may be necessary to complete preparation but may also overlap with general sanitation labor.

The implementation should define whether cleanup is included and how shared cleanup is allocated.

### Receiving and Storage

Receiving and storage may include:

- unloading;
- inspection;
- temperature checks;
- counting;
- put-away;
- rotation;
- and storage organization.

These activities occur before orders but are not necessarily ingredient preparation.

They should not automatically enter the KPI unless the approved scope includes them.

### Thawing and Passive Time

Some preparation includes passive elapsed time with little or no active labor.

Examples include:

- thawing;
- marinating;
- proofing;
- cooling;
- resting;
- fermenting;
- and soaking.

The implementation should distinguish:

- active labor time;
- equipment time;
- passive elapsed time;
- and total cycle time.

Counting an eight-hour marination as eight labor hours would be incorrect unless an employee actively works for the full duration.

### Equipment Time

Equipment may perform part of the preparation.

Examples include:

- mixers;
- slicers;
- processors;
- ovens;
- proofers;
- combi ovens;
- blast chillers;
- vacuum sealers;
- and automated dispensers.

Possible measures include:

- employee labor time;
- equipment run time;
- elapsed process time;
- and combined process cycle time.

The source refers to labor spent, so equipment time should not automatically be counted as labor time.

### Batch Preparation

Ingredients are often prepared in batches.

A batch may produce:

- several portions;
- several menu-item components;
- several days of inventory;
- or output for several locations.

The implementation should maintain a batch identifier when possible.

Possible batch attributes include:

- ingredient;
- recipe;
- batch size;
- yield;
- start time;
- end time;
- labor minutes;
- employees;
- location;
- station;
- equipment;
- quantity produced;
- quantity accepted;
- quantity wasted;
- and expiration date.

### Batch Size

Labor time ordinarily depends on batch size.

An absolute labor-hour measure can increase because:

- more product is prepared;
- the same product takes longer;
- more employees are used;
- or more rework occurs.

Useful normalized measures may divide labor by:

- pounds prepared;
- kilograms prepared;
- portions produced;
- batches completed;
- forecasted orders;
- actual orders;
- sales;
- or another approved quantity.

Those normalized measures are supplementary and are not shown in the source.

### Yield

Preparation can transform raw ingredients into usable output.

Possible yield measures include:

- gross input weight;
- edible output weight;
- usable portions;
- accepted batch quantity;
- and standard yield.

Time to Prepare should be interpreted with yield when trimming, cooking, or processing materially changes quantity.

A short preparation time with poor yield may not indicate better performance.

### Rework

Rework may occur because of:

- incorrect cut;
- incorrect recipe;
- incorrect portion;
- incorrect label;
- failed temperature;
- contamination concern;
- quality failure;
- or another issue.

Possible treatments include:

- include all rework labor in actual Time to Prepare;
- separately identify rework labor;
- exclude rework from standard comparison;
- or another approved rule.

Actual labor should ordinarily retain the labor consumed even when the output is later rejected.

### Waste and Spoilage

Prepared ingredients may be:

- discarded;
- spoiled;
- expired;
- contaminated;
- overproduced;
- damaged;
- or otherwise unusable.

The source does not define whether labor spent on wasted preparation remains in the KPI.

Because the labor was actually spent, an actual-labor measure would ordinarily include it while separately identifying waste-related prep labor.

### Overproduction

Advance preparation may exceed demand.

Overproduction can increase:

- Time to Prepare;
- labor cost;
- waste risk;
- storage use;
- and product aging.

A higher Time to Prepare may therefore reflect excess production rather than inefficient execution.

The KPI should be interpreted with production quantity, forecast accuracy, inventory, and waste.

### Underproduction

Insufficient advance preparation can reduce the KPI while causing:

- stockouts;
- mid-service prep work;
- slower order production;
- longer ticket times;
- inconsistent quality;
- and employee stress.

A lower Time to Prepare is not automatically favorable.

## Labor Population

### Qualifying Roles

Possible qualifying roles include:

- prep cook;
- line cook;
- baker;
- kitchen employee;
- commissary employee;
- production employee;
- manager performing prep;
- utility employee;
- dishwasher assigned to prep;
- server performing approved prep;
- and another approved role.

The implementation should define whether the KPI is based on:

- assigned activity;
- job code;
- labor department;
- work center;
- station;
- clock record;
- production record;
- or another source.

Job title alone may not identify the activity performed.

### Direct Labor

Direct preparation labor is employee time directly attributable to qualifying advance-preparation tasks.

Possible direct activities include:

- cutting;
- mixing;
- portioning;
- cooking;
- cooling;
- labeling;
- and staging.

### Indirect Labor

Possible indirect labor includes:

- supervision;
- production planning;
- cleaning;
- maintenance;
- receiving;
- inventory counting;
- training;
- meetings;
- and general kitchen support.

The implementation should define whether indirect labor is:

- excluded;
- allocated;
- reported separately;
- or included in a broader preparation-labor measure.

### Managers Performing Prep

Managers may perform preparation during:

- staffing shortages;
- training;
- rush recovery;
- opening;
- special events;
- or another condition.

The implementation should define whether manager labor is included based on activity rather than job title.

### Borrowed and Shared Employees

Employees may prepare ingredients for:

- several stations;
- several departments;
- several brands;
- several virtual brands;
- several locations;
- or a commissary network.

Shared labor should be allocated under an approved rule.

Possible allocation bases include:

- recorded task time;
- batch quantity;
- standard labor;
- output quantity;
- sales forecast;
- actual usage;
- or another approved basis.

### Training Time

Training may occur during productive preparation.

Possible treatments include:

- include trainee labor;
- include trainer labor;
- include both;
- exclude formal instruction time;
- allocate productive and training portions;
- or another approved method.

The source does not define training treatment.

### Breaks and Meal Periods

Paid or unpaid breaks should not automatically be counted as active preparation labor.

The implementation should define treatment of:

- meal periods;
- rest breaks;
- personal time;
- idle time;
- and required waiting time.

### Idle and Waiting Time

Possible idle time includes waiting for:

- equipment;
- ingredients;
- thawing;
- cooling;
- manager approval;
- storage space;
- labels;
- or another dependency.

The implementation should define whether Time to Prepare measures:

- active labor only;
- paid labor assigned to prep;
- total elapsed cycle time;
- or another concept.

### Overtime

Overtime does not change the number of labor hours but may change labor cost.

The implementation should distinguish:

- labor time;
- straight-time equivalent hours;
- paid hours;
- and labor cost.

An overtime hour is still one labor hour unless the methodology uses weighted labor.

## Time Capture

### Possible Data Sources

Possible sources include:

- timekeeping;
- labor scheduling;
- activity clocking;
- production-management systems;
- recipe-production systems;
- kitchen display systems;
- task-management systems;
- batch records;
- employee-entered logs;
- sensors;
- equipment logs;
- and another approved source.

The source does not identify a required system.

### Activity Clocking

Employees may clock into a preparation activity or work center.

The implementation should define:

- activity start;
- activity stop;
- task switching;
- concurrent tasks;
- missing punches;
- edited punches;
- manager corrections;
- and automatic timeouts.

### Production Records

A production record may capture:

- planned quantity;
- actual quantity;
- start time;
- completion time;
- employee;
- batch;
- waste;
- and status.

Production records may provide better task detail than general labor clocks, but they may not capture all labor.

### Manual Logs

Manual logs can record preparation time where systems are unavailable.

The implementation should define:

- required fields;
- approval;
- correction process;
- timestamp standard;
- and reconciliation to labor records.

### Concurrent Work

An employee may perform several tasks during the same interval.

Examples include:

- monitoring one batch while cutting another ingredient;
- operating equipment while portioning another item;
- supervising a trainee while completing personal work;
- and preparing components for several menu items.

The implementation should prevent the same employee minute from being counted fully in several tasks unless the methodology intentionally allows overlapping allocation.

### Multiple Employees

Several employees may work on one batch.

Total labor time should sum each qualifying employee’s contribution.

Example:

- three employees work `30` minutes each;
- total labor time is `90` labor minutes;
- elapsed time may be `30` minutes.

### Task Switching

Frequent switching can create:

- missing time;
- duplicated time;
- overly fragmented records;
- or excessive administrative burden.

The implementation should define a practical minimum recording grain.

### Missing Start or End Times

Possible treatments include:

- exclude the record;
- estimate using approved standards;
- use schedule or system events;
- require correction;
- report as incomplete;
- or another approved rule.

Estimated records should be separately identified.

### Edited Time

Corrections should retain:

- original value;
- corrected value;
- correction reason;
- approving person;
- correction timestamp;
- and affected reporting periods.

Edited time should not overwrite the audit trail.

### Shared Credentials

Shared logins can make employee-level attribution unreliable.

The implementation should monitor:

- generic production accounts;
- manager accounts;
- shared devices;
- badge sharing;
- and manual reassignment.

## Planning and Standards

### Production Forecast

Advance preparation may be based on:

- sales forecast;
- reservations;
- historical demand;
- on-hand inventory;
- daypart plan;
- event schedule;
- weather;
- promotion;
- and manager judgment.

Time to Prepare should be interpreted with the quantity planned and produced.

### Prep List

A prep list may define:

- ingredient or recipe;
- required quantity;
- on-hand quantity;
- quantity to prepare;
- priority;
- due time;
- station;
- assigned employee;
- standard labor time;
- and completion status.

The implementation should maintain effective-dated prep-list logic.

### Standard Labor Time

A standard may be defined per:

- batch;
- pound;
- kilogram;
- portion;
- pan;
- recipe;
- ingredient;
- or another unit.

Standard Preparation Labor = Standard Labor Time per Unit × Qualifying Quantity

The source does not provide this formula.

### Labor Variance

Preparation Labor Variance = Actual Preparation Labor − Standard Preparation Labor

A positive variance indicates actual labor exceeded standard under this convention.

A negative variance indicates actual labor was below standard.

This is supplementary and should not replace the source-aligned absolute measure without disclosure.

### Standard Maintenance

Standards may change because of:

- recipe changes;
- equipment changes;
- ingredient form;
- vendor changes;
- batch-size changes;
- process redesign;
- packaging changes;
- food-safety requirements;
- and training improvements.

Standards should be effective dated.

Historical results should not be recalculated using current standards unless an approved restatement is performed.

## Ingredient and Recipe Scope

### Ingredient Identifier

The implementation should maintain stable identifiers for:

- raw ingredient;
- prepared ingredient;
- subrecipe;
- batch recipe;
- menu component;
- packaging;
- and finished item.

### Subrecipes

A subrecipe may be used in several menu items.

Examples include:

- sauces;
- dressings;
- dough;
- batters;
- marinades;
- garnishes;
- cooked proteins;
- and prepared vegetables.

Labor should not be duplicated across every menu item using the same subrecipe.

### Ingredient Form

Preparation labor can vary depending on whether an ingredient is:

- whole;
- pre-cut;
- frozen;
- thawed;
- fresh;
- canned;
- pre-cooked;
- portioned;
- or ready to use.

Comparisons should use compatible ingredient forms.

### Recipe Versions

Recipe changes can alter:

- steps;
- equipment;
- batch size;
- yield;
- labor requirement;
- holding time;
- and food-safety controls.

The implementation should retain the recipe version used for each batch.

### Menu Mix

The total advance-preparation labor can change because the expected menu mix changes.

A location may use more labor while becoming more efficient per unit if it produces a larger or more complex mix.

## Location and Production Model

### On-Site Preparation

On-site preparation occurs at the restaurant that uses the ingredient.

The KPI may include all qualifying on-site labor.

### Commissary Preparation

A commissary may prepare ingredients for several restaurants.

The implementation should define whether labor is reported:

- at the commissary;
- allocated to receiving locations;
- both with reconciliation;
- or through another approved model.

The same labor should not be counted twice in consolidated reporting.

### Outsourced Preparation

A supplier or third party may provide prepared ingredients.

Internal Time to Prepare may decline even though preparation work still occurs externally.

The implementation should distinguish:

- internal labor;
- outsourced preparation cost;
- supplier lead time;
- and total supply-chain preparation.

### Multi-Brand Kitchens

One kitchen may prepare ingredients for:

- several restaurant brands;
- virtual brands;
- catering;
- retail products;
- and internal transfers.

Shared labor should use an approved allocation rule.

### New Locations

New locations may experience higher preparation labor because of:

- training;
- process learning;
- setup;
- lower batch efficiency;
- uncertain forecasts;
- and opening inventory.

Ramp-up periods may require separate reporting.

### Temporary Closures

A location may perform preparation before reopening after:

- maintenance;
- weather;
- remodel;
- emergency;
- seasonal closure;
- or another interruption.

The implementation should define reporting-period attribution for reopening preparation.

## Reporting Period

Possible reporting periods include:

- batch;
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

The implementation should define:

- business date;
- location time zone;
- shift boundaries;
- overnight treatment;
- period close;
- late-arriving records;
- and restatement policy.

### Advance Preparation Spanning Periods

Preparation may begin in one period and finish in another.

Possible attribution methods include:

- allocate labor by timestamp;
- assign all labor to batch completion;
- assign all labor to batch start;
- assign to the production business date;
- or another approved rule.

Labor-time allocation by actual timestamp is ordinarily the most direct for period totals, but the source does not prescribe a method.

### Overnight Preparation

A prep shift may occur overnight for the next business day.

The implementation should define whether labor is assigned to:

- calendar date;
- labor business date;
- production date;
- expected usage date;
- or another approved period.

### Late-Arriving Records

Time corrections and batch completions may arrive after reporting close.

Possible treatments include:

- restate prior periods;
- freeze historical results;
- report preliminary and final values;
- use an approved close window;
- or another policy.

## Zero and Invalid Values

### Zero Preparation Labor

A zero value may indicate:

- no advance preparation was required;
- all ingredients were ready to use;
- preparation was outsourced;
- the location was closed;
- labor was not recorded;
- labor was misclassified;
- or another condition.

Zero should not automatically be treated as strong performance.

### Negative Labor Time

Negative labor time is invalid for the source-aligned measure.

It may arise from:

- correction logic;
- reversed punches;
- time-zone errors;
- integration errors;
- or another issue.

Negative values should be corrected or flagged.

### Excessive Labor Time

An unusually high value may indicate:

- high production volume;
- large batch size;
- complex recipes;
- rework;
- waste;
- training;
- equipment problems;
- staffing inefficiency;
- duplicated time;
- or incorrect activity coding.

The absolute value should be reviewed with production quantity and labor coverage.

### Labor Outside Shift

Preparation labor outside an employee’s valid work interval may indicate:

- missing clock records;
- manual entry;
- system mismatch;
- borrowed labor;
- or invalid attribution.

### Overlapping Labor

The same employee time should not ordinarily be counted more than once in consolidated labor totals.

Overlapping task records should be:

- allocated;
- deduplicated;
- flagged;
- or handled under another approved method.

### Missing Production Quantity

An absolute Time to Prepare measure can still be calculated without quantity, but interpretation and efficiency analysis will be limited.

Missing quantity should be monitored.

## Aggregation Considerations

### Sum of Labor Time

Aggregate Time to Prepare = Sum of Qualifying Advance-Preparation Labor Time

This is the most direct aggregation of the source-aligned measure.

### Average Labor per Batch

Average Preparation Labor per Batch = Total Qualifying Preparation Labor Time ÷ Number of Qualifying Batches

This gives each batch equal weight only through the ratio of totals.

### Average Labor per Quantity

Preparation Labor per Unit = Total Qualifying Preparation Labor Time ÷ Total Qualifying Output Quantity

The output unit must be consistent.

### Average of Location Rates

Average Location Preparation Rate = Sum of Location Preparation Rates ÷ Number of Included Locations

This gives each location equal weight regardless of volume.

### Ratio of Totals

Network Preparation Labor per Unit = Total Network Preparation Labor ÷ Total Network Output Quantity

This weights locations according to output quantity.

### Standard-Adjusted Aggregation

Labor Efficiency Ratio = Standard Preparation Labor ÷ Actual Preparation Labor

This supplementary ratio requires aligned standard and actual scope.

### Incompatible Units

The implementation should not combine:

- labor minutes;
- elapsed minutes;
- labor cost;
- standard hours;
- equipment hours;
- and batch counts

as though they were the same measure.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, kitchen, commissary, department, station, employee, role, shift, business date, ingredient, prepared ingredient, subrecipe, recipe, recipe version, batch, task, prep-list, equipment, quantity, unit-of-measure, and reporting-period identifiers.
- Define whether the headline KPI measures actual labor time, standard labor time, scheduled labor time, elapsed duration, paid time, productive time, or labor cost.
- Use one clearly identified unit.
- Distinguish labor time from elapsed time.
- Distinguish actual labor from required or standard labor.
- Define the advance-preparation boundary.
- Define preparation start and completion events.
- Define setup, cleanup, receiving, storage, thawing, passive time, equipment time, final assembly, and order-triggered production treatment.
- Define qualifying preparation activities.
- Define direct and indirect labor treatment.
- Define qualifying employee roles based on activity rather than title alone.
- Define manager, trainee, trainer, borrowed employee, shared employee, and outsourced-labor treatment.
- Define breaks, meal periods, idle time, waiting time, meetings, and training treatment.
- Maintain stable employee and activity identifiers.
- Define activity-clock, production-record, task-log, schedule, and timekeeping source priority.
- Prevent duplicate labor across systems.
- Prevent overlapping employee minutes from being counted fully in several activities unless an approved allocation method applies.
- Define task-switching and concurrent-work allocation.
- Define batch identifiers and batch-size rules.
- Maintain input quantity, output quantity, yield, accepted quantity, and waste where available.
- Define rework, failed batches, discarded output, spoilage, overproduction, and underproduction treatment.
- Define ingredient, subrecipe, recipe, and menu-item mappings.
- Maintain effective-dated recipe versions and labor standards.
- Define treatment of pre-cut, ready-to-use, frozen, thawed, fresh, pre-cooked, and supplier-prepared ingredients.
- Define on-site, commissary, central-kitchen, multi-brand, catering, and outsourced-preparation scope.
- Prevent duplicate labor when commissary work is allocated to receiving locations.
- Define prep-list and production-forecast rules.
- Define standard-labor calculation and variance conventions when used.
- Define business date, time zone, shift boundary, overnight, reporting cutoff, late-arriving-data, and restatement rules.
- Define treatment of preparation spanning reporting periods.
- Define zero-activity interpretation.
- Reject negative labor time.
- Flag labor outside valid shifts, implausible durations, duplicate time, missing activity codes, missing employee identifiers, and missing production quantities.
- Define rounding and decimal precision.
- Define minimum volume or coverage requirements for normalized measures.
- Define whether aggregation uses sum of labor, labor per batch, labor per output unit, average location rates, ratio of totals, standard-adjusted efficiency, or another approved method.
- Do not aggregate incompatible units.
- Reconcile labor with timekeeping, scheduling, payroll, production, batch, recipe, inventory, waste, and task-management records.
- Monitor labor-record coverage, production-record coverage, missing punches, edited punches, generic credentials, unassigned time, overlapping time, and allocation residuals.
- Report the absolute labor amount with relevant production quantity, batch count, and standard where available.
- Apply the same activity, labor, ingredient, recipe, quantity, timing, scope, and aggregation rules across comparison periods.
- Retain source records, activity mappings, batch records, labor allocations, corrections, standards, recipe versions, exclusions, overrides, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure total labor devoted to advance ingredient preparation.
- Compare advance-preparation labor across periods, locations, kitchens, stations, recipes, ingredients, shifts, and dayparts.
- Support prep staffing and scheduling.
- Evaluate whether prep lists and forecasts align with actual production needs.
- Identify ingredients, recipes, batches, or stations with unusually high labor requirements.
- Compare actual preparation labor with approved standards.
- Identify rework, overproduction, waste, equipment, training, and process issues.
- Evaluate whether pre-prepared ingredients, equipment, layout, recipe, batch-size, or workflow changes correspond with labor changes.
- Support make-versus-buy and commissary-versus-on-site analysis.
- Support labor budgeting and production planning.
- Provide context for Item Average Prep Time, Average Production Time Per Dish, Inventory Usage Variance, Inventory Runouts, Waste, Equipment Reliability, Open/Close Compliance, Training Compliance, Order Accuracy by Channel, Table Turnover Rate, and Customer Satisfaction.
- Support reconciliation among workforce, scheduling, timekeeping, payroll, recipe, production, inventory, waste, task-management, equipment, and point-of-sale systems.
- Identify changes requiring operations, culinary, workforce management, training, procurement, finance, facilities, technology, integration, or data-quality review.

## Interpretation Considerations

A higher Time to Prepare value indicates more qualifying labor time was devoted to advance ingredient preparation under the selected definition.

A lower value indicates less qualifying labor time.

The result may change because of:

- production quantity;
- batch size;
- menu mix;
- forecast;
- inventory on hand;
- ingredient form;
- recipe complexity;
- recipe version;
- yield;
- waste;
- rework;
- employee experience;
- staffing;
- training;
- equipment;
- layout;
- process design;
- commissary allocation;
- outsourcing;
- service volume;
- special events;
- promotions;
- reporting-period length;
- activity coding;
- time-record coverage;
- and data quality.

A higher absolute value does not automatically indicate inefficiency. It may reflect more output.

A lower absolute value does not automatically indicate efficiency. It may reflect:

- underproduction;
- missing labor records;
- outsourced preparation;
- lower demand;
- reduced menu availability;
- insufficient staffing;
- or failure to complete required preparation.

A favorable interpretation ordinarily requires context such as:

- quantity prepared;
- standard labor;
- forecasted demand;
- actual demand;
- yield;
- waste;
- quality;
- inventory availability;
- order-production time;
- and customer outcomes.

The KPI can create undesirable incentives if used alone, including:

- underpreparing;
- skipping food-safety steps;
- reducing cleaning;
- using oversized batches;
- concealing rework;
- misclassifying labor;
- or relying excessively on ready-to-use ingredients without considering cost and quality.

Comparisons should use aligned labor units, activity definitions, ingredient forms, recipe versions, batch sizes, production quantities, location models, time periods, and allocation rules.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Time to Prepare

Time to Prepare = Qualifying Labor Time Spent Preparing Ingredients in Advance of Food Orders

### Preparation Labor Hours

Preparation Labor Hours = Total Qualifying Preparation Labor Minutes ÷ 60

### Preparation Labor per Batch

Preparation Labor per Batch = Total Qualifying Preparation Labor Time ÷ Number of Qualifying Batches

### Preparation Labor per Unit

Preparation Labor per Unit = Total Qualifying Preparation Labor Time ÷ Total Qualifying Output Quantity

### Preparation Labor per Portion

Preparation Labor per Portion = Total Qualifying Preparation Labor Time ÷ Total Qualifying Portions Produced

### Preparation Labor per Sales Unit

Preparation Labor per Sales Unit = Total Qualifying Preparation Labor Time ÷ Total Qualifying Units Sold Using the Prepared Ingredients

### Standard Preparation Labor

Standard Preparation Labor = Standard Labor Time per Unit × Qualifying Quantity to Prepare

### Preparation Labor Variance

Preparation Labor Variance = Actual Preparation Labor − Standard Preparation Labor

### Preparation Labor Variance Percentage

Preparation Labor Variance Percentage = (Actual Preparation Labor − Standard Preparation Labor) ÷ Standard Preparation Labor × 100

### Preparation Labor Efficiency Ratio

Preparation Labor Efficiency Ratio = Standard Preparation Labor ÷ Actual Preparation Labor

### Productive Preparation Percentage

Productive Preparation Percentage = Direct Qualifying Preparation Labor ÷ Total Paid Labor Assigned to Preparation × 100

### Rework Preparation Percentage

Rework Preparation Percentage = Qualifying Rework Preparation Labor ÷ Total Qualifying Preparation Labor × 100

### Waste-Associated Preparation Labor

Waste-Associated Preparation Labor = Qualifying Preparation Labor Attributed to Discarded or Unusable Output

### Preparation Plan Completion Percentage

Preparation Plan Completion Percentage = Number of Qualifying Prep Tasks Completed by the Approved Due Time ÷ Number of Qualifying Prep Tasks Due × 100

### Advance-Preparation Coverage Percentage

Advance-Preparation Coverage Percentage = Qualifying Planned Quantity Completed Before the Approved Service Cutoff ÷ Qualifying Planned Quantity Due × 100

These are supplementary implementation options and are not part of the displayed source calculation unless explicitly adopted.

## Relationship to Item Average Prep Time

Item Average Prep Time measures the average duration required to prepare qualifying entrées after the selected item-preparation start event.

Time to Prepare measures labor used for advance ingredient preparation before customer orders.

The measures differ in:

- timing;
- grain;
- labor versus elapsed duration;
- denominator;
- and operational purpose.

Advance preparation can reduce Item Average Prep Time by making ingredients ready before orders arrive.

Excessive or poor-quality advance preparation can increase waste or reduce product quality.

The two measures should not be combined without clearly defined boundaries.

## Relationship to Average Production Time Per Dish

Average Production Time Per Dish may measure the average production duration for completed dishes.

Time to Prepare concerns advance ingredient preparation.

A dish may have:

- advance preparation labor;
- order-triggered cooking;
- assembly;
- holding;
- plating;
- and fulfillment time.

The source does not define how these stages should be combined.

## Relationship to Inventory Usage Variance

Inventory Usage Variance compares theoretical and actual inventory usage under its approved definition.

Advance preparation can affect inventory usage through:

- trimming;
- yield;
- batch size;
- overproduction;
- spoilage;
- waste;
- portioning;
- and unrecorded consumption.

Preparation labor should be interpreted with yield and usage variance when process changes affect both labor and inventory.

## Relationship to Inventory Runouts

Inventory Runouts counts qualifying inventory-unavailability episodes.

Insufficient preparation can create a prepared-ingredient runout even when raw inventory is available.

Excessive preparation can reduce runouts while increasing waste.

Time to Prepare should therefore be reviewed with raw inventory, prepared inventory, forecast, and runout measures.

## Relationship to Waste

Waste measures discarded, spoiled, expired, overproduced, damaged, or otherwise unusable inventory under its approved definition.

Preparation decisions affect waste through:

- batch size;
- forecast;
- yield;
- shelf life;
- labeling;
- holding;
- and rework.

A reduction in labor achieved by preparing larger batches may increase waste risk.

A higher Time to Prepare may include labor spent on output that is later wasted.

## Relationship to Equipment Reliability

Equipment Reliability measures the share of approved equipment time not classified as outage time.

Equipment reliability can affect preparation labor through:

- slower manual workarounds;
- reduced batch capacity;
- repeated processing;
- waiting;
- rework;
- and schedule disruption.

New or reliable equipment may reduce active labor while changing elapsed cycle time.

## Relationship to Open/Close Compliance

Open/Close Compliance measures completion of qualifying opening and closing tasks.

Advance-preparation tasks may be included in:

- opening checklists;
- prep lists;
- station-readiness checks;
- food-safety checks;
- labeling checks;
- and storage checks.

The implementation should avoid double counting checklist completion as labor time unless actual duration is captured.

## Relationship to Training Compliance

Training Compliance measures whether employees satisfy approved training requirements.

Training may support:

- recipe execution;
- knife skills;
- equipment use;
- food safety;
- portioning;
- labeling;
- yield;
- batch planning;
- activity clocking;
- and waste recording.

Training compliance does not guarantee low preparation labor because production volume, recipe mix, equipment, ingredient form, and standards also matter.

## Relationship to Order Accuracy by Channel

Order Accuracy by Channel measures complaint-associated order accuracy under its approved definition.

Advance preparation can affect accuracy through:

- correct portioning;
- correct labeling;
- correct ingredient staging;
- allergen controls;
- modifier readiness;
- and ingredient availability.

Reducing preparation labor by skipping controls can increase error risk.

## Relationship to Table Turnover Rate

Table Turnover Rate measures customer throughput relative to a selected seat denominator.

Advance preparation can affect table turnover indirectly through:

- order-production speed;
- item availability;
- kitchen congestion;
- remakes;
- and ticket time.

Time to Prepare does not directly measure customer throughput.

## Relationship to Customer Satisfaction

Customer Satisfaction measures customers’ reported perceptions of the dining experience.

Advance preparation can affect satisfaction through:

- speed;
- availability;
- consistency;
- freshness;
- quality;
- accuracy;
- and food safety.

A lower preparation-labor value should not be treated as favorable without product and customer context.

## Source Notes and Limitations

The source states that Time to Prepare measures the amount of time required to prepare ingredients before food is ordered by a customer.

The source defines Time to Prepare as labor spent preparing ingredients in advance of food orders.

It does not define:

- whether the result is actual labor time, required labor time, scheduled labor, elapsed duration, paid time, productive time, standard time, or labor cost;
- the unit of measure;
- what qualifies as an ingredient;
- what qualifies as advance preparation;
- preparation start and end events;
- setup treatment;
- cleanup treatment;
- receiving and storage treatment;
- thawing, marinating, proofing, cooling, resting, and other passive-time treatment;
- equipment-time treatment;
- order-triggered production boundary;
- final assembly treatment;
- qualifying employee roles;
- direct versus indirect labor;
- manager labor;
- trainee and trainer labor;
- borrowed and shared labor;
- breaks, meal periods, waiting, idle time, meetings, and training treatment;
- concurrent-task treatment;
- overlapping-time treatment;
- batch definition;
- batch-size treatment;
- production quantity;
- yield;
- rework;
- waste;
- spoilage;
- overproduction;
- underproduction;
- ingredient form;
- subrecipe treatment;
- recipe-version treatment;
- standard-labor method;
- forecast and prep-list rules;
- on-site, commissary, central-kitchen, multi-brand, and outsourced-preparation treatment;
- reporting period;
- shift and daypart boundaries;
- business-date, time-zone, overnight, daylight-saving, and cutoff rules;
- treatment of preparation spanning periods;
- late-arriving data;
- zero-activity interpretation;
- negative-value treatment;
- minimum volume;
- normalization method;
- aggregation across employees, batches, recipes, locations, or periods;
- rounding or decimal precision;
- source-system requirements;
- reconciliation requirements;
- audit requirements;
- minimum data-quality requirements;
- target ranges;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
