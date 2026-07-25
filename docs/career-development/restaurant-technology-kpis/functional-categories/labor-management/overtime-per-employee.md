# Overtime/Employee

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Independent — From Survival to Stability
- Source Label: Independent Level Labor Management KPI
- KPI: Overtime/Employee

## Faithful Source Transcription

### Description

Overtime / Employee measures the amount of overtime hours across all employees. Excessive overtime hours are indicative of poor scheduling or the need to hire additional employees.

### How Is It Calculated?

Overtime/Employee = Total Number of Overtime Hours ÷ Total Number of Employees

## Source Calculation Classification

The displayed formula calculates the mean number of overtime hours per employee:

Overtime/Employee = Total Number of Overtime Hours ÷ Total Number of Employees

The result is ordinarily expressed as:

- overtime hours per employee;
- overtime minutes per employee;
- or another approved time unit per employee.

Example:

- Total Number of Overtime Hours: `120`
- Total Number of Employees: `40`
- Overtime/Employee: `3` overtime hours per employee

The source does not define:

- whether Total Number of Employees includes all active employees;
- whether employees must have worked during the reporting period;
- whether only overtime-eligible employees are included;
- whether only employees with overtime are included;
- whether part-time and full-time employees are weighted equally;
- whether salaried nonexempt employees are included;
- whether exempt managers are included;
- whether borrowed, shared, temporary, agency, contractor, or seasonal employees are included;
- whether daily overtime, weekly overtime, double time, contractual overtime, and company-policy overtime are combined;
- whether employee count is a point-in-time headcount, average headcount, distinct employee count, or full-time-equivalent count;
- whether hires, terminations, leaves, and transfers during the period are included;
- reporting-period scope;
- zero-employee treatment;
- aggregation across employees, locations, and periods;
- rounding, precision, target, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Overtime/Employee represents the average qualifying overtime hours incurred per qualifying employee during an aligned reporting period.

The implementation should define the employee population before comparison.

### Source-Aligned Calculation

Average Overtime Hours per Employee = Total Qualifying Overtime Hours ÷ Number of Qualifying Employees

### Alternative Population-Specific Measures

Average Overtime Hours per Employee With Worked Hours = Total Qualifying Overtime Hours ÷ Number of Qualifying Employees With Worked Hours

Average Overtime Hours per Overtime Employee = Total Qualifying Overtime Hours ÷ Number of Qualifying Employees With Overtime

Average Overtime Hours per Overtime-Eligible Employee = Total Qualifying Overtime Hours ÷ Number of Qualifying Overtime-Eligible Employees

These measures answer different questions and should not share one unlabeled KPI.

### Result Type

The source-aligned result is ordinarily a nonnegative duration per employee.

Possible display units include:

- decimal overtime hours per employee;
- overtime hours and minutes per employee;
- or overtime minutes per employee.

## Numerator: Total Number of Overtime Hours

### Overtime Classification

Overtime hours should come from an approved timekeeping or payroll classification.

Possible categories include:

- statutory overtime;
- daily overtime;
- weekly overtime;
- consecutive-day overtime;
- contractual overtime;
- union overtime;
- company-policy overtime;
- double time;
- and another approved premium-hour category.

The methodology should prevent duplicate counting when several rules apply to the same worked hour.

### Daily and Weekly Overtime

Daily and weekly overtime may overlap.

The implementation should define:

- which rule has precedence;
- whether one hour can appear in several overtime categories;
- and whether the KPI reports combined or separate categories.

### Double Time

Double-time hours may be:

- included in total overtime hours;
- reported separately;
- or included in both a combined overtime view and a distinct double-time view.

The treatment should be explicit.

### Salaried Nonexempt Employees

Salaried nonexempt employees may generate qualifying overtime hours.

Their hours should follow approved payroll classification.

### Exempt Employees

Exempt employees may work beyond scheduled hours without recorded overtime.

Their additional hours should not be inferred or added to the numerator unless the organization has an approved method.

### Borrowed and Shared Employees

Employees may work across:

- locations;
- departments;
- brands;
- jobs;
- and cost centers.

The implementation should define where overtime hours are assigned.

Possible allocation methods include:

- location where the overtime hour occurred;
- employee home location;
- proportional allocation across worked locations;
- department causing the overtime threshold crossing;
- or another approved method.

### Temporary, Agency, and Contractor Labor

External labor may be billed at premium rates without being classified as employee overtime hours.

Such hours should be excluded unless the methodology explicitly includes them.

### Corrections and Reclassifications

Negative overtime records may represent:

- payroll correction;
- duplicate removal;
- reclassification;
- reversal;
- or another adjustment.

They should be identified separately from physical negative work.

## Denominator: Total Number of Employees

