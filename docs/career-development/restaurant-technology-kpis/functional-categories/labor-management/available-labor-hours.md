# Available Labor Hours

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Labor Management KPI
- KPI: Available Labor Hours

## Faithful Source Transcription

### Description

Available Labor Hours are the number of hours that a manager has available to assign based on customer demand and employee availability.

### How Is It Calculated?

Available Labor Hours = Number of Hours Available to Assign

## Source Calculation Classification

The displayed formula defines Available Labor Hours as the number of labor hours available for assignment:

Available Labor Hours = Number of Hours Available to Assign

The result is ordinarily a nonnegative duration expressed in:

- hours;
- decimal hours;
- labor minutes;
- or another approved time unit.

Example:

- Employee A available hours: `20`
- Employee B available hours: `15`
- Employee C available hours: `10`
- Available Labor Hours: `45`

The source does not define:

- whether availability comes from employee-submitted availability, manager-entered availability, contract terms, or scheduled availability;
- whether customer demand changes the available-hours count or only the number of hours selected for scheduling;
- whether approved time off, leave, training, meetings, or administrative work reduce availability;
- whether legal, policy, union, or contractual hour limits are applied;
- whether overtime-eligible hours are included;
- whether employees already scheduled elsewhere are excluded;
- whether employees must be qualified for the role, station, shift, or location;
- whether borrowed, shared, temporary, agency, contractor, seasonal, or manager labor is included;
- whether availability is measured by day, shift, week, pay period, fiscal period, or another interval;
- whether overlapping availability windows are deduplicated;
- whether availability can exceed operating hours or forecasted demand;
- whether the KPI is calculated by employee, role, department, location, brand, or enterprise;
- zero-value treatment;
- aggregation across employees, locations, and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Available Labor Hours represents the total qualifying duration that eligible workers can be assigned during a defined scheduling period, after applying approved availability, eligibility, assignment, and policy constraints.

### Source-Aligned Calculation

Available Labor Hours = Sum of Qualifying Hours Available to Assign

### Employee-Level Calculation

Employee Available Labor Hours = Sum of Qualifying Unassigned Availability Windows for the Employee

### Organizational Calculation

Location Available Labor Hours = Sum of Qualifying Available Labor Hours Across Eligible Employees Assigned to the Location

### Result Type

The result is ordinarily:

- decimal hours;
- hours and minutes;
- or labor minutes.

The result should not be interpreted as scheduled, worked, or paid labor unless the KPI is explicitly relabeled.

## Availability Inputs

### Employee-Submitted Availability

Employees may provide recurring or one-time availability.

The implementation should define:

- effective date;
- expiration date;
- day of week;
- start time;
- end time;
- time zone;
- recurring versus exception availability;
- and approval status.

### Manager-Entered Availability

Managers may enter or adjust availability on behalf of employees.

Manager-entered changes should be auditable.

### Contractual Availability

Employment agreements, union rules, school schedules, visa limits, or other contractual conditions may restrict assignable hours.

### Scheduled Availability

An employee may be broadly available but already assigned to another shift, role, department, or location.

Hours already committed should ordinarily be removed from unassigned availability.

### Time-Off and Leave

Approved time off, leave, jury duty, training, meetings, and other unavailable periods should be handled under an approved rule.

## Eligibility Constraints

### Role and Skill Eligibility

An employee may be available in time but not qualified for a required role.

Possible qualification dimensions include:

- job code;
- station;
- certification;
- food-safety requirement;
- age restriction;
- equipment authorization;
- language requirement;
- manager approval;
- and another approved criterion.

### Location Eligibility

Employees may be eligible for:

- one home location;
- several approved locations;
- one brand;
- several brands;
- or enterprise-wide assignment.

### Employment Status

Possible populations include:

- active employees;
- employees on leave;
- terminated employees;
- new hires;
- full-time employees;
- part-time employees;
- hourly employees;
- salaried nonexempt employees;
- managers;
- seasonal employees;
- temporary employees;
- agency workers;
- contractors;
- and another approved population.

### Age and Work Restrictions

Minors and other protected employee groups may have:

- restricted operating hours;
- maximum shift lengths;
- school-day restrictions;
- break requirements;
- and prohibited tasks.

The implementation should apply approved restrictions before hours are considered assignable.

## Hour Limits

### Maximum Weekly Hours

An employee may have an approved maximum number of assignable hours per workweek.

### Minimum Rest

Required rest between shifts can reduce otherwise available time.

### Overtime Constraints

Available hours may be reported in separate categories:

- regular-rate available hours;
- overtime-eligible available hours;
- double-time-risk hours;
- and prohibited hours.

### Consecutive-Day Constraints

Some policies or rules limit consecutive workdays.

### Part-Time and Full-Time Limits

The implementation should define whether employee classification affects maximum assignable hours.

## Demand Relationship

The source states that managers assign hours based on customer demand and employee availability.

Available Labor Hours and Demanded Labor Hours are distinct measures.

