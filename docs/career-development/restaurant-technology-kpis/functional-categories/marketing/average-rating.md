# Average Rating

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: Average Rating

## Faithful Source Transcription

### Description

The Average Rating metric tracks the customer perception of the restaurant experience through numerous 3rd party sources (e.g. Google, Facebook, Yelp, OpenTable, etc.) and Internal sources (customer surveys).

### How Is It Calculated?

Average Rating = Average of scores collected over 1st party and 3rd party sources

The source uses “Internal sources” in the description and “1st party” in the calculation statement. Both source forms are preserved above.

## Cleaned Operational Interpretation

### Definition

Average Rating represents an aggregated measure of customer perception derived from included first-party or internal feedback sources and third-party rating platforms.

### Source-Identified Inputs

#### Third-Party Sources

- Google
- Facebook
- Yelp
- OpenTable
- Other included third-party sources

#### Internal or First-Party Sources

- Customer surveys
- Other included internal or first-party feedback sources

### Normalized Calculation

Average Rating = Average of Included Rating Scores Collected from Approved First-Party and Third-Party Sources

The source does not define whether this is:

- a simple average of all individual ratings;
- an average of source-level averages;
- a weighted average based on review count;
- a weighted average based on source importance or recency; or
- another aggregation method.

### Required Definition Decisions

Before implementation, document:

1. which first-party and third-party sources are included;
2. the rating scale used for each source;
3. how ratings on different scales are normalized;
4. whether all ratings or source-level averages are combined;
5. whether sources or ratings are weighted;
6. which reporting and observation periods apply; and
7. how duplicate, missing, removed, edited, or suspicious ratings are handled.

### Operational Considerations

- Maintain an approved inventory of included rating and survey sources.
- Define the reporting period and historical observation window.
- Document each source’s rating scale and scoring direction.
- Normalize scores before combining sources that use different scales.
- Define whether unrated, neutral, incomplete, or abandoned survey responses are excluded.
- Determine whether ratings are included by submission date, visit date, publication date, or another timestamp.
- Define how edited, deleted, moderated, appealed, or removed ratings affect historical results.
- Establish rules for identifying duplicate feedback across sources.
- Determine whether verified and unverified reviews are treated differently.
- Define treatment of employee, vendor, test, fraudulent, spam, incentivized, and otherwise ineligible responses.
- Determine whether ratings are aggregated by location, brand, region, channel, service mode, or enterprise.
- Define how locations with no ratings or low response volumes are represented.
- Establish a minimum response threshold where appropriate.
- Document source weighting, review-count weighting, recency weighting, and survey weighting.
- Retain both the aggregate result and source-level results for transparency.
- Reconcile third-party ratings with the available platform records and internal ratings with survey-system records.
- Apply the same source, scale, eligibility, weighting, timing, and aggregation rules across comparison periods.
- Retain methodology changes and source additions or removals for auditability and trend interpretation.

## Potential Uses

- Monitor customer perception of the restaurant experience.
- Compare ratings across periods, locations, brands, regions, and sources.
- Identify locations or experience areas requiring investigation.
- Track whether operational or marketing changes correspond with rating changes.
- Support reputation-management, customer-experience, training, and service-improvement efforts.
- Compare internal survey results with external public ratings.
- Identify differences between platforms or customer segments.
- Provide context for Social Media Engagement, Customer Return Rate, and Customer Lifetime Value.

## Interpretation Considerations

A higher Average Rating generally indicates more favorable included customer scores, while a lower rating indicates less favorable scores.

The result may be affected by source mix, rating scale, response volume, customer-selection effects, review solicitation, platform moderation, and aggregation methodology. Changes in the set of included sources can alter the metric even when underlying customer experience has not changed.

A combined rating should therefore be reviewed alongside source-level scores, review counts, response rates, and methodology changes.

These interpretation statements are operational inferences and are not presented as verbatim source content.

## Source Notes and Limitations

The source defines Average Rating as the average of scores collected from first-party and third-party sources. It does not define:

- the complete source list;
- rating-scale normalization;
- individual-rating versus source-average aggregation;
- simple versus weighted averaging;
- source or recency weighting;
- reporting and observation periods;
- review and survey eligibility;
- treatment of duplicate, edited, deleted, removed, suspicious, or missing ratings;
- minimum response thresholds;
- location, brand, region, channel, or service-mode scope;
- source-system requirements;
- reporting frequency; or
- whether “Internal sources” and “1st party sources” are intended to be equivalent.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
