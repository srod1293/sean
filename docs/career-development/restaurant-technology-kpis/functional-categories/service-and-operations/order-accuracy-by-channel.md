# Order Accuracy by Channel

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Order Accuracy by Channel

## Faithful Source Transcription

### Description

This metric tracks customer complaints for incorrect orders. Rising trend may indicate need for additional training or fraudulent customer activity.

### How Is It Calculated?

Order Accuracy = (Total Number of Orders − Number of Wrong Order Complaints) ÷ Total Number of Orders

## Source Calculation Classification

The displayed formula calculates an order-accuracy ratio:

Order Accuracy Ratio = (Total Number of Orders − Number of Wrong Order Complaints) ÷ Total Number of Orders

To express the result as a percentage:

Order Accuracy Percentage = Order Accuracy Ratio × 100

The multiplication by `100` is not shown in the source formula.

The KPI title specifies “by Channel,” but the displayed formula does not explicitly show channel segmentation.

A channel-specific implementation would apply the same formula separately to each approved channel:

Order Accuracy Ratio for Channel = (Qualifying Orders in Channel − Qualifying Wrong-Order Complaints in Channel) ÷ Qualifying Orders in Channel

The formula treats wrong-order complaints as a proxy for inaccurate orders.

That interpretation requires:

- each complaint to be linked to a qualifying order;
- multiple complaints about the same order to be deduplicated or otherwise defined;
- complaint validity to be classified consistently;
- the order and complaint populations to use the same channel and reporting scope;
- and unreported order errors to be recognized as outside the directly observed complaint count.

The displayed formula does not directly measure every inaccurate order unless every inaccurate order generates exactly one qualifying complaint and every qualifying complaint represents one inaccurate order.

## Cleaned Operational Interpretation

### Definition

Order Accuracy by Channel represents the proportion of qualifying orders within each approved ordering or fulfillment channel that are not associated with a qualifying wrong-order complaint under the approved complaint-classification and order-linkage rules.

### Normalized Calculation

For each approved channel:

Order Accuracy Ratio by Channel = (Number of Qualifying Orders in Channel − Number of Qualifying Orders With at Least One Valid Wrong-Order Complaint in Channel) ÷ Number of Qualifying Orders in Channel

Order Accuracy Percentage by Channel = Order Accuracy Ratio by Channel × 100

This normalized calculation uses orders with at least one qualifying complaint rather than raw complaint records.

That distinction prevents one inaccurate order with several complaint records from being subtracted several times.

The source uses “Number of Wrong Order Complaints,” so raw complaint-count treatment is preserved in the faithful transcription. The order-level deduplicated formulation is an operational interpretation.

### Result Type

When every qualifying wrong-order complaint is associated with a qualifying order and each affected order is counted once:

- the ratio ordinarily ranges from `0` to `1`;
- the percentage ordinarily ranges from `0%` to `100%`;
- `100%` indicates that no qualifying orders are associated with a qualifying wrong-order complaint;
- `0%` indicates that every qualifying order is associated with at least one qualifying wrong-order complaint; and
- values below `0%` or above `100%` ordinarily indicate duplicate complaint counting, inconsistent populations, incorrect joins, incompatible aggregation, or another data-quality problem.

The source does not specify rounding or decimal precision.

### Complaint-Based Proxy

The source formula measures complaint-associated order accuracy rather than directly observed production accuracy.

A complaint-based proxy can differ from actual order accuracy because:

- some incorrect orders are never reported;
- some customers do not notice an error;
- some customers notice an error but do not complain;
- some complaints are submitted more than once;
- one complaint can refer to several errors in one order;
- one complaint can refer to several orders;
- some complaints are not valid;
- some complaints cannot be linked to an order;
- some complaints concern quality, timing, or service rather than correctness;
- and channel access can influence how easily customers submit complaints.

The KPI should therefore be labeled and interpreted consistently with the approved complaint-based methodology.

### Direct Accuracy Measurement Versus Complaint Proxy

A direct order-accuracy measure may be calculated from verified order outcomes:

Direct Order Accuracy Percentage = Number of Qualifying Orders Verified as Accurate ÷ Total Number of Qualifying Orders × 100

The source formula instead infers accuracy by subtracting wrong-order complaints from total orders.

These measures are not interchangeable.

A direct verification process may use:

- kitchen checks;
- expo checks;
- packaging audits;
- customer confirmation;
- digital item reconciliation;
- delivery-provider confirmation;
- mystery shopping;
- or another approved evidence source.

