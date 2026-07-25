# Used Labor Hours

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Labor Management KPI
- KPI: Used Labor Hours

## Faithful Source Transcription

### Description

Tracks the actual use of labor hours over a fixed period of time.

### How Is It Calculated?

Used Labor Hours = Sum of Labor Hours Over a Given Period of Time

## Source Calculation Classification

The displayed formula calculates the total labor hours used during a defined period:

Used Labor Hours = Sum of Labor Hours Over a Given Period of Time

The result is ordinarily a nonnegative duration expressed in:

- hours;
- decimal hours;
- labor minutes;
- or another approved time unit.

Example:

- Regular labor hours: `320`
- Overtime labor hours: `20`
- Training labor hours: `8`
- Used Labor Hours: `348`

The source does not define:

- whether labor hours are scheduled, clocked, approved, payroll-final, or paid hours;
- whether regular, overtime, double-time, training, meeting, travel, call-in, on-call, holiday, sick, vacation, and leave hours are included;
- whether manager, salaried nonexempt, exempt, temporary, agency, contractor, borrowed, shared, or seasonal labor is included;
- whether paid but unworked hours are included;
- whether unpaid breaks are excluded;
- whether overlapping punches are deduplicated;
- whether edited or unapproved timecards are included;
- whether labor is attributed by home location, worked location, department, job, role, brand, or cost center;
- whether the period is a shift, business day, workday, workweek, pay period, fiscal period, month, or another interval;
- whether overnight shifts are split across dates;
- whether the KPI is reported by employee, location, department, role, or enterprise;
- zero-value treatment;
- aggregation across employees, locations, and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Used Labor Hours represents the total qualifying duration of labor actually consumed during a defined reporting period, based on approved worked-time records and an explicit labor-population scope.

### Source-Aligned Calculation

Used Labor Hours = Sum of Qualifying Labor Hours During the Reporting Period

### Employee-Level Calculation

Employee Used Labor Hours = Sum of Qualifying Worked Durations for the Employee

### Organizational Calculation

Location Used Labor Hours = Sum of Qualifying Worked Durations Attributed to the Location

### Result Type

The result is ordinarily:

- decimal hours;
- hours and minutes;
- or labor minutes.

Used Labor Hours should not be interpreted as labor cost, scheduled hours, available hours, or paid hours unless explicitly defined that way.

## Labor-Hour Basis

### Clocked Hours

Clocked hours are derived from recorded clock-in and clock-out timestamps.

Possible issues include:

- missed punches;
- duplicate punches;
- overlapping punches;
- early clock-ins;
- late clock-outs;
- unauthorized work;
- and unclosed shifts.

### Approved Timecard Hours

Approved timecard hours include validated edits and manager approval.

This is a strong candidate for operational reporting.

### Payroll-Final Hours

Payroll-final hours reflect the final payable time classification after payroll processing.

These may differ from operationally approved hours because of:

- retroactive corrections;
- pay-code changes;
- minimum-pay rules;
- rounding;
- and payroll adjustments.

### Scheduled Hours

Scheduled hours are planned, not used, labor.

They should not replace actual worked hours in this KPI unless the metric is relabeled.

### Paid Hours

Paid hours may include worked and unworked time.

The organization should distinguish:

- worked hours;
- paid but unworked hours;
- and total paid hours.

## Included Hour Categories

### Regular Hours

Regular worked hours are qualifying hours not classified as overtime or double time.

### Overtime Hours

Overtime hours may include:

- daily overtime;
- weekly overtime;
- consecutive-day overtime;
- contractual overtime;
- union overtime;
- company-policy overtime;
- and another approved category.

### Double-Time Hours

Double-time hours should be either:

- included in total used labor hours;
- reported separately;
- or included in both a combined and separate view.

### Training and Meetings

Required training and meetings may be worked time.

The implementation should define whether they are included in operational labor usage.

### Setup and Closing

Setup, opening, cleaning, receiving, inventory, closing, and administrative activity may be included when they are worked labor.

### Travel and Shared Work

