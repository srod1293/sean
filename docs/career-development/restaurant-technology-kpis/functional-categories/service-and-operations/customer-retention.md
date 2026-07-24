# Customer Retention

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Customer Retention

## Faithful Source Transcription

### Description

Customer Retention measures restaurants ability to keep customers.

### How Is It Calculated?

Customer Retention = (Number of Customers at End Period − Number of New Customers) ÷ Number of Customers at the Beginning of Time Period

The source wording “restaurants ability” is preserved above and normalized below.

## Source Calculation Classification

The displayed formula calculates a retention ratio:

Customer Retention Ratio = (Number of Customers at End Period − Number of New Customers) ÷ Number of Customers at the Beginning of Time Period

To express the result as a percentage:

Customer Retention Percentage = Customer Retention Ratio × 100

The multiplication by `100` is not shown in the source formula.

The formula attempts to isolate customers retained from the opening population by subtracting newly acquired customers from the ending customer count.

For that interpretation to hold:

- the beginning customer population must be defined;
- the ending customer population must be defined;
- new customers must be identified consistently;
- customer identity must be stable across the period;
- duplicate customer records must be resolved;
- and all three counts must use the same location, brand, channel, and customer-scope rules.

The displayed formula does not directly calculate:

- repeat-visit rate;
- returning-customer share;
- customer frequency;
- churn rate;
- reactivation rate;
- loyalty participation;
- customer lifetime value;
- average time between visits;
- or cohort survival over multiple periods.

Those measures require separate definitions and calculations.

## Cleaned Operational Interpretation

### Definition

Customer Retention represents the proportion of qualifying customers present in the approved beginning-of-period customer population who remain qualifying customers at the end of the defined reporting period.

### Normalized Calculation

Customer Retention Ratio = (Qualifying Customers at End of Period − Qualifying New Customers Acquired During Period) ÷ Qualifying Customers at Beginning of Period

Customer Retention Percentage = Customer Retention Ratio × 100

A more direct cohort formulation is:

Customer Retention Ratio = Number of Beginning-Period Customers Who Qualify as Retained at End of Period ÷ Number of Qualifying Customers at Beginning of Period

The cohort formulation avoids relying on subtraction when customer counts, identities, and status transitions can be matched directly.

The direct cohort formula is an operational interpretation and is not shown verbatim in the source.

### Result Type

When the beginning population, ending population, and new-customer population are aligned:

- the ratio ordinarily ranges from `0` to `1`;
- the percentage ordinarily ranges from `0%` to `100%`;
- `0%` means none of the qualifying beginning-period customers meet the approved retention condition;
- `100%` means every qualifying beginning-period customer meets the approved retention condition; and
- values below `0%` or above `100%` ordinarily indicate inconsistent populations, duplicate identities, incorrect new-customer classification, incompatible time windows, or another data-quality problem.

The source does not specify rounding or decimal precision.

### Beginning Customer Population

The denominator requires an approved definition of customers at the beginning of the time period.

Possible approaches include:

- customers active on the first day of the period;
- customers who transacted during a preceding lookback window;
- customers with an active loyalty account at period start;
- customers with at least one qualifying transaction before the period;
- customers assigned to a subscription or membership at period start;
- customers in a defined cohort;
- customers with an active relationship status;
- or another approved population.

These approaches are not interchangeable.

A customer who transacted once several years earlier should not automatically be considered active at the beginning of the period unless the approved definition allows it.

### Ending Customer Population

The numerator requires an approved definition of customers at the end of the period.

Possible approaches include:

- customers active on the final day of the period;
- customers who transacted during an ending activity window;
- customers with a qualifying purchase during the period;
- customers maintaining an active loyalty or membership status;
- customers whose last qualifying activity remains within an approved recency threshold;
- or another approved status.

The ending population should use the same customer-definition and eligibility rules as the beginning population unless a documented transition rule applies.

### New Customer Population

The displayed formula subtracts new customers from the ending customer count.

A new customer may be defined as a qualifying customer whose first approved activity occurred during the reporting period.

Possible first-activity events include:

- first qualifying transaction;
- first completed order;
- first paid order;
- first loyalty enrollment;
- first identifiable visit;
- first reservation;
- first subscription;
- first app order;
- or another approved event.

The source does not define the event.

A customer should not be classified as new merely because a duplicate profile was created, an email address changed, a loyalty account was merged, or the customer used a new channel.

### Direct Cohort Matching

When stable customer identity is available, direct cohort matching is generally clearer than subtracting ending customers and new customers.

For each customer in the beginning population:

Retained Customer Status = Retained when the customer satisfies the approved end-of-period activity or relationship condition

Then:

Customer Retention Ratio = Retained Beginning Customers ÷ Beginning Customers

This approach directly identifies who was retained.

The source does not require this method, but it can reduce ambiguity caused by aggregate subtraction.

### Customer Identity

The source does not define a customer identifier.

Possible identifiers include:

- loyalty account;
- customer relationship management identifier;
- verified email address;
- verified phone number;
- payment token;
- subscription identifier;
- household identifier;
- mobile-app account;
- delivery-platform identity;
- reservation profile;
- hashed identity key;
- or another approved identifier.

No single identifier necessarily covers all channels or customers.

The implementation should define:

- the authoritative customer identifier;
- identity-linking rules;
- duplicate-resolution rules;
- profile-merge rules;
- household treatment;
- shared-account treatment;
- guest checkout treatment;
- and treatment of changed contact information.

### Unique Customer Versus Customer Account

One human customer may have several accounts, while several people may share one account.

Possible counting units include:

- individual person;
- customer account;
- loyalty account;
- household;
- organization;
- payment identity;
- delivery-platform profile;
- subscription;
- or another approved entity.

These units are not interchangeable.

The KPI should be labeled according to the actual entity being counted.

### Anonymous Customers

Many restaurant transactions may not contain a reliable customer identity.

Possible treatments include:

- exclude anonymous transactions;
- include only loyalty-identified customers;
- use approved probabilistic identity matching;
- use payment-token matching;
- estimate anonymous-customer retention separately;
- report identified-customer retention with a coverage disclosure;
- or use another approved approach.

The source does not specify how anonymous customers are treated.

A result based only on identified customers should not be presented as retention for all customers without qualification.

### Retention Event

The implementation should define what behavior or status demonstrates that a customer was retained.

Possible conditions include:

- at least one qualifying transaction during the end period;
- at least one qualifying visit within a recency threshold;
- continued loyalty membership;
- continued subscription status;
- continued use of an approved channel;
- completion of a repeat purchase;
- continued customer-account activity;
- or another approved condition.

A customer can remain enrolled in a program without purchasing, so membership retention and purchasing retention should not be treated as the same measure.

### Reporting Period and Observation Windows

The source refers to a beginning and end period but does not define the time windows.

Possible designs include:

- calendar month;
- fiscal month;
- quarter;
- fiscal quarter;
- year;
- rolling 30-day period;
- rolling 90-day period;
- rolling 12-month period;
- anniversary cohort;
- or another approved interval.

The implementation should distinguish:

- the beginning population observation window;
- the retention observation window;
- the new-customer acquisition window;
- the end population observation window;
- and any inactivity or recency threshold.

These windows should not overlap in ways that create inconsistent classification unless overlap is intentional and documented.

### Point-in-Time Versus Activity-Window Measurement

A restaurant customer is rarely active at one exact instant.

Retention is therefore often measured using activity windows rather than point-in-time customer counts.

For example:

- beginning population: customers with a qualifying transaction in the prior 90 days;
- retained condition: at least one qualifying transaction during the current 90-day period;
- new customer: first-ever qualifying transaction during the current period.

This is an implementation example, not a source requirement.

The selected windows materially affect the result.

### Cohort Retention

Cohort retention follows a defined acquisition or activation group over time.

Possible cohorts include customers whose first qualifying activity occurred during:

- a specific month;
- a quarter;
- a promotion;
- a location opening;
- a loyalty launch;
- a menu launch;
- a campaign;
- or another approved event.

Cohort retention may be expressed as:

Cohort Retention at Period N = Number of Original Cohort Customers Active in Period N ÷ Original Cohort Size