### Available Labor Hours

Measures assignable employee capacity.

### Demand Labor Hours

Measures labor needed based on forecasted or actual demand.

### Assignable Labor Gap

Assignable Labor Gap = Available Labor Hours − Demand Labor Hours

A negative result indicates insufficient assignable capacity.

### Coverage Ratio

Labor Availability Coverage Ratio = Available Labor Hours ÷ Demand Labor Hours

This supplementary measure is undefined when demand labor hours equal zero.

## Overlapping Availability

An employee may have overlapping availability records.

The implementation should merge overlapping windows before summing duration.

Example:

- Availability 9:00 a.m.–1:00 p.m.
- Availability 12:00 p.m.–4:00 p.m.

The total unique availability is `7` hours, not `8`.

## Reporting Period

Possible periods include:

- shift;
- business day;
- calendar day;
- scheduling day;
- workweek;
- payroll week;
- pay period;
- fiscal week;
- month;
- rolling 7 days;
- or another approved interval.

### Time Zone

Availability should be evaluated in the location’s approved time zone.

### Overnight Windows

An availability window may cross midnight.

The implementation should preserve actual duration and assign the window according to an approved scheduling-date rule.

### Daylight-Saving Time

Daylight-saving transitions can change elapsed duration.

The implementation should use timestamp-aware calculations.

### Late Changes

Late availability changes, callouts, leave approvals, and schedule changes may alter prior-period results.

The reporting policy should define:

- preliminary versus final values;
- cutoff;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Available Labor Hours

A zero value may indicate:

- no employees available;
- all employees already assigned;
- location closed;
- missing availability records;
- pending approvals;
- invalid eligibility mappings;
- leave;
- or another condition.

Zero should not automatically be interpreted as no staffing capacity without data-quality review.

### Negative Hours

Negative physical availability is invalid.

Negative adjustments may represent:

- correction;
- duplicate removal;
- reversal;
- reclassification;
- or migration cleanup.

### End Before Start

Availability records with an end time before the start time should be treated as overnight windows only when explicitly allowed.

Otherwise, they should be flagged.

### Missing Time Zone

Availability without a valid time zone cannot be reliably aligned across locations.

### Missing Employee or Role Mapping

Unmapped records should be corrected or separately reported rather than silently excluded.

## Aggregation Considerations

### Sum of Unique Employee Availability

Enterprise Available Labor Hours = Sum of Distinct Qualifying Employee Availability Durations

### Employee-Level Totals

Employee availability should be deduplicated before organizational aggregation.

### Shared Employees

Employees available to several locations can create duplicate enterprise capacity if counted in each location simultaneously.

The implementation should distinguish:

- location-view availability;
- shared-pool availability;
- and enterprise unique availability.

### Average of Location Totals

A simple average of location totals gives each location equal weight and should not replace the enterprise sum.

### Rolling-Period Totals

Rolling-period results should sum unique qualifying durations within the full rolling window.

They should not add overlapping published windows.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, department, cost center, employee, employment status, role, job, skill, certification, availability record, assignment, shift, time-off event, leave event, workweek, scheduling period, time zone, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define employee-submitted, manager-entered, recurring, exception, contractual, and system-derived availability.
- Define approval status and effective dates.
- Define active, leave, terminated, new-hire, full-time, part-time, hourly, salaried nonexempt, manager, seasonal, temporary, agency, contractor, borrowed, and shared populations.
- Define role, location, station, certification, equipment, age, and legal eligibility.
- Define maximum hours, minimum rest, consecutive-day, overtime, double-time, and classification limits.
- Remove already assigned time from unassigned availability.
- Apply time-off, leave, training, meeting, and other unavailable periods.
- Merge overlapping availability windows.
- Prevent duplicate counting across jobs, locations, departments, brands, and systems.
- Define business date, scheduling date, work date, time zone, overnight, daylight-saving, cutoff, late-change, and restatement rules.
- Define zero-value and invalid-record treatment.
- Flag missing employees, locations, roles, skills, dates, times, time zones, approvals, and identifiers.
- Define decimal precision, rounding, display unit, thresholds, targets, and reporting frequency.
- Retain availability submissions, approvals, overrides, assignments, time-off records, leave records, eligibility records, corrections, and methodology changes for auditability.

## Potential Uses

- Measure assignable workforce capacity.
- Compare available labor with forecasted demand.
- Identify staffing gaps before schedules are published.
- Support schedule creation and shift-filling decisions.
- Identify locations, roles, and periods with limited employee availability.
- Support cross-location labor sharing.
- Evaluate whether hiring, cross-training, or availability changes are needed.
- Compare availability with used labor hours, planned labor, overtime, turnover, retention, and employee satisfaction.
- Support reconciliation among scheduling, timekeeping, payroll, human-resources, availability, leave, and workforce-management systems.

## Interpretation Considerations

A higher value indicates more qualifying assignable labor capacity.