Travel between locations and work performed for another location or department require an approved attribution rule.

### On-Call, Reporting, and Call-In Time

These hours may qualify as worked or paid time depending on policy and payroll classification.

### Paid but Unworked Time

Possible categories include:

- vacation;
- sick leave;
- holiday;
- bereavement;
- jury duty;
- paid leave;
- and another approved paid absence.

These should ordinarily be excluded from source-aligned used labor hours unless the organization explicitly defines the KPI as paid labor hours.

### Unpaid Breaks

Unpaid breaks should not be included in used labor hours.

### Paid Breaks

Paid breaks may remain part of worked labor under the approved timekeeping method.

## Employee and Labor Populations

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

### Exempt Managers

Exempt manager hours may not be recorded in the timekeeping system.

If manager labor is included, the organization should define the source and estimation method.

### Borrowed and Shared Employees

Employees may work across:

- locations;
- departments;
- brands;
- legal entities;
- and cost centers.

Used labor should be attributed through an approved method.

Possible methods include:

- worked location;
- home location;
- payroll location;
- department receiving the labor;
- proportional allocation;
- or another approved rule.

### Agency and Contractor Labor

Agency or contractor labor may be tracked as:

- hours;
- shifts;
- invoices;
- or labor cost.

It should not be mixed with employee hours unless the methodology explicitly includes it.

## Time Calculation

### Duration Calculation

Worked Duration = Clock-Out Timestamp − Clock-In Timestamp − Unpaid Break Duration

### Overnight Shifts

A shift may cross midnight.

The implementation should preserve actual elapsed duration and assign hours according to an approved business-date or work-date rule.

### Daylight-Saving Time

Daylight-saving transitions can change elapsed duration.

Timestamp-aware calculations should be used.

### Rounding

Possible rounding methods include:

- exact minute;
- nearest minute;
- nearest five minutes;
- nearest tenth of an hour;
- payroll-rule rounding;
- or another approved method.

The chosen method should be consistent and auditable.

### Overlapping Punches

Overlapping punches can double count labor.

The implementation should merge or reject overlaps according to an approved rule.

### Missing Punches

Incomplete records should be corrected, estimated under an approved process, or excluded with disclosure.

## Reporting Period

Possible reporting periods include:

- shift;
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

### Business Date Versus Work Date

Restaurant business dates may differ from payroll work dates, especially for overnight operations.

The implementation should define:

- business date;
- work date;
- payroll date;
- workweek date;
- time zone;
- cutoff;
- and overnight treatment.

### Cross-Period Shifts

A shift that spans two reporting periods may be:

- split by actual timestamps;
- assigned to shift start;
- assigned to shift end;
- assigned to business date;
- or handled another approved way.

### Late Adjustments

Timecard edits, missed-punch corrections, payroll changes, and reclassifications may change prior-period results.

The reporting policy should define:

- preliminary reporting;
- final reporting;
- close windows;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Used Labor Hours

A zero value may indicate:

- location closed;
- no qualifying work;
- no recorded punches;
- missing timekeeping data;
- outsourced labor;
- manager-only coverage;
- pending approval;
- or another condition.

Zero should not automatically be interpreted as no labor use without data-quality review.

### Negative Hours

Negative physical labor hours are invalid.

Negative adjustments may represent:

- correction;
- reversal;
- duplicate removal;
- payroll adjustment;
- or reclassification.

### End Before Start

A clock-out before clock-in may indicate:

- overnight work;
- time-zone error;
- date error;
- reversed timestamps;
- or invalid data.

### Excessive Shift Duration

Very long shifts should be flagged for:

- missing clock-out;
- duplicate records;
- overnight misclassification;
- or compliance review.

### Missing Employee or Location Mapping

Unmapped records should be corrected or reported separately rather than silently excluded.

## Aggregation Considerations

### Sum of Distinct Worked Durations

Enterprise Used Labor Hours = Sum of Distinct Qualifying Worked Durations

### Employee-Level Deduplication

Employee time should be deduplicated before organizational aggregation.

### Shared Labor

The same worked hour should not be counted twice at enterprise level.

