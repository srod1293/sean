# LTO Conversions

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: LTO Conversions

## Faithful Source Transcription

### Description

LTO Conversions measure the effectiveness of Limited Time Offers (LTO).

### How Is It Calculated?

LTO Conversions = Number of LTO Redemptions ÷ Total Number of Offers Extended

## Cleaned Operational Interpretation

### Definition

LTO Conversions represents the proportion of included Limited Time Offers that result in qualifying redemptions during a defined campaign and reporting period.

### Normalized Calculation

LTO Conversion Ratio = Number of Qualifying LTO Redemptions ÷ Total Number of Qualifying LTO Offers Extended

When presented as a percentage:

LTO Conversion Percentage = LTO Conversion Ratio × 100

The source does not explicitly state whether the displayed ratio should be multiplied by 100.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as a Limited Time Offer;
2. what counts as an offer extended;
3. what qualifies as a redemption;
4. whether offers and redemptions are counted by customer, code, coupon, impression, message, order, item, or another unit;
5. how redemptions are attributed to the original offer;
6. the campaign, redemption, and reporting periods; and
7. the included locations, brands, channels, and service modes.

### Operational Considerations

- Define the approved start and end dates for each Limited Time Offer.
- Maintain a unique identifier for each LTO, campaign, offer version, coupon, code, or promotion.
- Define whether an offer is considered extended when it is sent, delivered, displayed, viewed, activated, downloaded, claimed, or otherwise made available.
- Determine whether mass-media impressions, in-store signage, menu placement, app banners, email, text messages, direct mail, social media, paid media, loyalty offers, and employee-presented offers are included.
- Define whether the denominator counts total offer instances, unique recipients, eligible customers, delivered messages, viewed offers, or another approved exposure measure.
- Establish customer-identity and deduplication rules when unique recipients are used.
- Define treatment of anonymous, guest-checkout, cash, household, shared-account, and otherwise unidentified customers.
- Define whether a redemption requires a completed order, qualifying item purchase, code use, coupon scan, loyalty activation, or another approved event.
- Determine whether multiple redemptions by one customer count separately.
- Define treatment of partial redemptions, substitutions, bundles, modifiers, returns, refunds, voids, cancellations, test transactions, employee transactions, fraud, and duplicate redemptions.
- Establish attribution rules for customers exposed through multiple channels or offer versions.
- Define whether redemption must occur during the offer period or within an approved post-offer attribution window.
- Ensure the numerator and denominator use compatible units. A count of redemption events should not be divided by unique customers unless that difference is intentional and documented.
- Use consistent location, brand, market, channel, service-mode, and customer-segment scope.
- Define whether organic purchases of the promoted item without an identifiable offer interaction count as redemptions.
- Prevent division by zero when no qualifying offers are extended.
- Reconcile offer-extension counts with campaign, marketing-automation, loyalty, mobile, web, email, messaging, advertising, and point-of-sale records.
- Reconcile redemptions with point-of-sale, order-management, loyalty, coupon, promotion, and payment records.
- Apply the same eligibility, identity, exposure, redemption, attribution, timing, and scope rules across comparison periods.
- Retain campaign definitions, offer versions, audience files, codes, redemption records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Monitor how often extended Limited Time Offers lead to qualifying redemptions.
- Compare LTO performance across campaigns, periods, locations, brands, channels, markets, and customer segments.
- Identify offers or channels with higher or lower conversion.
- Support offer design, targeting, pricing, promotion, and media-allocation decisions.
- Evaluate whether changes in offer content, value, timing, or distribution correspond with conversion changes.
- Provide context for Traffic, Customer Frequency, Loyalty Participation, New Customers, and Marketing ROI.
- Identify unusual redemption patterns requiring operational or fraud review.

## Interpretation Considerations

A higher LTO Conversion result indicates that a larger proportion of included offers extended resulted in qualifying redemptions. A lower result indicates a smaller proportion.

The result may vary substantially based on how an offer extended is defined. Sent messages, delivered messages, impressions, views, activations, claims, and unique recipients represent different denominator concepts and should not be treated as interchangeable.

A higher conversion rate does not by itself demonstrate incremental sales, profitability, customer retention, or marketing return. Offer cost, discount depth, margin, customer substitution, fraud, and purchases that would have occurred without the offer may also affect economic performance.

These interpretation statements are operational or mathematical inferences and are not presented as verbatim source content.

## Relationship to Other Marketing KPIs

- Traffic may indicate total order activity during an LTO period.
- Customer Frequency may show whether customers visit more often during or after an LTO.
- Loyalty Participation may identify whether the offer is limited to or more effective among loyalty customers.
- New Customers may indicate whether an LTO attracts first-time customers.
- Marketing ROI provides financial context beyond redemption conversion.

These relationships are interpretive comparisons. The source does not define them on the LTO Conversions page.

## Source Notes and Limitations

The source defines LTO Conversions as the number of LTO redemptions divided by the total number of offers extended. It does not define:

- what qualifies as a Limited Time Offer;
- what constitutes an offer extended;
- what constitutes a redemption;
- whether offers and redemptions are counted as events, customers, codes, messages, impressions, views, claims, orders, or items;
- customer identity-resolution and deduplication rules;
- included marketing and ordering channels;
- treatment of anonymous, household, shared-account, or unidentified customers;
- treatment of multiple redemptions by one customer;
- treatment of partial redemptions, returns, refunds, voids, cancellations, test activity, employee activity, fraud, or duplicate redemptions;
- campaign-attribution methodology;
- treatment of customers exposed through multiple channels;
- campaign, redemption, attribution, and reporting periods;
- location, brand, market, service-mode, or customer-segment scope;
- whether the displayed ratio should be multiplied by 100;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
