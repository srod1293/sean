# Overtime Hours/Total Hours

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Independent — From Survival to Stability
- Source Label: Independent Level Labor Management KPI
- KPI: Overtime Hours/Total Hours

## Faithful Source Transcription

### Description

Overtime Hours/Total Hours measures the planning effectiveness of labor scheduling. Overtime impacts staff morale, decreases restaurant profitability, and undermines scheduling stability.

### How Is It Calculated?

Overtime Hours/Total Hours = Overtime Hours ÷ Total Number of Hours Worked

## Source Calculation Classification

The displayed formula calculates the share of total worked hours classified as overtime:

Overtime Hours/Total Hours = Overtime Hours ÷ Total Number of Hours Worked

The result is a decimal ratio.

To express the result as a percentage:

Overtime Hours Percentage = Overtime Hours ÷ Total Number of Hours Worked × 100

Multiplication by `100` is not shown in the source.

Example:

- Overtime Hours: `80`
- Total Number of Hours Worked: `2,000`
- Ratio: `0.04`
- Percentage presentation: `4%`

The numerator should be a subset of the denominator.

The source does not define:

- the overtime eligibility rule;
- whether overtime is measured daily, weekly, by workweek, by pay period, or under another threshold;
- whether double-time hours are included;
- whether salaried nonexempt employees are included;
- whether paid but unworked hours are included;
- whether training, meetings, holiday, vacation, sick, reporting, and call-in hours are included;
- whether borrowed, shared, temporary, agency, contractor, or manager hours are included;
- whether the denominator includes overtime hours as part of total hours worked;
- employee, location, department, role, job, shift, or reporting-period scope;
- treatment of corrections and negative adjustments;
- aggregation across employees, locations, and periods;
- rounding, precision, target, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Overtime Hours/Total Hours represents the proportion of qualifying worked labor hours that are classified as qualifying overtime during an aligned reporting period.

### Source-Aligned Ratio

Overtime Hours Ratio = Qualifying Overtime Hours ÷ Qualifying Total Hours Worked

### Percentage Presentation

Overtime Hours Percentage = Qualifying Overtime Hours ÷ Qualifying Total Hours Worked × 100

### Result Type

The result is ordinarily:

- a nonnegative decimal ratio; or
- a percentage between `0%` and `100%`.

A result above `100%` ordinarily indicates that the numerator is not a valid subset of the denominator or that the populations, units, or reporting periods are inconsistent.

## Numerator: Overtime Hours

### Overtime Classification

Overtime hours should be taken from an approved timekeeping or payroll classification.

Possible qualifying categories include:

- statutory overtime;
- contractual overtime;
- union overtime;
- company-policy overtime;
- daily overtime;
- weekly overtime;
- consecutive-day overtime;
- double time;
- and another approved premium-hour category.

These categories should not be combined without clear rules.

### Weekly Overtime

Weekly overtime may be based on hours worked above an approved workweek threshold.

The implementation should define:

- workweek start and end;
- employee time zone;
- threshold;
- eligible hour types;
- and treatment of hours spanning locations or departments.

### Daily Overtime

Some operating environments classify hours above a daily threshold as overtime.

Daily overtime and weekly overtime can overlap.

The implementation should prevent duplicate classification of the same hour unless the governing rule intentionally requires it.

### Double Time

Double-time hours are still overtime-related hours but may be reported separately.

Possible treatments include:

- include double-time hours in total overtime hours;
- report double-time hours as a separate numerator;
- or show both combined and separate measures.

### Salaried Nonexempt Employees

Salaried nonexempt employees may generate overtime hours even when their regular compensation is salaried.

Their overtime hours should follow the approved payroll classification.

### Tipped Employees

Tipped status does not by itself change whether an hour is overtime.

The time classification should remain distinct from the wage-cost calculation.

### Managers and Exempt Employees

Exempt manager hours are not ordinarily classified as overtime hours under the payroll system.

