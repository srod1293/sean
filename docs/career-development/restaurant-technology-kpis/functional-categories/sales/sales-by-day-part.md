# Sales By Day Part

[Restaurant Technology KPIs](../../README.md) / [Sales KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Sales
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Navigation Position: Multi-Unit
- Source Banner: Independent Level Sales KPI
- KPI: Sales By Day Part

The source navigation places this KPI under Multi-Unit, while the source banner says “Independent Level Sales KPI.” Both source elements are preserved because the source does not resolve the inconsistency.

## Faithful Source Transcription

### Description

Sales by Day Part seeks to understand the difference in restaurant sales performance based on time of day.

### How Is It Calculated?

Measure sales over fixed time periods:

- Breakfast (6am-10am)
- Lunch (10am-2pm)
- Snack (2-6pm)
- Dinner (6pm-10pm)
- Late Night/Snack (10pm-2am)
- Graveyard (2am-6am)

## Cleaned Operational Interpretation

### Definition

Sales By Day Part compares restaurant sales performance across consistently defined time-of-day segments.

### Source-Defined Dayparts

- Breakfast: 6:00 a.m.–10:00 a.m.
- Lunch: 10:00 a.m.–2:00 p.m.
- Snack: 2:00 p.m.–6:00 p.m.
- Dinner: 6:00 p.m.–10:00 p.m.
- Late Night/Snack: 10:00 p.m.–2:00 a.m.
- Graveyard: 2:00 a.m.–6:00 a.m.

### Normalized Measurement Approach

For each defined daypart, aggregate the included sales assigned to that daypart during the selected reporting period.

The source does not specify whether the included sales measure is Gross Sales, Net Sales, or another approved basis.

### Operational Considerations

- Use the same daypart boundaries across all compared periods and locations.
- Define the sales measure used for each daypart.
- Define which transaction timestamp assigns a sale to a daypart, such as order creation, payment, close, or fulfillment time.
- Define the applicable time zone for each location.
- Establish how the Late Night/Snack and Graveyard periods are assigned to a business date when they cross midnight.
- Define how daylight-saving-time changes are handled.
- Use a consistent location, brand, service-mode, and ordering-channel scope.
- Define treatment of cancelled, voided, refunded, partially refunded, test, duplicate, and delayed-close transactions.
- Document treatment of discounts, promotions, comps, taxes, tips, fees, and surcharges.
- Reconcile daypart totals with the applicable daily sales total.
- Apply the same inclusion, timing, and adjustment rules across comparison periods.
- Retain definitions and changes for auditability and trend interpretation.

## Potential Uses

- Compare sales performance by time of day.
- Support staffing and production planning.
- Evaluate daypart-specific menus, pricing, promotions, and marketing.
- Identify growth opportunities or declining periods.
- Compare daypart mix across locations, channels, and service modes.
- Improve forecasting and operating-hour decisions.
- Investigate whether total sales changes are concentrated within particular dayparts.

## Source Notes and Limitations

The source defines six fixed time periods but does not define:

- whether sales means Gross Sales, Net Sales, or another measure;
- the transaction timestamp used for assignment;
- business-date rules for periods crossing midnight;
- time-zone or daylight-saving-time treatment;
- included transaction statuses;
- treatment of refunds, voids, discounts, taxes, tips, fees, or surcharges;
- location, brand, service-mode, or channel scope;
- source-system requirements;
- comparison methodology; or
- the inconsistency between the Multi-Unit navigation and Independent source banner.

The operational considerations above are implementation guidance and are not presented as source requirements.

No external research was used to supplement or validate the KPI.