Location-level reporting may allocate the hour to one or more entities under an approved rule, but enterprise totals should remain unique.

### Average of Location Totals

A simple average of location labor totals gives each location equal weight and should not replace the enterprise sum.

### Rolling-Period Totals

Rolling-period totals should sum qualifying hours within the full rolling window.

They should not add overlapping published windows.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, department, cost center, employee, employment status, role, job, shift, punch, timecard, pay code, hour category, work date, business date, workweek, payroll period, time zone, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define clocked, approved, payroll-final, scheduled, worked, paid, and paid-but-unworked hours separately.
- Define regular, overtime, double-time, training, meeting, travel, call-in, on-call, setup, closing, cleaning, receiving, inventory, and administrative-hour treatment.
- Define hourly, salaried nonexempt, exempt manager, tipped, full-time, part-time, seasonal, temporary, agency, contractor, borrowed, and shared labor populations.
- Define attribution across locations, departments, roles, brands, legal entities, and cost centers.
- Exclude unpaid breaks.
- Define paid-break treatment.
- Prevent duplicate and overlapping punches.
- Define missed-punch correction.
- Define timestamp, time-zone, overnight, daylight-saving, business-date, work-date, cutoff, and cross-period rules.
- Define rounding and precision.
- Define approval, close, late-adjustment, and restatement rules.
- Define zero-value and invalid-record treatment.
- Flag missing employees, locations, roles, dates, timestamps, time zones, approvals, pay codes, and identifiers.
- Retain punches, edits, approvals, pay-code changes, allocations, corrections, exclusions, and methodology changes for auditability.

## Potential Uses

- Measure actual labor consumed.
- Compare actual labor with planned, scheduled, available, and forecasted labor.
- Identify locations, roles, shifts, and dayparts with unusually high or low labor use.
- Monitor overtime and premium-hour contribution.
- Support labor productivity and labor-cost analysis.
- Evaluate staffing-model accuracy.
- Support reconciliation among scheduling, timekeeping, payroll, human-resources, and workforce-management systems.
- Provide input to Net Revenue Per Labor Hour, Net Revenue Per Server, Actual to Planned Labor Ratio, Overtime Hours/Total Hours, and Overtime/Employee.

## Interpretation Considerations

A higher value indicates more qualifying labor hours used.

A lower value indicates fewer qualifying hours used.

The result may change because of:

- customer demand;
- operating hours;
- staffing;
- absenteeism;
- turnover;
- overtime;
- training;
- meetings;
- manager coverage;
- borrowed labor;
- shared labor;
- location openings or closures;
- timecard edits;
- payroll corrections;
- and reporting-period length.

A lower value does not automatically indicate better labor efficiency.

It may reflect:

- understaffing;
- unfilled shifts;
- reduced operating hours;
- service degradation;
- manager labor outside the timekeeping system;
- off-the-clock work;
- outsourced labor;
- or missing data.

A higher value does not automatically indicate poor labor control.

It may reflect:

- higher demand;
- extended operating hours;
- training;
- a new-store opening;
- events;
- emergency coverage;
- inventory activity;
- deep cleaning;
- or approved operational work.

The source does not define a productivity target or expected labor-hour level.

The KPI can create undesirable incentives if used alone, including:

- suppressing recorded hours;
- encouraging off-the-clock work;
- excluding legitimate training or meetings;
- shifting hours to another location or cost center;
- or understaffing.

Results should be interpreted with:

- net sales;
- transactions;
- guest counts;
- service speed;
- customer satisfaction;
- planned labor;
- available labor;
- scheduled labor;
- labor cost;
- overtime;
- role coverage;
- quality;
- and safety.

Comparisons should use aligned employee populations, hour categories, attribution rules, reporting periods, and time-calculation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Used Labor Hours

Used Labor Hours = Sum of Qualifying Labor Hours During the Reporting Period

### Regular Used Labor Hours

Regular Used Labor Hours = Sum of Qualifying Regular Worked Hours

### Overtime Used Labor Hours