### Employee Population

The denominator should use one approved employee definition.

Possible populations include:

- all active employees;
- employees active at period end;
- employees active at any time during the period;
- employees with worked hours;
- overtime-eligible employees;
- employees with overtime;
- average active headcount;
- or full-time-equivalent employees.

### All Active Employees

Using all active employees can dilute the result when many employees:

- did not work;
- were on leave;
- were newly hired;
- terminated early in the period;
- or were inactive in practice but still active in the system.

### Employees With Worked Hours

Using employees with qualifying worked hours better aligns the denominator with the period’s labor activity.

### Employees With Overtime

Using only employees with overtime measures the burden among affected employees.

It should be labeled:

Average Overtime Hours per Overtime Employee

This is not the same as the source formula when the source intends all employees.

### Overtime-Eligible Employees

Using only overtime-eligible employees can be useful when exempt employees are excluded from overtime rules.

The eligibility definition should be maintained in human-resources or payroll data.

### Point-in-Time Versus Period Headcount

A period-end headcount can differ from the number of employees active during the period.

Possible denominator methods include:

- period-end headcount;
- beginning headcount;
- average of beginning and ending headcount;
- average daily headcount;
- distinct employees with worked hours;
- or another approved method.

### Full-Time and Part-Time Employees

A simple employee count weights full-time and part-time employees equally.

That may be appropriate for employee burden but can distort workforce-capacity analysis.

A supplementary FTE-based measure may be useful.

### New Hires and Terminations

The implementation should define whether an employee who worked only part of the period counts as one employee.

Distinct employee count ordinarily counts that person once.

Average headcount may weight the employee by active days.

### Leaves of Absence

Employees on leave may remain active but have no worked hours.

Their inclusion can lower the average without reflecting scheduling conditions.

### Transfers

Employees transferred across locations or departments should not be double counted in enterprise totals.

Location-level reporting should use an approved allocation method.

## Reporting Period

Possible reporting periods include:

- shift;
- business day;
- workweek;
- payroll week;
- pay period;
- fiscal week;
- month;
- fiscal period;
- quarter;
- rolling 28 days;
- rolling 90 days;
- or another approved interval.

The overtime numerator and employee denominator should use aligned periods and populations.

### Workweek Alignment

Overtime classification may depend on a defined workweek.

The reporting process should preserve workweek logic even when results are displayed by month or fiscal period.

### Business Date and Work Date

Restaurant business dates may differ from payroll work dates for overnight shifts.

The implementation should define:

- business date;
- work date;
- workweek;
- time zone;
- overnight treatment;
- daylight-saving treatment;
- and reporting cutoff.

### Late Adjustments

Timecard edits, payroll corrections, missed punches, hire-date changes, termination-date changes, and eligibility changes can alter prior-period results.

The implementation should define:

- preliminary reporting;
- final reporting;
- close windows;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Employees

When Total Number of Employees equals zero, the source formula is undefined.

Possible outputs include:

- not applicable;
- no qualifying employees;
- location closed;
- data unavailable;
- null;
- or suppressed.

The denominator should not be replaced with `1`.

### Zero Overtime Hours

A zero numerator may indicate:

- no qualifying overtime;
- successful scheduling;
- low demand;
- insufficient staffing coverage;
- manager coverage outside the numerator;
- outsourced labor;
- incomplete time data;
- or delayed payroll classification.

Zero should not automatically be interpreted as ideal performance.

### Negative Overtime Hours

Negative overtime hours ordinarily represent adjustments rather than physical work.

They should be classified and disclosed.

### Employee Count Greater Than Active Population

This may indicate:

- duplicate employee records;
- multiple location assignments;
- repeated job records;
- or denominator logic errors.

### Overtime Employees Greater Than Qualifying Employees

This condition is invalid and should be investigated.

### Missing Employee Mapping

Overtime records without a valid employee identifier should not be silently excluded.

## Aggregation Considerations

### Ratio of Totals

Enterprise Average Overtime Hours per Employee = Total Qualifying Overtime Hours ÷ Total Qualifying Employees

This is the source-aligned aggregation when employee records are deduplicated across the enterprise.

### Average of Location Averages

Average Location Overtime per Employee = Sum of Location Overtime per Employee ÷ Number of Included Locations

This gives each location equal weight regardless of employee population.

It can differ materially from the ratio of totals.

### Employee-Weighted Location Average

Employee-Weighted Overtime per Employee = Sum of Location Overtime per Employee × Location Qualifying Employees ÷ Total Qualifying Employees

When location averages and employee counts are complete and employees are not duplicated, this reproduces the ratio of totals.

### Average of Period Averages

A simple average of weekly or monthly values gives each period equal weight.