The source does not require direct verification.

### Channel Dimension

The implementation should define the channel used to segment the KPI.

Possible channels include:

- dine-in;
- counter service;
- drive-thru;
- walk-up;
- kiosk;
- first-party web ordering;
- first-party mobile ordering;
- phone ordering;
- curbside;
- pickup;
- first-party delivery;
- third-party delivery;
- catering;
- room service;
- bar service;
- marketplace ordering;
- and another approved channel.

Channel should be assigned using one authoritative rule.

Possible channel bases include:

- order-entry channel;
- sales channel;
- fulfillment channel;
- payment channel;
- delivery channel;
- guest-facing channel;
- or another approved classification.

These classifications can differ for the same order.

For example, an order may be placed through a first-party mobile application, fulfilled as curbside pickup, and paid through a digital wallet.

The KPI should disclose which channel dimension is used.

### Order Population

The denominator requires an approved definition of a qualifying order.

Possible qualifying orders include orders that are:

- submitted;
- accepted;
- completed;
- fulfilled;
- handed off;
- delivered;
- paid;
- settled;
- or another approved final status.

Possible exclusions include:

- cancelled orders;
- rejected orders;
- test orders;
- training orders;
- duplicate orders;
- employee meals;
- fraud;
- no-shows;
- abandoned carts;
- fully refunded orders;
- voided orders;
- failed payments;
- and noncustomer transactions.

The source does not define order-status rules.

The order population should use the same rules across channels and reporting periods.

### Wrong-Order Complaint Definition

A qualifying wrong-order complaint requires a controlled definition.

Possible wrong-order complaint types include:

- missing item;
- incorrect item;
- incorrect quantity;
- incorrect size;
- incorrect modifier;
- incorrect customization;
- wrong side;
- wrong beverage;
- wrong temperature request;
- incorrect allergy-related preparation;
- extra item charged but not received;
- item received but not ordered;
- wrong order delivered;
- order delivered to wrong customer;
- wrong packaging label;
- or another approved accuracy issue.

Possible nonaccuracy complaints include:

- slow service;
- late delivery;
- poor food quality;
- food temperature not caused by an order-entry error;
- rude service;
- damaged packaging;
- pricing dispute;
- payment issue;
- promotion issue;
- product unavailability;
- or another nonaccuracy category.

The implementation should not silently classify every complaint as a wrong-order complaint.

### Complaint Validity

The source states that a rising trend may indicate fraudulent customer activity.

The implementation should define complaint-validity statuses such as:

- valid;
- partially valid;
- unverified;
- duplicate;
- invalid;
- suspected fraud;
- confirmed fraud;
- customer misunderstanding;
- merchant-caused;
- delivery-provider-caused;
- platform-caused;
- system-caused;
- unresolved;
- or another approved status.

Possible numerator treatments include:

- include all submitted wrong-order complaints;
- include only validated complaints;
- include validated and unresolved complaints;
- exclude suspected fraud;
- exclude only confirmed fraud;
- report suspected fraud separately;
- or use another approved rule.

The source does not select a validity rule.

Excluding suspected fraud before investigation can overstate accuracy, while including confirmed fraudulent complaints can understate accuracy.

### Complaint-to-Order Linkage

A complaint should ordinarily be linked to the order it concerns.

Possible linkage identifiers include:

- order identifier;
- transaction identifier;
- check identifier;
- delivery-provider order identifier;
- customer-service case identifier;
- receipt number;
- payment identifier;
- customer account;
- timestamp and location match;
- or another approved key.

The implementation should define:

- the authoritative order identifier;
- cross-system identifier mappings;
- tolerance windows for timestamp matching;
- treatment of missing identifiers;
- treatment of one complaint linked to several orders;
- treatment of several complaints linked to one order;
- and treatment of complaints that cannot be linked reliably.

Unlinked complaints should not be silently assigned to a channel.

### Multiple Complaints for One Order

One inaccurate order can generate several complaint records.

Examples include:

- the customer contacts the restaurant and the delivery platform;
- the customer calls and later submits an online form;
- several members of one party report the same issue;
- the complaint is reopened;
- the complaint creates separate item-level cases;
- or the complaint is transferred between systems.

Possible treatments include:

- count one affected order once;
- count one complaint case once;
- count each complaint event;
- count each incorrect item;
- count each complaint category;
- or another approved method.