This is a supplementary cohort measure and is not the displayed source formula.

### Returning Customer Share Versus Retention

Returning Customer Share may be calculated as:

Returning Customer Share = Returning Customers During Period ÷ Total Customers During Period

This is not the same as Customer Retention.

Returning Customer Share uses the current-period customer population as the denominator.

Customer Retention uses the beginning-period population as the denominator.

A business can have a high returning-customer share and low cohort retention, or the reverse, depending on acquisition volume and population definitions.

### Churn Relationship

Customer Churn can be defined as the proportion of beginning customers who do not satisfy the retention condition.

When retention and churn use the same population and rules:

Customer Churn Ratio = 1 − Customer Retention Ratio

Customer Churn Percentage = 100% − Customer Retention Percentage

The source does not display a churn formula.

Churn should not be calculated as the complement of retention when the two measures use different customer populations, windows, or status rules.

### Reactivated Customers

A previously inactive customer may return during the period.

The implementation should define whether a reactivated customer is:

- retained from the beginning population;
- new;
- returning but not retained;
- a separate reactivation category;
- or another approved status.

A reactivated customer should not ordinarily be classified as new when the identity record shows prior qualifying activity.

The source does not define reactivation treatment.

### Multiple Locations and Brands

A customer may interact with several locations or brands.

Possible retention scopes include:

- retained at the same location;
- retained within the same brand;
- retained anywhere in the enterprise;
- retained within a franchise group;
- retained within a market;
- retained in the same channel;
- or retained across all approved channels.

A customer who moves from one location to another may appear lost at the location level but retained at the enterprise level.

The reporting scope should be explicit.

### Channel Considerations

Customer identity and retention behavior may differ across:

- dine-in;
- counter service;
- drive-thru;
- pickup;
- curbside;
- first-party delivery;
- third-party delivery;
- catering;
- room service;
- loyalty;
- mobile ordering;
- kiosk;
- call center;
- and another approved channel.

Third-party delivery platforms may withhold customer identity or provide platform-specific identifiers that cannot be linked reliably to first-party records.

Channel-specific coverage and identity limitations should be disclosed.

### Transaction Qualification

The implementation should define which transactions establish customer activity.

Possible qualifying statuses include:

- completed;
- fulfilled;
- paid;
- settled;
- partially fulfilled;
- refunded after completion;
- complimentary;
- subscription-covered;
- loyalty redemption;
- or another approved status.

Possible exclusions include:

- cancelled orders;
- rejected orders;
- test orders;
- training orders;
- employee meals;
- fraud;
- duplicates;
- fully refunded transactions;
- chargebacks;
- marketplace adjustments;
- and noncustomer transactions.

The source does not define transaction-status rules.

### Refunds, Voids, and Reversals

A customer may complete a transaction that is later refunded or reversed.

Possible treatments include:

- retain the activity because service occurred;
- remove the activity because revenue was reversed;
- retain only partially refunded activity;
- exclude fraudulent or disputed transactions;
- or use another approved rule.

The selected treatment should be consistent across beginning, ending, new-customer, and retained-customer classifications.

### Customer Deletion and Privacy Requests

Customer records may be deleted, anonymized, or restricted because of privacy requests or retention policies.

The implementation should define treatment of:

- deleted accounts;
- anonymized identities;
- merged identities;
- suppressed identities;
- consent withdrawal;
- data-retention expiration;
- and inaccessible historical identifiers.

A deleted identity may make a retained customer appear lost unless privacy-preserving linkage or approved aggregate handling exists.

The source does not address privacy-related identity loss.

### Data Coverage and Representativeness

Customer retention may be measurable only for customers with identifiable records.

The implementation should disclose:

- percentage of transactions linked to a customer;
- percentage of sales linked to a customer;
- included locations;
- included brands;
- included channels;
- excluded third-party platforms;
- changes in loyalty adoption;
- changes in identity-capture methods;
- and material source-system gaps.

An increase in identification coverage can change retention even when underlying customer behavior is unchanged.

### New Location and Closed Location Treatment

Location openings and closures can affect customer counts.

