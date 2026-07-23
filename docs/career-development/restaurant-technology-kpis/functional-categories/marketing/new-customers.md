# New Customers

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: New Customers

## Faithful Source Transcription

### Description

The New Customers metric tracks the number of new customers gained over a fixed period of time.

### How Is It Calculated?

New Customers = Number of new customers over a fixed period of time

The source provides a counting statement rather than an arithmetic formula.

## Cleaned Operational Interpretation

### Definition

New Customers represents the number of qualifying customers whose approved first-customer event occurs during a fixed reporting period and who have no prior qualifying customer history within the approved historical lookback.

### Source-Aligned Measurement

New Customers = Count of Qualifying New Customers During the Fixed Reporting Period

The source does not define the event, history, or identity rules required to determine whether a customer is new.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as a customer;
2. what event establishes new-customer status;
3. the historical lookback period;
4. how customer identity is resolved and deduplicated across channels;
5. whether anonymous or unidentified customers can qualify;
6. the fixed reporting period; and
7. the included locations, brands, markets, service modes, and channels.

### Potential New-Customer Events

The following are implementation options rather than source requirements:

- Account creation
- Loyalty enrollment
- First identified visit
- First order
- First completed order
- First paid transaction
- First qualifying purchase
- First activity within a specific brand, location, market, or channel

The selected event should be documented and applied consistently.

### Operational Considerations

- Define the fixed reporting period.
- Define the historical lookback used to determine whether prior qualifying activity exists.
- Determine whether the lookback is lifetime, a fixed number of months or years, or another approved period.
- Define whether newness applies at the enterprise, brand, market, location, service-mode, or channel level.
- Establish customer-identity and deduplication rules across point-of-sale, loyalty, mobile, web, call-center, kiosk, reservation, delivery, payment, and third-party systems.
- Define treatment of anonymous, guest-checkout, cash, third-party, household, shared-account, and otherwise unidentified customers.
- Determine how one customer using multiple accounts, devices, payment methods, email addresses, phone numbers, or loyalty identifiers is counted.
- Determine how one account shared by multiple people is treated.
- Define whether account creation or enrollment without a completed transaction qualifies.
- Define whether a cancelled, voided, refunded, test, duplicate, fraudulent, employee, or zero-value transaction can establish new-customer status.
- Determine whether a customer who returns after a long inactive period is new, reactivated, or returning.
- Define treatment of acquired customer files, migrated accounts, merged brands, franchise transfers, and system conversions.
- Determine whether customers previously known through one brand or channel can be considered new to another.
- Define the timestamp used to assign the new-customer event to the reporting period.
- Use consistent time-zone and business-date rules.
- Prevent duplicate counting when multiple qualifying events occur during the same period.
- Reconcile new-customer counts with customer, loyalty, identity, order, payment, reservation, mobile, web, kiosk, call-center, and third-party records.
- Apply the same customer, identity, history, event, timing, and scope rules across comparison periods.
- Retain definitions, source records, identity matches, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Monitor customer acquisition volume over time.
- Compare new-customer growth across periods, campaigns, locations, brands, markets, service modes, and channels.
- Evaluate whether marketing, promotional, loyalty, and product initiatives correspond with changes in customer acquisition.
- Support acquisition planning, demand forecasting, budgeting, and market-development reviews.
- Provide the denominator for Customer Acquisition Cost.
- Compare new-customer acquisition with subsequent Customer Frequency, Recency, Customer Return Rate, and Customer Lifetime Value.
- Identify unusual increases or decreases requiring marketing, analytics, operational, or data-quality investigation.

## Interpretation Considerations

A higher New Customers result indicates that more qualifying customers met the approved new-customer definition during the reporting period. A lower result indicates fewer qualifying new customers.

The result may change materially based on the first-event definition, historical lookback, identity quality, anonymous activity, cross-brand scope, system migrations, and channel coverage.

An increase in new customers does not by itself demonstrate profitable acquisition, retention, incremental sales, or long-term value. Acquisition cost, subsequent behavior, margin, and Customer Lifetime Value provide additional context.

These interpretation statements are operational inferences and are not presented as verbatim source content.

## Relationship to Other Marketing KPIs

- Customer Acquisition Cost uses new customers as its denominator concept.
- Traffic may measure orders across channels rather than unique new customers.
- Mobile Engagement may identify activity among users who are new to mobile but not necessarily new to the restaurant.
- LTO Conversions may indicate whether Limited Time Offers contribute to qualifying new-customer activity.
- Customer Frequency and Recency provide context for post-acquisition behavior.
- Customer Return Rate indicates whether customers return after acquisition.
- Customer Lifetime Value provides longer-term economic context.
- Marketing ROI compares marketing return with marketing investment.

These relationships are interpretive comparisons. The source does not define them on the New Customers page.

## Source Notes and Limitations

The source defines New Customers as the number of new customers over a fixed period. It does not define:

- what qualifies as a customer;
- what event establishes new-customer status;
- the historical lookback period;
- enterprise, brand, market, location, service-mode, or channel scope;
- customer identity-resolution and deduplication rules;
- treatment of anonymous, guest-checkout, cash, household, shared-account, or third-party customers;
- treatment of customers with multiple accounts or identifiers;
- treatment of cancelled, voided, refunded, test, duplicate, fraudulent, employee, or zero-value transactions;
- treatment of reactivated customers;
- treatment of acquired, migrated, merged, or transferred customer records;
- timestamp, time-zone, or business-date rules;
- source-system requirements;
- reporting frequency; or
- an arithmetic calculation beyond counting new customers over time.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