The source wording supports complaint counting, but raw complaint counting can produce a negative accuracy result when complaint records exceed orders.

An order-level deduplicated count is operationally safer when the KPI is intended to represent order accuracy.

### Multiple Errors Within One Order

One order may contain several distinct errors.

Possible approaches include:

- count the order once as inaccurate;
- count each inaccurate item;
- count each error category;
- apply severity weighting;
- or report order-level and item-level measures separately.

The source formula is order-based and does not weight multiple errors within one order.

### Complaints Covering Multiple Orders

A complaint may refer to several orders, such as:

- a catering order with several suborders;
- a recurring corporate order;
- a customer reporting repeated issues;
- a delivery batch;
- or a complaint submitted without a specific receipt.

The implementation should define whether the complaint is:

- allocated to each verified affected order;
- counted once against the complaint case;
- excluded from order-level accuracy;
- assigned through investigation;
- or reported separately.

### Unreported Errors

The source formula cannot directly observe incorrect orders that generate no complaint.

Unreported errors may occur because:

- the customer does not notice;
- the customer accepts the error;
- the customer lacks a complaint channel;
- the customer abandons the complaint;
- the issue is corrected before handoff;
- the employee remakes the order without a formal complaint;
- or the error is recorded internally rather than by the customer.

The KPI should not be described as complete production accuracy unless supporting verification demonstrates that interpretation.

### Internal Error Records

Restaurants may record errors through:

- remake logs;
- void reasons;
- comp reasons;
- refund reasons;
- kitchen incident logs;
- expo rejections;
- delivery exceptions;
- manager corrections;
- customer-service cases;
- or another operational record.

Possible approaches include:

- use only customer complaints, matching the source;
- combine customer complaints with internal verified errors;
- report internal errors separately;
- or use internal records for validation.

Combining internal and customer-reported errors changes the source methodology and should be disclosed.

### Fraudulent Customer Activity

The source identifies fraudulent customer activity as one possible explanation for a rising trend.

Potential fraud-related patterns may include:

- repeated unsupported complaints;
- duplicate refund requests;
- complaints across several channels for one order;
- claims inconsistent with fulfillment records;
- repeated claims linked to one identity, address, device, or payment method;
- coordinated abuse;
- or another approved fraud indicator.

A complaint should not be labeled fraudulent solely because it is frequent or difficult to verify.

The implementation should use an approved investigation and classification process.

Suspected fraud, confirmed fraud, and invalid complaints should be distinguishable.

### Root-Cause Classification

Wrong-order complaints may originate from different stages.

Possible root causes include:

- customer order-entry error;
- menu configuration;
- pricing or modifier configuration;
- point-of-sale entry;
- kitchen production;
- expo verification;
- packaging;
- labeling;
- handoff;
- drive-thru sequencing;
- delivery dispatch;
- delivery-provider handling;
- marketplace transmission;
- integration failure;
- inventory substitution;
- employee training;
- or another cause.

The source mentions additional training as one possible response, but a rising trend does not by itself establish that training is the root cause.

Root-cause classification should be based on supporting evidence.

### Responsibility Attribution

A wrong order may be attributable to:

- restaurant staff;
- customer input;
- first-party technology;
- third-party platform;
- delivery provider;
- integration middleware;
- menu-data synchronization;
- payment or order-routing system;
- or another party.

The implementation should define whether all complaints are included regardless of responsible party or whether accuracy is reported by responsibility category.

Channel comparisons can be misleading when one channel includes third-party fulfillment and another does not.

### Item Substitutions

An unavailable item may be substituted with customer approval or without approval.

Possible treatments include:

- approved substitution counts as accurate;
- unapproved substitution counts as inaccurate;
- all substitutions are reported separately;
- or another approved rule.

The source does not define substitution treatment.

### Customizations and Modifiers

Order accuracy should define treatment of:

- additions;
- removals;
- allergen instructions;
- doneness requests;
- preparation methods;
- portion sizes;
- sauces;
- sides;
- beverage selections;
- packaging instructions;
- and delivery instructions.

A missing or incorrect modifier may be treated as an order error even when the base item is correct.

The source does not define modifier-level rules.

### Order Changes After Submission

Customers or employees may change an order after initial submission.

The implementation should define whether accuracy is measured against:

- the original order;
- the final accepted order;
- the final kitchen ticket;
- the final customer-confirmed order;
- the paid order;
- or another approved version.

