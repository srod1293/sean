# Open/Close Compliance

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Open/Close Compliance

## Faithful Source Transcription

### Description

Tracks the number of steps that were not properly completed in the Open/Close checklist.

### How Is It Calculated?

Open/Close Compliance = (Total Tasks − Incomplete Tasks) ÷ Total Tasks

## Source Calculation Classification

The displayed formula calculates a completion ratio:

Open/Close Compliance Ratio = (Total Tasks − Incomplete Tasks) ÷ Total Tasks

An equivalent form is:

Open/Close Compliance Ratio = Completed Tasks ÷ Total Tasks

where:

Completed Tasks = Total Tasks − Incomplete Tasks

To express the result as a percentage:

Open/Close Compliance Percentage = Open/Close Compliance Ratio × 100

The multiplication by `100` is not shown in the source formula.

When the formula is applied consistently:

- `1.00` or `100%` indicates that no included tasks were classified as incomplete;
- `0.90` or `90%` indicates that `90%` of included tasks were completed under the approved rules;
- `0.00` or `0%` indicates that every included task was classified as incomplete;
- a result above `1.00` or `100%` ordinarily indicates negative incomplete-task counts, duplicated denominator tasks, incompatible aggregation, or another data-quality problem; and
- a result below `0.00` ordinarily indicates Incomplete Tasks exceeds Total Tasks or another calculation problem.

The displayed formula does not define:

- the checklist population;
- whether opening and closing checklists are combined;
- the task grain;
- what qualifies as complete;
- what qualifies as incomplete;
- treatment of late completion;
- treatment of partial completion;
- treatment of unverified completion;
- treatment of optional, conditional, waived, or not-applicable tasks;
- treatment of reopened tasks;
- evidence requirements;
- task due times;
- location, brand, daypart, channel, or ownership scope;
- checklist versioning;
- treatment of temporary closures;
- reporting-period boundaries;
- aggregation across locations or checklist instances;
- or treatment of zero Total Tasks.

## Cleaned Operational Interpretation

### Definition

Open/Close Compliance represents the proportion of qualifying opening and closing checklist tasks that satisfy approved completion, timing, evidence, and verification requirements within the applicable checklist window.

### Normalized Calculation

Open/Close Compliance Ratio = (Qualifying Total Tasks − Qualifying Incomplete Tasks) ÷ Qualifying Total Tasks

Open/Close Compliance Percentage = Open/Close Compliance Ratio × 100

Equivalent form:

Open/Close Compliance Percentage = Qualifying Completed Tasks ÷ Qualifying Total Tasks × 100

where:

Qualifying Completed Tasks = Qualifying Total Tasks − Qualifying Incomplete Tasks

The numerator and denominator should use:

- the same checklist instances;
- the same task population;
- the same locations;
- the same opening or closing windows;
- the same completion-status rules;
- the same evidence and verification rules;
- and the same reporting cutoff.

### Result Type

The result is ordinarily a ratio between `0.00` and `1.00`, or a percentage between `0%` and `100%`.

Examples:

- Total Tasks `20`, Incomplete Tasks `0` produces `1.00` or `100%`;
- Total Tasks `20`, Incomplete Tasks `2` produces `0.90` or `90%`;
- Total Tasks `40`, Incomplete Tasks `10` produces `0.75` or `75%`;
- Total Tasks `15`, Incomplete Tasks `15` produces `0.00` or `0%`.

The source does not specify rounding or decimal precision.

The implementation should define whether reporting uses:

- a decimal ratio;
- a whole-number percentage;
- a percentage with one decimal place;
- a percentage with two decimal places;
- or another approved presentation.

### Checklist Population

The implementation should define which checklists are included.

Possible checklist types include:

- opening checklist;
- closing checklist;
- pre-opening checklist;
- post-closing checklist;
- shift-change checklist;
- daypart-transition checklist;
- kitchen opening checklist;
- kitchen closing checklist;
- front-of-house opening checklist;
- front-of-house closing checklist;
- bar opening checklist;
- bar closing checklist;
- drive-thru checklist;
- delivery-channel checklist;
- catering checklist;
- food-safety checklist;
- facilities checklist;
- technology checklist;
- security checklist;
- cash-control checklist;
- and another approved checklist type.

Different checklist types may have different task definitions, due windows, evidence requirements, and criticality.

The source refers generally to the Open/Close checklist and does not define whether one checklist or several checklists are included.

### Opening Versus Closing Compliance

Opening and closing compliance may be reported:

- as one combined percentage;
- as separate opening and closing percentages;
- by department;
- by checklist type;
- by location;
- or through another approved segmentation.

Combining opening and closing tasks can hide a pattern in which one checklist type performs well and the other performs poorly.