Overtime Used Labor Hours = Sum of Qualifying Overtime Worked Hours

### Double-Time Used Labor Hours

Double-Time Used Labor Hours = Sum of Qualifying Double-Time Worked Hours

### Productive Labor Hours

Productive Labor Hours = Sum of Qualifying Hours Assigned to Approved Productive Activities

### Nonproductive Worked Hours

Nonproductive Worked Hours = Sum of Qualifying Worked Hours Assigned to Approved Nonproductive Activities

### Used Labor Hours per Employee

Used Labor Hours per Employee = Total Qualifying Used Labor Hours ÷ Number of Qualifying Employees With Worked Hours

### Used-to-Available Labor Ratio

Used-to-Available Labor Ratio = Used Labor Hours ÷ Available Labor Hours

### Used-to-Scheduled Labor Ratio

Used-to-Scheduled Labor Ratio = Used Labor Hours ÷ Scheduled Labor Hours

### Timecard Approval Coverage Percentage

Timecard Approval Coverage Percentage = Qualifying Worked Hours on Approved Timecards ÷ Total Candidate Worked Hours × 100

### Punch Completeness Percentage

Punch Completeness Percentage = Qualifying Shifts With Valid Start and End Timestamps ÷ Total Candidate Shifts × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Available Labor Hours

Available Labor Hours measures assignable workforce capacity.

Used Labor Hours measures actual labor consumed.

Used hours may exceed available hours because of:

- overtime;
- emergency call-in;
- borrowed labor;
- manager coverage;
- availability overrides;
- or data-quality differences.

## Relationship to Actual to Planned Labor Ratio

Used Labor Hours can serve as the actual labor component when the organization defines actual labor as worked hours.

Planned labor should use the same hour categories, locations, roles, and reporting periods.

## Relationship to Overtime Hours/Total Hours

Used Labor Hours commonly forms the denominator when total qualifying worked hours are used.

Overtime hours should be a subset of used labor hours under that definition.

## Relationship to Overtime/Employee

Used Labor Hours provides context for overtime burden.

A location can have high overtime per employee even when total used labor hours are moderate.

## Relationship to Net Revenue Per Labor Hour

Used Labor Hours can serve as the denominator:

Net Revenue Per Labor Hour = Net Revenue ÷ Used Labor Hours

The labor-hour definition should remain aligned across periods and locations.

## Relationship to Net Revenue Per Server

Server-specific used labor hours may support:

Net Revenue Per Server Hour = Net Revenue Attributed to Servers ÷ Server Labor Hours

This differs from net revenue per distinct server employee.

## Relationship to Turnover Rate

Turnover may reduce used labor if shifts remain unfilled or increase overtime if remaining employees cover open shifts.

## Relationship to Employee Retention

Persistent understaffing or excessive used hours per employee may affect retention.

The source does not establish a direct causal relationship.

## Source Notes and Limitations

The source states that Used Labor Hours tracks the actual use of labor hours over a fixed period of time.

The source formula reads:

Used Labor Hours = Sum of Labor Hours Over a Given Period of Time

It does not define:

- clocked, approved, payroll-final, scheduled, worked, paid, and paid-but-unworked hour treatment;
- regular, overtime, double-time, training, meeting, travel, call-in, on-call, setup, closing, cleaning, receiving, inventory, and administrative-hour treatment;
- unpaid-break and paid-break treatment;
- hourly, salaried nonexempt, exempt manager, tipped, full-time, part-time, seasonal, temporary, agency, contractor, borrowed, and shared labor populations;
- location, department, role, brand, legal-entity, and cost-center attribution;
- punch deduplication and overlap treatment;
- missed-punch and unapproved-timecard treatment;
- rounding and precision;
- business-date, work-date, workweek, payroll-period, time-zone, overnight, daylight-saving, cutoff, and cross-period rules;
- late-adjustment and restatement treatment;
- zero-value and invalid-record treatment;
- aggregation across employees, locations, and periods;
- thresholds or target ranges;
- source-system requirements;
- reconciliation requirements;
- audit requirements;
- minimum data-quality requirements;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
