# Customer Satisfaction

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Customer Satisfaction

## Faithful Source Transcription

### Description

Quantitative and qualitative survey of customers for their perspective of the dining experience.

### How Is It Calculated?

Develop brand-specific survey to measures customer satisfaction on a scale of 0-5

The source wording “to measures” is preserved above and normalized below.

## Source Calculation Classification

The displayed guidance is procedural rather than computational.

It instructs the restaurant to develop a brand-specific survey that measures customer satisfaction on a scale of `0–5`.

It does not provide:

- a mathematical averaging formula;
- survey questions;
- scale anchors;
- a definition of what each score means;
- a respondent population;
- a sampling method;
- a minimum response count;
- a weighting method;
- a rule for combining several questions;
- treatment of missing answers;
- treatment of qualitative responses;
- a reporting period;
- or an aggregation method across locations or brands.

A possible operational score is:

Average Customer Satisfaction Score = Sum of Qualifying Customer Satisfaction Ratings ÷ Number of Qualifying Ratings

This formula is an implementation interpretation and is not shown verbatim in the source.

## Cleaned Operational Interpretation

### Definition

Customer Satisfaction represents customers’ reported perceptions of the dining experience, captured through an approved brand-specific survey that may include both quantitative ratings and qualitative feedback.

### Possible Quantitative Calculation

When one overall satisfaction question uses a `0–5` scale:

Average Customer Satisfaction Score = Sum of Qualifying Overall Satisfaction Ratings ÷ Number of Qualifying Overall Satisfaction Ratings

### Possible Percentage Conversion

When a normalized percentage is required:

Normalized Customer Satisfaction Percentage = Average Customer Satisfaction Score ÷ 5 × 100

For example:

- an average score of `5.0` corresponds to `100%`;
- an average score of `4.0` corresponds to `80%`;
- an average score of `2.5` corresponds to `50%`; and
- an average score of `0.0` corresponds to `0%`.

This conversion is not displayed in the source and should not be presented as source methodology.

### Result Type

The source specifies a `0–5` scale.

When an arithmetic mean is used:

- the result ordinarily ranges from `0.0` to `5.0`;
- `0.0` represents the lowest possible average under the approved scale;
- `5.0` represents the highest possible average under the approved scale;
- values below `0` or above `5` ordinarily indicate invalid responses, incorrect mappings, weighting errors, or another data-quality problem; and
- decimal results are possible even when individual responses are whole numbers.

The source does not specify rounding or decimal precision.

### Scale Anchors

The implementation should define what each response option means.

A possible scale is:

- `0` — Completely dissatisfied
- `1` — Very dissatisfied
- `2` — Dissatisfied
- `3` — Neither satisfied nor dissatisfied
- `4` — Satisfied
- `5` — Completely satisfied

This is an implementation example and is not stated by the source.

Alternative anchors may be appropriate for the brand, but the meaning of the scale should remain stable across comparison periods.

Changing the wording or meaning of scale points can change the score even when the underlying customer experience is unchanged.

### Brand-Specific Survey Design

The source explicitly calls for a brand-specific survey.

A brand-specific design may reflect:

- service model;
- menu;
- price point;
- customer promise;
- dining occasion;
- channel mix;
- restaurant format;
- hospitality expectations;
- speed expectations;
- loyalty proposition;
- delivery model;
- and other brand attributes.

Brand-specific questions may improve relevance but can reduce comparability across brands.

The implementation should distinguish:

- questions shared across all brands;
- questions unique to a brand;
- questions unique to a channel;
- questions unique to a service mode;
- and questions used only for diagnostic purposes.

### Overall Satisfaction Versus Attribute Satisfaction

A survey may ask one overall satisfaction question or several attribute questions.

Possible attributes include:

- food quality;
- order accuracy;
- service;
- friendliness;
- speed;
- cleanliness;
- value;
- atmosphere;
- convenience;
- menu variety;
- product availability;
- digital ordering;
- pickup;
- delivery;
- problem resolution;
- and another approved attribute.

An overall satisfaction score should not be silently replaced by an average of attribute scores unless the methodology explicitly defines that approach.

### Single-Question Approach

A single-question measure may use:

How satisfied were you with your overall experience?

Possible score:

Overall Customer Satisfaction Score = Sum of Qualifying Overall Ratings ÷ Number of Qualifying Overall Ratings

This approach is simple and easier to compare over time.

It may provide less diagnostic detail than a multi-question survey.