A useful implementation ordinarily reports both:

- overall Open/Close Compliance; and
- separate Opening Compliance and Closing Compliance.

The separate measures are supplementary unless explicitly adopted.

### Checklist Instance

A checklist instance is one approved checklist assigned to a defined location, operating date, shift, daypart, department, or responsible team.

Possible instance keys include:

- location;
- business date;
- checklist type;
- shift;
- daypart;
- department;
- version;
- and assigned owner.

The implementation should prevent duplicate checklist instances from inflating Total Tasks.

A checklist copied, reopened, or reassigned should not automatically become an additional instance unless the business process intends a new obligation.

### Task Grain

The implementation should define the lowest unit counted as one task.

Possible grains include:

- one checklist line;
- one yes-or-no step;
- one measured reading;
- one inspection point;
- one verification;
- one approval;
- one uploaded document;
- one equipment check;
- one inventory check;
- one cleaning task;
- one security task;
- or another approved unit.

A compound checklist line containing several actions can distort the metric if it is counted as one task while other actions are split into several tasks.

Task design should be sufficiently atomic that completion status is meaningful and comparable.

### Total Tasks

Total Tasks should represent the count of qualifying required tasks within included checklist instances.

A normalized denominator is:

Qualifying Total Tasks = Count of Required and Applicable Tasks in Included Checklist Instances

The implementation should define whether Total Tasks includes:

- required tasks;
- conditional tasks whose condition is met;
- optional tasks;
- informational acknowledgments;
- system-generated checks;
- supervisor approvals;
- not-applicable tasks;
- waived tasks;
- cancelled tasks;
- duplicated tasks;
- and ad hoc tasks.

Optional, cancelled, or not-applicable tasks should not automatically enter the denominator unless the methodology explicitly includes them.

### Completed Tasks

A task should be classified as complete only when it satisfies the approved completion rule.

Possible requirements include:

- completion status recorded;
- completion within the due window;
- required measurement entered;
- measurement within approved tolerance;
- required comment entered;
- required photograph uploaded;
- required signature captured;
- required supervisor verification completed;
- required issue escalation created;
- and no later invalidation.

A simple checkbox may be insufficient for tasks requiring evidence, a reading, or verification.

### Incomplete Tasks

The source formula subtracts Incomplete Tasks from Total Tasks.

A qualifying incomplete task may include a task that is:

- not started;
- started but unfinished;
- marked incomplete;
- missing required evidence;
- missing required measurement;
- missing required approval;
- completed after the approved cutoff;
- completed by an unauthorized role;
- completed outside the approved location;
- failed and not remediated;
- reopened and unresolved at cutoff;
- or otherwise noncompliant under the approved rules.

The implementation should distinguish between:

- incomplete;
- late;
- failed;
- unverified;
- not applicable;
- waived;
- cancelled;
- and system-error statuses.

These statuses may all require different operational treatment even when some are counted as incomplete for the headline KPI.

### Proper Completion

The source description refers to steps that were not “properly completed.”

Proper completion may require more than recording a completed status.

Possible proper-completion rules include:

- task performed according to procedure;
- task performed by an authorized employee;
- task completed within the required time window;
- required evidence captured;
- required reading entered;
- reading within tolerance;
- exception documented;
- corrective action initiated;
- and supervisor verification completed.

The implementation should document the minimum criteria for proper completion by task type.

### Required, Optional, and Conditional Tasks

Checklist tasks may be:

- always required;
- optional;
- conditionally required;
- informational;
- triggered by an event;
- triggered by equipment or menu configuration;
- triggered by weather;
- triggered by delivery activity;
- or triggered by another approved condition.

A conditional task should enter Total Tasks only when its approved condition is true.

The implementation should retain the condition result and supporting data.

A missing condition evaluation should not automatically be treated as not applicable.

### Not-Applicable Tasks

A task may be legitimately not applicable because:

- the location does not have the referenced equipment;
- a service channel is closed;
- a menu item is not offered;
- a department is not operating;
- a scheduled event did not occur;
- the location is temporarily closed;
- or another approved reason applies.

Possible treatments include:

- exclude the task from Total Tasks;
- retain it with a separate not-applicable status;
- require reason selection and approval;
- or another approved rule.

Not-applicable status should not be used as an undocumented substitute for incomplete work.

### Waived Tasks

A task may be waived by an authorized person because of:

- approved maintenance;
- construction;
- emergency conditions;
- regulatory direction;
- temporary process change;
- system outage;
- or another approved reason.

The implementation should define:

- who may grant a waiver;
- required reason;
- effective period;
- evidence;
- approval;
- and whether waived tasks are excluded from Total Tasks or counted separately.