If managers perform hourly coverage, the implementation should define whether those hours are:

- excluded;
- recorded separately;
- allocated as worked labor;
- or included under another approved labor category.

### Borrowed and Shared Employees

Employees may work across:

- locations;
- departments;
- brands;
- cost centers;
- and roles.

Overtime can arise from combined hours even when no single location schedules the threshold amount.

The implementation should define whether overtime hours are assigned to:

- the location where the overtime hour occurred;
- the employee’s home location;
- all worked locations proportionally;
- the department causing the threshold crossing;
- or another approved allocation.

### Temporary and Agency Labor

Temporary or agency labor may be billed at premium rates without being classified as employee overtime hours.

Such hours should not be included unless the methodology explicitly includes them.

### On-Call, Reporting, and Call-In Time

The implementation should define whether these hours qualify as worked hours and whether they can contribute to overtime classification.

### Training and Meetings

Required training and meetings may count as worked hours.

Their treatment should follow the approved timekeeping and payroll rules.

### Paid but Unworked Time

Possible categories include:

- vacation;
- sick leave;
- holiday;
- bereavement;
- jury duty;
- paid leave;
- and another approved paid absence.

These hours may or may not count toward overtime eligibility.

The KPI should distinguish paid hours from worked hours.

### Meal and Rest Periods

Paid meal or rest periods may count as worked time depending on policy and governing rules.

Unpaid periods should not be included in worked hours.

## Denominator: Total Number of Hours Worked

### Source-Aligned Denominator

The denominator should include all qualifying worked hours in the same population and reporting period as the overtime numerator.

A common structure is:

Total Hours Worked = Regular Hours Worked + Overtime Hours Worked + Double-Time Hours Worked + Other Qualifying Worked Hours

Under this structure, overtime hours are included in total hours worked.

### Regular Hours

Regular hours should include qualifying worked hours not classified as overtime or double time.

### Productive and Nonproductive Worked Hours

Worked hours may include:

- direct service;
- kitchen production;
- preparation;
- cleaning;
- receiving;
- inventory;
- setup;
- closing;
- training;
- meetings;
- administrative work;
- travel between work locations;
- and another approved activity.

The methodology should state whether all worked activities are included.

### Scheduled Versus Worked Hours

The source denominator is Total Number of Hours Worked, not scheduled hours.

Scheduled hours should not replace actual worked hours unless the KPI is explicitly relabeled.

### Paid Versus Worked Hours

Paid hours can include worked and unworked time.

The denominator should not silently use paid hours when the source says worked hours.

### Clocked Versus Adjusted Hours

Approved timecard edits may alter worked hours.

The implementation should define whether the KPI uses:

- preliminary clock records;
- approved timecards;
- payroll-final hours;
- or another status.

### Multiple Jobs and Rates

One employee may work several jobs or pay rates.

Hours should be counted once regardless of the number of rates attached to the same period of work.

### Concurrent Records

Duplicate integrations or overlapping punches can overstate total worked hours.

The implementation should detect overlapping or duplicated records.

## Reporting Period

Possible reporting periods include:

- shift;
- business day;
- workday;
- workweek;
- payroll week;
- pay period;
- fiscal week;
- month;
- fiscal period;
- quarter;
- rolling 28 days;
- or another approved interval.

The numerator and denominator must use the same reporting period and employee population.

### Workweek Alignment

Overtime classification often depends on the employee’s defined workweek.

The reporting period should preserve workweek logic even when results are displayed by business day, fiscal week, or month.

### Business Date Versus Work Date

Restaurant business dates may differ from payroll work dates for overnight shifts.

The implementation should define:

- business date;
- work date;
- workweek date;
- location time zone;
- overnight treatment;
- and cutoff.

### Cross-Period Shifts

A shift may begin in one period and end in another.

Hours should be allocated according to an approved rule, ordinarily based on actual timestamps.