### Multi-Question Approach

A multi-question survey may calculate a composite score.

Possible unweighted method:

Composite Customer Satisfaction Score = Sum of All Qualifying Question Ratings ÷ Number of Qualifying Question Ratings

Possible respondent-level method:

1. Calculate each respondent’s average across completed required questions.
2. Average the respondent-level scores.

Possible weighted method:

Weighted Customer Satisfaction Score = Sum of Question Rating × Approved Question Weight ÷ Sum of Applied Weights

These methods can produce different results.

The source does not select one.

### Required Versus Optional Questions

The implementation should define:

- which questions are required;
- which questions are optional;
- which questions contribute to the headline KPI;
- which questions are diagnostic only;
- and how skipped questions are treated.

A respondent who answers only one favorable question should not necessarily receive the same weight as a respondent who completes the full survey unless the methodology intentionally allows it.

### Missing Responses

Possible treatments for unanswered questions include:

- exclude the unanswered item from the respondent’s calculation;
- exclude the entire response when a required question is missing;
- impute a value;
- assign a neutral score;
- report incomplete responses separately;
- or another approved rule.

Assigning a zero to a missing answer can materially understate satisfaction and should not be done unless the survey design explicitly defines zero as the missing-response treatment.

The source does not define missing-response rules.

### Quantitative and Qualitative Components

The source references both quantitative and qualitative surveys.

Quantitative data may include:

- overall rating;
- attribute ratings;
- likelihood measures;
- yes-or-no responses;
- ranked choices;
- frequency responses;
- and structured categories.

Qualitative data may include:

- open-ended comments;
- complaint narratives;
- praise;
- improvement suggestions;
- issue descriptions;
- occasion context;
- and service-recovery feedback.

Qualitative responses should not be forced into the numeric score without an approved coding method.

### Qualitative Coding

Possible qualitative coding dimensions include:

- positive;
- neutral;
- negative;
- mixed;
- food quality;
- service;
- order accuracy;
- speed;
- cleanliness;
- value;
- atmosphere;
- availability;
- digital experience;
- pickup;
- delivery;
- staff recognition;
- service recovery;
- safety;
- and another approved theme.

The implementation should define:

- the codebook;
- whether several themes can apply to one comment;
- sentiment rules;
- severity rules;
- who performs the coding;
- treatment of automated coding;
- validation and quality-assurance procedures;
- and treatment of ambiguous comments.

Qualitative theme counts and sentiment scores are supplementary measures, not the displayed source calculation.

### Respondent Population

The source refers to customers but does not define respondent eligibility.

Possible eligible respondents include:

- verified purchasers;
- loyalty members;
- reservation holders;
- dine-in guests;
- pickup customers;
- delivery customers;
- drive-thru customers;
- catering customers;
- customers receiving a receipt invitation;
- randomly sampled customers;
- customers who contacted support;
- or another approved population.

These populations are not interchangeable.

A survey limited to loyalty members may not represent all customers.

### Transaction Verification

The implementation should define whether a survey response must be linked to a qualifying transaction or visit.

Possible verification methods include:

- receipt code;
- order identifier;
- transaction identifier;
- loyalty account;
- reservation identifier;
- payment token;
- delivery-provider order identifier;
- survey invitation token;
- or another approved key.

Verified responses can reduce duplicate or fraudulent submissions but may exclude legitimate customers whose transaction cannot be linked.

### Survey Invitation Method

Possible invitation channels include:

- printed receipt;
- digital receipt;
- email;
- SMS;
- mobile application;
- website;
- QR code;
- table tent;
- kiosk;
- delivery packaging;
- loyalty communication;
- call center;
- or another approved channel.

Invitation method can affect who responds and how they score the experience.

For example, app users may differ from walk-in customers, and email respondents may differ from receipt respondents.

### Sampling Method

Possible sampling approaches include:

- invite every qualifying customer;
- random sample;
- systematic sample;
- transaction-based sample;
- stratified sample;
- channel-based sample;
- location-based sample;
- loyalty-member sample;
- post-complaint sample;
- or another approved method.

The implementation should document:

- sampling frame;
- selection method;
- invitation rate;
- exclusion rules;
- contact-frequency limits;
- and any weighting used to restore representativeness.

### Self-Selection Bias

Customers who choose to respond may be systematically more satisfied or more dissatisfied than customers who do not respond.

A high or low score therefore may not represent all customers.

The implementation should monitor:

- response rate;
- channel coverage;
- location coverage;
- respondent mix;
- invitation mix;
- and material changes in survey participation.

The source does not address self-selection bias.

### Response Rate

A possible response-rate measure is:

Survey Response Rate = Number of Qualifying Completed Survey Responses ÷ Number of Qualifying Survey Invitations Delivered × 100

The response rate should be reported separately from the satisfaction score.

A score based on a very small response share may be unstable or unrepresentative.

The source does not define a response-rate threshold.

### Duplicate Responses

One customer may submit several responses for the same experience.

Possible treatments include:

- allow one response per transaction;
- allow one response per customer per day;
- allow one response per invitation;
- keep the latest response;
- keep the first response;
- average duplicate responses;
- investigate suspected abuse;
- or another approved rule.

The implementation should define duplicate-detection rules using approved privacy-preserving identifiers.

### Fraudulent or Manipulated Responses

Potential response-manipulation risks include:

- employees completing customer surveys;
- managers soliciting only favorable responses;
- repeated submissions;
- automated submissions;
- incentive abuse;
- competitor manipulation;
- customer refund abuse;
- and fabricated transactions.

Possible controls include:

- unique invitation tokens;
- transaction verification;
- rate limits;
- anomaly detection;
- employee-network controls;
- device or browser checks;
- manual review;
- and another approved control.

Responses should not be excluded merely because they are unfavorable.

The implementation should distinguish suspected manipulation from confirmed manipulation.

### Survey Incentives

Incentives may increase response volume but can change respondent behavior.

Possible incentives include:

- discount;
- sweepstakes entry;
- loyalty points;
- free item;
- future purchase credit;
- or another approved reward.

The implementation should disclose material incentive changes and monitor whether they affect:

- response rate;
- respondent mix;
- completion rate;
- score distribution;
- and duplicate behavior.

### Survey Timing

The timing between the customer experience and the survey can affect recall and sentiment.

Possible timing rules include:

- immediately after payment;
- immediately after fulfillment;
- shortly after departure;
- after delivery confirmation;
- within 24 hours;
- within a defined number of days;
- or another approved interval.

The source does not define timing.

The implementation should also define the maximum age of an experience eligible for survey submission.

### Period Attribution

A survey response may be attributed to:

- transaction date;
- visit date;
- order date;
- fulfillment date;
- survey submission date;
- complaint date;
- business date;
- or another approved period.

Experience-date attribution generally aligns the response with operational data from the same visit, while submission-date attribution reflects when feedback was received.

The source does not define period attribution.

### Late-Arriving Responses

Responses may be submitted after a reporting period closes.

Possible treatments include:

- restate prior periods;
- freeze historical results;
- use a survey-lag window;
- report preliminary and final results;
- or another approved policy.

The source does not define late-arriving response treatment.

### Channel Considerations

Customer satisfaction may differ across:

- dine-in;
- counter service;
- drive-thru;
- pickup;
- curbside;
- first-party delivery;
- third-party delivery;
- kiosk;
- mobile application;
- web ordering;
- catering;
- room service;
- bar service;
- and another approved channel.

The implementation should define the channel dimension used for reporting.

A customer may place an order through one channel and receive it through another.

Possible channel bases include:

- order-entry channel;
- fulfillment channel;
- service mode;
- payment channel;
- delivery provider;
- or another approved classification.

### Brand and Location Comparability

Brand-specific surveys may use different wording, questions, weights, or anchors.

A score of `4.2` for one brand may not be directly comparable with `4.2` for another brand when the underlying instruments differ.

Possible approaches include:

- maintain one common overall question across brands;
- compare only within each brand;
- normalize scores using an approved method;
- report brand-specific benchmarks;
- or use another approved approach.

The source does not define cross-brand comparability.

### Survey Versioning

Question wording and survey design may change over time.

The implementation should maintain:

- survey identifier;
- version;
- effective date;
- retirement date;
- question identifiers;
- question wording;
- response scale;
- scale anchors;
- required-question rules;
- weights;
- branching logic;
- language;
- and channel applicability.

Historical comparisons should disclose material instrument changes.

### Language and Localization

Survey meaning can change through translation.

The implementation should define:

- supported languages;
- authoritative translations;
- localization review;
- scale-anchor consistency;
- treatment of untranslated comments;
- and treatment of machine-translated qualitative feedback.

Responses across languages should be combined only when the survey meaning is sufficiently aligned.

### Accessibility

