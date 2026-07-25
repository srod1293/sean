# Actual to Planned Labor Ratio

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Labor Management KPI
- KPI: Actual to Planned Labor Ratio

## Faithful Source Transcription

### Description

Actual to Planned Labor Ratio measures actual labor hours used versus planned hours scheduled. Decreasing trends may indicate problems with manager planning (e.g. sending people home early) or employee commitment (not showing up for scheduled shifts).

### How Is It Calculated?

Actual Planned Labor Ratio = Hours of Labor Actually Used ÷ Hours of Labor Planned

## Source Calculation Classification

The displayed formula calculates actual labor hours as a share of planned labor hours:

Actual Planned Labor Ratio = Hours of Labor Actually Used ÷ Hours of Labor Planned

The KPI title includes the word “to,” while the formula label omits it.

The result is a decimal ratio.

To express the result as a percentage:

Actual to Planned Labor Percentage = Hours of Labor Actually Used ÷ Hours of Labor Planned × 100

Multiplication by `100` is not shown in the source.

Example:

- Hours of Labor Actually Used: `380`
- Hours of Labor Planned: `400`
- Ratio: `0.95`
- Percentage presentation: `95%`

The source does not define:

- whether actual labor hours are clocked, approved, payroll-final, worked, or paid hours;
- whether planned labor hours are forecast, budget, target, draft-schedule, published-schedule, or final-schedule hours;
- whether regular, overtime, double-time, training, meeting, travel, manager, agency, contractor, borrowed, and shared labor hours are included;
- whether paid but unworked hours are included;
- whether unpaid breaks are excluded;
- whether callouts, no-shows, early releases, late arrivals, schedule extensions, shift swaps, and added shifts alter planned hours;
- whether the denominator is frozen at schedule publication or updated after schedule edits;
- whether actual and planned hours use the same employee population, role, location, department, and reporting period;
- whether overnight shifts are split across dates;
- whether the KPI is reported by shift, daypart, business day, workweek, pay period, fiscal period, or another interval;
- zero-planned-hours treatment;
- aggregation across employees, locations, and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Actual to Planned Labor Ratio represents qualifying labor hours actually used divided by qualifying labor hours planned for the same organizational scope and reporting period.

### Source-Aligned Calculation

Actual to Planned Labor Ratio = Qualifying Actual Labor Hours ÷ Qualifying Planned Labor Hours

### Percentage Presentation

Actual to Planned Labor Percentage = Qualifying Actual Labor Hours ÷ Qualifying Planned Labor Hours × 100

### Variance Measures

Labor-Hour Variance = Actual Labor Hours − Planned Labor Hours

Labor-Hour Variance Percentage = (Actual Labor Hours − Planned Labor Hours) ÷ Planned Labor Hours × 100

These variance measures are supplementary and are not shown in the source.

### Result Type

The result is ordinarily:

- a decimal ratio; or
- a percentage.

Interpretation examples:

- `1.00` or `100%`: actual labor equals planned labor;
- below `1.00` or `100%`: actual labor is lower than planned;
- above `1.00` or `100%`: actual labor is higher than planned.

## Numerator: Hours of Labor Actually Used

### Recommended Basis

A strong operational basis is approved worked hours from the timekeeping system.

Possible actual-hour bases include:

- raw clocked hours;
- manager-approved timecard hours;
- payroll-final worked hours;
- paid hours;
- or another approved basis.

The basis should remain consistent across locations and periods.

### Included Hour Categories

The implementation should define treatment of:

- regular hours;
- overtime hours;
- double-time hours;
- training;
- meetings;
- setup;
- opening;
- closing;
- cleaning;
- receiving;
- inventory;
- travel;
- call-in;
- on-call;
- paid breaks;
- unpaid breaks;
- paid leave;
- and another approved category.

### Actual-Hour Population

Possible populations include:

- hourly employees;
- salaried nonexempt employees;
- exempt managers;
- tipped employees;
- full-time employees;
- part-time employees;
- seasonal employees;
- temporary employees;
- agency workers;
- contractors;
- borrowed employees;
- shared employees;
- and another approved group.

### Attribution

Actual labor should be attributed using an approved rule such as:

- worked location;
- home location;
- payroll location;
- receiving department;
- assigned role;
- cost center;
- or another approved method.

## Denominator: Hours of Labor Planned

### Planned-Hour Basis

Possible planned-hour bases include:

- forecast labor requirement;
- labor budget;
- manager labor plan;
- draft schedule;
- published schedule;
- final schedule before shift start;
- or another approved planning state.