### Late Adjustments

Timecard edits, payroll corrections, missed punches, and retroactive classifications can change prior-period results.

The implementation should define:

- preliminary reporting;
- final reporting;
- close windows;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Total Hours Worked

When Total Number of Hours Worked equals zero, the source ratio is undefined.

Possible outputs include:

- not applicable;
- no qualifying labor;
- location closed;
- data unavailable;
- null;
- or suppressed.

The denominator should not be replaced with `1`.

### Zero Overtime Hours

A zero numerator may indicate:

- no qualifying overtime;
- staffing within regular-hour thresholds;
- incomplete time data;
- delayed payroll classification;
- manager coverage outside the numerator;
- outsourced labor;
- or another condition.

Zero should not automatically be interpreted as ideal scheduling.

### Negative Overtime Hours

Negative overtime hours may arise from:

- correction;
- reversal;
- duplicate removal;
- reclassification;
- or payroll adjustment.

They should be reported as adjustments rather than physical negative work.

### Negative Total Hours

Negative total worked hours are invalid for the denominator.

### Overtime Hours Greater Than Total Hours

This condition is ordinarily invalid and may indicate:

- population mismatch;
- denominator exclusion of overtime;
- duplicated overtime;
- reporting-period mismatch;
- or data error.

### Missing Employee or Location Mapping

Unmapped records should be corrected, disclosed, or reported separately rather than silently dropped.

## Aggregation Considerations

### Ratio of Totals

Enterprise Overtime Hours Ratio = Total Qualifying Overtime Hours ÷ Total Qualifying Hours Worked

This is the preferred source-aligned aggregation.

### Average of Employee Ratios

Average Employee Overtime Ratio = Sum of Employee Overtime Ratios ÷ Number of Included Employees

This gives each employee equal weight regardless of hours worked.

It can differ materially from the ratio of totals.

### Hours-Weighted Employee Ratio

Hours-Weighted Overtime Ratio = Sum of Employee Overtime Ratio × Employee Total Hours Worked ÷ Total Hours Worked

When employee ratios and hours are complete, this reproduces the ratio of totals.

### Average of Location Ratios

A simple average of location ratios gives each location equal weight regardless of labor volume.

### Hours-Weighted Location Ratio

Hours-Weighted Location Ratio = Sum of Location Overtime Ratio × Location Total Hours Worked ÷ Total Hours Worked

This reproduces the ratio of totals when inputs are complete.

### Average of Period Ratios

A simple average of weekly or monthly ratios gives each period equal weight.

A ratio of totals weights periods by hours worked and is ordinarily more appropriate for consolidated reporting.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, department, cost center, employee, employment type, exempt status, role, job, shift, work date, workweek, payroll period, business date, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define the overtime eligibility rule and threshold.
- Define daily, weekly, consecutive-day, contractual, union, company-policy, and double-time treatment.
- Prevent duplicate classification when more than one overtime rule applies.
- Define hourly, salaried nonexempt, tipped, manager, borrowed, shared, temporary, agency, and contractor populations.
- Define worked, paid, productive, nonproductive, scheduled, regular, overtime, double-time, training, meeting, travel, on-call, reporting, call-in, holiday, vacation, sick, and leave hours.
- Ensure overtime hours are included in total worked hours when using the source-aligned denominator.
- Do not substitute scheduled or paid hours for worked hours without relabeling the KPI.
- Define allocation of overtime across locations, departments, brands, jobs, and cost centers.
- Prevent duplicate employee minutes across jobs, systems, and overlapping punches.
- Define business date, work date, workweek, time zone, overnight, daylight-saving, shift, cutoff, close, late-adjustment, and restatement rules.
- Define zero-denominator treatment.
- Classify negative adjustments.
- Flag overtime greater than total hours.
- Flag missing employee, location, department, job, status, time, and workweek mappings.
- Define decimal precision, rounding, percentage display, target, and reporting frequency.
- Use ratio-of-totals aggregation for consolidated reporting.
- Do not average employee, location, or period ratios without specifying weighting.
- Retain punches, schedules, timecard edits, approvals, payroll classifications, allocations, exclusions, and methodology changes for auditability.