Survey accessibility can affect who is able to respond.

Possible considerations include:

- screen-reader compatibility;
- keyboard navigation;
- text size;
- contrast;
- mobile usability;
- language access;
- cognitive accessibility;
- and alternative response methods.

The source does not define accessibility requirements.

### Privacy and Consent

Surveys may collect:

- contact information;
- order identifiers;
- loyalty identifiers;
- demographic information;
- location;
- device information;
- comments;
- complaint details;
- and other personal data.

The implementation should use approved privacy, consent, security, retention, access, and de-identification controls.

Customer comments may contain sensitive or identifying information and should be handled accordingly.

### Employee and Manager Influence

Restaurant employees or managers may influence responses through:

- selective invitation;
- coaching customers;
- completing surveys;
- offering unauthorized incentives;
- suppressing invitations after poor experiences;
- or directing customers toward particular scores.

The implementation should monitor invitation coverage and unusual response patterns.

Customer Satisfaction should not be used as a standalone employee-performance measure without accounting for sampling, volume, service mode, customer mix, and operational context.

### Small-Sample Considerations

A location with few responses can show large score changes from one survey.

Possible controls include:

- minimum response count;
- minimum invitation count;
- confidence or stability flags;
- rolling periods;
- suppression of small samples;
- and another approved rule.

The source does not define minimum sample size.

### Score Distribution

An average can hide important differences.

For example, an average of `3.0` can result from:

- every respondent selecting `3`;
- half selecting `1` and half selecting `5`;
- or another distribution.

The implementation should consider reporting:

- count of responses;
- median;
- standard deviation;
- score distribution;
- top-box rate;
- bottom-box rate;
- and response rate.

These are supplementary measures.

### Top-Box and Bottom-Box Measures

Possible top-box measure:

Top-Box Satisfaction Rate = Number of Qualifying Ratings at the Approved Highest Score ÷ Total Qualifying Ratings × 100

Possible top-two-box measure:

Top-Two-Box Satisfaction Rate = Number of Qualifying Ratings at `4` or `5` ÷ Total Qualifying Ratings × 100

Possible bottom-box measure:

Bottom-Box Satisfaction Rate = Number of Qualifying Ratings at the Approved Lowest Score ÷ Total Qualifying Ratings × 100

These formulas are implementation options and are not part of the displayed source guidance.

### Net Promoter Score Distinction

Net Promoter Score ordinarily uses a different question, response scale, and calculation method.

A `0–5` customer-satisfaction score should not be labeled Net Promoter Score unless the approved survey and calculation actually follow that methodology.

The source does not reference Net Promoter Score.

### Service Recovery

A customer may rate the original experience, the recovery experience, or both.

The implementation should define whether a post-resolution survey measures:

- original satisfaction;
- resolution satisfaction;
- overall satisfaction after recovery;
- likelihood to return;
- or another approved outcome.

A successful recovery may improve satisfaction without changing the fact that the original experience contained an error.

### Qualitative Escalation

Certain comments may require escalation.

Possible categories include:

- food safety;
- allergen concern;
- injury;
- harassment;
- discrimination;
- violence;
- privacy;
- payment security;
- fraud;
- legal threat;
- media inquiry;
- severe service failure;
- and another approved issue.

The implementation should define escalation rules, response ownership, timing, and audit requirements.

The source does not define escalation procedures.

### Benchmarking

Possible comparison bases include:

- prior period;
- same period last year;
- location target;
- brand target;
- market average;
- channel average;
- enterprise average;
- survey-version benchmark;
- or another approved benchmark.

Comparisons should use aligned survey instruments, populations, sampling, and response rules.

### Aggregation Considerations

Customer Satisfaction can be aggregated in different ways.

#### Response-Weighted Average

Aggregate Customer Satisfaction = Sum of All Qualifying Ratings Across Included Groups ÷ Total Number of Qualifying Ratings Across Included Groups

This approach weights groups by response count.

#### Equal-Group Average

Average of Group Satisfaction Scores = Sum of Group Average Scores ÷ Number of Included Groups

This approach gives every included location, brand, or channel equal weight regardless of response count.

#### Transaction-Weighted or Sales-Weighted Average

A score may also be weighted by transactions or sales, but that changes the interpretation and is not specified by the source.

These aggregation methods can produce different results.

The implementation should disclose which method is used.

### Operational Considerations

