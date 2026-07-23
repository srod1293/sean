# Social Media Engagement

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Marketing KPI
- KPI: Social Media Engagement

## Faithful Source Transcription

### Description

Social Media Engagement tracks the number of content engagement (e.g. likes, repost, mentions) of a restaurant brand's social media account over time. This metric will be specific to each social channel.

### How Is It Calculated?

Social Media Engagement = Number of customer engagement (e.g. likes, repost, comments, etc.) per social media channel

The source uses “mentions” in the description and “comments” in the calculation examples. Both source forms are preserved above.

## Cleaned Operational Interpretation

### Definition

Social Media Engagement represents the number of included interaction events associated with a restaurant brand’s social-media content or account, reported separately for each included social channel over a defined period.

### Source-Identified Engagement Types

The source identifies the following examples:

- Likes
- Reposts
- Mentions
- Comments
- Other included engagement types

### Normalized Calculation

Social Media Engagement by Channel = Count of Included Customer-Engagement Events for the Channel During the Defined Reporting Period

The source describes a channel-specific engagement count. It does not define an engagement rate, unique-engaged-user count, weighted engagement score, or combined cross-channel total.

### Required Definition Decisions

Before implementation, document:

1. which social-media channels and accounts are included;
2. which interaction types qualify as engagement on each channel;
3. whether the metric counts total events or unique engaged users;
4. whether organic and paid activity are combined;
5. whether engagement is attributed to published content, the account, or both;
6. the reporting period and event timestamp used; and
7. whether results remain separate by channel or are also aggregated.

### Operational Considerations

- Maintain an approved inventory of included platforms and accounts.
- Define the qualifying engagement events available on each platform.
- Map platform-specific terminology to controlled engagement categories.
- Determine whether likes, reactions, reposts, shares, mentions, comments, replies, saves, clicks, and other platform events are included.
- Define whether multiple engagements by the same user count as multiple events.
- Determine whether unique-engaged-user reporting is required in addition to total events.
- Define whether engagement with paid, sponsored, boosted, organic, user-generated, or partner content is included.
- Define whether brand responses, employee interactions, test activity, automated activity, bots, spam, fraudulent activity, and deleted accounts are included or excluded.
- Determine how edited, deleted, hidden, moderated, or removed posts and comments affect historical counts.
- Define whether engagement is attributed by event date, content-publication date, campaign date, or another timestamp.
- Use consistent time-zone and reporting-period rules.
- Establish treatment for missing, delayed, estimated, restated, or unavailable platform data.
- Record platform methodology and API changes that may alter reported engagement.
- Retain account and content identifiers to prevent duplicate counting.
- Report channel-level results because the source states that the metric is specific to each social channel.
- Avoid comparing raw engagement counts across channels without considering audience size, content volume, platform behavior, and metric definitions.
- Reconcile reported values with native platform analytics or approved social-media management records.
- Apply the same channel, event, timing, attribution, and inclusion rules across comparison periods.
- Retain definitions and methodology changes for auditability and trend interpretation.

## Potential Uses

- Monitor customer interaction with social-media content and accounts.
- Compare engagement trends over time within each social channel.
- Identify content, campaigns, accounts, or channels receiving higher or lower interaction.
- Support content planning, community management, campaign evaluation, and channel strategy.
- Evaluate whether audience growth is accompanied by increased interaction.
- Identify unusual engagement changes requiring investigation.
- Provide context for Social Media Audience and broader marketing-performance reviews.

## Interpretation Considerations

A higher Social Media Engagement count indicates more included interaction events for the selected channel and reporting period.

Raw engagement counts do not by themselves indicate engagement quality, sentiment, unique customer participation, sales impact, or marketing return. Results may also be affected by audience size, posting volume, paid promotion, platform algorithms, content format, and channel-specific event definitions.

Because the source requires channel-specific measurement, comparisons should primarily use consistent definitions within the same channel. Cross-channel comparisons require additional normalization that the source does not define.

These interpretation statements are operational inferences and are not presented as verbatim source content.

## Relationship to Social Media Audience

Social Media Audience measures the size of the included follower base. Social Media Engagement measures included interaction events within each social channel.

The source does not define an engagement-rate calculation. A possible implementation could divide engagement events by an approved audience, reach, impression, or content-volume measure, but that would be a separate derived KPI rather than the source-defined count.

## Source Notes and Limitations

The source defines Social Media Engagement as the number of customer-engagement events per social-media channel. It does not define:

- the included channels or accounts;
- the complete list of qualifying engagement types;
- whether mentions and comments are both required;
- total-event versus unique-user counting;
- organic versus paid activity;
- account-level versus content-level attribution;
- treatment of brand, employee, automated, fraudulent, deleted, hidden, or moderated activity;
- treatment of edited or removed content;
- reporting and attribution timestamps;
- cross-channel aggregation;
- weighting of different engagement types;
- engagement-rate calculation;
- treatment of missing, delayed, estimated, or restated data;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
