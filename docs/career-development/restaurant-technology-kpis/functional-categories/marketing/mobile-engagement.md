# Mobile Engagement

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: Mobile Engagement

## Faithful Source Transcription

### Description

The Mobile Engagement metric tracks the number of mobile engagements over a period of time.

### How Is It Calculated?

Mobile Engagement = Number of active mobile users over a fixed period of time

The source description refers to the number of mobile engagements, while the calculation refers to active mobile users. The source does not reconcile this difference.

## Cleaned Operational Interpretation

### Source-Aligned Meaning

The source uses Mobile Engagement to describe activity associated with mobile users during a fixed reporting period.

### Source Calculation, Normalized for Grammar

Mobile Engagement = Number of Active Mobile Users During a Fixed Reporting Period

This calculation measures active users rather than engagement events. One active user may produce multiple mobile engagements, so the description and calculation may represent different KPI concepts.

### Required Definition Decision

Before implementation, document whether Mobile Engagement means:

1. **Active Mobile Users** — the number of unique users who meet an approved activity threshold during the reporting period; or
2. **Mobile Engagement Events** — the number of qualifying mobile interactions completed during the reporting period.

The source calculation supports Active Mobile Users. The source description suggests Mobile Engagement Events. The source does not identify which interpretation takes precedence.

### Operational Considerations

- Define which mobile experiences are included, such as native applications, mobile web, mobile wallet, messaging, or another approved channel.
- Define what qualifies a user as active.
- Determine whether opening the application, signing in, viewing content, searching, activating an offer, placing an order, completing a payment, earning or redeeming loyalty value, or another event establishes activity.
- Define which mobile engagement events qualify when event-based reporting is used.
- Establish whether the metric counts unique users, accounts, devices, sessions, events, or another approved unit.
- Define the fixed reporting period and activity lookback window.
- Establish customer, account, and device identity-resolution rules.
- Determine how one user with multiple devices or accounts is counted.
- Determine how shared devices or shared accounts are treated.
- Define treatment of anonymous, guest, logged-out, third-party, employee, test, fraudulent, automated, and bot activity.
- Define treatment of duplicate, retried, failed, cancelled, refunded, or incomplete events.
- Determine whether background application activity, push-notification delivery, notification opens, and passive sessions qualify as engagement.
- Define the event timestamp used to assign activity to the reporting period.
- Use consistent time-zone and business-date rules.
- Determine whether mobile activity across brands, locations, service modes, and ordering channels is combined.
- Establish rules for missing, delayed, duplicated, estimated, or restated event data.
- Record application-version, analytics-SDK, consent, privacy, and tracking-methodology changes that may affect reported activity.
- Prevent double counting across mobile applications, mobile web, loyalty, ordering, payment, and marketing systems.
- Reconcile mobile activity with approved application analytics, customer, loyalty, ordering, payment, and marketing-platform records.
- Apply the same activity, identity, timing, deduplication, and scope rules across comparison periods.
- Retain calculation definitions and methodology changes for auditability and trend interpretation.

## Potential Uses

- Monitor the size of the active mobile-user population.
- Track qualifying engagement activity within mobile experiences.
- Compare mobile activity across periods, applications, brands, markets, locations, and customer segments.
- Evaluate whether mobile campaigns, application releases, offers, loyalty features, or ordering features correspond with changes in activity.
- Identify declines or unusual changes requiring product, marketing, analytics, or operational investigation.
- Support mobile-product planning, campaign planning, loyalty strategy, and channel investment.
- Provide context for Traffic, Loyalty Participation, LTO Conversions, New Customers, Customer Frequency, and Marketing ROI.

## Interpretation Considerations

When implemented as active users, a higher Mobile Engagement value indicates more included users met the approved activity threshold during the reporting period.

When implemented as engagement events, a higher value indicates more qualifying mobile interactions occurred.

Those measures are not interchangeable. Active-user growth may occur without proportional growth in engagement events, while a stable user population may generate more events per user.

The result may also be affected by application adoption, customer-identification coverage, feature changes, notification strategy, analytics instrumentation, consent choices, outages, releases, seasonality, promotions, and changes to the reporting period.

These interpretation statements are operational inferences and are not presented as verbatim source content.

## Relationship to Other Marketing KPIs

- Traffic may measure total orders across channels rather than mobile users or mobile events.
- Loyalty Participation may include customers who use mobile loyalty features.
- LTO Conversions may include offers distributed or redeemed through mobile experiences.
- New Customers may identify first-time customers acquired through mobile channels.
- Customer Frequency may help evaluate whether mobile users visit more often.
- Marketing ROI may provide financial context for mobile campaigns and investments.

These relationships are interpretive comparisons. The source does not define them on the Mobile Engagement page.

## Source Notes and Limitations

The source describes Mobile Engagement as the number of mobile engagements but calculates it as the number of active mobile users over a fixed period. It does not define:

- whether the KPI counts active users or engagement events;
- which mobile experiences are included;
- what qualifies a user as active;
- what qualifies as a mobile engagement;
- whether users, accounts, devices, sessions, or events are counted;
- identity-resolution and deduplication rules;
- treatment of anonymous, guest, shared-device, shared-account, employee, test, fraudulent, automated, or bot activity;
- treatment of duplicate, failed, cancelled, refunded, or incomplete events;
- treatment of notification, background, or passive activity;
- the reporting period or activity lookback window;
- included brands, locations, service modes, or channels;
- timestamp, time-zone, or business-date rules;
- treatment of missing, delayed, estimated, or restated data;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
