# Traffic

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Independent — From Survival to Stability
- Source Label: Independent Level Marketing KPI
- KPI: Traffic

## Faithful Source Transcription

### Description

Traffic refers to the number of customer that do business with the restaurant across all channels over a period of time.

### How Is It Calculated?

Traffic = Total number of orders across all channels over a give period of time

The source description refers to the number of customers, while the calculation counts orders. The source does not reconcile this difference. The phrase “over a give period of time” is preserved above and normalized to “over a given period of time” below.

## Cleaned Operational Interpretation

### Source-Aligned Meaning

The source uses Traffic to describe customer activity across all restaurant channels during a defined period.

### Source Formula, Normalized for Grammar

Traffic = Total Number of Included Orders Across All Channels During a Given Reporting Period

This calculation measures order volume. It does not necessarily measure the number of unique customers described in the source definition because one customer may place multiple orders and some orders may not be associated with an identified customer.

### Required Definition Decision

Before implementation, document whether Traffic means:

1. **Order Traffic** — the number of included orders across all channels; or
2. **Customer Traffic** — the number of qualifying customers, preferably distinct customers, who transact across included channels.

The source formula supports Order Traffic. The source description suggests Customer Traffic. The source does not identify which interpretation takes precedence.

### Operational Considerations

- Define the reporting period.
- Define all included ordering and service channels.
- Define which order statuses qualify for inclusion.
- Determine whether cancelled, voided, refunded, test, duplicate, and zero-value orders are included or excluded.
- Establish rules for identifying and deduplicating customers when customer count is used.
- Define how anonymous, guest-checkout, cash, third-party, and otherwise unidentified transactions are handled.
- Determine whether multiple orders from one customer count once or multiple times.
- Use consistent location, brand, service-mode, and channel scope.
- Define the transaction timestamp used to assign activity to the reporting period.
- Reconcile order counts with point-of-sale, order-management, e-commerce, mobile, call-center, kiosk, and third-party channel records.
- Reconcile identified-customer counts with customer, loyalty, and identity records when applicable.
- Apply consistent inclusion, identity, timing, and deduplication rules across comparison periods.
- Retain calculation definitions and changes for auditability and trend interpretation.

## Potential Uses

- Monitor order activity across restaurant channels.
- Compare traffic trends across periods, locations, service modes, and channels.
- Evaluate whether marketing activity is associated with changes in order volume.
- Identify channel growth, decline, or shifts in customer behavior.
- Support demand forecasting, staffing, production, and channel planning.
- Provide context for conversion, average-order-value, customer-frequency, and acquisition metrics.
- Investigate unusual differences between customer counts and order counts.

## Relationship to Other KPIs

- Average Order Value measures revenue per included order.
- New Customers may focus on first-time identified customers rather than total orders.
- Customer Frequency may measure how often identified customers transact.
- Customer Acquisition Cost may compare acquisition spending with new-customer results.

These relationships are interpretive comparisons. The source does not define them on the Traffic page.

## Source Notes and Limitations

The source does not define:

- whether Traffic is an order count or customer count;
- whether customers must be unique;
- included channels;
- qualifying order or transaction statuses;
- treatment of anonymous, unidentified, third-party, cancelled, voided, refunded, test, duplicate, or zero-value orders;
- identity-resolution and deduplication rules;
- location, brand, or service-mode scope;
- source-system requirements;
- reporting frequency; or
- how the description and formula should be reconciled.

The operational and relationship guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
