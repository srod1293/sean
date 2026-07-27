# Gift Card Fraud

[Restaurant Technology KPIs](../../README.md) / [Financials KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Financials
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Financials KPI
- KPI: Gift Card Fraud

## Faithful Source Transcription

### Description

Tracks the amount of fraudulent gift card activity.

### How Is It Calculated?

Gift Card Fraud = Sum of fraudulent gift card purchases

## Source Calculation Classification

The displayed formula defines an additive fraud measure:

Gift Card Fraud = Sum of Fraudulent Gift Card Purchases

A source-aligned operational reading is:

Gift Card Fraud Amount = Sum of Qualifying Fraudulent Gift Card Purchase Amounts

Example:

- Fraudulent gift card purchase 1: `$75.00`
- Fraudulent gift card purchase 2: `$120.00`
- Fraudulent gift card purchase 3: `$55.00`
- Gift Card Fraud Amount: `$250.00`

The source describes an amount, not a transaction count.

The source does not define:

- whether the measure covers gift cards purchased fraudulently;
- whether it covers fraudulent purchases paid with gift cards;
- whether both acquisition fraud and redemption fraud are included;
- whether the amount basis is face value, funded value, redeemed value, disputed amount, chargeback amount, or net loss;
- whether processing, chargeback, replacement, and investigation fees are included;
- what evidence qualifies an event as fraudulent;
- treatment of stolen credit cards used to buy gift cards;
- treatment of account takeover;
- treatment of compromised gift card numbers or PINs;
- treatment of physical and digital gift cards;
- treatment of promotional, loyalty, employee, refund, and stored-value cards;
- treatment of partial activation and partial redemption;
- treatment of canceled cards;
- treatment of refunded purchases;
- treatment of recovered balances;
- treatment of reversals and chargeback wins;
- treatment of duplicate records;
- reporting period;
- purchase-date, activation-date, redemption-date, discovery-date, dispute-date, resolution-date, or settlement-date basis;
- store, brand, channel, processor, gift-card program, legal-entity, or enterprise scope;
- currency conversion;
- zero and negative values;
- aggregation across stores and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Gift Card Fraud Amount measures the total qualifying monetary value associated with confirmed or approved fraudulent gift-card activity during a defined reporting period and operating scope.

Because the source does not distinguish fraud stages, the methodology should keep these categories separate:

- fraudulent gift-card acquisition;
- fraudulent gift-card activation or loading;
- fraudulent gift-card redemption;
- gift-card account takeover;
- gift-card balance theft;
- refund or return fraud involving gift cards;
- and another approved gift-card fraud type.

### Source-Aligned Calculation

Gift Card Fraud Amount = Sum of Qualifying Fraudulent Gift Card Purchase Amounts

### Optional Count Calculation

Gift Card Fraud Transaction Count = Number of Qualifying Gift Card Fraud Transactions

### Result Types

The KPI may be expressed as:

- dollars per day;
- dollars per week;
- dollars per fiscal period;
- dollars per month;
- dollars per quarter;
- dollars per year;
- dollars per store;
- dollars per brand;
- dollars per gift-card program;
- dollars per sales channel;
- dollars per fraud type;
- or another approved currency and scope.

## Fraud-Scope Definitions

### Acquisition Fraud

Acquisition fraud occurs when a gift card is purchased using:

- a stolen payment card;
- compromised account credentials;
- an unauthorized payment method;
- synthetic identity information;
- fraudulent checks;
- or another unauthorized funding source.

### Activation or Loading Fraud

Activation or loading fraud may include:

- unauthorized manual activation;
- unauthorized balance loading;
- employee collusion;
- point-of-sale override abuse;
- altered activation records;
- and another unauthorized funding event.

### Redemption Fraud

Redemption fraud occurs when a gift-card balance is used without the authorization of the legitimate holder.

Possible causes include:

- stolen physical cards;
- compromised card numbers;
- compromised PINs;
- account takeover;
- credential stuffing;
- phishing;
- malware;
- social engineering;
- insider misuse;
- and another unauthorized-access method.

### Refund and Return Fraud

Refund and return fraud may include:

- refunds issued to gift cards for merchandise not legitimately purchased;
- duplicate refunds;
- refunds after chargebacks;
- altered receipts;
- fraudulent returns;
- and another unauthorized credit event.

### Balance Transfer Fraud

Balance transfer fraud may include unauthorized movement of value between:

- cards;
- accounts;
- wallets;
- loyalty programs;
- or another stored-value instrument.

## Qualification Criteria

An event should qualify only when the approved evidence supports a fraud classification.

Possible evidence includes:

- confirmed unauthorized payment;
- processor fraud code;
- issuer confirmation;
- customer affidavit;
- account-takeover investigation;
- compromised credential evidence;
- chargeback documentation;
- gift-card platform case record;
- law-enforcement report;
- internal investigation;
- employee-admission record;
- or another approved evidence type.

The organization should define:

- evidence thresholds;
- provisional versus confirmed classification;
- approval authority;
- case-review standard;
- dispute status;
- documentation retention;
- and reclassification rules.

## Amount Basis

Possible amount bases include:

### Gift Card Face Value

The printed or issued face value of the gift card.

### Funded Value

The amount actually loaded onto the card.

### Fraudulent Purchase Amount

The amount paid in a transaction classified as fraudulent.

### Fraudulent Redemption Amount

The amount of stored value redeemed without authorization.

### Gross Gift Card Fraud Exposure

Gross Gift Card Fraud Exposure = Sum of Qualifying Fraudulent Gift Card Amounts Before Recoveries

### Net Gift Card Fraud Loss

Net Gift Card Fraud Loss = Qualifying Fraudulent Gift Card Amounts
+ Approved Processing and Chargeback Fees
+ Approved Investigation and Replacement Costs
− Recovered Balances
− Reversed Transactions
− Chargeback Recoveries
− Customer Repayments
− Insurance Recoveries

The source does not specify which basis applies.

## Gift Card Types

Possible gift-card types include:

- physical gift cards;
- digital gift cards;
- e-gift cards;
- mobile-wallet gift cards;
- promotional cards;
- loyalty rewards;
- refund cards;
- employee cards;
- comp cards;
- stored-value cards;
- and another approved card type.

The methodology should define which card types are included.

### Promotional and Loyalty Cards

Promotional and loyalty cards may have no cash funding but can still create financial exposure.

They should be reported separately when their accounting treatment differs from purchased gift cards.

### Refund Cards

Refund cards should be linked to the originating refund and original transaction to prevent duplicate reimbursement or fraudulent value creation.

## Gift Card Lifecycle

Possible lifecycle stages include:

- issuance;
- purchase;
- activation;
- loading;
- transfer;
- redemption;
- reload;
- suspension;
- cancellation;
- expiration;
- replacement;
- recovery;
- closure;
- and another program-defined status.

The methodology should define which stage determines inclusion.

### Unactivated Cards

Unactivated cards should ordinarily have no usable value, but theft or unauthorized activation risk may still exist.

### Partially Redeemed Cards

Fraud exposure should use the approved amount basis rather than automatically using full face value.

### Canceled Cards

Canceled balances should not remain in net loss unless value was already redeemed or another approved policy applies.

### Recovered Balances

Recovered unused balances should reduce net loss when the recovery is confirmed and available.

## Payment and Funding Methods

Possible funding methods include:

- cash;
- credit card;
- debit card;
- digital wallet;
- bank transfer;
- marketplace payment;
- corporate invoice;
- loyalty points;
- store credit;
- and another approved method.

The source does not define whether fraud is limited to card-funded gift card purchases.

### Stolen Payment Cards

Gift cards purchased with stolen payment cards may create:

- chargeback loss;
- gift-card redemption loss;
- processor fees;
- and duplicate exposure if both funding and redemption are counted without case linkage.

### Cash Purchases

Cash-funded gift-card fraud may arise from:

- counterfeit currency;
- internal theft;
- unauthorized activation;
- refund abuse;
- or another scheme.

## Transaction and Card Matching

Each fraud event should be linked, where available, to:

- gift-card identifier;
- gift-card program;
- activation transaction;
- funding transaction;
- redemption transaction;
- order;
- check;
- payment transaction;
- customer;
- store;
- brand;
- channel;
- employee;
- device;
- IP address;
- and business date.

Matching may use:

- tokenized card number;
- serial number;
- activation code;
- processor transaction identifier;
- authorization code;
- order identifier;
- check identifier;
- customer account;
- email address;
- telephone number;
- device identifier;
- IP address;
- timestamp;
- amount;
- or another approved identifier.

## Channels

Possible channels include:

- in-store point of sale;
- restaurant website;
- mobile application;
- call center;
- catering portal;
- kiosk;
- third-party marketplace;
- bulk corporate sales;
- reseller;
- and another approved channel.

### Digital Gift Cards

Digital gift cards may have elevated exposure to:

- automated attacks;
- account takeover;
- compromised email;
- credential stuffing;
- rapid redemption;
- and geographically inconsistent activity.

### Physical Gift Cards

Physical gift cards may have exposure to:

- card theft;
- package theft;
- barcode tampering;
- PIN compromise;
- rack scanning;
- and unauthorized activation.

## Refunds, Reversals, and Recoveries

### Pre-Fraud Refunds

A refund completed before fraud identification may reduce or eliminate exposure if funds are recovered.

### Post-Fraud Refunds

Refunds issued after chargeback or fraud reimbursement should be reviewed to prevent duplicate recovery.

### Chargeback Recoveries

Chargeback outcomes should be linked to the funding transaction.

### Balance Freezes

Frozen balances should not be counted as recovered until the organization has legally and operationally retained the funds.

### Customer Reimbursement

Customer reimbursement should be reported separately from merchant loss.

## Fees and Secondary Costs

Possible secondary costs include:

- chargeback fees;
- processor fees;
- gift-card platform fees;
- card replacement costs;
- customer-service costs;
- investigation costs;
- arbitration fees;
- legal costs;
- and another approved fraud-response cost.

These costs should be reported separately or included only under a clearly labeled net-loss definition.

## Reporting Date Basis

Possible date bases include:

- gift-card purchase date;
- activation date;
- loading date;
- redemption date;
- fraud-discovery date;
- dispute-opened date;
- chargeback date;
- resolution date;
- settlement date;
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

Fraud may be discovered after the original purchase or redemption period.

## Store and Enterprise Scope

### Store-Level Gift Card Fraud

Store Gift Card Fraud Amount = Sum of Qualifying Gift Card Fraud Attributed to the Store

### Brand-Level Gift Card Fraud

Brand Gift Card Fraud Amount = Sum of Qualifying Gift Card Fraud Attributed to the Brand

### Program-Level Gift Card Fraud

Program Gift Card Fraud Amount = Sum of Qualifying Gift Card Fraud Attributed to the Gift Card Program

### Enterprise Gift Card Fraud

Enterprise Gift Card Fraud Amount = Sum of Consolidated Qualifying Gift Card Fraud After Approved Eliminations

### Centralized Gift Card Programs

When several stores or brands share one gift-card program, fraud should be attributed using the underlying funding, activation, redemption, or settlement records.

### Cross-Brand Redemption

Cross-brand and cross-entity gift-card redemption should follow approved liability-transfer and settlement rules.

## Currency Conversion

Multi-currency gift-card activity should be converted using an approved exchange-rate policy.

The methodology should define:

- funding currency;
- gift-card currency;
- redemption currency;
- settlement currency;
- reporting currency;
- exchange-rate source;
- exchange-rate date;
- conversion fees;
- and treatment of exchange differences.

## Zero and Invalid Values

### Zero Gift Card Fraud

A zero result may indicate:

- no qualifying fraud;
- no reported fraud;
- incomplete gift-card platform data;
- unresolved classifications;
- missing fraud evidence;
- or delayed case recognition.

### Negative Gift Card Fraud

A negative result may indicate:

- balance recovery;
- reversal;
- chargeback recovery;
- customer repayment;
- processor correction;
- prior-period adjustment;
- or data-quality error.

### Missing Evidence

An event should not be classified as confirmed Gift Card Fraud when required evidence is missing.

### Duplicate Cases

Duplicate fraud cases, chargebacks, and platform records can materially overstate the KPI.

### Unmatched Transactions

Fraud events that cannot be linked to a card, funding transaction, activation, or redemption should be reported separately.

### Invalid Gift Card Status

Transactions involving inactive, canceled, expired, or nonexistent cards should be investigated and classified under an approved exception policy.

## Aggregation Considerations

### Enterprise Total

Enterprise Gift Card Fraud Amount = Sum of Qualifying Gift Card Fraud Amounts

### Average Gift Card Fraud Amount

Average Gift Card Fraud Amount = Gift Card Fraud Amount ÷ Gift Card Fraud Transaction Count

### Gift Card Fraud Sales Ratio

Gift Card Fraud Sales Ratio = Gift Card Fraud Amount ÷ Qualifying Gift Card Sales × 100

### Gift Card Fraud Redemption Ratio

Gift Card Fraud Redemption Ratio = Fraudulent Gift Card Redemption Amount ÷ Total Gift Card Redemption Amount × 100

### Gift Card Fraud Share of Chargebacks

Gift Card Fraud Share of Chargebacks = Gift Card Fraud Chargeback Amount ÷ Total Chargeback Amount × 100

### Rolling-Period Amount

A rolling-period result should sum qualifying fraud amounts across the full approved window.

It should not sum overlapping published totals.

## Operational Considerations

- Maintain approved enterprise, brand, market, store, legal entity, gift-card program, gift-card identifier, processor, issuer, acquirer, customer, employee, order, check, payment transaction, activation transaction, redemption transaction, chargeback case, channel, device, currency, purchase date, activation date, redemption date, discovery date, dispute date, resolution date, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define acquisition fraud, activation fraud, redemption fraud, account takeover, balance theft, refund fraud, and transfer fraud separately.
- Define face value, funded value, redeemed value, disputed amount, chargeback amount, gross exposure, fees, recoveries, and net loss separately.
- Define physical, digital, promotional, loyalty, refund, employee, and stored-value cards.
- Define provisional, confirmed, recovered, reversed, canceled, and closed statuses.
- Define funding, activation, transfer, redemption, cancellation, replacement, and recovery events.
- Define cash, credit-card, debit-card, wallet, marketplace, corporate, loyalty, and store-credit funding.
- Define channel, device, customer, employee, and geographic attribution.
- Define refunds, credits, duplicate reimbursement, partial activation, partial redemption, and recovered balances.
- Define purchase-date, activation-date, redemption-date, discovery-date, dispute-date, resolution-date, and settlement-date reporting.
- Define cross-brand and cross-entity gift-card settlement.
- Define currency conversion and program fees.
- Define zero, negative, missing, unmatched, duplicate, stale, late, and reversed records.
- Define currency precision, rounding, targets, thresholds, and reporting frequency.
- Recalculate consolidated Gift Card Fraud from aligned transaction- and case-level amounts.
- Retain gift-card platform records, activation logs, redemption logs, processor records, customer reports, chargeback records, refund records, account-access logs, device data, investigation notes, recovery records, and methodology changes for auditability.

## Potential Uses

- Measure financial exposure from fraudulent gift-card activity.
- Compare fraud across stores, brands, gift-card programs, processors, channels, markets, and periods.
- Identify opportunities to improve activation controls, purchase limits, account security, velocity controls, device controls, redemption monitoring, and refund procedures.
- Support fraud management, loss prevention, finance, gift-card operations, customer service, cybersecurity, and merchant-processing teams.
- Reconcile point-of-sale, e-commerce, gift-card platform, processor, bank, customer-service, identity, and general-ledger systems.

## Interpretation Considerations

Higher Gift Card Fraud may reflect:

- stolen payment cards;
- account takeover;
- compromised card numbers;
- weak activation controls;
- excessive purchase limits;
- rapid redemption;
- weak device controls;
- employee misuse;
- refund abuse;
- or improved fraud detection.

Lower Gift Card Fraud may reflect:

- stronger controls;
- reduced gift-card volume;
- lower digital sales;
- incomplete detection;
- unresolved cases;
- missing platform data;
- or classification changes.

A lower result does not automatically indicate stronger fraud control.

It may reflect:

- delayed discovery;
- incomplete platform integration;
- missing evidence;
- unclassified chargebacks;
- or fraud recorded under another category.

A higher result does not automatically mean controls worsened.

It may reflect better detection, broader coverage, improved case matching, or a temporary attack campaign.

The KPI can create undesirable incentives if used alone, including:

- underreporting cases;
- delaying confirmation;
- rejecting valid customer claims;
- blocking legitimate gift-card purchases;
- excluding recovered-but-still-costly incidents;
- or shifting cases to another fraud category.

Results should be interpreted with:

- Friendly Fraud;
- Card Not Present Fraud;
- Total Chargebacks Fraud;
- gift-card sales;
- gift-card redemption volume;
- chargeback count;
- refund rate;
- account-takeover incidents;
- activation exceptions;
- redemption velocity;
- recovery rate;
- customer complaints;
- and gift-card program growth.

Comparisons should use aligned fraud definitions, evidence standards, amount bases, card types, lifecycle statuses, reporting dates, currencies, channels, and consolidation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Gift Card Fraud Amount

Gift Card Fraud Amount = Sum of Fraudulent Gift Card Purchases

### Gift Card Fraud Transaction Count

Gift Card Fraud Transaction Count = Number of Qualifying Gift Card Fraud Transactions

### Average Gift Card Fraud Amount

Average Gift Card Fraud Amount = Gift Card Fraud Amount ÷ Gift Card Fraud Transaction Count

### Gift Card Fraud Sales Ratio

Gift Card Fraud Sales Ratio = Gift Card Fraud Amount ÷ Qualifying Gift Card Sales × 100

### Gift Card Fraud Redemption Ratio

Gift Card Fraud Redemption Ratio = Fraudulent Gift Card Redemption Amount ÷ Total Gift Card Redemption Amount × 100

### Gift Card Fraud Share of Chargebacks

Gift Card Fraud Share of Chargebacks = Gift Card Fraud Chargeback Amount ÷ Total Chargeback Amount × 100

### Net Gift Card Fraud Loss

Net Gift Card Fraud Loss = Gross Gift Card Fraud Exposure
+ Approved Fees and Secondary Costs
− Approved Recoveries

### Gift Card Fraud Recovery Rate

Gift Card Fraud Recovery Rate = Recovered Gift Card Fraud Amount ÷ Gross Gift Card Fraud Exposure × 100

### Gift Card Fraud Data-Completeness Percentage

Gift Card Fraud Data-Completeness Percentage = Cases With Valid Gift Card, Transaction, Amount, Classification, Evidence, Status, Date, and Currency ÷ Total Candidate Gift Card Fraud Cases × 100

### Gift Card Transaction-Match Percentage

Gift Card Transaction-Match Percentage = Gift Card Fraud Cases Matched to a Funding, Activation, or Redemption Transaction ÷ Total Gift Card Fraud Cases × 100

These supplementary measures are not part of the displayed source formula unless explicitly adopted.

## Relationship to Friendly Fraud

Friendly Fraud classifies chargebacks in which the customer later acknowledges making or authorizing the purchase.

Gift Card Fraud classifies fraudulent activity involving gift-card acquisition, activation, balance, or redemption.

A single incident may qualify for both categories depending on the approved classification framework.

The methodology should define whether categories are mutually exclusive or overlapping.

## Relationship to Card Not Present Fraud

Digital gift-card purchases and redemptions may occur in card-not-present channels.

Gift Card Fraud classifies the product or stored-value instrument involved.

Card Not Present Fraud classifies the transaction channel or fraud context.

## Relationship to Total Chargebacks Fraud

Gift-card-related chargebacks may form part of Total Chargebacks Fraud.

Not all gift-card fraud results in a chargeback.

Examples include:

- stolen gift-card balances;
- unauthorized redemption;
- internal activation fraud;
- refund-card abuse;
- and fraudulent balance transfers.

## Relationship to Gift Card Liability

Unredeemed purchased gift-card balances may be recorded as liabilities.

Fraudulent activation, redemption, cancellation, and recovery can affect the recorded liability and should be reconciled to the gift-card subledger.

## Relationship to Profit Margin and Cash Flow

Gift Card Fraud can reduce Profit Margin and Operating Cash Flow through:

- chargeback loss;
- unauthorized redemption;
- customer reimbursement;
- processor fees;
- replacement cost;
- investigation cost;
- and delayed settlement.

Accounting and cash timing may differ from the original gift-card purchase or redemption date.

## Source Notes and Limitations

The source states:

Tracks the amount of fraudulent gift card activity.

The source formula reads:

Gift Card Fraud = Sum of fraudulent gift card purchases

It does not define:

- whether purchases means gift cards purchased fraudulently or purchases made using gift cards;
- acquisition, activation, redemption, account-takeover, balance-theft, refund, and transfer fraud;
- amount basis;
- transaction count;
- evidence standards;
- provisional and confirmed status;
- gift-card types;
- funding methods;
- chargeback fees;
- recoveries;
- reversals;
- partial activation and redemption;
- refunds;
- physical and digital channels;
- reporting date;
- reporting period;
- store, brand, program, channel, processor, and enterprise scope;
- cross-brand settlement;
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
