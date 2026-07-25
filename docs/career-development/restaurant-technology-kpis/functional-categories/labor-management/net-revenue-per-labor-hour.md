# Net Revenue Per Labor Hour

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Labor Management KPI
- KPI: Net Revenue Per Labor Hour

## Faithful Source Transcription

### Description

Net Revenue Per Labor Hour shows how much sales a single hour of labor is generating. Unsustainably high values may be an indicator of overworked staff and serve as a leading indicator for future higher turnover or increasing employee dissatisfaction.

### How Is It Calculated?

Net Revenue Per Labor Hour = Sales ÷ Number of Employees Worked in the Defined Hour

## Source Calculation Classification

The KPI title and description frame the metric as revenue generated per labor hour.

The displayed formula reads:

Net Revenue Per Labor Hour = Sales ÷ Number of Employees Worked in the Defined Hour

The denominator wording describes an employee count within a defined hour rather than an explicit sum of labor hours.

If interpreted literally, the displayed formula calculates sales per employee present during a defined hour:

Sales Per Employee in Defined Hour = Sales During the Defined Hour ÷ Number of Employees Working During the Defined Hour

If interpreted according to the KPI title and description, the operational calculation is:

Net Revenue Per Labor Hour = Qualifying Net Revenue ÷ Qualifying Labor Hours

The operational interpretation is not presented as a correction to the source. It is documented separately because the source formula and KPI title are not fully aligned.

Example using the displayed formula:

- Sales during the defined hour: `$1,200`
- Employees working during the defined hour: `6`
- Result: `$200` per employee for the defined hour

Example using a labor-hour denominator:

- Net revenue during the period: `$12,000`
- Qualifying labor hours: `300`
- Net Revenue Per Labor Hour: `$40`

The source does not define:

- whether “Sales” means gross sales, net sales, recognized revenue, collected revenue, or another revenue basis;
- whether discounts, refunds, voids, taxes, gratuities, tips, service charges, delivery fees, gift-card activity, and loyalty redemptions are included;
- whether the denominator is employee count, scheduled labor hours, clocked labor hours, approved labor hours, payroll-final hours, or paid hours;
- whether regular, overtime, double-time, training, meeting, manager, agency, contractor, borrowed, and shared labor are included;
- whether paid but unworked hours are included;
- whether unpaid breaks are excluded;
- whether revenue and labor are aligned to the same location, daypart, business date, and reporting period;
- whether the KPI is calculated by hour, shift, daypart, business day, week, fiscal period, or another interval;
- whether the employee count is distinct people, concurrent employees, assignments, or positions;
- zero-labor treatment;
- aggregation across locations and periods;
- currency conversion;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Net Revenue Per Labor Hour represents qualifying net revenue generated for each qualifying labor hour used during the same reporting period and organizational scope.

### Source-Aligned Displayed Calculation

Net Revenue Per Labor Hour = Sales ÷ Number of Employees Worked in the Defined Hour

### Operational Labor-Hour Calculation

Net Revenue Per Labor Hour = Qualifying Net Revenue ÷ Qualifying Labor Hours

### Literal Employee-Count Interpretation

Sales Per Employee in Defined Hour = Qualifying Sales During the Defined Hour ÷ Distinct Qualifying Employees Working During the Defined Hour

This literal interpretation should be labeled separately because employee count and labor hours are not interchangeable.

### Result Type

The result is ordinarily expressed as currency per labor hour.

Examples include:

- dollars per labor hour;
- euros per labor hour;
- pounds per labor hour;
- or another approved currency per labor hour.

## Numerator: Qualifying Net Revenue

### Revenue Basis

Possible revenue bases include:

- gross sales;
- net sales;
- recognized revenue;
- collected revenue;
- point-of-sale net sales;
- accounting net revenue;
- or another approved basis.

The selected basis should remain consistent across locations and periods.

### Common Adjustments

The implementation should define treatment of:

- discounts;
- refunds;
- voids;
- comps;
- promotions;
- loyalty redemptions;
- gift-card sales;
- gift-card redemption;
- taxes;
- gratuities;
- tips;
- service charges;
- delivery fees;
- marketplace commissions;
- catering deposits;
- deferred revenue;
- and another approved transaction type.

### Sales Versus Net Revenue

The source formula uses the word “Sales,” while the KPI title uses “Net Revenue.”

These terms may differ.

