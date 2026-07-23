# Customer Lifetime Value

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Marketing KPI
- KPI: Customer Lifetime Value

## Faithful Source Transcription

### Description

The Customer Lifetime Value Is the total net revenue a restaurant makes from a given customer.

### How Is It Calculated?

Customer Lifetime Value = (Avg. Spend Per Month × Gross Margin) ÷ Monthly Customer Churn Rate

The source capitalization in “Is” is preserved above and normalized below.

## Cleaned Operational Interpretation

### Definition

Customer Lifetime Value represents the estimated value associated with a qualifying customer under the source formula, using average monthly spend, gross margin, and monthly customer churn rate.

### Normalized Calculation

Customer Lifetime Value = (Average Spend per Customer per Month × Gross Margin) ÷ Monthly Customer Churn Rate

The source does not define whether Gross Margin and Monthly Customer Churn Rate should be entered as decimal ratios, percentages, or other values.

### Source Terminology Difference

The source description calls Customer Lifetime Value “total net revenue,” while the formula applies Gross Margin.

Those concepts are not automatically equivalent:

- revenue represents sales value;
- margin generally adjusts sales for some level of cost; and
- net revenue may have a separate organizational definition.

The source does not explain how these terms should be reconciled. The implemented KPI should therefore retain an approved business definition stating whether the result represents revenue, gross-profit contribution, margin-adjusted value, or another measure.

### Unit Compatibility Requirement

For the formula to produce a monetary result:

- Average Spend per Month should be expressed as currency per customer per month;
- Gross Margin should be a dimensionless ratio, such as a decimal representation; and
- Monthly Customer Churn Rate should be a dimensionless monthly ratio.

This is a mathematical interpretation of the displayed formula. The source does not explicitly define these units.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as a customer;
2. what qualifies as an active customer;
3. what qualifies as a churned customer;
4. how Average Spend per Month is calculated;
5. whether spend uses Gross Sales, Net Sales, collected revenue, or another measure;
6. how Gross Margin is defined and represented;
7. how Monthly Customer Churn Rate is calculated;
8. the observation and reporting periods;
9. how customer identity is resolved and deduplicated across channels; and
10. whether the result represents revenue, margin-adjusted value, or another approved concept.

### Possible Average-Spend Calculation

One implementation approach could define:

Average Spend per Customer per Month = Included Customer Sales During the Observation Period ÷ Included Customer-Months During the Same Period

This is an implementation option rather than a source requirement. The source does not provide a separate calculation for Average Spend per Month.

### Possible Monthly-Churn Calculation

One implementation approach could define:

Monthly Customer Churn Rate = Number of Qualifying Customers Classified as Churned During the Month ÷ Number of Qualifying Active Customers Eligible to Churn

This is an implementation option rather than a source requirement. The source does not define churn, the eligible population, or the point in time at which active customers are counted.

### Operational Considerations

- Define the customer population included in the KPI.
- Establish customer-identity and deduplication rules across point-of-sale, loyalty, mobile, web, call-center, kiosk, reservation, delivery, payment, and third-party systems.
- Define treatment of anonymous, guest-checkout, cash, household, shared-account, and otherwise unidentified customers.
- Determine how one customer using multiple accounts, devices, payment methods, email addresses, phone numbers, or loyalty identifiers is counted.
- Determine how one account used by multiple people is treated.
- Define the observation period used to calculate spend, margin, and churn.
- Determine whether Average Spend per Month is calculated for each customer, customer segment, cohort, location, brand, market, or enterprise population.
- Define the included sales measure and treatment of discounts, promotions, loyalty value, refunds, chargebacks, cancellations, voids, taxes, tips, fees, and surcharges.
- Define whether Average Spend includes only completed qualifying transactions.
- Define the Gross Margin measure and which costs are included.
- Determine whether Gross Margin is calculated at the customer, order, item, location, brand, segment, or enterprise level.
- Use Gross Margin and churn values expressed consistently as decimal ratios or percentages and document the selected representation.
- Define the inactivity threshold or other event that establishes churn.
- Determine whether churn can be observed directly or must be inferred from the absence of activity.
- Define whether a churned customer can later be reactivated.
- Determine whether reactivated customers retain their prior history or begin a new customer lifecycle.
- Define treatment of customers whose history is incomplete because of system migrations, acquisitions, franchise transfers, or unavailable channels.
- Use consistent time-zone and business-date rules.
- Prevent division by zero when Monthly Customer Churn Rate is zero.
- Establish a documented rule for very low churn rates, which can produce unusually large values under the source formula.
- Use consistent currency and foreign-exchange rules.
- Determine whether inflation, pricing changes, store openings, closures, remodels, seasonality, and other structural changes require adjustment.
- Reconcile customer sales with point-of-sale, order-management, payment, loyalty, and financial records.
- Reconcile Gross Margin inputs with approved financial and cost records.
- Reconcile active-customer and churn counts with customer, identity, loyalty, and transaction records.
- Apply the same customer, spend, margin, churn, timing, and scope rules across comparison periods.
- Retain calculation definitions, source data, identity matches, financial mappings, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Estimate customer value under the source formula.
- Compare customer value across cohorts, segments, locations, brands, markets, acquisition channels, and periods.
- Support customer-acquisition, retention, loyalty, re-engagement, and marketing-investment decisions.
- Compare estimated customer value with Customer Acquisition Cost.
- Evaluate whether higher-value customer groups have different frequency, recency, return-rate, loyalty, or channel behavior.
- Support segmentation, campaign prioritization, and long-term customer-strategy reviews.
- Identify unexpected changes requiring marketing, finance, customer, analytics, or data-quality investigation.