These are not interchangeable.

### Frozen Plan

A frozen plan preserves the planned denominator at a defined cutoff.

Possible freeze points include:

- schedule publication;
- 72 hours before shift;
- 24 hours before shift;
- start of business day;
- shift start;
- or another approved cutoff.

A frozen plan supports accountability because later edits do not rewrite the original expectation.

### Latest Plan

A latest-plan denominator reflects the most recent approved schedule.

This may improve operational relevance but can conceal repeated last-minute changes.

### Forecast Versus Schedule

Forecast labor hours represent modeled need.

Scheduled labor hours represent assigned employee time.

The source description refers to “planned hours scheduled,” suggesting a schedule-based denominator, but it does not define the schedule version.

### Planned-Hour Population

Planned labor should use the same:

- employee types;
- labor categories;
- roles;
- locations;
- departments;
- and time periods

as actual labor.

## Schedule Changes and Exceptions

### Callouts and No-Shows

A scheduled employee who does not work may reduce the ratio.

The implementation should distinguish:

- excused absence;
- unexcused absence;
- no-show;
- leave;
- schedule error;
- and another approved cause.

### Early Releases

Sending employees home before their scheduled end time can reduce actual hours relative to plan.

The source specifically identifies this as a possible management-planning issue.

### Late Arrivals

Late arrivals reduce actual labor unless the shift is extended.

### Schedule Extensions

Employees working beyond the planned end time increase actual hours relative to plan.

### Added Shifts

Unplanned or emergency shifts can increase actual labor.

The denominator should not be retroactively increased unless the methodology intentionally uses a latest-plan basis.

### Shift Swaps

A properly covered shift swap may change the assigned employee without changing planned labor hours.

### Role Changes

An employee may work the planned duration in a different role.

Role-level ratios should reflect the actual role worked or another approved attribution rule.

### Manager Coverage

Exempt manager coverage may replace planned hourly labor without recorded manager hours.

This can lower the ratio even when operational coverage remains adequate.

## Reporting Period

Possible reporting periods include:

- shift;
- daypart;
- business day;
- calendar day;
- workday;
- workweek;
- payroll week;
- pay period;
- fiscal week;
- month;
- fiscal period;
- quarter;
- rolling 7 days;
- rolling 28 days;
- or another approved interval.

### Time Alignment

Actual and planned hours should use the same:

- time zone;
- business date;
- work date;
- shift boundary;
- workweek;
- reporting cutoff;
- and organizational scope.

### Overnight Shifts

A shift crossing midnight may be:

- split by actual timestamps;
- assigned to shift start;
- assigned to shift end;
- assigned to business date;
- or handled another approved way.

The actual and planned sides must use the same method.

### Daylight-Saving Time

Timestamp-aware calculations should be used when elapsed hours cross daylight-saving transitions.

### Late Adjustments

Timecard corrections, schedule edits, payroll changes, and reclassifications may alter prior-period values.

The reporting policy should define:

- preliminary reporting;
- final reporting;
- close windows;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Planned Labor Hours

When planned labor hours equal zero, the ratio is undefined.

Possible outputs include:

- not applicable;
- no planned labor;
- location closed;
- unplanned operation;
- data unavailable;
- null;
- or suppressed.

The denominator should not be replaced with `1`.

### Zero Actual Labor Hours

A zero numerator with positive planned hours may indicate:

- location closure;
- complete absence;
- no recorded punches;
- manager-only coverage;
- outsourced labor;
- schedule cancellation;
- or missing data.

### Actual Hours With Zero Planned Hours

This may indicate:

- unplanned work;
- emergency opening;
- added shifts;
- schedule-data failure;
- plan not loaded;
- or incorrect period alignment.

It should be reported as an exception rather than forced into a numeric ratio.

### Negative Hours

Negative physical labor hours are invalid.

Negative adjustments may represent:

- correction;
- reversal;
- duplicate removal;
- reclassification;
- or payroll adjustment.

### Missing Actual or Planned Data

A ratio should not be reported when either side is incomplete without clear disclosure.

## Aggregation Considerations

### Ratio of Totals

Enterprise Actual to Planned Labor Ratio = Total Qualifying Actual Labor Hours ÷ Total Qualifying Planned Labor Hours

This is the preferred consolidated calculation.

### Average of Location Ratios

Average Location Ratio = Sum of Location Actual-to-Planned Ratios ÷ Number of Included Locations

This gives each location equal weight regardless of planned labor volume.