The organization should define one authoritative numerator and preserve the source wording separately.

## Denominator: Qualifying Labor Hours

### Recommended Basis

A strong operational basis is approved worked hours from the timekeeping system.

Possible hour bases include:

- raw clocked hours;
- manager-approved timecard hours;
- payroll-final worked hours;
- scheduled hours;
- paid hours;
- or another approved basis.

### Included Hour Categories

The implementation should define treatment of:

- regular hours;
- overtime hours;
- double-time hours;
- training;
- meetings;
- opening;
- closing;
- setup;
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

### Employee Population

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
- and another approved population.

### Exempt Manager Hours

Exempt manager hours may not be recorded in the timekeeping system.

If manager labor is included, the methodology should define the source and estimation method.

### Shared and Borrowed Labor

Revenue and labor should be attributed to the same operating unit.

Possible labor-attribution methods include:

- worked location;
- home location;
- receiving department;
- payroll location;
- proportional allocation;
- or another approved method.

## Defined-Hour Interpretation

The source formula refers to “the Defined Hour.”

Possible interpretations include:

- a clock hour;
- a rolling 60-minute interval;
- a trading hour;
- a daypart segment;
- a scheduled labor bucket;
- or another approved time window.

The implementation should define:

- start timestamp;
- end timestamp;
- time zone;
- business date;
- partial-hour treatment;
- and overlapping-window treatment.

### Concurrent Employee Count

If the displayed employee-count denominator is implemented literally, the denominator should count distinct employees working at any point during the defined hour under an approved rule.

Possible methods include:

- employee present for any portion of the hour;
- employee present for the full hour;
- average concurrent employees;
- employee assignments;
- or another approved method.

These methods produce different results.

## Time Alignment

Revenue and labor must use the same:

- reporting period;
- location;
- business date;
- time zone;
- shift boundary;
- daypart;
- and cutoff.

### Overnight Operations

Restaurant business dates may cross midnight.

Revenue and labor should use the same overnight assignment rule.

### Daylight-Saving Time

Timestamp-aware calculations should be used for periods crossing daylight-saving transitions.

### Late Adjustments

Timecard edits, payroll corrections, sales adjustments, refunds, voids, and accounting entries may change prior-period values.

The reporting policy should define:

- preliminary reporting;
- final reporting;
- close windows;
- restatement;
- and audit treatment.

## Zero and Invalid Values

### Zero Labor Hours

When qualifying labor hours equal zero, the operational ratio is undefined.

Possible outputs include:

- not applicable;
- no qualifying labor;
- location closed;
- data unavailable;
- null;
- or suppressed.

The denominator should not be replaced with `1`.

### Revenue With Zero Labor

This may indicate:

- automated or unattended sales;
- manager labor outside the timekeeping system;
- delayed revenue posting;
- missing punches;
- incorrect period alignment;
- or data failure.

It should be reported as an exception rather than forced into a numeric ratio.

### Zero Revenue

A zero numerator with positive labor may indicate:

- location closure;
- pre-opening labor;
- training;
- cleaning;
- inventory;
- system outage;
- no sales;
- or missing revenue data.

### Negative Revenue

Negative revenue may result from:

- refunds;
- chargebacks;
- gift-card accounting;
- returns;
- corrections;
- or period reversals.

### Negative Labor Hours

Negative physical labor hours are invalid.

Negative adjustments may represent:

- reversal;
- correction;
- duplicate removal;
- payroll adjustment;
- or reclassification.

### Currency Mismatch

Revenue values must use one approved currency or an approved currency-conversion method before consolidation.

## Aggregation Considerations

### Ratio of Totals

Enterprise Net Revenue Per Labor Hour = Total Qualifying Net Revenue ÷ Total Qualifying Labor Hours

This is the preferred consolidated calculation.

### Average of Location Ratios

A simple average of location ratios gives each location equal weight regardless of revenue or labor volume.

It can differ materially from the ratio of totals.

### Labor-Hour-Weighted Average

Labor-Hour-Weighted Revenue Per Labor Hour = Sum of Location Ratio × Location Qualifying Labor Hours ÷ Total Qualifying Labor Hours

When definitions are aligned, this reproduces the ratio of totals.

### Average of Hourly Ratios

A simple average of hourly ratios gives each hour equal weight.

A ratio of totals weights each hour by labor hours.

### Rolling-Period Ratio

