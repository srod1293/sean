# Average Weekly Working Hours Per Employee

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Labor Management KPI
- KPI: Average Weekly Working Hours Per Employee

## Faithful Source Transcription

### Description

Average Weekly Working Hours/Employee measures hours actually worked by each employee on a weekly basis.

### How Is It Calculated?

Average Weekly Working Hours/Employee = Total Hours Worked by Each Employee Over the Last Month ÷ 4

## Source Calculation Classification

The displayed formula calculates an employee-level weekly average from the employee’s total hours over the last month:

Average Weekly Working Hours/Employee = Total Hours Worked by Each Employee Over the Last Month ÷ 4

The result is ordinarily a duration expressed in hours per employee per week.

Example:

- Total Hours Worked by Employee Over the Last Month: `152`
- Divisor: `4`
- Average Weekly Working Hours for the Employee: `38`

The source formula is employee-specific. It does not divide total workforce hours by the number of employees.

The source does not define:

- whether “last month” means the prior calendar month, current month-to-date, rolling 28 days, rolling four weeks, payroll month, or fiscal period;
- whether every month is treated as exactly four weeks;
- whether the employee must have been active for the full period;
- whether regular, overtime, double-time, training, meeting, travel, paid-break, and paid-but-unworked hours are included;
- whether unpaid breaks are excluded;
- whether hours are clocked, approved, payroll-final, worked, or paid hours;
- whether employees on leave, new hires, terminated employees, seasonal employees, temporary employees, contractors, or agency workers are included;
- whether zero-hour employees remain in workforce-level averages;
- whether cross-location and cross-role hours are combined;
- whether overnight shifts are split across dates;
- whether the KPI is reported for each employee, averaged across employees, or summarized by location, role, department, brand, or enterprise;
- zero-value treatment;
- aggregation across employees, locations, and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Average Weekly Working Hours Per Employee represents the average number of qualifying hours worked per week by an individual employee during a defined observation period.

### Source-Aligned Employee Calculation

Average Weekly Working Hours Per Employee = Employee Qualifying Hours Worked Over the Last Month ÷ 4

### Period-Length-Adjusted Employee Calculation

When the observation period is not exactly four weeks:

Average Weekly Working Hours Per Employee = Employee Qualifying Hours Worked During the Observation Period ÷ Number of Equivalent Weeks in the Observation Period

Equivalent Weeks = Number of Calendar Days in the Observation Period ÷ 7

This period-adjusted method is supplementary and is not shown in the source.

### Workforce-Level Average

Average Weekly Working Hours Across Employees = Sum of Employee Average Weekly Working Hours ÷ Number of Qualifying Employees

This is a separate aggregation measure and is not the displayed source formula.

### Ratio-of-Totals Workforce Calculation

Workforce Average Weekly Working Hours Per Employee = Total Qualifying Hours Worked ÷ Total Qualifying Employee-Weeks

Employee-Weeks should reflect the amount of time each qualifying employee was active or eligible during the reporting period.

### Result Type

The result is ordinarily:

- decimal hours per employee per week;
- hours and minutes per employee per week;
- or labor minutes per employee per week.

## Numerator: Total Hours Worked by Each Employee

### Recommended Basis

A strong operational basis is approved worked hours from the timekeeping system.

Possible hour bases include:

- raw clocked hours;
- manager-approved timecard hours;
- payroll-final worked hours;
- paid hours;
- or another approved basis.

The basis should remain consistent across employees, locations, and periods.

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
- vacation;
- sick time;
- holiday;
- and another approved category.

### Worked Versus Paid Hours

Worked hours and paid hours are not equivalent.

Paid hours may include:

- vacation;
- sick leave;
- holiday;
- bereavement;
- jury duty;
- and other paid but unworked time.

The source refers to hours actually worked, suggesting that paid but unworked hours should not automatically be included.

### Break Treatment

Unpaid breaks should ordinarily be excluded from worked hours.

Paid-break treatment should follow the approved timekeeping definition.

## Denominator: Four Weeks

### Source Divisor

The source divides monthly hours by `4`.

This assumes the observation period is exactly four weeks.

### Calendar-Month Issue

Calendar months contain approximately:

- `28` days;
- `29` days;
- `30` days;
- or `31` days.