## Potential Uses

- Measure the proportion of worked labor hours classified as overtime.
- Monitor scheduling effectiveness across locations, departments, roles, shifts, dayparts, and periods.
- Identify staffing shortages, vacancies, absenteeism, and demand spikes.
- Support scheduling, hiring, cross-training, and labor-budget review.
- Compare overtime exposure across employee populations.
- Identify repeated overtime concentration among specific employees or roles.
- Monitor double-time and premium-hour trends.
- Evaluate whether schedule changes reduce overtime without harming service, safety, quality, or employee workload.
- Provide context for Cost of Overtime/Net Sales Ratio, Overtime/Employee, Turnover Rate, Available Labor Hours, Used Labor Hours, Actual to Planned Labor Ratio, Average Weekly Working Hours per Employee, Employee Retention, Employee Satisfaction, and Time to Hire.
- Support reconciliation among timekeeping, scheduling, payroll, human-resources, point-of-sale, and workforce-management systems.

## Interpretation Considerations

A higher ratio indicates that a larger share of qualifying worked hours is classified as overtime.

A lower ratio indicates a smaller share.

The result may change because of:

- staffing levels;
- vacancies;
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
- scheduling;
- overtime thresholds;
- workweek definitions;
- employee mix;
- shared labor;
- timecard corrections;
- and data timing.

A lower ratio does not automatically indicate better performance.

It may result from:

- understaffing;
- off-the-clock work;
- manager coverage outside the numerator;
- outsourced labor;
- reduced operating hours;
- incomplete time records;
- or excessive use of part-time labor.

A higher ratio does not automatically indicate poor performance.

It may reflect:

- an approved demand surge;
- emergency coverage;
- a new-store opening;
- training;
- temporary vacancies;
- severe weather;
- event business;
- or an intentional staffing decision.

The KPI can create undesirable incentives if used alone, including:

- suppressing recorded hours;
- encouraging off-the-clock work;
- misclassifying overtime;
- shifting hours to excluded cost centers;
- excessive part-time scheduling;
- understaffing;
- or avoiding legitimate coverage.

The source states that overtime affects morale, profitability, and scheduling stability, but the image does not provide a causal model, threshold, or supporting evidence for those effects.

Results should be interpreted with:

- overtime cost;
- total labor cost;
- staffing levels;
- vacancies;
- turnover;
- employee availability;
- schedule adherence;
- customer satisfaction;
- service speed;
- quality;
- safety;
- and legal compliance.

Comparisons should use aligned overtime rules, hour definitions, employee populations, workweeks, locations, and reporting periods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Overtime Hours Ratio

Overtime Hours Ratio = Qualifying Overtime Hours ÷ Qualifying Total Hours Worked

### Overtime Hours Percentage

Overtime Hours Percentage = Qualifying Overtime Hours ÷ Qualifying Total Hours Worked × 100

### Double-Time Hours Percentage

Double-Time Hours Percentage = Qualifying Double-Time Hours ÷ Qualifying Total Hours Worked × 100

### Employees With Overtime Percentage

Employees With Overtime Percentage = Number of Qualifying Employees With Overtime ÷ Number of Qualifying Employees With Worked Hours × 100

### Average Overtime Hours per Overtime Employee

Average Overtime Hours per Overtime Employee = Qualifying Overtime Hours ÷ Number of Qualifying Employees With Overtime

### Average Overtime Hours per Employee

Average Overtime Hours per Employee = Qualifying Overtime Hours ÷ Number of Qualifying Employees With Worked Hours

### Overtime Concentration Percentage

Overtime Concentration Percentage = Overtime Hours Worked by the Highest-Overtime Employee Group ÷ Total Qualifying Overtime Hours × 100