Version history should distinguish:

- customer-requested changes;
- employee corrections;
- system substitutions;
- cancelled items;
- and post-payment adjustments.

### Partial Fulfillment

An order may be partially fulfilled.

Possible treatments include:

- count the order as inaccurate;
- count only the affected item;
- exclude incomplete orders;
- count the order after final resolution;
- or another approved rule.

The source does not define partial-fulfillment treatment.

### Remakes, Refunds, and Credits

A wrong-order complaint may result in:

- remake;
- replacement;
- refund;
- partial refund;
- credit;
- loyalty award;
- discount;
- apology only;
- no action;
- or another resolution.

Resolution does not change whether the original order was accurate.

The implementation should not automatically remove a complaint because the issue was resolved.

Resolution measures should be reported separately.

### Complaint Timing

Complaints may be submitted:

- before handoff;
- at handoff;
- during the visit;
- after departure;
- after delivery;
- several days later;
- or after the reporting period closes.

The implementation should define whether a complaint is attributed to:

- order date;
- fulfillment date;
- complaint date;
- resolution date;
- business date;
- or another approved period.

Order-date attribution generally aligns the complaint with the denominator order population, but the source does not specify a timing rule.

### Late-Arriving Complaints

Complaints can arrive after an order-accuracy report is produced.

Possible policies include:

- restate prior periods;
- freeze historical results;
- use a complaint-lag window;
- report preliminary and final values;
- or use another approved method.

The source does not define late-arriving complaint treatment.

### Cross-Channel Complaints

A customer may place an order through one channel and complain through another.

For example:

- a third-party delivery order may generate a restaurant phone complaint;
- a drive-thru order may generate an app complaint;
- a dine-in order may generate an email complaint;
- or a first-party order may be escalated through social media.

The KPI should assign the complaint to the order’s approved channel dimension, not necessarily the complaint-submission channel, unless the report intentionally measures complaint channel.

### Channel Taxonomy Changes

Channel definitions can change over time because of:

- new mobile applications;
- marketplace migrations;
- curbside launches;
- kiosk deployment;
- delivery-provider changes;
- channel consolidation;
- point-of-sale configuration changes;
- or another operating change.

The implementation should maintain effective-dated channel mappings.

Historical comparisons should use consistent mappings or disclose reclassification.

### Order and Complaint Scope Alignment

For a meaningful result, orders and complaints should use the same:

- reporting period;
- location scope;
- brand scope;
- channel definition;
- service mode;
- order-status rules;
- ownership scope;
- time-zone rules;
- and data cutoff.

Complaints linked to orders outside the denominator population should not be subtracted from the denominator unless explicitly intended.

### Zero-Order Denominator

If a channel has no qualifying orders, the displayed calculation is undefined.

The implementation should not report `0%` as though every order was inaccurate when no orders existed.

Possible outputs include:

- not applicable;
- no qualifying orders;
- null;
- suppressed;
- or another approved status.

### Small-Sample Considerations

A channel with few orders can show large percentage changes from one complaint.

Possible reporting controls include:

- minimum order count;
- minimum complaint count;
- confidence or stability flags;
- rolling periods;
- suppression of very small samples;
- or another approved rule.

The source does not define minimum-volume rules.

### Aggregation Considerations

Order Accuracy by Channel can be aggregated in different ways.

#### Ratio of Totals

Aggregate Order Accuracy = (Total Qualifying Orders − Total Qualifying Complaint-Affected Orders) ÷ Total Qualifying Orders

This approach weights channels, locations, or periods by order volume.

#### Average of Group Accuracy Rates

Average Order Accuracy = Sum of Group Order Accuracy Ratios ÷ Number of Included Groups

This approach gives each included group equal weight regardless of order volume.

These methods can produce different results.

The source does not define enterprise aggregation.

### Operational Considerations