Waivers should be auditable and time limited.

### Partial Completion

A task may be partially completed.

Examples include:

- some required areas cleaned;
- some equipment checked;
- one of several measurements entered;
- one photograph uploaded when several are required;
- one approval obtained when two are required;
- or corrective action started but not completed.

Possible treatments include:

- classify the task as incomplete;
- divide the task into atomic subtasks;
- apply a partial-completion score;
- or another approved rule.

The source formula is binary and does not provide partial credit.

Atomic task design is ordinarily preferable when partial completion must be measured.

### Late Completion

A task may be completed after its due time.

Possible treatments include:

- count it as incomplete for the original checklist window;
- count it as complete but late;
- count it as complete if finished before opening or closing is finalized;
- apply a grace period;
- or another approved rule.

The implementation should distinguish:

- completion status; and
- on-time status.

A location can achieve a high final completion percentage while repeatedly completing critical work late.

### Due Windows

Each task should have an approved due window.

Possible time references include:

- before scheduled opening;
- before first customer transaction;
- before first production activity;
- within a fixed number of minutes before opening;
- after final customer departure;
- after final transaction;
- before employee clock-out;
- before facility lock;
- or another approved event.

The source does not define the opening or closing cutoff.

The due window should align with the operational risk controlled by the task.

### Sequence and Dependencies

Some tasks must be completed in an approved sequence.

Examples include:

- equipment inspection before startup;
- temperature check after equipment reaches operating range;
- cash count before drawer activation;
- cleaning before sanitizing;
- security check before final lock;
- and issue resolution before managerial sign-off.

A task completed out of sequence may be marked complete in a system but still be improperly completed.

The implementation should define sequence validation for tasks where order is material.

### Evidence Requirements

Possible evidence includes:

- timestamp;
- employee identifier;
- manager approval;
- photograph;
- video;
- sensor reading;
- temperature reading;
- cash amount;
- checklist comment;
- work-order number;
- issue ticket;
- digital signature;
- geolocation;
- device identifier;
- or another approved record.

The implementation should define evidence requirements by task.

Evidence presence does not prove that the task was performed correctly, but missing required evidence may justify incomplete or unverified status.

### Verification

Some tasks may require independent verification.

Possible verification methods include:

- manager review;
- second-person sign-off;
- automated sensor validation;
- audit sampling;
- exception review;
- photo review;
- or another approved method.

The implementation should distinguish:

- self-reported completion;
- evidence-supported completion;
- verified completion;
- and audited completion.

The headline KPI may use one of these levels, but the selected level should be disclosed.

### Failed Tasks and Corrective Action

A task can be performed properly and still produce a failed result.

Examples include:

- refrigeration temperature outside tolerance;
- equipment test failure;
- cash discrepancy;
- missing inventory;
- sanitation failure;
- security issue;
- or network outage.

Possible treatments include:

- task is complete because the check was performed, while the result is failed;
- task remains incomplete until corrective action is finished;
- task is complete but noncompliant;
- or separate completion and outcome measures are reported.

The source does not distinguish checklist execution from checklist outcome.

A robust implementation should report:

- task completion;
- task timeliness;
- failed check results;
- and corrective-action closure

as separate statuses or measures.

### Reopened Tasks

A completed task may be reopened because:

- evidence was rejected;
- a reading was corrected;
- an audit found an issue;
- a manager invalidated completion;
- the underlying condition changed;
- or corrective action failed.

The implementation should define whether the task status at reporting cutoff controls the KPI.

A reopened unresolved task should not remain counted as complete solely because an earlier completion timestamp exists.

### Corrections and Backdating

Users may correct task statuses or timestamps.

Possible controls include:

- retain original and corrected values;
- require correction reason;
- require approval;
- prohibit completion timestamps before assignment;
- prohibit completion after checklist lock without override;
- and identify backdated entries.

Corrections should not overwrite the audit trail.

### Task Ownership

Tasks may be assigned to:

- one employee;
- one role;
- one department;
- one shift;
- one manager;
- one location team;
- or another accountable group.

The implementation should define whether reassignment changes the original owner, current owner, or both.

Unassigned tasks should not disappear from the denominator.

### Handoffs

Opening and closing activities may cross shifts or departments.

Examples include:

- overnight cleaning handed to opening management;
- closing maintenance issue handed to facilities;
- kitchen checklist handed to front-of-house manager for final approval;
- and cash discrepancy handed to finance or loss prevention.

The implementation should define whether the original task remains incomplete until the receiving party accepts or resolves the handoff.

### Repeated Tasks

Some tasks recur:

- once per day;
- once per shift;
- once per daypart;
- hourly;
- after each delivery;
- after each cleaning cycle;
- after each equipment restart;
- or on another schedule.

The checklist engine should generate the expected task instances from approved schedules and events.

Repeated system reminders should not create duplicate obligations for the same occurrence.

### Opening Readiness

A location may complete many tasks but still be unready to open because one critical task remains incomplete.

Examples include:

- food-safety check;
- refrigeration check;
- fire or life-safety check;
- security disarm;
- payment-system availability;
- cash-control requirement;
- or another critical dependency.

The implementation should distinguish:

- task-level compliance; and
- opening-readiness status.

A high overall percentage should not override a failed critical opening requirement.

### Closing Completion

Closing tasks may continue after customer service ends.

The implementation should define when closing compliance is finalized.

Possible endpoints include:

- final transaction;
- final customer departure;
- scheduled close;
- employee clock-out;
- manager lock;
- checklist submission;
- or another approved event.

A checklist submitted before all required closing work is completed should not automatically receive full compliance.

### Critical Tasks

Not all checklist tasks have equal operational importance.

Possible criticality levels include:

- critical;
- high;
- moderate;
- low;
- or another approved scale.

Criticality may reflect:

- food safety;
- employee safety;
- customer safety;
- cash control;
- security;
- regulatory requirement;
- equipment protection;
- operational readiness;
- data protection;
- or another risk.

The source formula gives every task equal weight.

A location can therefore achieve a high percentage while missing one critical task.

Critical-task compliance should ordinarily be reported separately.

### Weighted Compliance

A supplementary weighted formula may be:

Weighted Open/Close Compliance = Sum of Completed Task Weight ÷ Sum of Qualifying Task Weight × 100

Possible weights include:

- criticality;
- regulatory importance;
- operational impact;
- risk score;
- or another approved basis.

Weighted compliance is not shown in the source and should not replace the unweighted source calculation without explicit disclosure.

### Safety and Regulatory Tasks

Some tasks may support:

- food-safety requirements;
- fire-safety requirements;
- employee-safety requirements;
- accessibility;
- alcohol controls;
- cash controls;
- security;
- environmental requirements;
- or another regulated process.

The KPI itself does not establish legal or regulatory compliance.

A completed checkbox does not prove that the underlying requirement was performed correctly.

Required regulatory evidence and retention should follow the approved policy for the applicable jurisdiction.

### Automated Tasks

Some checklist steps may be completed or validated automatically through:

- sensor data;
- equipment monitoring;
- point-of-sale status;
- network monitoring;
- refrigeration monitoring;
- access-control logs;
- cash systems;
- or another source.

The implementation should define:

- the authoritative automated signal;
- minimum data quality;
- acceptable latency;
- failure treatment;
- and whether manual override is permitted.

An unavailable automated signal should not automatically be treated as successful completion.

### Manual Tasks

Manual tasks depend on employee entry.

Possible risks include:

- skipped work;
- completion without performance;
- bulk completion;
- backdating;
- shared credentials;
- copied comments;
- duplicate photographs;
- and device-location mismatch.

The implementation may use audit controls without assuming that every manual completion is invalid.

### Bulk Completion

Some systems allow several tasks to be completed at once.

Bulk completion can improve efficiency but may reduce evidence that each task was performed.

The implementation should define:

- which tasks may be bulk completed;
- whether critical tasks require individual action;
- evidence requirements;
- and audit flags for improbable completion patterns.

### Offline Completion

A location may lose connectivity.

Possible treatments include:

- allow offline completion with device timestamps;
- synchronize later;
- require reason code;
- retain original device time and server receipt time;
- or another approved process.

Late synchronization should not automatically make an on-time task late if trusted device evidence supports timely completion.

The implementation should also guard against manipulated device clocks.

### System Outages

Checklist-system outages can prevent task recording.

Possible treatments include:

- approved paper fallback;
- alternate application;
- manager attestation;
- later transcription;
- incident-based waiver;
- or another approved process.

The implementation should distinguish:

- operational noncompletion; and
- recording-system failure.

A system outage should not automatically create full compliance or full noncompliance without evidence.

### Duplicate Tasks and Checklists

Duplicates may arise from:

- repeated assignment;
- checklist regeneration;
- version migration;
- user retry;
- system synchronization;
- location cloning;
- or another technical issue.

The implementation should deduplicate by approved checklist-instance and task-instance identifiers.

Duplicate tasks should not inflate Total Tasks or Incomplete Tasks.

### Checklist Versioning

Checklists may change because of:

- policy updates;
- menu changes;
- equipment changes;
- process redesign;
- regulatory requirements;
- seasonal operations;
- technology changes;
- and audit findings.