Dividing all calendar months by `4` can overstate the weekly average for months longer than 28 days.

### Rolling Four Weeks

A rolling 28-day period aligns directly with the source divisor of `4`.

### Payroll and Fiscal Periods

Payroll or fiscal periods may contain:

- four weeks;
- five weeks;
- semimonthly intervals;
- or irregular closing periods.

The denominator should match the actual observation length.

### Partial Periods

Employees may be active for only part of the period because of:

- new hire;
- termination;
- leave;
- transfer;
- temporary assignment;
- or another status change.

Possible methods include:

- divide by the full period;
- divide by active employee-weeks;
- report separately;
- or exclude employees below a minimum coverage threshold.

The selected method should be explicit.

## Employee Population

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
- employees on leave;
- new hires;
- terminated employees;
- and another approved population.

### Zero-Hour Employees

Employees with zero qualifying hours may be:

- active but unscheduled;
- on leave;
- newly hired;
- terminated;
- inactive in error;
- or missing time records.

The methodology should define whether they remain in workforce-level averages.

### Multiple Jobs and Locations

An employee may work across several:

- jobs;
- roles;
- departments;
- locations;
- brands;
- legal entities;
- or cost centers.

Enterprise employee-level reporting should combine qualifying hours under one authoritative employee identity unless a role- or location-specific view is intended.

### Borrowed and Shared Employees

Shared labor should be attributed under an approved rule while preventing duplicate enterprise counting.

Possible attribution methods include:

- worked location;
- home location;
- receiving department;
- payroll location;
- proportional allocation;
- or another approved method.

## Time Calculation

### Worked Duration

Worked Duration = Clock-Out Timestamp − Clock-In Timestamp − Unpaid Break Duration

### Overnight Shifts

A shift may cross midnight.

The implementation should preserve elapsed duration and assign hours under an approved work-date or business-date rule.

### Daylight-Saving Time

Timestamp-aware calculations should be used for shifts crossing daylight-saving transitions.

### Missing Punches

Incomplete time records should be:

- corrected;
- estimated through an approved process;
- excluded with disclosure;
- or separately flagged.

### Overlapping Punches

Overlapping time records can double count hours.

They should be merged, rejected, or corrected under an approved rule.

### Rounding

Possible methods include:

- exact minute;
- nearest minute;
- nearest five minutes;
- nearest tenth of an hour;
- payroll-rule rounding;
- or another approved method.

The selected method should be consistent and auditable.

## Reporting Period

Possible periods include:

- rolling four weeks;
- rolling 28 days;
- prior calendar month;
- current month-to-date;
- payroll month;
- fiscal period;
- quarter;
- rolling 90 days;
- or another approved interval.

### Observation Window

The report should identify:

- start date;
- end date;
- number of calendar days;
- equivalent weeks;
- time zone;
- and cutoff.

### Business Date Versus Work Date

Restaurant business dates may differ from payroll work dates, especially for overnight operations.

The actual-hour and denominator logic should use aligned dates.

### Late Adjustments

Timecard corrections, payroll changes, transfers, and employee-status updates may change prior-period results.

The reporting policy should define:

- preliminary reporting;
- final reporting;
- close windows;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Hours Worked

A zero employee value may indicate:

- no scheduled work;
- leave;
- absence;
- new-hire delay;
- termination;
- missing punches;
- missing source data;
- or another condition.

### Zero Observation Weeks

A calculation is undefined when the denominator equals zero.

The denominator should not be replaced with `1`.

### Negative Hours

Negative physical worked hours are invalid.

Negative adjustments may represent:

- correction;
- reversal;
- duplicate removal;
- payroll adjustment;
- or reclassification.

### Excessive Weekly Hours

Unusually high results should be reviewed for:

- missed clock-outs;
- overlapping records;
- duplicate employees;
- cross-location duplication;
- incorrect divisor;
- or compliance concerns.

### Missing Employee Mapping

Hours without a valid employee identifier should be corrected or separately reported rather than silently excluded.

## Aggregation Considerations

### Employee-Level Source Calculation

Each employee’s monthly qualifying hours are divided by `4`.

### Simple Average Across Employees

Simple Workforce Average = Sum of Employee Weekly Averages ÷ Number of Included Employees

This gives each included employee equal weight.