The implementation should define treatment of:

- customers acquired by newly opened locations;
- customers displaced by closures;
- customers transferred to nearby locations;
- temporary closures;
- remodel closures;
- seasonal locations;
- and ownership changes.

A location closure may reduce location-level retention while enterprise-level retention remains stable.

### Acquisitions, Divestitures, and Ownership Changes

Changes in organizational scope can materially affect the beginning and ending customer populations.

The implementation should define treatment of:

- acquired brands;
- divested brands;
- franchise transfers;
- legal-entity changes;
- customer-database migrations;
- rebranding;
- and market exits.

Beginning and ending populations should use a comparable organizational scope unless the report explicitly presents a changed-scope result.

### Household and Group Customers

Some transactions may be associated with households, companies, schools, event organizers, or catering accounts rather than individuals.

The implementation should define whether these entities are:

- included as customers;
- reported separately;
- counted once per account;
- expanded to estimated individuals;
- or excluded.

The source does not define household or organizational treatment.

### Customer Merge and Split Events

Identity systems may merge duplicate profiles or split incorrectly combined profiles.

These changes can alter customer counts without actual customer behavior changing.

The implementation should define:

- effective dates for merges and splits;
- historical restatement rules;
- source-system precedence;
- survivorship rules;
- and audit records.

A merged profile should not create an artificial lost customer and a retained customer simultaneously.

### Late-Arriving Data

Transactions and customer-linkage records may arrive after the reporting cutoff.

Possible treatments include:

- use a fixed data cutoff;
- restate prior periods;
- freeze historical results;
- report preliminary and final values;
- or use another approved policy.

The source does not define late-arriving data treatment.

### Zero Beginning-Customer Denominator

If no qualifying customers exist at the beginning of the period, the displayed formula is undefined.

The implementation should not report `0%` as though no customers were retained when there was no beginning population.

Possible outputs include:

- not applicable;
- no beginning customers;
- null;
- suppressed;
- or another approved status.

### Aggregate Subtraction Risk

At aggregate level, the displayed formula assumes:

Ending Customers − New Customers = Retained Beginning Customers

That equality can fail when:

- customers are duplicated;
- customers are reactivated;
- beginning and ending populations use different rules;
- customer records merge or split;
- locations or brands enter or leave scope;
- new customers are misclassified;
- anonymous customers cannot be matched;
- or channel coverage changes.

Direct customer-level cohort matching is preferable when reliable identity is available.

### Aggregation Considerations

Customer Retention can be aggregated in different ways.

#### Ratio of Totals

Aggregate Customer Retention = Total Retained Beginning Customers ÷ Total Beginning Customers

This approach weights locations, brands, or cohorts by beginning-customer count.

#### Average of Group Retention Rates

Average Customer Retention = Sum of Group Retention Ratios ÷ Number of Included Groups

This approach gives each included group equal weight regardless of customer count.

These methods can produce different results.

The source does not define an enterprise aggregation method.

### Seasonality and Visit Cadence

Customer visit cadence varies by:

- restaurant concept;
- geography;
- daypart;
- customer segment;
- channel;
- occasion;
- loyalty status;
- menu type;
- and season.

A monthly retention window may be inappropriate for customers who typically visit quarterly.

The reporting period and recency threshold should reflect the intended behavior being measured.

### Operational Considerations