A rolling-period ratio should recalculate total net revenue and total labor hours across the full rolling window.

It should not average overlapping published ratios.

## Operational Considerations

- Maintain approved enterprise, brand, market, location, restaurant category, department, cost center, employee, role, job, sales transaction, revenue category, labor record, hour category, currency, business date, work date, shift, daypart, time zone, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define sales, net sales, and net revenue separately.
- Define discount, refund, void, comp, promotion, loyalty, gift-card, tax, gratuity, tip, service-charge, delivery-fee, commission, and deferred-revenue treatment.
- Define clocked, approved, payroll-final, scheduled, worked, and paid labor hours separately.
- Define regular, overtime, double-time, training, meeting, manager, agency, contractor, borrowed, shared, paid-break, unpaid-break, and paid-leave treatment.
- Align revenue and labor populations, locations, and reporting periods.
- Define the “defined hour” and partial-hour treatment.
- Define distinct employee count and concurrent-employee treatment if the displayed denominator is implemented literally.
- Define attribution across locations, departments, roles, brands, legal entities, and cost centers.
- Define business-date, work-date, time-zone, overnight, daylight-saving, cutoff, and cross-period rules.
- Define close, late-adjustment, and restatement rules.
- Define zero-labor, zero-revenue, negative-value, missing-data, and currency treatment.
- Define decimal precision, rounding, currency display, targets, thresholds, and reporting frequency.
- Use ratio-of-totals aggregation for consolidated reporting.
- Do not average location or period ratios without specifying weighting.
- Retain sales records, revenue mappings, timecards, punches, approvals, allocations, adjustments, corrections, exclusions, and methodology changes for auditability.

## Potential Uses

- Measure revenue productivity relative to labor use.
- Compare locations, roles, shifts, dayparts, and periods.
- Support labor forecasting, scheduling, staffing, and productivity analysis.
- Identify unusually high or low labor productivity.
- Compare labor productivity with overtime, staffing levels, available labor, planned labor, turnover, retention, employee satisfaction, service speed, quality, and customer satisfaction.
- Support reconciliation among point-of-sale, scheduling, timekeeping, payroll, finance, and workforce-management systems.

## Interpretation Considerations

A higher value indicates more qualifying net revenue generated per qualifying labor hour.

A lower value indicates less qualifying net revenue per labor hour.

The result may change because of:

- sales volume;
- pricing;
- discounts;
- product mix;
- daypart;
- seasonality;
- operating hours;
- labor scheduling;
- staffing;
- overtime;
- training;
- manager coverage;
- borrowed labor;
- service model;
- technology;
- and data timing.

A lower value does not automatically indicate poor labor management.

It may reflect:

- lower demand;
- new-store ramp-up;
- training;
- cleaning;
- maintenance;
- service recovery;
- intentional staffing for quality or safety;
- or missing revenue data.

A higher value does not automatically indicate strong performance.

It may reflect:

- understaffing;
- excessive workload;
- missed breaks;
- manager coverage outside recorded labor;
- off-the-clock work;
- omitted labor categories;
- or unusually high pricing.

The source states that unsustainably high values may indicate overworked staff and may serve as a leading indicator of future turnover or employee dissatisfaction.

The source does not define:

- a sustainable range;
- a workload threshold;
- a causal relationship;
- or a forecasting method.

The KPI can create undesirable incentives if used alone, including:

- understaffing;
- suppressing recorded hours;
- encouraging off-the-clock work;
- excluding training or support labor;
- reducing service quality;
- or shifting labor to another location or cost center.

Results should be interpreted with:

- sales;
- guest counts;
- transactions;
- average check;
- service speed;
- customer satisfaction;
- quality;
- safety;
- staffing levels;
- overtime;
- employee workload;
- turnover;
- retention;
- employee satisfaction;
- and total labor cost.

Comparisons should use aligned revenue definitions, labor-hour definitions, employee populations, attribution rules, currencies, and reporting periods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Displayed Ratio

Net Revenue Per Labor Hour = Sales ÷ Number of Employees Worked in the Defined Hour

### Operational Net Revenue Per Labor Hour

Net Revenue Per Labor Hour = Qualifying Net Revenue ÷ Qualifying Labor Hours

### Gross Sales Per Labor Hour

Gross Sales Per Labor Hour = Qualifying Gross Sales ÷ Qualifying Labor Hours