### Employee-Week Ratio of Totals

Workforce Average Weekly Working Hours Per Employee = Total Qualifying Hours Worked ÷ Total Qualifying Employee-Weeks

This is preferred when employees are active for different portions of the period.

### Location Aggregation

A simple average of location averages gives each location equal weight regardless of workforce size.

An employee-week-weighted calculation better reflects consolidated workforce experience.

### Rolling-Period Aggregation

A rolling-period measure should recalculate total qualifying hours and employee-weeks over the full window.

It should not average overlapping published results without defining weighting.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, department, cost center, employee, employment status, role, job, shift, punch, timecard, pay code, hour category, hire date, termination date, leave date, transfer date, work date, business date, workweek, time zone, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define worked, approved, payroll-final, scheduled, and paid hours separately.
- Define regular, overtime, double-time, training, meeting, travel, paid-break, unpaid-break, paid-leave, vacation, sick, and holiday treatment.
- Define hourly, salaried nonexempt, exempt manager, tipped, full-time, part-time, seasonal, temporary, agency, contractor, borrowed, shared, leave, new-hire, and terminated populations.
- Define the observation period and whether the divisor is fixed at `4` or adjusted to equivalent weeks.
- Define partial-period and active-employee-week treatment.
- Define zero-hour employee treatment.
- Deduplicate employees across jobs, locations, departments, brands, legal entities, and systems.
- Define labor attribution for shared employees.
- Define timestamp, time-zone, overnight, daylight-saving, business-date, work-date, cutoff, and cross-period rules.
- Prevent duplicate and overlapping punches.
- Define missed-punch correction.
- Define rounding and precision.
- Define close, late-adjustment, and restatement rules.
- Define zero-value and invalid-record treatment.
- Flag missing employees, dates, timestamps, time zones, approvals, pay codes, statuses, and identifiers.
- Retain punches, edits, approvals, pay-code changes, employment-status history, allocations, corrections, exclusions, and methodology changes for auditability.

## Potential Uses

- Monitor workload by employee, role, location, and period.
- Compare weekly working hours across full-time, part-time, and other employee groups.
- Identify employees with unusually high or low hours.
- Support overtime, scheduling, fatigue, staffing, and retention analysis.
- Compare workload with availability, planned labor, used labor, turnover, employee satisfaction, and service performance.
- Identify locations or roles dependent on a small number of heavily scheduled employees.
- Support reconciliation among scheduling, timekeeping, payroll, human-resources, and workforce-management systems.

## Interpretation Considerations

A higher value indicates more qualifying hours worked per employee per week.

A lower value indicates fewer qualifying hours.

The result may change because of:

- customer demand;
- operating hours;
- staffing levels;
- employee availability;
- absenteeism;
- turnover;
- overtime;
- training;
- meetings;
- role mix;
- schedule changes;
- new hires;
- terminations;
- leave;
- timecard corrections;
- and period length.

A lower value does not automatically indicate better workload management.

It may reflect:

- understaffing combined with manager coverage outside timekeeping;
- reduced demand;
- shortened operating hours;
- unfilled shifts;
- missing punches;
- excessive use of contractors not included in the measure;
- or a broad denominator containing inactive employees.

A higher value does not automatically indicate poor management.

It may reflect:

- higher demand;
- seasonal peaks;
- events;
- extended hours;
- emergency coverage;
- employee preference;
- understaffing;
- or a narrow denominator.

The source does not define a target range, maximum safe workload, full-time threshold, or overtime threshold.

The KPI can create undesirable incentives if used alone, including:

- suppressing recorded hours;
- encouraging off-the-clock work;
- excluding low-hour employees;
- shifting hours across employee records;
- or reducing staffing without considering service, quality, safety, and fatigue.

Results should be interpreted with:

- overtime hours;
- total used labor;
- available labor;
- planned labor;
- labor cost;
- employee classification;
- employee availability;
- absence;
- turnover;
- retention;
- employee satisfaction;
- service speed;
- quality;
- and safety.

Comparisons should use aligned hour definitions, employee populations, observation periods, week-equivalent methods, attribution rules, and time-calculation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Average Weekly Working Hours Per Employee

Average Weekly Working Hours Per Employee = Employee Qualifying Hours Worked Over the Last Month ÷ 4