The implementation should maintain effective-dated checklist and task versions.

Each checklist instance should retain the version assigned at the time.

Historical results should not be recalculated using a later checklist version unless an explicit restatement is approved.

### Task Additions and Removals

Adding or removing tasks can change the compliance percentage even when employee behavior remains unchanged.

For example:

- adding several easy tasks may increase the overall percentage;
- adding critical evidence requirements may reduce it;
- removing difficult tasks may improve it;
- and changing a compound task into several atomic tasks may alter weighting.

Trend interpretation should disclose material checklist-design changes.

### Location Configuration

Checklist content may depend on:

- restaurant format;
- equipment;
- menu;
- service channels;
- alcohol service;
- drive-thru;
- delivery;
- patio;
- catering;
- local regulation;
- and operating hours.

The implementation should maintain effective-dated location configuration.

A task should not be marked not applicable merely because the checklist was configured incorrectly.

### Temporary Closures

A location may be closed because of:

- holiday;
- weather;
- maintenance;
- remodel;
- utility outage;
- emergency;
- staffing;
- or another approved reason.

Possible treatments include:

- suppress the ordinary checklist;
- issue a closure-specific checklist;
- retain critical shutdown tasks;
- mark the checklist not applicable;
- or another approved rule.

If an equipment or safety issue caused the closure, removing all tasks from the denominator could hide operational risk.

### New Locations

New locations may use:

- pre-opening checklists;
- training checklists;
- commissioning tasks;
- opening-day tasks;
- and temporary operating procedures.

The implementation should define when a new location enters ordinary Open/Close Compliance reporting.

Ramp-up periods may be reported separately when checklist design or staffing differs materially.

### Permanently Closed Locations

A permanently closed location should leave the ordinary checklist population on its approved closure date.

Closure and decommissioning tasks may require a separate checklist.

The implementation should prevent retired locations from generating recurring missed tasks.

### Reporting Period

Possible reporting periods include:

- shift;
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
- period start and end;
- location time zone;
- checklist due windows;
- reporting cutoff;
- and treatment of late-arriving completions.

### Business Date and Overnight Operations

Closing work may occur after midnight while belonging to the prior business date.

Opening work may begin before the calendar date of service.

The implementation should define:

- business-date attribution;
- overnight-shift rules;
- time-zone conversion;
- daylight-saving treatment;
- and scheduled-open or scheduled-close references.

Calendar date should not automatically replace business date.

### Checklist Instances Spanning Periods

A closing checklist may begin in one reporting period and finish in another.

Possible attribution methods include:

- assign the checklist to the business date it closes;
- assign it to the scheduled close date;
- allocate task outcomes by due timestamp;
- or another approved rule.

The implementation should use one consistent method and disclose it.

### Late-Arriving Data

Task completions, approvals, photographs, and offline synchronization may arrive after the reporting cutoff.

Possible treatments include:

- restate prior periods;
- freeze historical results;
- report preliminary and final values;
- use an approved close window;
- or another policy.

The source does not define late-arriving-data treatment.

### Zero Total Tasks

When Total Tasks equals zero, the displayed formula is undefined.

Possible outputs include:

- not applicable;
- no qualifying tasks;
- checklist not assigned;
- location closed;
- null;
- suppressed;
- or another approved status.

A zero-task checklist should not receive `100%` compliance automatically.

### Negative or Invalid Counts

Invalid conditions include:

- Incomplete Tasks below zero;
- Total Tasks below zero;
- Incomplete Tasks greater than Total Tasks;
- duplicate task counts;
- completed and incomplete statuses both assigned;
- required task missing from the checklist instance;
- or another inconsistent state.

The implementation should reject, correct, or separately flag invalid records before calculation.

### Aggregation Considerations

Open/Close Compliance can be aggregated in different ways.

#### Ratio of Total Tasks

Aggregate Open/Close Compliance = (Total Qualifying Tasks − Total Qualifying Incomplete Tasks) ÷ Total Qualifying Tasks

This approach weights each included task equally.

Locations with more tasks receive more weight.

#### Average of Checklist Percentages

Average Checklist Compliance = Sum of Checklist Compliance Percentages ÷ Number of Included Checklist Instances

This approach gives each checklist instance equal weight regardless of task count.

#### Average of Location Percentages

Average Location Compliance = Sum of Location Compliance Percentages ÷ Number of Included Locations

This approach gives each location equal weight regardless of checklist volume or task count.

#### Criticality-Weighted Compliance

Criticality-Weighted Compliance = Sum of Completed Task Weight ÷ Sum of Qualifying Task Weight

This approach weights tasks according to an approved criticality model.

#### Full-Compliance Rate

