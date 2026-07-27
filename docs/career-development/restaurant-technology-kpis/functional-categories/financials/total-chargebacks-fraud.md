# Total Chargebacks Fraud

[Restaurant Technology KPIs](../../README.md) / [Financials KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Financials
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Financials KPI
- KPI: Total Chargebacks Fraud
- Displayed Formula Label: Chargebacks Fraud

## Faithful Source Transcription

### Description

Tracks volume of chargeback fraud. Increasing level of fraud may require investment in countermeasures.

### How Is It Calculated?

Chargebacks Fraud = Total volume of charge back fraud over a fixed period of time

## Source Calculation Classification

The displayed formula defines an additive fraud-volume measure:

Chargebacks Fraud = Total Volume of Chargeback Fraud Over a Fixed Period of Time

A source-aligned operational reading is:

Total Chargebacks Fraud Volume = Sum of Qualifying Chargeback-Fraud Activity During the Reporting Period

The source does not define whether “volume” means:

- monetary amount;
- chargeback case count;
- disputed transaction count;
- fraud event count;
- or another measure.

For operational reporting, monetary amount and case count should be kept separate.

### Example — Monetary Amount

- Qualifying fraud chargeback 1: `$45.00`
- Qualifying fraud chargeback 2: `$115.00`
- Qualifying fraud chargeback 3: `$90.00`
- Total Chargebacks Fraud Amount: `$250.00`

### Example — Case Count

- Qualifying fraud chargeback cases: `3`
- Total Chargebacks Fraud Count: `3`

The source does not define:

- what qualifies a chargeback as fraud;
- whether the measure includes all chargebacks or fraud-classified chargebacks only;
- whether Friendly Fraud is included;
- whether Gift Card Fraud is included;
- whether Card Not Present Fraud is included;
- whether fraud categories are mutually exclusive or overlapping;
- whether amount means disputed amount, chargeback amount, gross exposure, or net loss;
- whether case count or transaction count is intended;
- whether chargeback fees are included;
- whether retrieval, representment, pre-arbitration, and arbitration cases are included;
- whether open, won, lost, reversed, recovered, and closed cases are included;
- treatment of partial disputes;
- treatment of duplicate disputes;
- treatment of multiple disputes tied to one order;
- treatment of refunds and duplicate reimbursement;
- treatment of representment recoveries;
- treatment of processor or platform reimbursements;
- reporting period;
- transaction-date, dispute-date, chargeback-date, fraud-classification-date, resolution-date, or settlement-date basis;
- store, brand, channel, processor, merchant account, legal-entity, or enterprise scope;
- treatment of card-present and card-not-present transactions;
- treatment of digital wallets, delivery platforms, marketplaces, and gift cards;
- treatment of taxes, tips, gratuities, service charges, delivery fees, and marketplace commissions;
- currency conversion;
- zero and negative values;
- aggregation across stores and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Total Chargebacks Fraud measures the total qualifying fraud-classified chargeback activity during a defined reporting period and operating scope.

Because the source uses the term “volume,” two primary result types should be kept distinct:

- Total Chargebacks Fraud Amount;
- Total Chargebacks Fraud Count.

### Source-Aligned Calculation

Total Chargebacks Fraud Volume = Total Qualifying Chargeback-Fraud Activity During the Reporting Period

### Monetary Calculation

Total Chargebacks Fraud Amount = Sum of Qualifying Fraud Chargeback Amounts

### Count Calculation

Total Chargebacks Fraud Count = Number of Qualifying Fraud Chargeback Cases

### Result Types

The KPI may be expressed as:

- dollars per day;
- dollars per week;
- dollars per fiscal period;
- dollars per month;
- dollars per quarter;
- dollars per year;
- cases per reporting period;
- dollars per store;
- dollars per brand;
- dollars per processor;
- dollars per merchant account;
- dollars per sales channel;
- cases per store;
- cases per brand;
- or another approved currency, count, and scope.

## Qualification Criteria

A chargeback should qualify only when approved evidence supports a fraud classification.

Possible evidence includes:

- issuer fraud confirmation;
- processor fraud code;
- chargeback reason code;
- customer affidavit;
- account-takeover investigation;
- stolen-payment-credential evidence;
- gift-card fraud investigation;
- customer acknowledgment;
- device or identity investigation;
- delivery or pickup evidence;
- law-enforcement report;
- internal fraud review;
- or another approved evidence type.

The organization should define:

- provisional versus confirmed fraud;
- evidence thresholds;
- approval authority;
- case-review standard;
- documentation retention;
- dispute-status requirements;
- and reclassification rules.

## Chargeback Population

Possible chargeback populations include:

- all fraud-coded chargebacks;
- only finalized fraud losses;
- open and closed fraud cases;
- first chargebacks;
- represented cases;
- pre-arbitration cases;
- arbitration cases;
- reversed fraud chargebacks;
- recovered fraud chargebacks;
- and another approved population.

The selected population should be documented.

### Open Cases

Open cases may represent unresolved exposure and should be reported separately from finalized losses.

### Won Cases

A merchant win may reduce or eliminate the net loss.

### Lost Cases

A merchant loss may become a finalized chargeback-fraud loss.

### Reversed Cases

Reversed chargebacks should not remain in net loss unless another approved rule applies.

### Recovered Cases

Recovered amounts should reduce net loss when recovery is confirmed.

## Fraud Categories

Possible chargeback-fraud categories include:

- Friendly Fraud;
- Gift Card Fraud;
- Card Not Present Fraud;
- stolen card fraud;
- account takeover;
- card testing;
- delivery fraud;
- pickup fraud;
- refund-related fraud;
- employee or insider fraud;
- counterfeit card fraud;
- lost or stolen card fraud;
- and another approved category.

### Mutually Exclusive Classification

Under a mutually exclusive framework, each chargeback case belongs to one primary fraud category.

This supports clean category totals.

### Overlapping Classification

Under an overlapping framework, one case may carry several labels.

For example, a fraudulent digital gift-card purchase may be both:

- Gift Card Fraud;
- and Card Not Present Fraud.

When overlapping classifications are allowed, category totals should not be summed to calculate Total Chargebacks Fraud unless duplicates are eliminated.

## Amount Basis

Possible amount bases include:

### Disputed Amount

The amount challenged by the cardholder.

### Chargeback Amount

The amount removed or withheld through the chargeback process.

### Gross Chargeback-Fraud Exposure

Gross Chargeback-Fraud Exposure = Sum of Qualifying Fraud Chargeback Amounts Before Recoveries

### Net Chargeback-Fraud Loss

Net Chargeback-Fraud Loss = Qualifying Fraud Chargeback Amounts
+ Approved Chargeback and Processing Fees
+ Approved Fulfillment and Investigation Costs
− Representment Recoveries
− Reversed Chargebacks
− Customer Repayments
− Processor, Platform, or Insurance Recoveries

The source does not specify which amount basis applies.

## Count Basis

Possible count bases include:

- one count per chargeback case;
- one count per disputed transaction;
- one count per original order;
- one count per fraud incident;
- or another approved basis.

The methodology should prevent one case from being counted more than once when it appears in multiple lifecycle stages or systems.

## Chargeback Lifecycle

Possible lifecycle stages include:

- inquiry;
- retrieval request;
- first chargeback;
- representment;
- pre-arbitration;
- arbitration;
- reversal;
- recovery;
- case closure;
- and another processor-defined status.

The methodology should define which stage determines inclusion.

### Representment

Representment may recover some or all of the chargeback amount.

### Pre-Arbitration

Pre-arbitration may reopen a previously represented case.

### Arbitration

Arbitration may create additional fees and final resolution.

### Case Reopening

Reopened cases should retain the original case identity to avoid duplicate counting.

## Order and Payment Matching

Each chargeback should be linked, where available, to:

- original order;
- check;
- payment transaction;
- authorization;
- capture;
- settlement;
- processor transaction;
- chargeback case;
- customer;
- store;
- brand;
- channel;
- device;
- IP address;
- delivery address;
- pickup location;
- gift-card identifier;
- and business date.

Matching may use:

- processor transaction identifier;
- authorization code;
- payment token;
- order identifier;
- check identifier;
- chargeback case identifier;
- customer account;
- email address;
- telephone number;
- device identifier;
- IP address;
- timestamp;
- amount;
- delivery address;
- and another approved identifier.

## Refunds and Duplicate Reimbursement

### Refund Before Chargeback

A refund completed before a chargeback may indicate:

- settlement delay;
- customer misunderstanding;
- duplicate reimbursement;
- or abuse.

### Refund After Chargeback

Refunds issued after a chargeback should be reviewed to prevent the customer from receiving both:

- a merchant refund;
- and a chargeback credit.

### Partial Refunds

Partial refunds should be matched to the disputed amount.

### Merchant Credits

Merchant credits and processor recoveries should be tied to the original case.

## Fees and Secondary Costs

Possible secondary costs include:

- chargeback fees;
- retrieval fees;
- processor fees;
- fraud-screening fees;
- representment fees;
- pre-arbitration fees;
- arbitration fees;
- food and packaging cost;
- delivery cost;
- customer-service cost;
- investigation cost;
- legal cost;
- and another approved fraud-response cost.

These costs should be reported separately or included only under a clearly labeled net-loss definition.

## Reporting Date Basis

Possible date bases include:

- original transaction date;
- authorization date;
- capture date;
- settlement date;
- fraud-discovery date;
- dispute-opened date;
- chargeback-posted date;
- fraud-classification date;
- resolution date;
- recovery date;
- or another approved date.

The selected basis should be consistent.

## Reporting Period

Possible periods include:

- day;
- week;
- fiscal period;
- month;
- quarter;
- year;
- rolling 28 days;
- rolling 90 days;
- or another approved interval.

Chargebacks may occur weeks or months after the original sale.

The source requires a fixed period of time but does not define the interval.

## Store and Enterprise Scope

### Store-Level Total Chargebacks Fraud

Store Total Chargebacks Fraud Amount = Sum of Qualifying Fraud Chargebacks Attributed to the Store

### Brand-Level Total Chargebacks Fraud

Brand Total Chargebacks Fraud Amount = Sum of Qualifying Fraud Chargebacks Attributed to the Brand

### Channel-Level Total Chargebacks Fraud

Channel Total Chargebacks Fraud Amount = Sum of Qualifying Fraud Chargebacks Attributed to the Channel

### Enterprise Total Chargebacks Fraud

Enterprise Total Chargebacks Fraud Amount = Sum of Consolidated Qualifying Fraud Chargebacks After Approved Deduplication and Eliminations

### Centralized Merchant Accounts

When multiple stores share one merchant account, chargebacks should be attributed using the original transaction record.

### Centralized E-Commerce Platforms

Orders processed through one enterprise account should be assigned to the correct:

- store;
- brand;
- channel;
- legal entity;
- and reporting period.

### Marketplace Transactions

Marketplace chargebacks may be:

- handled by the restaurant;
- handled by the marketplace;
- deducted from remittances;
- absorbed by the marketplace;
- reimbursed under a fraud guarantee;
- or treated under another contractual arrangement.

## Currency Conversion

Multi-currency chargebacks should be converted using an approved exchange-rate policy.

The methodology should define:

- transaction currency;
- settlement currency;
- chargeback currency;
- reporting currency;
- exchange-rate source;
- exchange-rate date;
- processor conversion fees;
- and treatment of exchange differences.

## Zero and Invalid Values

### Zero Total Chargebacks Fraud

A zero result may indicate:

- no qualifying fraud;
- no reported fraud;
- incomplete processor data;
- unresolved classifications;
- missing evidence;
- no chargebacks;
- or delayed case recognition.

### Negative Total Chargebacks Fraud

A negative amount may indicate:

- chargeback reversal;
- representment recovery;
- customer repayment;
- platform reimbursement;
- processor correction;
- prior-period adjustment;
- or data-quality error.

### Missing Evidence

A chargeback should not be classified as confirmed fraud when required evidence is missing.

### Duplicate Cases

Duplicate chargeback records, processor imports, or lifecycle-stage records can materially overstate the KPI.

### Unmatched Cases

Cases that cannot be linked to the original order and payment transaction should be reported separately.

### Category Overlap

Overlapping Friendly Fraud, Gift Card Fraud, and Card Not Present Fraud classifications can cause double counting if category totals are added without case-level deduplication.

## Aggregation Considerations

### Enterprise Amount

Enterprise Total Chargebacks Fraud Amount = Sum of Qualifying Fraud Chargeback Amounts

### Enterprise Count

Enterprise Total Chargebacks Fraud Count = Number of Unique Qualifying Fraud Chargeback Cases

### Average Fraud Chargeback Amount

Average Fraud Chargeback Amount = Total Chargebacks Fraud Amount ÷ Total Chargebacks Fraud Count

### Chargeback-Fraud Sales Ratio

Chargeback-Fraud Sales Ratio = Total Chargebacks Fraud Amount ÷ Qualifying Card Sales × 100

### Chargeback-Fraud Transaction Rate

Chargeback-Fraud Transaction Rate = Total Chargebacks Fraud Count ÷ Qualifying Card Transaction Count × 100

### Fraud Share of Total Chargebacks

Fraud Share of Total Chargebacks = Total Chargebacks Fraud Amount ÷ Total Chargeback Amount × 100

### Rolling-Period Amount

A rolling-period result should sum qualifying fraud amounts across the full approved window.

It should not sum overlapping published totals.

## Operational Considerations

- Maintain approved enterprise, brand, market, store, legal entity, merchant account, processor, acquirer, issuer, customer, order, check, payment transaction, authorization, capture, settlement, chargeback case, fraud category, reason code, channel, device, currency, transaction date, discovery date, dispute date, classification date, resolution date, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define whether volume means amount, count, or both.
- Define fraud qualification and evidence standards.
- Define provisional, confirmed, open, won, lost, reversed, recovered, and closed statuses.
- Define disputed amount, chargeback amount, gross exposure, fees, recoveries, and net loss separately.
- Define Friendly Fraud, Gift Card Fraud, Card Not Present Fraud, and other fraud categories.
- Define mutually exclusive versus overlapping classification.
- Define case, transaction, order, and incident count bases.
- Define card-present, card-not-present, wallet, gift-card, delivery, marketplace, curbside, pickup, catering, and other channel treatment.
- Define refunds, credits, duplicate reimbursement, partial disputes, representment, pre-arbitration, arbitration, reversals, and recoveries.
- Define transaction-date, dispute-date, chargeback-date, classification-date, resolution-date, and settlement-date reporting.
- Define centralized merchant-account and e-commerce attribution.
- Define currency conversion and processor fees.
- Define zero, negative, missing, unmatched, duplicate, late, recovered, and overlapping records.
- Define currency precision, count precision, rounding, targets, thresholds, and reporting frequency.
- Recalculate consolidated Total Chargebacks Fraud from unique aligned case-level records.
- Retain processor records, issuer notices, chargeback files, order records, payment records, customer reports, authentication results, delivery evidence, pickup evidence, gift-card records, refund records, representment documents, recovery records, case notes, and methodology changes for auditability.

## Potential Uses

- Measure total fraud-classified chargeback exposure.
- Compare fraud across stores, brands, processors, merchant accounts, channels, markets, and periods.
- Identify whether increasing fraud volume may justify investment in countermeasures.
- Support fraud management, finance, e-commerce, gift-card operations, delivery operations, customer service, cybersecurity, and merchant-processing teams.
- Reconcile point-of-sale, online ordering, mobile applications, delivery platforms, gift-card systems, processors, banks, customer-service systems, and the general ledger.
- Track the effect of prevention, authentication, representment, recovery, and customer-communication programs.

## Interpretation Considerations

Higher Total Chargebacks Fraud may reflect:

- higher card-sales volume;
- higher digital-sales volume;
- stolen payment credentials;
- account takeover;
- Friendly Fraud;
- Gift Card Fraud;
- Card Not Present Fraud;
- weak authentication;
- unclear statement descriptors;
- poor delivery or pickup verification;
- increased attack activity;
- or improved fraud detection.

Lower Total Chargebacks Fraud may reflect:

- stronger controls;
- lower card-sales volume;
- fewer fraudulent transactions;
- improved authentication;
- clearer customer communication;
- better dispute handling;
- incomplete detection;
- unresolved cases;
- missing processor data;
- or classification changes.

A lower result does not automatically indicate stronger fraud control.

It may reflect:

- delayed chargebacks;
- incomplete integrations;
- missing evidence;
- unclassified cases;
- marketplace-absorbed losses;
- or underreporting.

A higher result does not automatically mean controls worsened.

It may reflect higher sales, broader data coverage, improved case matching, or a temporary attack campaign.

The KPI can create undesirable incentives if used alone, including:

- declining legitimate orders;
- creating excessive checkout friction;
- rejecting valid customer claims;
- underreporting chargebacks;
- delaying fraud classification;
- excluding open cases;
- or shifting cases among fraud categories.

Results should be interpreted with:

- total card sales;
- card transaction count;
- overall chargeback amount;
- overall chargeback count;
- Friendly Fraud;
- Gift Card Fraud;
- Card Not Present Fraud;
- refund rate;
- approval rate;
- decline rate;
- representment win rate;
- recovery rate;
- authentication success rate;
- customer complaints;
- delivery-confirmation quality;
- pickup-verification quality;
- and digital-sales growth.

Comparisons should use aligned fraud definitions, evidence standards, amount bases, case-count rules, lifecycle statuses, categories, reporting dates, currencies, channels, and consolidation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Total Chargebacks Fraud Volume

Total Chargebacks Fraud Volume = Total Volume of Chargeback Fraud Over the Reporting Period

### Total Chargebacks Fraud Amount

Total Chargebacks Fraud Amount = Sum of Qualifying Fraud Chargeback Amounts

### Total Chargebacks Fraud Count

Total Chargebacks Fraud Count = Number of Unique Qualifying Fraud Chargeback Cases

### Average Fraud Chargeback Amount

Average Fraud Chargeback Amount = Total Chargebacks Fraud Amount ÷ Total Chargebacks Fraud Count

### Chargeback-Fraud Sales Ratio

Chargeback-Fraud Sales Ratio = Total Chargebacks Fraud Amount ÷ Qualifying Card Sales × 100

### Chargeback-Fraud Transaction Rate

Chargeback-Fraud Transaction Rate = Total Chargebacks Fraud Count ÷ Qualifying Card Transaction Count × 100

### Fraud Share of Total Chargebacks

Fraud Share of Total Chargebacks = Total Chargebacks Fraud Amount ÷ Total Chargeback Amount × 100

### Net Chargeback-Fraud Loss

Net Chargeback-Fraud Loss = Gross Chargeback-Fraud Exposure
+ Approved Fees and Secondary Costs
− Approved Recoveries

### Chargeback-Fraud Recovery Rate

Chargeback-Fraud Recovery Rate = Recovered Chargeback-Fraud Amount ÷ Gross Chargeback-Fraud Exposure × 100

### Chargeback-Fraud Data-Completeness Percentage

Chargeback-Fraud Data-Completeness Percentage = Cases With Valid Transaction, Amount, Fraud Classification, Evidence, Status, Date, and Currency ÷ Total Candidate Chargeback-Fraud Cases × 100

### Chargeback Transaction-Match Percentage

Chargeback Transaction-Match Percentage = Fraud Chargeback Cases Matched to an Original Order and Payment Transaction ÷ Total Fraud Chargeback Cases × 100

These supplementary measures are not part of the displayed source formula unless explicitly adopted.

## Relationship to Friendly Fraud

Friendly Fraud is one possible chargeback-fraud category.

A Friendly Fraud case may be included in Total Chargebacks Fraud when the approved framework treats it as fraud.

## Relationship to Gift Card Fraud

Gift-card-related chargebacks may be included in Total Chargebacks Fraud.

Not all Gift Card Fraud produces a chargeback.

## Relationship to Card Not Present Fraud

Card Not Present Fraud may produce chargebacks that are included in Total Chargebacks Fraud.

Not all attempted or confirmed Card Not Present Fraud results in a chargeback.

## Relationship Among Fraud Categories

When categories are mutually exclusive:

Total Chargebacks Fraud Amount = Friendly Fraud Amount
+ Gift Card Fraud Chargeback Amount
+ Card Not Present Fraud Chargeback Amount
+ Other Approved Fraud Chargeback Amounts

When categories overlap, Total Chargebacks Fraud should be recalculated from unique chargeback cases rather than by summing category totals.

## Relationship to Profit Margin and Cash Flow

Total Chargebacks Fraud can reduce Profit Margin and Operating Cash Flow through:

- chargeback loss;
- processor fees;
- food and packaging cost;
- delivery cost;
- customer reimbursement;
- fraud-screening cost;
- investigation cost;
- legal cost;
- and delayed settlement.

Accounting and cash timing may differ from the original transaction date.

## Source Notes and Limitations

The source states:

Tracks volume of chargeback fraud. Increasing level of fraud may require investment in countermeasures.

The source formula reads:

Chargebacks Fraud = Total volume of charge back fraud over a fixed period of time

It does not define:

- whether volume means amount, count, or another measure;
- fraud qualification;
- evidence standards;
- fraud categories;
- category overlap;
- amount basis;
- count basis;
- chargeback lifecycle;
- fees;
- recoveries;
- reversals;
- representment;
- refunds;
- duplicate reimbursement;
- reporting date;
- fixed reporting period;
- store, brand, channel, processor, merchant-account, and enterprise scope;
- centralized attribution;
- zero and negative values;
- aggregation across stores and periods;
- currency conversion;
- source-system requirements;
- reconciliation requirements;
- audit requirements;
- minimum data-quality requirements;
- target ranges;
- or reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