A ratio of totals weights periods by employee count.

When the same employee appears in several periods, the interpretation should specify whether the denominator is:

- employee-period observations;
- distinct employees across the full period;
- average headcount;
- or another measure.

### Distinct Employees Across Locations

Enterprise reporting should deduplicate shared employees.

Location reporting may count an employee in more than one location when the methodology intentionally reflects local staffing exposure.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, department, cost center, employee, employment type, exempt status, overtime eligibility, role, job, shift, work date, workweek, payroll period, business date, hire date, termination date, leave status, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define the overtime rule and qualifying categories.
- Define daily, weekly, contractual, union, company-policy, and double-time treatment.
- Prevent duplicate overtime classification.
- Define active, worked, overtime-eligible, and overtime-incurring employee populations.
- Define hourly, salaried nonexempt, exempt, tipped, manager, borrowed, shared, temporary, agency, contractor, and seasonal employee treatment.
- Define point-in-time, average, distinct, and FTE denominator options.
- Define new-hire, termination, leave, transfer, and inactive-employee treatment.
- Align overtime hours and employee counts to the same period.
- Define allocation across locations, departments, brands, roles, and cost centers.
- Deduplicate employees in enterprise reporting.
- Define business date, work date, workweek, time zone, overnight, daylight-saving, cutoff, close, late-adjustment, and restatement rules.
- Define zero-denominator treatment.
- Classify negative overtime adjustments.
- Flag missing employees, duplicate employee records, invalid eligibility, and inconsistent populations.
- Define decimal precision, rounding, time-unit display, target, and reporting frequency.
- Use ratio-of-totals aggregation for consolidated reporting.
- Do not average location or period values without specifying weighting and denominator treatment.
- Retain timecards, overtime classifications, employee-status records, eligibility changes, allocations, exclusions, corrections, and methodology changes for auditability.

## Potential Uses

- Measure average overtime burden across employees.
- Compare overtime by location, department, role, shift, daypart, and period.
- Identify whether overtime is broadly distributed or concentrated among a small employee group.
- Support scheduling, hiring, cross-training, succession, and labor-budget decisions.
- Identify repeated overtime exposure for individual employees.
- Monitor staffing shortages, vacancies, absenteeism, and demand spikes.
- Compare overtime burden among full-time, part-time, and overtime-eligible populations.
- Evaluate whether hiring or schedule changes reduce overtime concentration.
- Provide context for Cost of Overtime/Net Sales Ratio, Overtime Hours/Total Hours, Turnover Rate, Available Labor Hours, Used Labor Hours, Actual to Planned Labor Ratio, Average Weekly Working Hours per Employee, Employee Retention, Employee Satisfaction, and Time to Hire.
- Support reconciliation among timekeeping, scheduling, payroll, human-resources, recruiting, and workforce-management systems.

## Interpretation Considerations

A higher value indicates more qualifying overtime hours per qualifying employee.

A lower value indicates fewer qualifying overtime hours per employee.

The result may change because of:

- overtime hours;
- employee count;
- staffing vacancies;
- turnover;
- absenteeism;
- employee availability;
- demand;
- seasonality;
- promotions;
- operating hours;
- training;
- weather;
- events;
- equipment outages;
- schedule design;
- overtime rules;
- workforce mix;
- transfers;
- leave;
- timecard corrections;
- and denominator choice.

A lower value does not automatically indicate better performance.

It may result from:

- understaffing;
- off-the-clock work;
- exempt manager coverage;
- outsourced labor;
- reduced operating hours;
- incomplete time records;
- or a broad denominator that includes employees who did not work.

A higher value does not automatically indicate poor performance.

It may reflect:

- approved peak-demand coverage;
- temporary vacancies;
- a new-store opening;
- emergency operations;
- training;
- event business;
- or a deliberate alternative to immediate hiring.

The source states that excessive overtime can indicate poor scheduling or a need to hire additional employees. The image does not define “excessive,” establish a threshold, or prove that those are the only causes.

The KPI can create undesirable incentives if used alone, including:

- suppressing recorded hours;
- encouraging off-the-clock work;
- misclassifying overtime;
- inflating employee counts;
- shifting overtime to excluded locations;
- understaffing;
- or avoiding legitimate coverage.

Results should be interpreted with:

- overtime hours percentage;
- overtime cost;
- total labor hours;
- employee headcount;
- FTE count;
- vacancies;
- turnover;
- availability;
- employee satisfaction;
- service speed;
- quality;
- safety;
- and legal compliance.

Comparisons should use aligned overtime definitions, employee populations, workweeks, locations, and reporting periods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Overtime per Employee

Overtime per Employee = Total Qualifying Overtime Hours ÷ Number of Qualifying Employees