- Maintain approved customer, account, household, transaction, order, visit, loyalty, location, brand, channel, and ownership identifiers.
- Define the authoritative customer entity and identifier.
- Define identity-linking, deduplication, merge, split, and survivorship rules.
- Define the beginning customer population.
- Define the ending customer population.
- Define the new-customer event and acquisition window.
- Define the retained-customer condition.
- Define treatment of reactivated customers.
- Define treatment of anonymous and guest-checkout customers.
- Define treatment of shared accounts, households, and organizational accounts.
- Define qualifying transaction and activity statuses.
- Define treatment of cancellations, rejections, refunds, reversals, chargebacks, complimentary transactions, employee meals, test orders, fraud, and duplicates.
- Define location, brand, market, franchise, legal-entity, and enterprise scope.
- Define whether cross-location and cross-brand activity counts as retention.
- Define treatment of first-party and third-party channels.
- Document identity and transaction coverage by channel.
- Define the reporting period, beginning window, end window, acquisition window, recency threshold, business date, time zone, and data cutoff.
- Define treatment of visits or transactions spanning reporting boundaries.
- Define treatment of deleted, anonymized, consent-restricted, and privacy-requested customer records.
- Define treatment of location openings, closures, remodels, seasonal operations, acquisitions, divestitures, and ownership changes.
- Prevent duplicate counting across point-of-sale, loyalty, mobile, reservation, payment, delivery, customer-relationship, and marketing systems.
- Define treatment of late-arriving transactions and identity links.
- Prevent division by zero when no beginning customers exist.
- Flag values below `0%` or above `100%`.
- Define minimum beginning-customer counts for detailed reporting.
- Define whether aggregation uses a ratio of totals, average of rates, or another approved method.
- Reconcile beginning, ending, new, retained, churned, and reactivated populations.
- Reconcile customer counts with transactions, orders, loyalty, payment, reservation, delivery, and customer-relationship records.
- Monitor changes in customer-identification coverage and source-system adoption.
- Apply the same identity, eligibility, transaction, timing, location, brand, channel, new-customer, reactivation, and aggregation rules across comparison periods.
- Retain customer definitions, cohort rules, identity mappings, exclusions, overrides, source records, coverage disclosures, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the proportion of qualifying beginning-period customers who remain active or otherwise retained.
- Compare retention across periods, locations, brands, markets, channels, cohorts, and customer segments.
- Identify customer groups or locations with unusually high customer loss.
- Support service, loyalty, menu, staffing, operations, customer-experience, and recovery decisions.
- Evaluate whether operational, technology, pricing, promotion, loyalty, or service-model changes correspond with retention changes.
- Distinguish acquisition growth from retention of existing customers.
- Analyze churn and reactivation when customer identity is available.
- Provide context for Average Customer Dwell Time, Order Accuracy by Channel, Customer Satisfaction, Customer Frequency, Recency, Customer Return Rate, Loyalty Participation, and Customer Lifetime Value.
- Support reconciliation among point-of-sale, loyalty, mobile, reservation, payment, delivery, customer-relationship, and marketing systems.
- Identify changes requiring operations, marketing, loyalty, technology, privacy, integration, or data-quality review.

## Interpretation Considerations

A higher Customer Retention result indicates that a larger proportion of the qualifying beginning customer population meets the approved retention condition.

A lower result indicates that a smaller proportion meets the retention condition.

The result may change because of:

- customer experience;
- service quality;
- order accuracy;
- product availability;
- menu changes;
- pricing;
- promotions;
- loyalty behavior;
- channel mix;
- customer mix;
- visit cadence;
- location openings or closures;
- brand migration;
- acquisition volume;
- reactivation;
- identity capture;
- duplicate resolution;
- transaction-status rules;
- observation windows;
- source-system coverage;
- and data quality.

A higher result does not by itself establish stronger customer satisfaction or greater profitability.

A lower result does not by itself prove service failure. It may reflect seasonality, naturally infrequent visits, customer relocation, location closure, changed identity capture, or a shorter observation window.

Retention should be interpreted with acquisition, frequency, recency, satisfaction, revenue, and customer-value measures.

Changes in new-customer classification can change the displayed formula even when the true retained cohort is unchanged.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Customer Retention Percentage

Customer Retention Percentage = Retained Beginning Customers ÷ Beginning Customers × 100

### Customer Churn Percentage

Customer Churn Percentage = Beginning Customers Not Retained ÷ Beginning Customers × 100

### Returning Customer Share

Returning Customer Share = Returning Customers During Period ÷ Total Customers During Period × 100

### Customer Reactivation Percentage

Customer Reactivation Percentage = Reactivated Customers During Period ÷ Eligible Inactive Customers at Beginning of Period × 100

### Cohort Retention

Cohort Retention at Period N = Original Cohort Customers Active in Period N ÷ Original Cohort Size × 100

### Identified-Customer Coverage