- Maintain approved survey, survey-version, question, response, respondent, transaction, order, visit, location, brand, channel, service-mode, and invitation identifiers.
- Define the headline customer-satisfaction question or composite.
- Define the `0–5` scale anchors.
- Define which questions contribute to the KPI.
- Define whether the score is a simple average, respondent-level average, weighted composite, top-box rate, or another approved method.
- Define respondent eligibility.
- Define whether transaction verification is required.
- Define the authoritative experience identifier.
- Define sampling and invitation rules.
- Define contact-frequency limits.
- Define response-window and survey-expiration rules.
- Define treatment of incomplete responses and skipped questions.
- Define duplicate-response rules.
- Define treatment of suspected and confirmed response manipulation.
- Define treatment of employee-generated responses.
- Define treatment of survey incentives.
- Define the period-attribution rule.
- Define treatment of late-arriving responses and restatement.
- Define location, brand, channel, service-mode, market, franchise, legal-entity, and ownership scope.
- Maintain effective-dated channel mappings.
- Maintain effective-dated survey versions and question mappings.
- Define translation and localization controls.
- Define qualitative coding, sentiment, severity, and escalation rules.
- Define privacy, consent, retention, security, access, and de-identification controls.
- Prevent duplicate counting across survey, loyalty, point-of-sale, reservation, payment, delivery, marketplace, customer-service, and marketing systems.
- Define minimum response counts for detailed reporting.
- Prevent division by zero when no qualifying responses exist.
- Flag scores below `0` or above `5`.
- Monitor response rate, invitation delivery, respondent mix, channel coverage, location coverage, and survey-version changes.
- Define whether aggregation uses a response-weighted average, equal-group average, transaction weighting, or another approved method.
- Reconcile survey invitations, responses, transactions, orders, visits, customer-service cases, and channel records.
- Apply the same eligibility, question, scale, sampling, weighting, timing, duplicate, manipulation, and aggregation rules across comparison periods.
- Retain survey definitions, versions, response records, coding rules, exclusions, overrides, source records, coverage disclosures, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure customers’ reported perception of the dining experience.
- Compare satisfaction across periods, locations, brands, markets, channels, service modes, and customer segments.
- Identify experience attributes with unusually low ratings.
- Analyze qualitative themes and recurring customer concerns.
- Support service, food quality, order accuracy, speed, cleanliness, value, digital, pickup, delivery, and recovery decisions.
- Evaluate whether staffing, training, process, menu, pricing, technology, layout, or service-model changes correspond with satisfaction changes.
- Identify severe comments requiring operational, safety, legal, privacy, or customer-care escalation.
- Provide context for Average Customer Dwell Time, Customer Retention, Order Accuracy by Channel, Training Compliance, Server Errors Per Guest, Inventory Runouts, Time to Prepare, and Table Turnover Rate.
- Support reconciliation among survey, point-of-sale, loyalty, reservation, payment, delivery, marketplace, customer-service, and marketing systems.
- Identify changes requiring operations, training, customer experience, marketing, technology, delivery, privacy, integration, or data-quality review.

## Interpretation Considerations

A higher Customer Satisfaction score indicates that qualifying respondents reported more favorable perceptions under the approved survey design.

A lower score indicates less favorable reported perceptions.

The result may change because of:

- actual customer experience;
- food quality;
- order accuracy;
- service;
- speed;
- cleanliness;
- value;
- atmosphere;
- product availability;
- service recovery;
- channel mix;
- customer mix;
- survey wording;
- scale anchors;
- sampling;
- invitation method;
- incentive design;
- response timing;
- response rate;
- self-selection;
- duplicate handling;
- manipulation controls;
- survey version;
- source-system coverage;
- and data quality.

A high score does not prove that every customer was satisfied.

A low score does not by itself identify the cause of dissatisfaction.

A change in response rate or respondent mix can change the score even when the underlying experience remains stable.

A brand-specific score should not be compared directly with another brand’s score unless the surveys and calculation methods are sufficiently aligned.

Qualitative comments can explain themes and context that the average numeric score does not reveal.

These interpretation statements are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Average Customer Satisfaction Score

Average Customer Satisfaction Score = Sum of Qualifying Satisfaction Ratings ÷ Number of Qualifying Satisfaction Ratings

### Normalized Customer Satisfaction Percentage

Normalized Customer Satisfaction Percentage = Average Customer Satisfaction Score ÷ 5 × 100

### Top-Box Satisfaction Rate

Top-Box Satisfaction Rate = Number of Qualifying Ratings at `5` ÷ Total Qualifying Ratings × 100