It can differ materially from the ratio of totals.

### Planned-Hour-Weighted Average

Planned-Hour-Weighted Ratio = Sum of Location Ratio × Location Planned Labor Hours ÷ Total Planned Labor Hours

When inputs are complete and definitions are aligned, this reproduces the ratio of totals.

### Average of Period Ratios

A simple average of daily or weekly ratios gives each period equal weight.

A ratio of totals weights periods by planned labor hours.

### Rolling-Period Ratio

A rolling-period ratio should recalculate total actual and total planned hours across the full rolling window.

It should not average or sum overlapping published ratios.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, department, cost center, employee, role, job, shift, schedule version, plan version, actual timecard, punch, pay code, hour category, business date, work date, workweek, time zone, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define actual labor as clocked, approved, payroll-final, worked, or paid hours.
- Define planned labor as forecast, budget, draft schedule, published schedule, frozen schedule, or latest approved schedule.
- Define the plan-freeze point.
- Use aligned actual and planned employee populations and hour categories.
- Define regular, overtime, double-time, training, meeting, travel, manager, agency, contractor, borrowed, shared, paid-break, unpaid-break, and paid-leave treatment.
- Define callout, no-show, late-arrival, early-release, added-shift, extension, swap, cancellation, and role-change treatment.
- Define attribution across locations, departments, roles, brands, legal entities, and cost centers.
- Define business-date, work-date, shift-boundary, time-zone, overnight, daylight-saving, cutoff, and cross-period rules.
- Define schedule-change, timecard-change, close, late-adjustment, and restatement rules.
- Define zero-planned-hours and incomplete-data treatment.
- Flag actual hours without planned hours and planned hours without actual records.
- Define decimal precision, rounding, percentage display, targets, thresholds, and reporting frequency.
- Use ratio-of-totals aggregation for consolidated reporting.
- Do not average location or period ratios without specifying weighting.
- Retain plan versions, schedule versions, publication timestamps, edits, approvals, timecards, punches, allocations, corrections, exclusions, and methodology changes for auditability.

## Potential Uses

- Compare actual labor use with the approved labor plan.
- Monitor schedule execution.
- Identify chronic underuse or overuse of labor.
- Detect no-shows, callouts, early releases, late arrivals, and unplanned extensions.
- Evaluate planning accuracy by location, manager, role, shift, and daypart.
- Support labor forecasting, scheduling, hiring, cross-training, and workforce-allocation decisions.
- Provide context for Available Labor Hours, Used Labor Hours, Overtime Hours/Total Hours, Overtime/Employee, Net Revenue Per Labor Hour, service speed, customer satisfaction, and labor cost.
- Support reconciliation among scheduling, timekeeping, payroll, human-resources, forecasting, and workforce-management systems.

## Interpretation Considerations

A value below `1.00` indicates actual labor hours were lower than planned hours.

A value above `1.00` indicates actual labor hours exceeded planned hours.

A value near `1.00` indicates close alignment between actual and planned hours.

A lower ratio does not automatically indicate better labor efficiency.

It may reflect:

- no-shows;
- callouts;
- late arrivals;
- early releases;
- understaffing;
- reduced operating hours;
- manager coverage outside timekeeping;
- missing punches;
- or missing actual-hour data.

A higher ratio does not automatically indicate poor labor control.

It may reflect:

- higher-than-forecast demand;
- emergency coverage;
- extended operating hours;
- training;
- meetings;
- inventory;
- cleaning;
- new-store activity;
- schedule-data omissions;
- or unplanned but necessary work.

The source states that decreasing trends may indicate manager-planning problems or lack of employee commitment. It does not establish those as the only explanations.

The KPI can create undesirable incentives if used alone, including:

- rewriting the plan after the fact;
- suppressing recorded hours;
- encouraging off-the-clock work;
- understaffing;
- sending employees home solely to meet a target;
- excluding legitimate training or meetings;
- or shifting labor to another location or cost center.

Results should be interpreted with:

- demand forecast;
- sales;
- transactions;
- guest counts;
- service speed;
- customer satisfaction;
- schedule changes;
- absence;
- overtime;
- labor cost;
- role coverage;
- quality;
- safety;
- and employee satisfaction.

Comparisons should use aligned plan versions, actual-hour definitions, employee populations, hour categories, attribution rules, and reporting periods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Actual to Planned Labor Ratio

Actual to Planned Labor Ratio = Qualifying Actual Labor Hours ÷ Qualifying Planned Labor Hours

### Actual to Planned Labor Percentage