Full-Compliance Checklist Rate = Number of Checklist Instances With No Qualifying Incomplete Tasks ÷ Number of Included Checklist Instances × 100

These methods answer different questions and can produce different results.

The source does not define an aggregation method.

### Operational Considerations

- Maintain approved enterprise, brand, market, location, department, shift, daypart, checklist, checklist-version, checklist-instance, task, task-version, employee, role, device, evidence, approval, exception, and reporting-period identifiers.
- Define the checklist types included.
- Define whether opening and closing compliance are combined or separately reported.
- Define the checklist-instance grain.
- Define the task grain.
- Define qualifying Total Tasks.
- Define Completed Tasks and Incomplete Tasks.
- Define proper-completion requirements by task type.
- Define required, optional, conditional, informational, waived, cancelled, and not-applicable statuses.
- Define condition-evaluation rules for conditional tasks.
- Define waiver authority, reason, evidence, effective period, and approval.
- Define treatment of partial completion.
- Define due windows and grace periods.
- Define on-time versus final completion.
- Define sequence and dependency requirements.
- Define evidence requirements.
- Define verification and audit requirements.
- Distinguish task execution from failed task outcome.
- Define corrective-action and reopening rules.
- Retain original and corrected task values.
- Define backdating and correction controls.
- Define task ownership, reassignment, and handoffs.
- Define repeated-task generation and deduplication.
- Define opening-readiness and critical-closing requirements.
- Define criticality levels and whether weighting is used.
- Define treatment of safety and regulatory tasks.
- Define automated and manual task sources.
- Define bulk-completion controls.
- Define offline-completion and synchronization rules.
- Define fallback procedures for checklist-system outages.
- Prevent duplicate checklist and task instances.
- Maintain effective-dated checklist and task versions.
- Monitor task additions, removals, splits, combinations, and evidence-rule changes.
- Maintain effective-dated location configuration.
- Define treatment of new, temporarily closed, permanently closed, seasonal, and remodeled locations.
- Define business date, time zone, daylight-saving, due-window, reporting-cutoff, and late-arriving-data rules.
- Define treatment of checklist instances spanning periods.
- Prevent division by zero when Total Tasks is zero.
- Reject negative counts and Incomplete Tasks greater than Total Tasks.
- Define whether results are shown as ratios, percentages, or both.
- Define rounding and decimal precision.
- Define whether aggregation uses ratio of total tasks, checklist averages, location averages, weighted compliance, full-compliance rate, or another approved method.
- Reconcile checklist assignments, task statuses, timestamps, evidence, approvals, exceptions, system logs, employee rosters, operating schedules, and location status.
- Monitor checklist-assignment coverage, missing task instances, missing evidence, suspicious bulk completion, duplicate evidence, backdating, shared credentials, and offline synchronization delays.
- Apply the same checklist, task, status, timing, evidence, verification, exception, scope, and aggregation rules across comparison periods.
- Retain checklist definitions, versions, assignments, task records, evidence, approvals, waivers, corrections, overrides, audits, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the percentage of qualifying opening and closing tasks completed under approved rules.
- Compare checklist execution across periods, locations, markets, brands, departments, shifts, and checklist types.
- Identify recurring incomplete, late, failed, or unverified tasks.
- Identify locations that frequently miss critical opening or closing requirements.
- Support operational-readiness, food-safety, security, cash-control, equipment, cleaning, inventory, and facilities review.
- Distinguish task completion from failed operational outcomes.
- Track corrective-action closure for failed checks.
- Evaluate whether training, staffing, process, checklist-design, technology, or management changes correspond with compliance changes.
- Detect checklist-system coverage gaps, duplicate tasks, missing evidence, suspicious completion patterns, and configuration errors.
- Provide context for Training Compliance, Equipment Reliability, Inventory Runouts, Inventory Usage Variance, Waste, Time to Prepare, Customer Satisfaction, Order Accuracy by Channel, and Table Turnover Rate.
- Support reconciliation among checklist, workforce, scheduling, maintenance, food-safety, security, cash-management, point-of-sale, inventory, sensor, facilities, and audit systems.
- Identify changes requiring operations, training, food safety, facilities, security, finance, information technology, human resources, internal audit, integration, or data-quality review.

## Interpretation Considerations

A higher Open/Close Compliance result indicates that a greater share of qualifying tasks satisfied the approved completion rules.

A lower result indicates more qualifying incomplete tasks relative to Total Tasks.

The result may change because of:

- actual task execution;
- staffing;
- training;
- task ownership;
- checklist design;
- task count;
- task criticality;
- due-window rules;
- evidence requirements;
- verification rules;
- conditional-task logic;
- not-applicable treatment;
- waivers;
- location configuration;
- operating schedules;
- temporary closures;
- checklist versioning;
- system availability;
- offline synchronization;
- reporting cutoff;
- and data quality.

