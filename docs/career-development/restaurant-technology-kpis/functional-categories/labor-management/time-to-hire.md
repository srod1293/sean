# Time to Hire

[Restaurant Technology KPIs](../../README.md) / [Labor Management KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Labor Management
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Labor Management KPI
- KPI: Time to Hire

## Faithful Source Transcription

### Description

Time to Hire measures the amount of time it takes to fill a position from the point the position is opened. Unusually high values may indicate a need to adjust the hiring process.

### How Is It Calculated?

Time to Hire = Number of Days to Hire a Qualified Candidate

## Source Calculation Classification

The displayed calculation defines an elapsed-time measure:

Time to Hire = Number of Days to Hire a Qualified Candidate

The description identifies the starting point as the date the position is opened.

A source-aligned operational reading is:

Time to Hire = Qualified Candidate Hire Date − Position Open Date

The result is ordinarily expressed in days.

Example:

- Position opened: March 1
- Qualified candidate hired: March 18
- Time to Hire: 17 elapsed days

The source does not define:

- whether the position-open event is requisition creation, approval, posting, publication, or first candidate acceptance;
- whether the hiring event is offer approval, offer acceptance, background-check completion, employment-record creation, start date, or first day worked;
- whether elapsed days are calendar days or business days;
- whether the first and last day are included;
- whether weekends and holidays are excluded;
- whether paused, frozen, canceled, or reopened requisitions stop the clock;
- how evergreen requisitions are treated;
- how multiple openings on one requisition are treated;
- whether internal candidates, transfers, promotions, rehires, seasonal hires, temporary hires, agency workers, and contractors are included;
- what qualifies a candidate as “qualified”;
- how withdrawn offers, rescinded offers, failed background checks, no-shows, and replacement hires are handled;
- whether the measure is calculated per requisition, opening, candidate, hire, role, store, or reporting period;
- aggregation across hires and locations;
- zero-day and negative-duration treatment;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Time to Hire represents the elapsed time between an approved position-opening event and the approved hiring milestone for a qualified candidate.

### Source-Aligned Calculation

Time to Hire = Qualified Candidate Hire Date − Position Open Date

### Calendar-Day Calculation

Calendar-Day Time to Hire = Calendar Days Between Position Open Date and Qualified Candidate Hire Date

### Business-Day Calculation

Business-Day Time to Hire = Approved Business Days Between Position Open Date and Qualified Candidate Hire Date

Calendar-day and business-day results should be labeled separately.

### Result Type

The result is ordinarily expressed in:

- calendar days;
- business days;
- hours;
- or another approved duration unit.

## Start Event: Position Opened

Possible start events include:

- requisition created;
- requisition submitted;
- requisition approved;
- position budget approved;
- requisition posted internally;
- requisition posted externally;
- first sourcing activity;
- first application accepted;
- or another approved event.

The selected event should be applied consistently.

### Requisition Approval

Using requisition approval excludes earlier planning and approval delays.

### Requisition Posting

Using the posting date excludes the time between approval and publication.

### Requisition Creation

Using the creation date includes approval and posting delays.

These are different measures.

## End Event: Candidate Hired

Possible end events include:

- candidate selected;
- offer approved;
- offer extended;
- offer accepted;
- background check completed;
- pre-employment screening completed;
- employment record created;
- start date confirmed;
- first day worked;
- or another approved milestone.

The source uses “hire” without identifying the exact event.

### Offer Acceptance

Offer acceptance measures recruiting-cycle completion before the employee starts.

### First Day Worked

First day worked includes pre-employment and pre-start delays.

### Employment Record Creation

System creation dates may not align with the actual hiring decision.

## Qualified Candidate

The source requires a qualified candidate but does not define qualification.

Possible qualification rules include:

- minimum job requirements met;
- required certifications verified;
- interview threshold met;
- hiring-manager approval obtained;
- background screening completed;
- work authorization verified;
- or another approved requirement.

Qualification should not be inferred solely from eventual hire status unless that is the approved rule.

## Requisition Structure

### Single-Opening Requisition

One requisition represents one position and closes after one hire.

### Multi-Opening Requisition

One requisition may represent several positions.

Possible methods include:

- calculate separately for each filled opening;
- use the first hire;
- use the final hire;
- use the average hire date;
- or another approved method.

### Evergreen Requisition

An evergreen requisition remains open for continuing hiring.

It should ordinarily be measured through hire-level or opening-level clocks rather than one indefinitely running requisition clock.

### Replacement Requisition

A replacement requisition may begin before or after the prior employee’s departure.

The approved opening event should determine the start date.

## Requisition Status Treatment

Possible statuses include:

- draft;
- pending approval;
- approved;
- open;
- posted;
- on hold;
- frozen;
- canceled;
- closed;
- filled;
- reopened;
- and another approved status.

### Paused Requisitions

Possible methods include:

- continue counting elapsed time;
- exclude approved pause intervals;
- report gross and net time separately;
- or another approved rule.

### Canceled Requisitions

Canceled requisitions should ordinarily be excluded from completed-hire averages and reported separately.

### Reopened Requisitions

A reopened requisition may:

- retain the original opening date;
- begin a new clock;
- preserve both gross and restarted durations;
- or follow another approved rule.

## Candidate and Hire Population

Possible included populations include:

- external hires;
- internal hires;
- promotions;
- transfers;
- rehires;
- seasonal hires;
- temporary hires;
- temporary-to-permanent hires;
- agency hires;
- contractors;
- interns;
- hourly hires;
- salaried hires;
- managers;
- corporate hires;
- and another approved population.

The report should disclose the included population.

### Internal Candidates

Internal hiring may have different sourcing and approval steps.

Internal and external time-to-hire results should be segmented when processes differ materially.

### Rehires

Rehires may move through an abbreviated process.

They should be labeled or segmented separately where appropriate.

### Agency and Contractor Workers

Agency workers and contractors may not follow the employee hiring process.

They should not be combined with employee hires without an approved definition.

## Offer Outcomes

### Accepted Offer

An accepted offer may complete the time-to-hire clock when offer acceptance is the approved endpoint.

### Withdrawn Offer

A candidate who withdraws before the endpoint should not be treated as a completed hire.

### Rescinded Offer

A rescinded offer should be excluded from successful-hire measures and reported separately.

### Failed Screening

A candidate who fails required screening should not be treated as a qualified completed hire unless the approved endpoint occurred earlier.

### No-Show

A candidate who accepts but does not start may count as hired under an offer-acceptance endpoint but not under a first-day-worked endpoint.

### Replacement Hire

When one candidate fails to start and another candidate is hired, the methodology should define whether the clock continues from the original opening date.

## Day-Count Convention

### Exclusive Start-Date Method

Time to Hire = End Date − Start Date

A position opened and filled on the same date produces `0` days.

### Inclusive Method

Time to Hire = End Date − Start Date + 1

A position opened and filled on the same date produces `1` day.

The selected convention should be explicit.

### Business Calendar

Business-day calculations should define:

- weekends;
- company holidays;
- local holidays;
- store closure days;
- and time zone.

### Timestamp Precision

When hours matter, timestamps should be used instead of dates.

## Reporting Period

Possible period attribution methods include:

- hire date;
- offer-acceptance date;
- start date;
- requisition-close date;
- position-open date;
- or another approved event.

Completed-hire reporting commonly attributes the result to the completion period.

### Open Requisitions

Open requisitions do not yet have a completed time-to-hire value.

Possible supplementary measures include:

- current requisition age;
- open-requisition aging bands;
- and overdue requisition count.

### Late Data

Late requisition updates, backdated offers, corrected hire dates, and delayed employee-record creation may change prior-period values.

The reporting policy should define restatement.

## Zero and Invalid Values

### Zero-Day Time to Hire

A zero-day result may be valid when the approved start and end events occur on the same date.

It may also indicate:

- preselected candidate;
- backdated requisition;
- late requisition creation;
- data-entry timing;
- or incorrect event mapping.

### Negative Time to Hire

A negative result is invalid and may indicate:

- hire date before requisition opening;
- backdated records;
- incorrect time zone;
- event-sequence error;
- or system-integration failure.

### Missing Start Date

A hire without a valid position-open date cannot produce a source-aligned result.

### Missing End Date

An open requisition without a valid hiring event should remain incomplete rather than receive an artificial duration.

### Duplicate Hires

Duplicate candidate, requisition, or employee records can overstate hire counts and distort averages.

## Aggregation Considerations

### Mean Time to Hire

Mean Time to Hire = Sum of Valid Time-to-Hire Durations ÷ Number of Valid Completed Hires

### Median Time to Hire

Median Time to Hire = Median of Valid Time-to-Hire Durations

The median can reduce the influence of unusually long durations.

### Percentile Time to Hire

Examples include:

- 75th percentile;
- 90th percentile;
- or another approved percentile.

### Weighted Aggregation

A simple average gives each completed hire equal weight.

Store-level or role-level averages should not be averaged again without weighting by valid hire count.

### Enterprise Ratio of Totals

Enterprise Mean Time to Hire = Total Valid Hire Days ÷ Total Valid Completed Hires

### Rolling-Period Measure

A rolling-period result should recalculate durations for valid completed hires in the full window.

It should not average overlapping published averages without weighting.

## Operational Considerations

- Maintain approved enterprise, brand, market, store, legal entity, department, cost center, requisition, opening, job, role, candidate, application, offer, hire, employee, recruiter, hiring manager, referral source, status, milestone, business calendar, and reporting-period identifiers.
- Preserve the source description and calculation wording exactly in the faithful transcription.
- Define the position-open event and qualified-candidate hire event.
- Define calendar-day, business-day, inclusive, and exclusive counting conventions.
- Define qualified-candidate criteria.
- Define single-opening, multi-opening, evergreen, replacement, reopened, paused, frozen, canceled, and closed requisition treatment.
- Define external, internal, transfer, promotion, rehire, seasonal, temporary, agency, contractor, intern, hourly, salaried, and manager populations.
- Define offer withdrawal, rescission, failed screening, no-show, and replacement-hire treatment.
- Define reporting-period attribution.
- Define open-requisition aging separately from completed time to hire.
- Define duplicate, missing-date, zero-duration, negative-duration, backdated-record, late-data, and time-zone treatment.
- Define decimal precision, rounding, duration display, targets, thresholds, and reporting frequency.
- Use valid-hire-count weighting for consolidated averages.
- Retain requisition events, status history, postings, candidate milestones, offers, approvals, screenings, hire records, corrections, exclusions, and methodology changes for auditability.

## Potential Uses

- Measure recruiting-cycle speed.
- Compare hiring performance by store, market, brand, role, recruiter, hiring manager, source, and period.
- Identify roles or locations with unusually long hiring cycles.
- Support recruiting-capacity, sourcing, approval, interview, screening, and workforce-planning decisions.
- Monitor whether hiring-process changes reduce elapsed time.
- Compare time to hire with vacancy duration, overtime, staffing gaps, turnover, retention, candidate source, referral activity, and onboarding speed.
- Reconcile applicant-tracking, human-resources, payroll, scheduling, and workforce-management systems.

## Interpretation Considerations

A higher value indicates a longer elapsed hiring cycle under the approved event definitions.

A lower value indicates a shorter cycle.

The result may change because of:

- labor-market conditions;
- role requirements;
- location;
- pay;
- scheduling;
- approval delays;
- recruiter workload;
- interview availability;
- screening requirements;
- candidate supply;
- offer competitiveness;
- seasonality;
- and data quality.

A high value does not automatically indicate a poor recruiting process.

It may reflect:

- specialized roles;
- required certifications;
- background checks;
- limited candidate supply;
- remote locations;
- or approved hiring pauses.

A low value does not automatically indicate a strong process.

It may reflect:

- preselected candidates;
- incomplete screening;
- late requisition creation;
- weak qualification standards;
- or backdated records.

The source states that unusually high values may indicate a need to adjust the hiring process.

The source does not define:

- an unusually high threshold;
- an expected range;
- a role-adjusted benchmark;
- a causal diagnosis;
- or a required corrective action.

The KPI can create undesirable incentives if used alone, including:

- opening requisitions late;
- closing clocks before the approved hire milestone;
- weakening qualification standards;
- bypassing screening;
- excluding difficult roles;
- or favoring speed over candidate quality.

Results should be interpreted with:

- requisition volume;
- candidate volume;
- qualified-candidate rate;
- interview conversion;
- offer acceptance;
- screening completion;
- candidate quality;
- new-hire retention;
- turnover;
- vacancy cost;
- overtime;
- and hiring-manager satisfaction.

Comparisons should use aligned event definitions, day-count conventions, candidate populations, role categories, pause rules, and reporting periods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Time to Hire

Time to Hire = Qualified Candidate Hire Date − Position Open Date

### Mean Time to Hire

Mean Time to Hire = Sum of Valid Time-to-Hire Durations ÷ Number of Valid Completed Hires

### Median Time to Hire

Median Time to Hire = Median of Valid Time-to-Hire Durations

### Business-Day Time to Hire

Business-Day Time to Hire = Approved Business Days Between Position Open and Hire

### Net Time to Hire Excluding Approved Pauses

Net Time to Hire = Gross Elapsed Hiring Time − Approved Pause Duration

### Current Requisition Age

Current Requisition Age = Current Date − Position Open Date

### Time to First Qualified Candidate

Time to First Qualified Candidate = First Qualified Candidate Date − Position Open Date

### Time to Interview

Time to Interview = First Interview Date − Position Open Date

### Time to Offer

Time to Offer = Offer Extended Date − Position Open Date

### Offer Acceptance Time

Offer Acceptance Time = Offer Accepted Date − Offer Extended Date

### Qualified-Candidate Conversion Percentage

Qualified-Candidate Conversion Percentage = Qualified Candidates ÷ Valid Applicants × 100

### Offer Acceptance Percentage

Offer Acceptance Percentage = Accepted Offers ÷ Extended Offers × 100

### Requisition Data-Completeness Percentage

Requisition Data-Completeness Percentage = Completed Hires With Valid Start and End Events ÷ Total Candidate Completed Hires × 100

### Invalid-Duration Percentage

Invalid-Duration Percentage = Completed Hire Records With Negative or Otherwise Invalid Duration ÷ Total Candidate Completed Hires × 100

These are supplementary implementation options and are not part of the displayed source calculation unless explicitly adopted.

## Relationship to Referral Bonus Awards Redemption

Employee referrals may provide qualified candidates and may affect hiring speed.

Referral payout totals alone do not establish whether referred candidates were hired faster.

## Relationship to Time to On-Board

Time to Hire ends at the approved hiring milestone.

Time to On-Board begins at an approved post-hire or pre-start milestone and tracks readiness or completion.

The two measures should use clearly separated event boundaries.

## Relationship to Turnover Rate

High turnover can increase requisition volume and recruiting workload, which may affect time to hire.

## Relationship to Employee Retention

A shorter time to hire does not guarantee that the hired employee will remain.

Hiring speed and retention should be evaluated together.

## Relationship to Employee Satisfaction (NPS)

Persistent vacancies and prolonged hiring cycles may affect workload and employee sentiment.

The source does not establish a causal relationship.

## Relationship to Overtime Hours/Total Hours

Long vacancies may increase overtime for existing staff.

Time-to-hire trends can be compared with overtime trends using aligned locations and periods.

## Source Notes and Limitations

The source states that Time to Hire measures the amount of time it takes to fill a position from the point the position is opened.

It also states that unusually high values may indicate a need to adjust the hiring process.

The source calculation reads:

Time to Hire = Number of Days to Hire a Qualified Candidate

It does not define:

- the position-open event;
- the hire event;
- calendar versus business days;
- inclusive versus exclusive counting;
- qualified-candidate criteria;
- single-opening, multi-opening, evergreen, paused, frozen, canceled, reopened, and replacement requisition treatment;
- external, internal, transfer, promotion, rehire, seasonal, temporary, agency, contractor, intern, hourly, salaried, and manager populations;
- withdrawn, rescinded, failed-screening, no-show, and replacement-hire treatment;
- reporting-period attribution;
- open-requisition treatment;
- duplicate, missing-date, zero-duration, negative-duration, late-data, and time-zone treatment;
- aggregation across hires, stores, roles, and periods;
- rounding or decimal precision;
- target ranges;
- source-system requirements;
- reconciliation requirements;
- audit requirements;
- minimum data-quality requirements;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