Actual to Planned Labor Percentage = Qualifying Actual Labor Hours ÷ Qualifying Planned Labor Hours × 100

### Labor-Hour Variance

Labor-Hour Variance = Qualifying Actual Labor Hours − Qualifying Planned Labor Hours

### Labor-Hour Variance Percentage

Labor-Hour Variance Percentage = (Qualifying Actual Labor Hours − Qualifying Planned Labor Hours) ÷ Qualifying Planned Labor Hours × 100

### Under-Plan Labor Hours

Under-Plan Labor Hours = Maximum of Planned Labor Hours − Actual Labor Hours and `0`

### Over-Plan Labor Hours

Over-Plan Labor Hours = Maximum of Actual Labor Hours − Planned Labor Hours and `0`

### Schedule-Adherence Employee Percentage

Schedule-Adherence Employee Percentage = Qualifying Employees Within Approved Actual-versus-Planned Hour Tolerance ÷ Qualifying Scheduled Employees × 100

### No-Show Labor-Hour Percentage

No-Show Labor-Hour Percentage = Planned Labor Hours Lost to Qualifying No-Shows ÷ Total Qualifying Planned Labor Hours × 100

### Early-Release Labor-Hour Percentage

Early-Release Labor-Hour Percentage = Planned Labor Hours Removed by Qualifying Early Releases ÷ Total Qualifying Planned Labor Hours × 100

### Unplanned Labor-Hour Percentage

Unplanned Labor-Hour Percentage = Qualifying Actual Labor Hours Without Matching Planned Hours ÷ Total Qualifying Actual Labor Hours × 100

### Plan-Version Coverage Percentage

Plan-Version Coverage Percentage = Qualifying Planned Hours With Valid Approved Plan Version ÷ Total Candidate Planned Hours × 100

### Actual-Hour Approval Coverage Percentage

Actual-Hour Approval Coverage Percentage = Qualifying Actual Hours on Approved Timecards ÷ Total Candidate Actual Hours × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Used Labor Hours

Used Labor Hours commonly supplies the numerator when actual labor is defined as qualifying worked hours.

The two KPIs should use the same hour categories, employee populations, locations, and reporting periods.

## Relationship to Available Labor Hours

Available Labor Hours measures assignable capacity.

Planned labor may be infeasible when qualified available labor is insufficient.

## Relationship to Overtime Hours/Total Hours

A ratio above plan may be driven partly by overtime.

A ratio below plan can coexist with high overtime when labor is concentrated among fewer employees.

## Relationship to Overtime/Employee

Unexpected absence or insufficient staffing can reduce total actual hours while increasing overtime burden among employees who remain.

## Relationship to Net Revenue Per Labor Hour

Actual-to-plan performance should be interpreted with labor productivity.

A ratio below plan may improve Net Revenue Per Labor Hour while harming service, quality, or safety.

## Relationship to Employee Satisfaction

Frequent schedule cuts, extensions, call-ins, and plan changes may affect employee experience.

The source does not establish a direct causal relationship.

## Relationship to Turnover Rate

Persistent understaffing, schedule volatility, or excessive cuts may affect turnover.

The relationship should be evaluated over aligned periods rather than assumed from one observation.

## Source Notes and Limitations

The source states that Actual to Planned Labor Ratio measures actual labor hours used versus planned hours scheduled.

It also states that decreasing trends may indicate problems with manager planning, such as sending people home early, or employee commitment, such as not showing up for scheduled shifts.

The source formula reads:

Actual Planned Labor Ratio = Hours of Labor Actually Used ÷ Hours of Labor Planned

It does not define:

- actual-hour basis;
- planned-hour basis;
- plan version or freeze point;
- forecast, budget, draft, published, frozen, and final schedule treatment;
- regular, overtime, double-time, training, meeting, travel, manager, agency, contractor, borrowed, shared, paid-break, unpaid-break, and paid-leave treatment;
- employee population;
- role, location, department, brand, legal-entity, and cost-center attribution;
- callout, no-show, late-arrival, early-release, extension, added-shift, swap, cancellation, and role-change treatment;
- business-date, work-date, workweek, time-zone, overnight, daylight-saving, cutoff, and cross-period rules;
- late-adjustment and restatement treatment;
- zero-planned-hours treatment;
- incomplete-data treatment;
- aggregation across employees, locations, and periods;
- rounding or decimal precision;
- target ranges;
- source-system requirements;
- reconciliation requirements;
- audit requirements;
- minimum data-quality requirements;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