A high percentage does not prove that the location was operationally ready when a critical task was missed.

A high final completion rate does not prove that tasks were completed on time.

A completed task does not prove that the underlying check passed.

A low percentage does not necessarily prove poor execution when tasks were duplicated, assigned incorrectly, or made inapplicable by an unrecorded location change.

A change in checklist task count or structure can change the percentage even when operating behavior remains unchanged.

A location with many detailed tasks may receive a different score from a location with a shorter checklist despite similar operational performance.

Self-reported completion and independently verified completion should not be treated as identical unless the methodology explicitly does so.

Comparisons should use aligned checklist populations, versions, task rules, due windows, evidence requirements, location scope, and aggregation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Open/Close Compliance Percentage

Open/Close Compliance Percentage = (Total Tasks − Incomplete Tasks) ÷ Total Tasks × 100

### Incomplete Task Percentage

Incomplete Task Percentage = Incomplete Tasks ÷ Total Tasks × 100

### On-Time Compliance Percentage

On-Time Compliance Percentage = Number of Qualifying Tasks Properly Completed by the Approved Due Time ÷ Number of Qualifying Tasks Due × 100

### Opening Compliance Percentage

Opening Compliance Percentage = Qualifying Completed Opening Tasks ÷ Qualifying Total Opening Tasks × 100

### Closing Compliance Percentage

Closing Compliance Percentage = Qualifying Completed Closing Tasks ÷ Qualifying Total Closing Tasks × 100

### Critical-Task Compliance Percentage

Critical-Task Compliance Percentage = Qualifying Completed Critical Tasks ÷ Qualifying Total Critical Tasks × 100

### Verified Compliance Percentage

Verified Compliance Percentage = Number of Qualifying Tasks With Approved Verification ÷ Number of Qualifying Tasks Requiring Verification × 100

### Full-Compliance Checklist Rate

Full-Compliance Checklist Rate = Number of Qualifying Checklist Instances With Zero Incomplete Tasks ÷ Number of Qualifying Checklist Instances × 100

### Location Full-Compliance Rate

Location Full-Compliance Rate = Number of Included Locations With Full Compliance ÷ Number of Included Locations × 100

### Late Task Percentage

Late Task Percentage = Number of Qualifying Tasks Completed After the Approved Due Time ÷ Number of Qualifying Tasks Due × 100

### Failed Check Percentage

Failed Check Percentage = Number of Completed Check Tasks With Failed Results ÷ Number of Completed Check Tasks × 100

### Corrective-Action Closure Rate

Corrective-Action Closure Rate = Number of Qualifying Corrective Actions Closed by the Approved Due Time ÷ Number of Qualifying Corrective Actions Due × 100

### Repeat Noncompliance Rate

Repeat Noncompliance Rate = Number of Qualifying Tasks Meeting the Approved Repeat-Noncompliance Definition ÷ Number of Qualifying Incomplete Tasks × 100

### Exception Rate

Exception Rate = Number of Qualifying Waived or Exception Tasks ÷ Number of Qualifying Assigned Tasks × 100

These are supplementary implementation options and are not part of the displayed source calculation unless explicitly adopted.

## Relationship to Training Compliance

Training Compliance measures whether employees satisfy approved training requirements.

Open/Close Compliance measures execution of assigned opening and closing tasks.

Training may support:

- correct task performance;
- evidence capture;
- equipment checks;
- food-safety checks;
- security procedures;
- cash controls;
- and issue escalation.

High Training Compliance does not guarantee high Open/Close Compliance because staffing, scheduling, checklist design, supervision, system access, workload, and accountability also matter.

Repeated checklist failures can identify areas requiring targeted training review.

## Relationship to Equipment Reliability

Equipment Reliability measures the share of approved equipment time not classified as outage time.

Open and closing checklists may include:

- equipment inspection;
- startup tests;
- shutdown procedures;
- cleaning;
- calibration;
- temperature checks;
- fault reporting;
- and preventive-maintenance observations.

Missed checklist tasks can delay failure detection or contribute to avoidable equipment problems.

An equipment failure can also prevent successful completion of an opening task.

The measures should distinguish task completion from equipment outcome.

## Relationship to Inventory Runouts

Inventory Runouts counts qualifying inventory-unavailability episodes.

Opening or closing checklists may include:

- inventory counts;
- replenishment checks;
- receiving review;
- transfer review;
- low-stock escalation;
- waste posting;
- and menu-availability updates.

Incomplete checklist work can contribute to delayed runout detection or inaccurate menu availability.