## Interpretation Considerations

Under the source formula:

- higher Average Spend per Month increases Customer Lifetime Value;
- higher Gross Margin increases Customer Lifetime Value; and
- higher Monthly Customer Churn Rate decreases Customer Lifetime Value.

These are direct mathematical implications of the source formula.

The result may change materially based on customer identity, observation period, spend definition, margin methodology, churn definition, customer-segment mix, reporting scope, and data completeness.

The source formula is an estimate based on summarized inputs. It does not directly observe all future customer transactions, future margin, changes in customer behavior, discounting of future value, acquisition cost, retention cost, or uncertainty.

A higher Customer Lifetime Value does not by itself demonstrate that a customer or segment is profitable after all acquisition, service, loyalty, fulfillment, marketing, and overhead costs.

These interpretation statements beyond the displayed formula are operational inferences and are not presented as verbatim source content.

## Relationship to Customer Acquisition Cost

Customer Acquisition Cost measures included marketing cost per qualifying new customer.

Customer Lifetime Value estimates value associated with a customer under the source formula.

Comparing the measures may provide acquisition-economics context, but the source does not define a required ratio, target, payback period, or decision threshold.

## Relationship to Customer Return Rate

Customer Return Rate measures the proportion of customers who qualify as returning.

Customer Lifetime Value uses Monthly Customer Churn Rate rather than Return Rate.

Return and churn may be related, but they are not automatically complements unless the customer populations, periods, and definitions are aligned.

## Relationship to Customer Frequency and Recency

Customer Frequency measures visits per unique customer during a fixed period.

Recency measures elapsed time between qualifying visits.

Both may help explain customer behavior associated with lifetime value, but neither appears directly in the displayed source formula.

## Relationship to Loyalty Participation

Loyalty Participation measures the proportion of customers meeting the approved loyalty-customer definition.

Customer Lifetime Value may be compared across loyalty and non-loyalty groups, but loyalty participation alone does not establish higher value or profitability.

## Source Notes and Limitations

The source defines Customer Lifetime Value as total net revenue from a given customer and calculates it as Average Spend per Month multiplied by Gross Margin, divided by Monthly Customer Churn Rate. It does not define:

- what qualifies as a customer;
- what qualifies as an active or churned customer;
- whether churn is observed or inferred;
- the churn inactivity threshold;
- the Average Spend per Month calculation;
- the included sales measure;
- Gross Margin composition or calculation;
- whether Gross Margin and churn are percentages or decimal ratios;
- customer identity-resolution and deduplication rules;
- treatment of anonymous, guest-checkout, household, shared-account, or third-party customers;
- treatment of discounts, promotions, loyalty value, refunds, taxes, tips, fees, or surcharges;
- treatment of reactivated customers;
- observation and reporting periods;
- location, brand, market, channel, service-mode, or customer-segment scope;
- currency, foreign-exchange, inflation, or price-change treatment;
- treatment of a zero or very low churn rate;
- future-value discounting;
- acquisition, retention, service, fulfillment, loyalty, or overhead costs;
- whether the result represents net revenue, gross profit, margin-adjusted value, or another concept;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
