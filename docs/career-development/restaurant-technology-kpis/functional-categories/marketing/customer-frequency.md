# Customer Frequency

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: Customer Frequency

## Faithful Source Transcription

### Description

The Customer Frequency metric focuses on how frequently a customer may visit a restaurant over a given period of time. Rising values may indicate Increase loyalty. Unexpected decreases In value may Indicate a poor customer experience, competitive pressures, or loss of mindshare.

### How Is It Calculated?

Customer Frequency = Total Number Of Customer Visits ÷ Total Number of Unique Customers Over a Fixed Period of Time

The source capitalization in “Increase,” “In,” “Indicate,” and “Of” is preserved above and normalized below.

## Cleaned Operational Interpretation

### Definition

Customer Frequency represents the average number of qualifying customer visits per unique qualifying customer during a fixed reporting period.

### Normalized Calculation

Customer Frequency = Total Number of Qualifying Customer Visits During the Fixed Reporting Period ÷ Total Number of Unique Qualifying Customers During the Same Reporting Period

The source explicitly places the denominator within a fixed period. The normalized calculation applies that same period to both numerator and denominator so that the values are aligned.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as a customer visit;
2. what qualifies as a unique customer;
3. how customer identity is resolved and deduplicated across channels;
4. whether anonymous or unidentified visits are included;
5. how multiple visits by one customer on the same day are treated;
6. the fixed reporting period; and
7. the included locations, brands, service modes, and channels.

### Operational Considerations

- Define whether a visit requires an order, completed transaction, loyalty interaction, reservation, check-in, or another approved event.
- Define which visit or transaction statuses qualify for inclusion.
- Determine whether cancelled, voided, refunded, test, duplicate, fraudulent, employee, and zero-value transactions are included or excluded.
- Establish customer-identity and deduplication rules across point-of-sale, loyalty, mobile, web, call-center, kiosk, reservation, delivery, and third-party systems.
- Define treatment of anonymous, guest-checkout, cash, shared-account, household, and otherwise unidentified customers.
- Determine whether one customer using multiple accounts or identifiers is counted once or multiple times.
- Determine whether one account used by multiple people is treated as one customer or multiple customers.
- Define how multiple qualifying visits by the same customer on the same day are counted.
- Define whether visits across different locations, brands, service modes, and channels are combined.
- Use the same fixed reporting period for customer visits and unique customers.
- Define the timestamp used to assign a visit to the reporting period.
- Use consistent time-zone and business-date rules.
- Prevent division by zero when no qualifying unique customers are recorded.
- Reconcile visit counts with point-of-sale, order-management, reservation, loyalty, mobile, web, kiosk, call-center, and third-party records.
- Reconcile unique-customer counts with customer, loyalty, identity, and consent-management records where applicable.
- Apply the same visit, identity, timing, deduplication, and scope rules across comparison periods.
- Retain calculation definitions and methodology changes for auditability and trend interpretation.

## Potential Uses

- Monitor how often included customers visit during a defined period.
- Compare visit frequency across periods, locations, brands, channels, service modes, and customer segments.
- Support loyalty, retention, re-engagement, and promotional planning.
- Identify customer groups whose visit frequency is increasing or declining.
- Evaluate whether marketing or loyalty activity corresponds with changes in repeat visits.
- Provide context for Recency, Customer Return Rate, Customer Lifetime Value, and New Customers.
- Support demand forecasting and customer-behavior analysis.
- Investigate unexpected changes in repeat-visit behavior.

## Interpretation Considerations

A higher Customer Frequency value indicates more qualifying visits per included unique customer during the reporting period. A lower value indicates fewer visits per included unique customer.

The source states that rising values may indicate increased loyalty and that unexpected decreases may indicate poor customer experience, competitive pressures, or loss of mindshare.

Those explanations are possible interpretations rather than proof of causation. Frequency may also be affected by seasonality, promotions, restaurant availability, channel shifts, customer-identification quality, reporting-period length, and changes in the included customer population.

## Relationship to Recency

Customer Frequency measures the average number of visits per unique customer during a fixed period.

Recency measures the average number of days between visits.

The KPIs are related but not interchangeable. A customer population can have the same frequency with different spacing between visits, and the source does not define how the two metrics should be mathematically aligned.

## Relationship to Traffic

The source formula for Traffic counts orders across channels, while Customer Frequency divides customer visits by unique customers.

Differences between orders, visits, and unique customers should be formally defined before Traffic and Customer Frequency are compared.

## Source Notes and Limitations

The source defines Customer Frequency as total customer visits divided by unique customers over a fixed period. It does not define:

- what qualifies as a customer visit;
- what qualifies as a unique customer;
- whether a visit requires a completed transaction;
- customer identity-resolution and deduplication rules;
- treatment of anonymous, guest-checkout, cash, shared-account, or household activity;
- treatment of multiple same-day visits;
- treatment of cancelled, voided, refunded, test, duplicate, fraudulent, employee, or zero-value transactions;
- included locations, brands, service modes, or channels;
- the reporting-period duration;
- timestamp, time-zone, or business-date rules;
- source-system requirements;
- reporting frequency; or
- whether changes in the KPI can be causally attributed to loyalty, customer experience, competitive pressure, or mindshare.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