A runout does not by itself prove checklist noncompliance.

## Relationship to Inventory Usage Variance

Inventory Usage Variance compares theoretical usage with actual inventory depletion.

Open or closing checklist tasks may include:

- inventory counts;
- transfer entry;
- delivery verification;
- waste recording;
- recipe or production checks;
- and variance review.

Missed or improperly completed tasks can create inaccurate opening counts, closing counts, transfers, waste records, or other inputs used by Inventory Usage Variance.

## Relationship to Waste

Waste measures discarded, spoiled, damaged, expired, overproduced, or otherwise unusable inventory under its approved definition.

Opening and closing tasks may support:

- temperature control;
- date labeling;
- storage;
- rotation;
- cleaning;
- shutdown;
- production planning;
- and waste recording.

Checklist noncompliance can increase waste risk or leave waste unrecorded.

A completed checklist does not prove that waste was prevented or recorded accurately.

## Relationship to Time to Prepare

Time to Prepare may measure the duration required to prepare qualifying orders or products.

Incomplete opening work can increase preparation time through:

- missing mise en place;
- unavailable equipment;
- low inventory;
- unready stations;
- missing supplies;
- or unresolved system issues.

Incomplete closing work can create delays for the next opening period.

Open/Close Compliance does not directly measure production speed.

## Relationship to Customer Satisfaction

Customer Satisfaction measures customers’ reported perceptions of the dining experience.

Open or closing failures can affect satisfaction through:

- delayed opening;
- unavailable menu items;
- poor cleanliness;
- uncomfortable facilities;
- payment issues;
- longer waits;
- product-quality problems;
- or reduced service readiness.

Open/Close Compliance does not directly measure customer perception.

## Relationship to Order Accuracy by Channel

Order Accuracy by Channel measures complaint-associated order accuracy within approved channels.

Opening tasks may include:

- menu synchronization;
- printer checks;
- kitchen-display checks;
- payment checks;
- modifier review;
- delivery-platform activation;
- and station readiness.

Incomplete tasks can contribute to routing errors, unavailable items, incorrect substitutions, or missing order information.

The measures provide context for one another but are not interchangeable.

## Relationship to Table Turnover Rate

Table Turnover Rate may measure how frequently tables are reused during an operating period.

Incomplete opening or closing work can affect:

- dining-room readiness;
- cleaning supplies;
- point-of-sale availability;
- dishwashing capacity;
- staffing readiness;
- and payment processing.

These conditions may influence table turnover, but turnover also depends on demand, service model, meal duration, staffing, and customer behavior.

## Source Notes and Limitations

The source states that Open/Close Compliance tracks the number of steps that were not properly completed in the Open/Close checklist.

The source defines Open/Close Compliance as Total Tasks minus Incomplete Tasks, divided by Total Tasks.

It does not define:

- whether the result is shown as a decimal or percentage;
- whether multiplication by `100` is required;
- the checklist population;
- whether opening and closing are combined or separately reported;
- the checklist-instance grain;
- the task grain;
- what qualifies as Total Tasks;
- what qualifies as Completed Tasks;
- what qualifies as Incomplete Tasks;
- what constitutes proper completion;
- treatment of optional tasks;
- treatment of conditional tasks;
- treatment of informational tasks;
- treatment of not-applicable tasks;
- treatment of waived tasks;
- treatment of cancelled tasks;
- treatment of partial completion;
- treatment of late completion;
- due windows or grace periods;
- sequence requirements;
- evidence requirements;
- verification requirements;
- treatment of failed check outcomes;
- corrective-action treatment;
- reopened-task treatment;
- correction and backdating rules;
- task ownership or handoffs;
- repeated-task generation;
- opening-readiness criteria;
- closing-finalization criteria;
- critical-task treatment;
- task weighting;
- safety or regulatory task treatment;
- automated-versus-manual task treatment;
- bulk-completion controls;
- offline-completion treatment;
- system-outage fallback;
- duplicate-checklist or duplicate-task treatment;
- checklist and task versioning;
- location-configuration rules;
- treatment of new, temporarily closed, permanently closed, seasonal, or remodeled locations;
- reporting period;
- business-date, time-zone, daylight-saving, and cutoff rules;
- treatment of checklist instances spanning periods;
- late-arriving data and restatement;
- treatment of zero Total Tasks;
- location, brand, market, department, shift, daypart, channel, legal-entity, or ownership scope;
- aggregation across tasks, checklists, locations, or periods;
- rounding or decimal precision;
- source-system coverage requirements;
- evidence-retention requirements;
- audit requirements;
- reconciliation requirements;
- minimum data-quality requirements;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