Identified-Customer Coverage = Qualifying Transactions Linked to Approved Customer Identity ÷ Total Qualifying Transactions × 100

These are supplementary implementation options and are not part of the displayed source formula.

## Relationship to Average Customer Dwell Time

Average Customer Dwell Time measures visit duration.

Customer Retention measures whether beginning-period customers remain active or otherwise retained.

Longer or shorter visits may influence future behavior, but the source does not define a direct causal relationship or combined formula.

Dwell time should be segmented by service mode and customer occasion before being interpreted alongside retention.

## Relationship to Order Accuracy by Channel

Order Accuracy by Channel may measure correct order fulfillment within each channel.

Order accuracy can influence whether customers return, but retention also depends on price, product, convenience, service, location, customer need, and other factors.

The measures are related but not interchangeable.

## Relationship to Customer Satisfaction

Customer Satisfaction may measure survey responses, ratings, complaints, or another approved customer-perception measure.

Customer Retention measures observed relationship continuation or activity.

A satisfied customer may not return because of location, need, or visit cadence, while a dissatisfied customer may return because of convenience or limited alternatives.

The source does not define a causal relationship.

## Relationship to Customer Frequency

Customer Frequency may measure visits or transactions per customer during a defined period.

Customer Retention determines whether customers remain active across periods.

A retained customer can have low frequency, and a high-frequency customer can later churn.

The measures answer different questions.

## Relationship to Recency

Recency measures elapsed time since or between customer visits, depending on its approved definition.

A recency threshold may be used to classify whether a customer is active at the end of the period.

The source does not define a recency threshold or combined calculation.

## Relationship to Customer Return Rate

Customer Return Rate may measure the proportion of customers making repeat visits over a fixed period.

Customer Retention uses a beginning-period population and evaluates continuation into an ending period.

Return rate and retention may use different denominators and should not be treated as interchangeable without aligned definitions.

## Relationship to Loyalty Participation

Loyalty Participation measures the share of customers participating in a loyalty program.

Loyalty identity can improve retention measurement coverage, but loyalty participation does not guarantee retention.

Retention among loyalty and nonloyalty customers should be compared only when customer identity and transaction coverage are sufficiently reliable.

## Relationship to Customer Lifetime Value

Customer Lifetime Value estimates customer value over an approved relationship horizon.

Retention assumptions often influence lifetime-value models, but the source does not define a combined formula.

A change in retention may materially affect projected lifetime value depending on spending, margin, frequency, churn, and discount-rate assumptions.

## Source Notes and Limitations

The source defines Customer Retention as Number of Customers at End Period minus Number of New Customers, divided by Number of Customers at the Beginning of Time Period, and states that Customer Retention measures restaurants ability to keep customers.

It does not define:

- whether the result is a ratio or percentage;
- whether multiplication by `100` is required;
- who or what qualifies as a customer;
- whether the counting unit is a person, account, household, organization, payment identity, device, or another entity;
- the authoritative customer identifier;
- identity-linking and deduplication rules;
- the beginning customer population;
- the ending customer population;
- what event establishes a new customer;
- what behavior or status establishes retention;
- treatment of repeat customers;
- treatment of reactivated customers;
- treatment of anonymous customers;
- treatment of guest checkout;
- treatment of duplicate, merged, and split customer records;
- treatment of shared accounts and households;
- qualifying transaction and activity statuses;
- treatment of cancellations, refunds, reversals, chargebacks, complimentary transactions, employee meals, fraud, test orders, and duplicates;
- treatment of deleted, anonymized, or privacy-restricted identities;
- treatment of multiple locations, brands, channels, franchises, and legal entities;
- treatment of location openings, closures, acquisitions, divestitures, and ownership changes;
- beginning, ending, acquisition, and recency windows;
- point-in-time versus activity-window measurement;
- minimum customer-count thresholds;
- late-arriving data and restatement;
- treatment of a zero beginning-customer denominator;
- aggregation across locations, brands, channels, cohorts, or customer segments;
- the reporting period;
- location, brand, channel, customer-population, or ownership scope;
- source-system requirements;
- identity and transaction coverage requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