- Maintain approved order, item, complaint, case, customer, transaction, location, brand, channel, service-mode, and responsibility identifiers.
- Define the authoritative order identifier.
- Define the authoritative complaint identifier.
- Define the channel dimension used for reporting.
- Maintain effective-dated channel mappings.
- Define qualifying order statuses.
- Define qualifying wrong-order complaint categories.
- Distinguish accuracy complaints from quality, timing, service, pricing, and payment complaints.
- Define complaint-validity statuses.
- Define treatment of suspected and confirmed fraud.
- Define complaint-to-order linkage rules.
- Define treatment of unlinked complaints.
- Prevent duplicate complaint counting across restaurant, call-center, social, delivery-platform, marketplace, and customer-service systems.
- Define whether one affected order is counted once or whether raw complaint records are counted.
- Define treatment of several errors within one order.
- Define treatment of complaints covering several orders.
- Define treatment of internal errors, remakes, voids, comps, and refunds.
- Define whether approved substitutions count as accurate.
- Define modifier and customization accuracy rules.
- Define the order version used as the accuracy standard.
- Define treatment of partial fulfillment, split orders, merged orders, cancelled items, and post-submission changes.
- Define responsibility attribution among restaurant, customer, technology, marketplace, and delivery provider.
- Define complaint timing and period attribution.
- Define treatment of late-arriving complaints and historical restatement.
- Define treatment of cancelled, rejected, duplicate, test, training, employee, fraud, no-show, voided, failed-payment, and fully refunded orders.
- Align order and complaint populations by location, brand, channel, service mode, time period, business date, time zone, and data cutoff.
- Prevent division by zero when a channel has no qualifying orders.
- Flag values below `0%` or above `100%`.
- Define minimum order counts for detailed channel reporting.
- Define whether aggregation uses a ratio of totals, average of rates, or another approved method.
- Reconcile order counts with point-of-sale, order-management, payment, kitchen, delivery, marketplace, and accounting records.
- Reconcile complaint counts with customer-service, refund, remake, delivery-provider, social, and fraud-management records.
- Monitor complaint-capture coverage and changes in complaint access by channel.
- Apply the same order, complaint, validity, fraud, linkage, channel, timing, status, and aggregation rules across comparison periods.
- Retain complaint definitions, channel mappings, validity decisions, fraud classifications, linkages, exclusions, overrides, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure complaint-based order accuracy within each approved channel.
- Compare order accuracy across periods, locations, brands, channels, and service modes.
- Identify channels with unusually high wrong-order complaint rates.
- Support training, menu, point-of-sale, kitchen, packaging, handoff, delivery, and integration review.
- Distinguish restaurant-caused issues from customer-entry, platform, integration, and delivery-provider issues.
- Evaluate whether process, staffing, menu, technology, packaging, labeling, or channel changes correspond with accuracy changes.
- Identify repeated complaint patterns requiring fraud review.
- Provide context for Customer Retention, Customer Satisfaction, Training Compliance, Server Errors Per Guest, Time to Prepare, and Inventory Runouts.
- Support reconciliation among point-of-sale, order-management, kitchen, delivery, marketplace, customer-service, refund, and fraud systems.
- Identify changes requiring operations, training, technology, delivery, customer-experience, fraud, integration, or data-quality review.

## Interpretation Considerations

A higher Order Accuracy result indicates that a larger proportion of qualifying orders are not associated with a qualifying wrong-order complaint under the approved rules.

A lower result indicates that a larger proportion are associated with a qualifying wrong-order complaint.

The result may change because of:

- actual order-entry or fulfillment accuracy;
- customer complaint behavior;
- complaint-channel accessibility;
- employee training;
- staffing;
- menu complexity;
- modifier complexity;
- inventory substitutions;
- packaging;
- labeling;
- handoff;
- delivery-provider performance;
- marketplace transmission;
- integration quality;
- channel mix;
- order mix;
- fraud;
- complaint validation;
- deduplication;
- reporting lag;
- source-system coverage;
- and data quality.

A rising wrong-order complaint trend may indicate a training need or fraudulent customer activity, as stated by the source, but it may also reflect process, technology, integration, inventory, packaging, delivery, or complaint-capture changes.

A high result does not prove that every order was accurate because unreported errors may exist.

A low result does not by itself prove restaurant-employee error because responsibility may lie with customers, systems, marketplaces, or delivery providers.

Channel comparisons should account for differences in identity, complaint access, fulfillment responsibility, and order complexity.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Wrong-Order Complaint Rate

Wrong-Order Complaint Rate = Number of Qualifying Complaint-Affected Orders ÷ Total Qualifying Orders × 100

When the same population and rules are used:

Order Accuracy Percentage = 100% − Wrong-Order Complaint Rate

### Valid Complaint Rate

Valid Complaint Rate = Number of Orders With at Least One Valid Wrong-Order Complaint ÷ Total Qualifying Orders × 100

### Suspected Fraud Complaint Rate