The employee-group definition should be approved before use.

### Overtime Workweek Incidence

Overtime Workweek Incidence = Number of Employee Workweeks With Overtime ÷ Number of Qualifying Employee Workweeks × 100

### Timecard Coverage Percentage

Timecard Coverage Percentage = Qualifying Time Records With Complete Required Fields ÷ Total Candidate Time Records × 100

### Overtime Classification Coverage Percentage

Overtime Classification Coverage Percentage = Qualifying Worked Hours With Final Overtime Classification ÷ Total Qualifying Worked Hours × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Cost of Overtime/Net Sales Ratio

Overtime Hours/Total Hours measures overtime exposure by hours.

Cost of Overtime/Net Sales Ratio measures overtime financial impact relative to sales.

The two metrics can move differently because of:

- employee pay rates;
- overtime premiums;
- double time;
- bonuses;
- labor mix;
- and sales volume.

## Relationship to Overtime/Employee

Overtime/Employee measures overtime burden per employee under its approved definition.

The current KPI measures overtime as a share of all worked hours.

A location can have a moderate overall overtime ratio but a high burden concentrated among a small number of employees.

## Relationship to Turnover Rate

Turnover can increase overtime when remaining employees cover vacancies.

Persistent overtime may also affect workload and retention.

The relationship should be evaluated over aligned periods rather than assumed from one observation.

## Relationship to Available Labor Hours

Available Labor Hours reflects employee capacity available for scheduling.

Low available hours can contribute to overtime when demand remains unchanged.

Availability and overtime should be compared by role, location, and time period.

## Relationship to Used Labor Hours

Used Labor Hours reflects labor actually consumed under its approved definition.

The source denominator is total hours worked, which may closely align with Used Labor Hours.

The organization should define whether these are identical or distinct measures.

## Relationship to Actual to Planned Labor Ratio

Actual labor above plan may result from regular hours, overtime hours, or both.

The overtime-hours ratio identifies the overtime share of worked labor but does not show whether total labor exceeded plan.

## Relationship to Average Weekly Working Hours per Employee

Average Weekly Working Hours per Employee can rise without overtime when employees remain below the applicable threshold.

Overtime classification depends on the approved workweek and eligibility rules.

## Relationship to Employee Retention

Persistent overtime concentration may indicate staffing pressure and may affect employee retention.

A temporary overtime increase may be an approved alternative to immediate hiring.

## Relationship to Employee Satisfaction

The source states that overtime impacts staff morale.

Employee-satisfaction data can provide context, but the image does not establish a direct causal relationship or expected effect size.

## Relationship to Time to Hire

Longer time to hire can leave roles vacant and increase overtime coverage.

Hiring speed should be interpreted with hiring quality, labor demand, and retention.

## Source Notes and Limitations

The source states that Overtime Hours/Total Hours measures the planning effectiveness of labor scheduling.

It also states that overtime impacts staff morale, decreases restaurant profitability, and undermines scheduling stability.

The source formula reads:

Overtime Hours/Total Hours = Overtime Hours ÷ Total Number of Hours Worked

It does not define:

- overtime eligibility rules;
- daily, weekly, consecutive-day, contractual, union, company-policy, and double-time treatment;
- workweek threshold or boundaries;
- salaried nonexempt treatment;
- tipped-employee treatment;
- manager and exempt-employee treatment;
- borrowed, shared, temporary, agency, contractor, and outsourced labor;
- worked versus paid hours;
- scheduled versus actual hours;
- training, meeting, travel, on-call, reporting, call-in, holiday, vacation, sick, and leave treatment;
- whether overtime hours are included in total hours worked;
- employee, role, job, department, cost-center, brand, location, and channel scope;
- labor-allocation rules;
- business-date, work-date, workweek, time-zone, overnight, daylight-saving, shift, and cutoff rules;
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