A lower value indicates less qualifying assignable capacity.

The result may change because of:

- employee availability;
- approved time off;
- leave;
- training;
- meetings;
- role qualifications;
- location eligibility;
- labor sharing;
- maximum-hour rules;
- minimum-rest rules;
- overtime constraints;
- employee status;
- operating hours;
- forecast horizon;
- and data timing.

A lower value does not automatically indicate poor staffing.

It may reflect:

- lower demand;
- shorter operating hours;
- planned closure;
- tighter eligibility rules;
- approved leave;
- or a narrower reporting scope.

A higher value does not automatically indicate adequate staffing.

Available employees may lack:

- required skills;
- required certifications;
- location eligibility;
- role coverage;
- daypart availability;
- or willingness to accept shifts.

The source states that managers assign hours based on customer demand and employee availability. It does not define a staffing model or demand-forecast method.

The KPI can create undesirable incentives if used alone, including:

- pressuring employees to expand availability;
- ignoring legal or contractual restrictions;
- overstating shared labor capacity;
- counting unavailable or unqualified employees;
- or treating availability as a commitment to work.

Results should be interpreted with:

- forecasted demand;
- planned labor;
- used labor;
- scheduled labor;
- overtime;
- employee classification;
- role coverage;
- absence;
- turnover;
- retention;
- employee satisfaction;
- and service requirements.

Comparisons should use aligned employee populations, eligibility rules, scheduling periods, time zones, and availability definitions.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Available Labor Hours

Available Labor Hours = Sum of Qualifying Hours Available to Assign

### Regular-Rate Available Labor Hours

Regular-Rate Available Labor Hours = Qualifying Assignable Hours Before Overtime Threshold

### Overtime-Eligible Available Labor Hours

Overtime-Eligible Available Labor Hours = Qualifying Assignable Hours That Would Be Paid at an Overtime Rate

### Available Labor Hours per Employee

Available Labor Hours per Employee = Total Qualifying Available Labor Hours ÷ Number of Qualifying Employees

### Employees With Availability

Employees With Availability = Count of Distinct Qualifying Employees With at Least One Available Hour

### Availability Coverage Ratio

Availability Coverage Ratio = Available Labor Hours ÷ Demand Labor Hours

### Assignable Labor Gap

Assignable Labor Gap = Available Labor Hours − Demand Labor Hours

### Role Coverage Percentage

Role Coverage Percentage = Demand Labor Hours With Sufficient Qualified Availability ÷ Total Demand Labor Hours × 100

### Availability Record Coverage Percentage

Availability Record Coverage Percentage = Qualifying Employees With Valid Availability Records ÷ Total Candidate Employees × 100

### Availability Approval Coverage Percentage

Availability Approval Coverage Percentage = Qualifying Availability Records With Valid Approval Status ÷ Total Candidate Availability Records × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Used Labor Hours

Available Labor Hours measures assignable capacity.

Used Labor Hours measures labor actually consumed under its approved definition.

Used hours should not exceed available hours without an approved exception, borrowed labor, overtime, manager coverage, or data-quality explanation.

## Relationship to Actual to Planned Labor Ratio

Available labor constrains whether planned labor can be scheduled.

A plan may be operationally infeasible when qualified availability is insufficient.

## Relationship to Overtime Hours/Total Hours

Low regular-rate availability may increase overtime when demand remains unchanged.

High availability does not guarantee low overtime if schedules are poorly designed or qualifications are mismatched.

## Relationship to Overtime/Employee

Low availability concentrated among a small workforce may increase overtime burden per employee.

## Relationship to Turnover Rate

Turnover can reduce available labor capacity until replacement employees are hired, onboarded, and trained.

## Relationship to Employee Retention

Availability practices can affect retention when schedules conflict with employee constraints or preferences.

## Relationship to Employee Satisfaction

Employee satisfaction may be affected by how managers use and override stated availability.

The source does not establish a direct causal relationship.

## Relationship to Time to Hire

Persistent availability gaps may increase hiring demand.

Longer time to hire can prolong capacity shortages.

## Source Notes and Limitations

The source states that Available Labor Hours are the number of hours a manager has available to assign based on customer demand and employee availability.

The source formula reads:

Available Labor Hours = Number of Hours Available to Assign

It does not define:

- availability source;
- recurring versus exception availability;
- manager overrides;
- employee commitment;
- approved time off;
- leave;
- training;
- meetings;
- already assigned hours;
- role, skill, certification, age, equipment, and location eligibility;
- employment-status population;
- full-time, part-time, manager, seasonal, temporary, agency, contractor, borrowed, and shared labor treatment;
- maximum hours;
- minimum rest;
- consecutive-day limits;
- overtime and double-time treatment;
- demand forecasting;
- operating-hour constraints;
- overlap deduplication;
- business-date, scheduling-date, work-date, time-zone, overnight, daylight-saving, and cutoff rules;
- late-change and restatement treatment;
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