### Top-Two-Box Satisfaction Rate

Top-Two-Box Satisfaction Rate = Number of Qualifying Ratings at `4` or `5` ÷ Total Qualifying Ratings × 100

### Bottom-Two-Box Dissatisfaction Rate

Bottom-Two-Box Dissatisfaction Rate = Number of Qualifying Ratings at `0` or `1` ÷ Total Qualifying Ratings × 100

### Survey Response Rate

Survey Response Rate = Number of Qualifying Completed Responses ÷ Number of Qualifying Invitations Delivered × 100

### Qualitative Theme Rate

Qualitative Theme Rate = Number of Qualifying Responses Assigned to a Theme ÷ Number of Qualifying Responses With Qualitative Feedback × 100

These are supplementary implementation options and are not part of the displayed source guidance.

## Relationship to Average Customer Dwell Time

Average Customer Dwell Time measures visit duration.

Customer Satisfaction measures reported perception.

A longer visit may reflect an enjoyable dining occasion or an unwanted delay, so dwell time does not determine satisfaction by itself.

The source does not define a direct calculation relationship.

## Relationship to Customer Retention

Customer Retention measures whether beginning-period customers remain active or otherwise retained.

Customer Satisfaction measures reported perception among survey respondents.

Satisfaction can influence retention, but customers may not return because of location, need, price, or cadence, and dissatisfied customers may still return because of convenience or limited alternatives.

The measures are related but not interchangeable.

## Relationship to Order Accuracy by Channel

Order Accuracy by Channel measures complaint-associated order accuracy within each approved channel.

Incorrect orders may lower satisfaction, but effective service recovery can improve the customer’s final perception.

Customer Satisfaction can also be affected by food quality, speed, service, cleanliness, value, atmosphere, and other factors.

## Relationship to Training Compliance

Training Compliance measures whether employees satisfy approved training and operational requirements.

Training may support better service and consistency, but compliance does not prove that customers are satisfied.

Satisfaction results should not be used as the sole evidence of training effectiveness.

## Relationship to Server Errors Per Guest

Server Errors Per Guest measures qualifying service errors relative to guests served.

Customer Satisfaction measures reported perception among respondents.

A service error may lower satisfaction, but some errors are recovered successfully, and some dissatisfaction occurs without a recorded server error.

The measures may provide context for one another but should not be treated as interchangeable.

## Relationship to Inventory Runouts

Inventory Runouts may measure unavailable inventory or menu items.

Runouts can affect satisfaction through unavailable products, substitutions, delays, or cancelled items.

The impact may differ by customer expectation, communication, and recovery.

## Relationship to Time to Prepare

Time to Prepare may measure production duration.

Long preparation time can reduce satisfaction when customers perceive an unacceptable delay, but expectations differ by service mode and dining occasion.

A fast preparation time does not guarantee satisfaction if quality, accuracy, service, or value is poor.

## Relationship to Table Turnover Rate

Table Turnover Rate may measure how often tables are reused during an operating period.

Faster turnover may improve capacity but may reduce satisfaction if customers feel rushed.

Slower turnover may reflect a relaxed experience or operational delay.

The source does not define an optimal relationship between the measures.

## Source Notes and Limitations

The source describes Customer Satisfaction as a quantitative and qualitative survey of customers for their perspective of the dining experience and instructs the restaurant to develop a brand-specific survey to measure customer satisfaction on a scale of `0–5`.

It does not define:

- a mathematical calculation;
- the wording or number of survey questions;
- scale anchors;
- whether the score is an average, median, top-box rate, composite, or another statistic;
- whether qualitative feedback affects the numeric score;
- respondent eligibility;
- customer or transaction verification;
- sampling rules;
- invitation method;
- invitation frequency;
- response window;
- treatment of incomplete responses;
- missing-response rules;
- duplicate-response rules;
- treatment of suspected or confirmed manipulation;
- treatment of employee-generated responses;
- treatment of incentives;
- survey timing;
- period attribution;
- late-arriving responses and restatement;
- minimum response counts;
- response-rate requirements;
- weighting;
- brand comparability;
- cross-channel comparability;
- survey versioning;
- translation and localization;
- qualitative coding;
- sentiment analysis;
- escalation rules;
- privacy and consent requirements;
- aggregation across locations, brands, channels, or service modes;
- the reporting period;
- location, brand, customer-population, channel, service-mode, or ownership scope;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
