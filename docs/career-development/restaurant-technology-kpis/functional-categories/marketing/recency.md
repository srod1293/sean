# Recency

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: Recency

## Faithful Source Transcription

### Description

Recency measures how much time typically passes between customer visits.

### How Is It Calculated?

Recency = Average number of days between visits

## Cleaned Operational Interpretation

### Definition

Recency represents the typical elapsed time, measured in days, between qualifying visits by identified customers.

### Normalized Calculation

Recency = Average Number of Days Between Consecutive Qualifying Customer Visits

A basic implementation would:

1. identify qualifying visits for each customer;
2. order each customer’s visits chronologically;
3. calculate the number of days between consecutive visits; and
4. average the resulting visit intervals.

This procedure is an implementation interpretation. The source provides only the high-level statement “Average number of days between visits.”

### Operational Considerations

- Define what qualifies as a customer visit.
- Determine whether a visit requires an order, completed transaction, loyalty interaction, reservation, check-in, or another approved event.
- Establish customer-identity and deduplication rules across all included channels.
- Define treatment of anonymous, guest-checkout, cash, third-party, and otherwise unidentified visits.
- Determine whether visits across different locations, brands, service modes, and channels are combined.
- Define which visit or transaction statuses qualify for inclusion.
- Exclude or document treatment of cancelled, voided, refunded, test, duplicate, and zero-value transactions.
- Define the timestamp used to establish the visit date.
- Use consistent time-zone and business-date rules.
- Determine how multiple qualifying visits by the same customer on the same day are treated.
- Define how customers with only one recorded visit are handled because they do not produce a between-visit interval.
- Define the observation window and minimum customer-history requirements.
- Determine whether the calculation averages all visit intervals equally or first calculates a customer-level average.
- Document whether the arithmetic mean, median, or another summary is used; the source states “average” without further definition.
- Reconcile visit records with point-of-sale, order-management, loyalty, customer, reservation, mobile, web, call-center, kiosk, and third-party records.
- Apply the same identity, visit, timing, and averaging rules across comparison periods.
- Retain calculation definitions and changes for auditability and trend interpretation.

## Potential Uses

- Monitor how frequently customers tend to return.
- Compare return timing across periods, locations, channels, service modes, and customer segments.
- Identify customers or segments whose visit intervals are increasing.
- Support retention, loyalty, re-engagement, and promotional planning.
- Evaluate whether marketing activity is associated with shorter or longer intervals between visits.
- Provide context for Customer Frequency, Customer Return Rate, and Customer Lifetime Value.
- Investigate differences in repeat-visit behavior across customer groups.

## Interpretation Considerations

A lower Recency value indicates fewer days between qualifying visits, while a higher value indicates more days between visits.

Recency alone does not explain why visit intervals change. Seasonality, restaurant availability, customer identification quality, channel shifts, promotions, location changes, and observation-window differences may affect the result.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Customer Frequency

Recency focuses on elapsed time between visits. Customer Frequency may focus on how many visits occur during a defined period.

The two measures are related but are not necessarily interchangeable. The source does not define their exact relationship or calculation alignment.

## Source Notes and Limitations

The source defines Recency as the average number of days between visits. It does not define:

- what qualifies as a visit;
- whether customers must be identified;
- customer identity-resolution and deduplication rules;
- included locations, brands, service modes, or channels;
- qualifying visit or transaction statuses;
- treatment of same-day repeat visits;
- treatment of customers with only one visit;
- the observation window;
- customer-history requirements;
- whether intervals or customer-level averages are weighted equally;
- whether “average” means arithmetic mean, median, or another summary;
- timestamp, time-zone, or business-date rules;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