Suspected Fraud Complaint Rate = Number of Qualifying Suspected-Fraud Wrong-Order Complaints ÷ Total Qualifying Orders × 100

### Confirmed Fraud Complaint Rate

Confirmed Fraud Complaint Rate = Number of Qualifying Confirmed-Fraud Wrong-Order Complaints ÷ Total Qualifying Orders × 100

### Directly Verified Order Accuracy

Directly Verified Order Accuracy = Number of Audited Orders Verified as Accurate ÷ Total Audited Orders × 100

### Item Accuracy Percentage

Item Accuracy Percentage = Number of Qualifying Items Verified as Accurate ÷ Total Qualifying Items × 100

### Complaint Linkage Rate

Complaint Linkage Rate = Number of Qualifying Wrong-Order Complaints Linked to a Qualifying Order ÷ Total Qualifying Wrong-Order Complaints × 100

These are supplementary implementation options and are not part of the displayed source formula.

## Relationship to Customer Retention

Customer Retention measures whether beginning-period customers remain active or otherwise retained.

Order Accuracy by Channel measures complaint-based accuracy within an order population.

Incorrect orders may influence future customer behavior, but retention also depends on price, product, convenience, service recovery, location, need, and visit cadence.

The source does not define a causal relationship or combined formula.

## Relationship to Customer Satisfaction

Customer Satisfaction may measure survey responses, ratings, complaints, or another approved customer-perception measure.

Wrong-order complaints can affect satisfaction, but complaint-based accuracy and satisfaction are not interchangeable.

A customer may receive an incorrect order and remain satisfied after effective recovery, while an accurate order may still produce low satisfaction for other reasons.

## Relationship to Training Compliance

Training Compliance measures whether employees satisfy approved training and operational requirements.

The source identifies additional training as one possible response to a rising wrong-order complaint trend.

Training may influence order accuracy, but compliance does not prove correct execution, and accuracy issues may originate in systems, integrations, inventory, packaging, or delivery.

## Relationship to Server Errors Per Guest

Server Errors Per Guest measures qualifying service errors relative to guests served.

Order Accuracy by Channel measures complaint-associated order accuracy relative to orders.

A server error may cause an inaccurate order, but some order errors occur without a server, and some server errors do not affect order accuracy.

The measures may overlap but should not be treated as interchangeable.

## Relationship to Time to Prepare

Time to Prepare may measure production duration.

Long preparation time can create operational pressure that contributes to errors, while rushed preparation can also affect accuracy.

The source does not define a direct calculation relationship.

## Relationship to Inventory Runouts

Inventory Runouts may measure unavailable inventory or menu items.

Runouts can lead to substitutions, cancelled items, menu mismatches, or unapproved replacements that generate wrong-order complaints.

Order-accuracy reporting should distinguish approved substitutions from inaccurate fulfillment.

## Source Notes and Limitations

The source defines Order Accuracy as Total Number of Orders minus Number of Wrong Order Complaints, divided by Total Number of Orders, and states that the metric tracks customer complaints for incorrect orders. It also states that a rising trend may indicate a need for additional training or fraudulent customer activity.

It does not define:

- whether the result is a ratio or percentage;
- whether multiplication by `100` is required;
- how “by Channel” is applied;
- the authoritative channel dimension;
- channel categories or mappings;
- what qualifies as an order;
- qualifying order statuses;
- what qualifies as a wrong-order complaint;
- whether the numerator uses complaint records or complaint-affected orders;
- how several complaints for one order are treated;
- how one complaint covering several orders is treated;
- how several errors within one order are treated;
- complaint-to-order linkage rules;
- treatment of unlinked complaints;
- complaint-validity rules;
- treatment of suspected and confirmed fraud;
- treatment of unreported errors;
- treatment of internal remakes, voids, refunds, comps, and error records;
- responsibility attribution among restaurant, customer, technology, marketplace, and delivery provider;
- treatment of substitutions, customizations, modifiers, and order changes;
- treatment of partial fulfillment;
- treatment of cancelled, rejected, duplicate, test, training, employee, fraudulent, no-show, voided, failed-payment, and refunded orders;
- complaint timing and reporting-period attribution;
- late-arriving complaints and restatement;
- treatment of a zero-order denominator;
- minimum order-count thresholds;
- aggregation across locations, brands, channels, or service modes;
- the reporting period;
- location, brand, channel, service-mode, or ownership scope;
- source-system requirements;
- complaint-capture coverage requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