### Net Sales Per Labor Hour

Net Sales Per Labor Hour = Qualifying Net Sales ÷ Qualifying Labor Hours

### Sales Per Employee in Defined Hour

Sales Per Employee in Defined Hour = Qualifying Sales During the Defined Hour ÷ Distinct Qualifying Employees Working During the Defined Hour

### Net Revenue Per Regular Labor Hour

Net Revenue Per Regular Labor Hour = Qualifying Net Revenue ÷ Qualifying Regular Labor Hours

### Net Revenue Per Paid Labor Hour

Net Revenue Per Paid Labor Hour = Qualifying Net Revenue ÷ Qualifying Paid Labor Hours

### Net Revenue Per Productive Labor Hour

Net Revenue Per Productive Labor Hour = Qualifying Net Revenue ÷ Qualifying Productive Labor Hours

### Revenue Mapping Coverage Percentage

Revenue Mapping Coverage Percentage = Qualifying Revenue With Valid Revenue Classification ÷ Total Candidate Revenue × 100

### Labor-Hour Approval Coverage Percentage

Labor-Hour Approval Coverage Percentage = Qualifying Labor Hours on Approved Timecards ÷ Total Candidate Labor Hours × 100

### Revenue-and-Labor Alignment Coverage Percentage

Revenue-and-Labor Alignment Coverage Percentage = Reporting Intervals With Complete Revenue and Labor Data ÷ Total Candidate Reporting Intervals × 100

These are supplementary implementation options and are not part of the displayed source formula unless explicitly adopted.

## Relationship to Used Labor Hours

Used Labor Hours commonly supplies the operational denominator.

The hour categories, employee populations, locations, and reporting periods should remain aligned.

## Relationship to Actual to Planned Labor Ratio

Actual-to-plan indicates whether labor use matched the approved labor plan.

Net Revenue Per Labor Hour indicates the revenue productivity of actual labor use.

A location can match plan while producing either high or low revenue per labor hour.

## Relationship to Average Weekly Working Hours Per Employee

A high revenue-per-labor-hour result can coexist with excessive workload concentrated among a small number of employees.

Average weekly working hours provides employee-level workload context.

## Relationship to Overtime Hours/Total Hours

A higher overtime share may raise labor cost even when revenue per labor hour is high.

The two KPIs should be reviewed together.

## Relationship to Overtime/Employee

High productivity combined with high overtime per employee may indicate workload concentration.

## Relationship to Turnover Rate

The source suggests that unsustainably high values may precede higher turnover.

This should be treated as a hypothesis to evaluate with aligned historical data, not as a proven causal relationship.

## Relationship to Employee Satisfaction

The source suggests that unsustainably high values may precede increasing employee dissatisfaction.

Employee-satisfaction data is needed to evaluate that relationship.

## Relationship to Benefits to Payroll Ratio

Benefits to Payroll Ratio measures benefit cost relative to wages.

Net Revenue Per Labor Hour measures revenue productivity relative to labor time.

Together with wage cost and benefit cost, they support a fuller view of labor economics.

## Source Notes and Limitations

The source states that Net Revenue Per Labor Hour shows how much sales a single hour of labor is generating.

It also states that unsustainably high values may indicate overworked staff and may serve as a leading indicator for future higher turnover or increasing employee dissatisfaction.

The source formula reads:

Net Revenue Per Labor Hour = Sales ÷ Number of Employees Worked in the Defined Hour

The source does not define:

- whether the denominator is employee count or labor hours;
- sales, net-sales, and net-revenue treatment;
- discount, refund, void, comp, promotion, loyalty, gift-card, tax, gratuity, tip, service-charge, delivery-fee, commission, and deferred-revenue treatment;
- clocked, approved, payroll-final, scheduled, worked, and paid labor-hour treatment;
- regular, overtime, double-time, training, meeting, manager, agency, contractor, borrowed, shared, paid-break, unpaid-break, and paid-leave treatment;
- employee population;
- distinct employee, concurrent employee, assignment, and position-count treatment;
- location, department, role, brand, legal-entity, and cost-center attribution;
- the meaning of “defined hour”;
- business-date, work-date, time-zone, overnight, daylight-saving, cutoff, and cross-period rules;
- late-adjustment and restatement treatment;
- zero-labor, zero-revenue, negative-value, missing-data, and currency treatment;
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
