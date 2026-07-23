# Marketing ROI

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: Marketing ROI

## Faithful Source Transcription

### Description

Marketing ROI measures the value of a marketing campaign in comparison to the cost of set campaign.

### How Is It Calculated?

Marketing ROI = (Sales Growth − Marketing Cost) ÷ Marketing Cost

The source phrase “cost of set campaign” is preserved above. The source does not clarify whether “set campaign” means the selected, specified, or subject campaign.

## Cleaned Operational Interpretation

### Definition

Marketing ROI represents the result of subtracting included marketing cost from included sales growth and dividing the difference by the same marketing cost, according to the source formula.

### Normalized Calculation

Marketing ROI Ratio = (Qualifying Sales Growth − Included Marketing Cost) ÷ Included Marketing Cost

When presented as a percentage:

Marketing ROI Percentage = Marketing ROI Ratio × 100

The source does not explicitly state whether the result should be displayed as a decimal ratio or percentage.

### Unit Compatibility Requirement

Sales Growth and Marketing Cost must use compatible units for the source formula to be mathematically meaningful.

For example, if Marketing Cost is expressed as currency, Sales Growth should also be expressed as a currency amount rather than as a percentage growth rate.

This requirement is a mathematical implication of the source formula. The source does not define the units of Sales Growth.

### Required Definition Decisions

Before implementation, document:

1. what Sales Growth means;
2. the baseline and comparison periods used to calculate growth;
3. the sales measure used;
4. how sales growth is attributed to the marketing campaign;
5. which marketing costs are included;
6. the campaign and post-campaign attribution windows;
7. how shared costs and shared sales effects are allocated; and
8. whether the result is presented as a ratio or percentage.

### Possible Sales-Growth Interpretation

One implementation approach could define:

Sales Growth = Included Campaign-Period Sales − Approved Baseline Sales

This is an implementation option rather than a source requirement. The source does not provide a baseline formula or state whether Sales Growth must be incremental, attributed, gross, net, forecast-relative, or year-over-year.

### Operational Considerations

- Define the campaign, reporting, baseline, comparison, and attribution periods.
- Maintain a unique identifier for each campaign, campaign version, channel, offer, audience, and creative execution.
- Define whether Sales Growth uses Gross Sales, Net Sales, revenue, contribution margin, profit, or another approved financial measure.
- Use a monetary Sales Growth amount when Marketing Cost is monetary.
- Define the approved baseline, such as prior period, prior year, forecast, control group, matched market, or another method.
- Establish how seasonality, holidays, weather, pricing, store openings, closures, remodels, distribution changes, and other non-marketing effects are treated.
- Select and document the attribution method, such as direct, first-touch, last-touch, multi-touch, campaign-code, matched-control, test-versus-control, or another approved approach.
- Define treatment of customers exposed through multiple campaigns or channels.
- Determine whether organic sales, brand effects, halo effects, cannibalization, substitution, and post-campaign sales are included.
- Define which marketing costs qualify, including media, agency, creative, production, technology, data, promotion, printing, mailing, events, labor, discounts, incentives, and overhead where applicable.
- Distinguish committed, invoiced, accrued, paid, allocated, and credited marketing costs.
- Define treatment of taxes, fees, rebates, credits, vendor incentives, make-goods, and cancelled media.
- Establish allocation rules for costs and sales effects shared across brands, locations, markets, campaigns, channels, products, or reporting periods.
- Define treatment of promotional discounts, coupons, loyalty value, free items, and offer redemptions.
- Define treatment of cancelled, voided, refunded, fraudulent, test, duplicate, employee, and zero-value transactions.
- Use consistent currency and foreign-exchange rules.
- Determine whether inflation or price changes require adjustment.
- Prevent division by zero when Included Marketing Cost is zero.
- Reconcile Sales Growth inputs with point-of-sale, order-management, customer, campaign, and financial records.
- Reconcile Marketing Cost with marketing, procurement, accounts-payable, agency, media, and financial records.
- Apply the same sales, baseline, cost, attribution, timing, allocation, and scope rules across comparison periods.
- Retain campaign definitions, source data, attribution outputs, cost allocations, approvals, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Evaluate campaign results relative to included marketing cost.
- Compare campaigns, channels, markets, brands, and periods when consistent definitions are used.
- Support marketing-budget allocation and campaign planning.
- Identify campaigns with positive or negative results under the source formula.
- Evaluate whether additional marketing investment is associated with proportionate sales growth.
- Provide financial context for Traffic, New Customers, Customer Acquisition Cost, LTO Conversions, Mobile Engagement, and Customer Frequency.
- Support post-campaign reviews and investigation of unexpected outcomes.

## Interpretation Considerations

Under the source formula:

- A result of `0` indicates Sales Growth equals Marketing Cost.
- A positive result indicates Sales Growth exceeds Marketing Cost.
- A negative result indicates Sales Growth is less than Marketing Cost.
- A result of `1`, or 100% when expressed as a percentage, indicates Sales Growth equals two times Marketing Cost.

These statements are direct mathematical implications of the source formula. Their business meaning depends on the approved definitions of Sales Growth, Marketing Cost, attribution, and baseline.

A positive Marketing ROI result does not necessarily indicate profit, margin improvement, incrementality, or long-term customer value. The source formula uses Sales Growth rather than profit or contribution margin and does not address sales that may have occurred without the campaign.

Results may change materially based on attribution method, baseline, reporting window, cost inclusion, discount treatment, customer behavior, and external conditions.

## Relationship to Other Marketing KPIs

- Customer Acquisition Cost measures included marketing cost per qualifying new customer.
- New Customers measures acquisition volume.
- LTO Conversions measures offer redemptions relative to offers extended.
- Traffic may measure order volume across channels.
- Customer Frequency and Recency provide context for customer behavior.
- Mobile Engagement and Social Media Engagement measure activity rather than financial return.
- Customer Lifetime Value provides longer-term economic context beyond campaign-period sales growth.

These relationships are interpretive comparisons. The source does not define them on the Marketing ROI page.

## Source Notes and Limitations

The source defines Marketing ROI as Sales Growth minus Marketing Cost, divided by Marketing Cost. It does not define:

- the meaning or units of Sales Growth;
- whether Sales Growth is gross, net, incremental, attributed, forecast-relative, or year-over-year;
- the baseline or comparison period;
- the sales measure;
- marketing-attribution methodology;
- campaign, reporting, and post-campaign attribution windows;
- included and excluded marketing-cost categories;
- committed, invoiced, accrued, paid, credited, or allocated cost treatment;
- shared-cost and shared-sales allocation;
- treatment of promotions, discounts, loyalty value, refunds, taxes, tips, fees, or surcharges;
- treatment of organic sales, halo effects, cannibalization, or substitution;
- treatment of external influences such as seasonality, pricing, weather, openings, closures, or remodels;
- currency, foreign-exchange, or inflation treatment;
- whether the result should be multiplied by 100;
- source-system requirements;
- reporting frequency; or
- the intended meaning of “set campaign.”

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