### Period-Length-Adjusted Weekly Hours

Period-Length-Adjusted Weekly Hours Per Employee = Employee Qualifying Hours Worked ÷ Equivalent Weeks in Observation Period

### Workforce Average Weekly Working Hours

Workforce Average Weekly Working Hours Per Employee = Total Qualifying Hours Worked ÷ Total Qualifying Employee-Weeks

### Median Weekly Working Hours

Median Weekly Working Hours = Median of Qualifying Employee Weekly Hours

### Average Weekly Regular Hours

Average Weekly Regular Hours Per Employee = Total Qualifying Regular Hours ÷ Total Qualifying Employee-Weeks

### Average Weekly Overtime Hours

Average Weekly Overtime Hours Per Employee = Total Qualifying Overtime Hours ÷ Total Qualifying Employee-Weeks

### Employees Above Approved Weekly-Hour Threshold

Employees Above Threshold = Count of Distinct Qualifying Employees Whose Average Weekly Hours Exceed the Approved Threshold

### High-Hours Employee Percentage

High-Hours Employee Percentage = Employees Above Approved Weekly-Hour Threshold ÷ Qualifying Employees × 100

### Zero-Hour Employee Percentage

Zero-Hour Employee Percentage = Qualifying Active Employees With Zero Qualifying Worked Hours ÷ Qualifying Active Employees × 100

### Timecard Approval Coverage Percentage

Timecard Approval Coverage Percentage = Qualifying Worked Hours on Approved Timecards ÷ Total Candidate Worked Hours × 100

### Employee-Week Coverage Percentage

Employee-Week Coverage Percentage = Qualifying Employee-Weeks With Complete Worked-Hour Data ÷ Total Candidate Employee-Weeks × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Used Labor Hours

Used Labor Hours provides the total qualifying hours that may feed employee-level and workforce-level weekly averages.

The hour-category and reporting-period definitions should remain aligned.

## Relationship to Available Labor Hours

Average weekly hours can be compared with employee availability to identify:

- unused availability;
- employees scheduled near their limits;
- insufficient availability;
- or workload concentration.

## Relationship to Actual to Planned Labor Ratio

Actual-to-plan shows whether labor use matched the plan.

Average weekly working hours shows how that labor was distributed across employees.

A location can match plan while concentrating hours among a small number of employees.

## Relationship to Overtime Hours/Total Hours

Higher average weekly hours may increase overtime exposure, depending on applicable rules and employee classification.

The source does not define an overtime threshold.

## Relationship to Overtime/Employee

Average weekly working hours provides context for overtime burden per employee.

Employees with similar total hours can still have different overtime outcomes depending on daily, weekly, contractual, or jurisdiction-specific rules.

## Relationship to Turnover Rate

Persistent high workload or unstable low hours may affect turnover.

The relationship should be evaluated over aligned periods rather than assumed from one observation.

## Relationship to Employee Retention

Weekly workload patterns may provide context for employee retention, especially when hours are consistently above or below employee expectations.

## Relationship to Employee Satisfaction

Workload, schedule stability, and hours offered may affect employee experience.

The source does not establish a direct causal relationship.

## Source Notes and Limitations

The source states that Average Weekly Working Hours/Employee measures hours actually worked by each employee on a weekly basis.

The source formula reads:

Average Weekly Working Hours/Employee = Total Hours Worked by Each Employee Over the Last Month ÷ 4

It does not define:

- the meaning of “last month”;
- whether the divisor is always fixed at `4`;
- treatment of months longer or shorter than 28 days;
- actual-hour basis;
- regular, overtime, double-time, training, meeting, travel, paid-break, unpaid-break, paid-leave, vacation, sick, and holiday treatment;
- employee population;
- full-time, part-time, exempt, nonexempt, tipped, manager, seasonal, temporary, agency, contractor, borrowed, shared, leave, new-hire, and terminated treatment;
- partial-period and employee-week treatment;
- zero-hour employee treatment;
- location, department, role, brand, legal-entity, and cost-center attribution;
- business-date, work-date, workweek, payroll-period, time-zone, overnight, daylight-saving, cutoff, and cross-period rules;
- late-adjustment and restatement treatment;
- zero-value and invalid-record treatment;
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