### Average Overtime Hours per Employee With Worked Hours

Average Overtime Hours per Employee With Worked Hours = Total Qualifying Overtime Hours ÷ Number of Qualifying Employees With Worked Hours

### Average Overtime Hours per Overtime Employee

Average Overtime Hours per Overtime Employee = Total Qualifying Overtime Hours ÷ Number of Qualifying Employees With Overtime

### Average Overtime Hours per Overtime-Eligible Employee

Average Overtime Hours per Overtime-Eligible Employee = Total Qualifying Overtime Hours ÷ Number of Qualifying Overtime-Eligible Employees

### Employees With Overtime Percentage

Employees With Overtime Percentage = Number of Qualifying Employees With Overtime ÷ Number of Qualifying Employees With Worked Hours × 100

### Median Overtime Hours per Employee

Median Overtime Hours per Employee = Median of Qualifying Employee Overtime Hours

### 90th-Percentile Overtime Hours per Employee

90th-Percentile Overtime Hours per Employee = Overtime hours at or below which 90% of qualifying employees fall

### Overtime Concentration Percentage

Overtime Concentration Percentage = Overtime Hours Worked by the Highest-Overtime Employee Group ÷ Total Qualifying Overtime Hours × 100

### Average Overtime Hours per FTE

Average Overtime Hours per FTE = Total Qualifying Overtime Hours ÷ Average Qualifying Full-Time-Equivalent Employees

### Employee Record Coverage Percentage

Employee Record Coverage Percentage = Qualifying Overtime Records With Valid Employee and Population Fields ÷ Total Candidate Overtime Records × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Overtime Hours/Total Hours

Overtime Hours/Total Hours measures the share of total worked hours classified as overtime.

Overtime/Employee measures average overtime burden per employee.

The two measures can move differently because of:

- employee count;
- regular-hour volume;
- part-time mix;
- and overtime concentration.

## Relationship to Cost of Overtime/Net Sales Ratio

Cost of Overtime/Net Sales Ratio measures overtime financial impact relative to net sales.

Overtime/Employee measures overtime hours relative to employee count.

The two measures can move differently because of:

- pay rates;
- premium rates;
- double time;
- labor mix;
- and sales volume.

## Relationship to Turnover Rate

Turnover can increase overtime per employee when remaining employees cover vacancies.

Persistent overtime concentration may also affect workload and retention.

The relationship should be evaluated over aligned periods rather than assumed from one observation.

## Relationship to Available Labor Hours

Available Labor Hours reflects capacity available for scheduling.

Low availability can increase overtime per employee when demand remains unchanged.

## Relationship to Used Labor Hours

Used Labor Hours reflects actual labor consumption.

Overtime/Employee isolates the overtime portion relative to employee count.

## Relationship to Actual to Planned Labor Ratio

Actual labor above plan may include regular and overtime hours.

Overtime/Employee can reveal whether excess labor is concentrated among a small employee group.

## Relationship to Average Weekly Working Hours per Employee

Average Weekly Working Hours per Employee includes regular and overtime hours.

Overtime/Employee isolates overtime hours.

The two should use aligned employee populations and periods.

## Relationship to Employee Retention

Persistent overtime burden may indicate staffing pressure and may affect retention.

A temporary increase may also reflect an approved staffing decision.

## Relationship to Employee Satisfaction

The source states that excessive overtime may indicate scheduling or staffing problems.

Employee-satisfaction results can provide context, but the image does not establish a direct causal relationship.

## Relationship to Time to Hire

Longer time to hire can leave vacancies open and increase overtime per employee.

Hiring speed should be interpreted with hiring quality, labor demand, and retention.

## Source Notes and Limitations

The source states that Overtime / Employee measures the amount of overtime hours across all employees.

It also states that excessive overtime hours are indicative of poor scheduling or the need to hire additional employees.

The source formula reads:

Overtime/Employee = Total Number of Overtime Hours ÷ Total Number of Employees

It does not define:

- overtime eligibility rules;
- daily, weekly, contractual, union, company-policy, and double-time treatment;
- workweek threshold or boundaries;
- hourly, salaried nonexempt, exempt, tipped, manager, borrowed, shared, temporary, agency, contractor, and seasonal populations;
- whether the denominator includes all active employees, employees with worked hours, overtime-eligible employees, or employees with overtime;
- point-in-time, average, distinct, and FTE headcount treatment;
- new-hire, termination, leave, transfer, and inactive-employee treatment;
- employee allocation across locations and departments;
- business-date, work-date, workweek, time-zone, overnight, daylight-saving, and cutoff rules;
- late-adjustment and restatement treatment;
- zero-denominator treatment;
- negative-adjustment treatment;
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
