# Card Not Present Fraud (CNP)

[Restaurant Technology KPIs](../../README.md) / [Financials KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Financials
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Financials KPI
- KPI: Card Not Present Fraud (CNP)

## Faithful Source Transcription

### Description

With the growth of curbside pickup and native delivery, every brick and mortar restaurant has become a mobile online business which is dependent on credit card transactions where the card is not physically available for a chip verification. CNP fraud tracks chargebacks due to illegitimate credit card transactions.

### How Is It Calculated?

CNP Fraud = Sum of fraudulent credit card transactions

## Source Calculation Classification

The displayed formula defines an additive fraud measure:

CNP Fraud = Sum of Fraudulent Credit Card Transactions

A source-aligned operational reading is:

CNP Fraud Amount = Sum of Qualifying Fraudulent Card-Not-Present Transaction Amounts

Example:

- Fraudulent CNP transaction 1: `$48.00`
- Fraudulent CNP transaction 2: `$92.00`
- Fraudulent CNP transaction 3: `$60.00`
- CNP Fraud Amount: `$200.00`

The source describes an amount, not a transaction count.

The source does not define:

- whether the measure uses authorized amount, captured amount, settled amount, disputed amount, chargeback amount, or net loss;
- whether attempted, declined, authorized, captured, settled, refunded, and charged-back transactions are included;
- whether only chargeback-confirmed fraud qualifies;
- what evidence qualifies a transaction as illegitimate;
- whether card-present fallback transactions are included;
- treatment of keyed transactions at the restaurant;
- treatment of telephone orders;
- treatment of online ordering;
- treatment of mobile applications;
- treatment of curbside pickup;
- treatment of native delivery;
- treatment of third-party delivery marketplaces;
- treatment of digital wallets and tokenized cards;
- treatment of 3-D Secure and other authentication methods;
- treatment of account takeover;
- treatment of stolen card credentials;
- treatment of friendly fraud;
- treatment of gift-card purchases;
- treatment of refunds, reversals, chargeback recoveries, and representment;
- treatment of duplicate disputes and multiple disputes tied to one order;
- treatment of taxes, tips, gratuities, service charges, delivery fees, and marketplace commissions;
- reporting period;
- transaction-date, dispute-date, chargeback-date, fraud-confirmation-date, resolution-date, or settlement-date basis;
- store, brand, channel, processor, merchant account, legal-entity, or enterprise scope;
- currency conversion;
- zero and negative values;
- aggregation across stores and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Card Not Present Fraud Amount measures the total qualifying monetary value of confirmed or approved fraudulent credit-card transactions in which the physical card was not available for chip or other in-person verification.

### Source-Aligned Calculation

CNP Fraud Amount = Sum of Qualifying Fraudulent Card-Not-Present Transaction Amounts

### Optional Count Calculation

CNP Fraud Transaction Count = Number of Qualifying Fraudulent Card-Not-Present Transactions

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
- dollars per processor;
- dollars per merchant account;
- dollars per channel;
- or another approved currency and scope.

## Card-Not-Present Scope

Possible card-not-present channels include:

- restaurant website;
- mobile application;
- telephone order;
- call center;
- catering portal;
- curbside pickup order;
- native delivery order;
- third-party delivery marketplace;
- digital kiosk without card-present verification;
- payment link;
- recurring billing;
- stored card credential;
- and another approved remote-payment channel.

The methodology should define which channels qualify.

### Online Ordering

Online orders may include:

- browser-based orders;
- mobile web orders;
- authenticated customer-account orders;
- guest checkout;
- and another approved online-ordering type.

### Mobile Applications

Mobile application transactions may use:

- stored payment credentials;
- network tokens;
- device tokens;
- digital wallets;
- account-based checkout;
- or another approved payment method.

### Telephone Orders

Telephone orders may involve manually keyed card details and should be classified consistently.

### Curbside Pickup

Curbside pickup may be:

- prepaid online;
- paid by mobile application;
- paid by payment link;
- or paid in person.

Only transactions without physical-card verification should ordinarily be classified as CNP.

### Native Delivery

Native delivery refers to delivery operated directly by the restaurant or brand.

The methodology should define whether payment is processed by the restaurant, a delivery platform, or another party.

### Marketplace Delivery

Marketplace transactions may be:

- processed by the marketplace;
- processed by the restaurant;
- deducted from marketplace remittances;
- covered by platform fraud guarantees;
- or handled under another contractual model.

## Qualification Criteria

A transaction should qualify only when approved evidence supports both:

- a card-not-present classification;
- and a fraudulent or illegitimate transaction classification.

Possible fraud evidence includes:

- issuer fraud confirmation;
- processor fraud code;
- chargeback reason code;
- customer affidavit;
- account-takeover investigation;
- stolen credential evidence;
- device or identity investigation;
- law-enforcement report;
- internal fraud review;
- or another approved evidence type.

The organization should define:

- provisional versus confirmed fraud;
- evidence thresholds;
- approval authority;
- case-review standard;
- documentation retention;
- and reclassification rules.

## Transaction Status Scope

Possible transaction statuses include:

- attempted;
- declined;
- approved;
- authorized;
- captured;
- settled;
- refunded;
- disputed;
- charged back;
- represented;
- reversed;
- recovered;
- and closed.

The source formula refers to fraudulent credit-card transactions, while the description says CNP fraud tracks chargebacks.

The methodology should therefore state whether the KPI includes:

- only chargeback-confirmed fraud;
- all confirmed fraudulent settled transactions;
- attempted fraud;
- or another approved population.

## Amount Basis

Possible amount bases include:

### Authorized Amount

The amount approved by the issuer.

### Captured Amount

The amount submitted for settlement.

### Settled Amount

The amount settled to the merchant.

### Disputed Amount

The amount challenged by the cardholder.

### Chargeback Amount

The amount removed or withheld through the chargeback process.

### Gross CNP Fraud Exposure

Gross CNP Fraud Exposure = Sum of Qualifying Fraudulent CNP Transaction Amounts Before Recoveries

### Net CNP Fraud Loss

Net CNP Fraud Loss = Qualifying CNP Fraud Amounts
+ Approved Chargeback and Processing Fees
+ Approved Investigation and Fulfillment Costs
− Representment Recoveries
− Reversed Chargebacks
− Customer Repayments
− Insurance or Platform Recoveries

The source does not specify which amount basis applies.

## Authentication and Verification

Possible authentication and verification methods include:

- card verification value;
- address verification;
- 3-D Secure;
- one-time password;
- device authentication;
- biometric authentication;
- account login;
- tokenized payment;
- digital-wallet cryptogram;
- velocity controls;
- geolocation;
- device fingerprint;
- and another approved control.

### Chip Verification

The source contrasts CNP transactions with physical-card chip verification.

A transaction may still be CNP even when other authentication controls are used.

### Digital Wallets

Digital-wallet transactions may be:

- card present;
- card not present;
- tokenized;
- authenticated;
- or another network-defined category.

The methodology should use processor or network classification rather than assuming all wallet transactions are CNP.

### Stored Credentials

Stored-card transactions should be distinguished between:

- customer-initiated transactions;
- merchant-initiated transactions;
- recurring transactions;
- unscheduled credential-on-file transactions;
- and another approved type.

## Fraud Types

Possible CNP fraud types include:

- stolen card credentials;
- account takeover;
- credential stuffing;
- phishing;
- synthetic identity;
- bot attack;
- card testing;
- triangulation fraud;
- delivery-address manipulation;
- reshipping fraud;
- promotion abuse tied to stolen credentials;
- and another approved CNP fraud type.

### Account Takeover

Account takeover may involve unauthorized access to:

- customer account;
- loyalty account;
- stored payment method;
- gift-card balance;
- or another digital identity.

### Card Testing

Card testing may involve many low-value attempts used to determine whether stolen credentials are valid.

Declined attempts should be measured separately unless the approved KPI includes attempted fraud.

### Triangulation Fraud

Triangulation fraud may involve a fraudulent intermediary placing legitimate-looking restaurant orders using stolen payment credentials.

## Order and Payment Matching

Each fraud case should be linked, where available, to:

- order;
- check;
- payment transaction;
- authorization;
- capture;
- settlement;
- chargeback case;
- customer account;
- delivery address;
- pickup location;
- store;
- brand;
- channel;
- device;
- IP address;
- processor;
- merchant account;
- and business date.

Matching may use:

- processor transaction identifier;
- authorization code;
- payment token;
- order identifier;
- check identifier;
- customer account;
- email address;
- telephone number;
- device identifier;
- IP address;
- timestamp;
- amount;
- delivery address;
- and another approved identifier.

## Refunds, Reversals, and Recoveries

### Pre-Dispute Refunds

A refund completed before a dispute may reduce loss but can create duplicate reimbursement if a later chargeback also succeeds.

### Post-Dispute Refunds

Refunds issued after a chargeback should be reviewed carefully.

### Representment

Representment may recover some or all of the chargeback amount.

### Chargeback Reversal

A reversed chargeback should not remain in net loss unless another approved policy applies.

### Platform Recovery

A marketplace or fraud-guarantee provider may reimburse the merchant.

### Goods Recovery

Recovered goods may reduce economic loss but do not automatically reverse the payment dispute.

## Fees and Secondary Costs

Possible secondary costs include:

- chargeback fees;
- processor fees;
- fraud-screening fees;
- delivery cost;
- food and packaging cost;
- customer-service cost;
- investigation cost;
- representment cost;
- arbitration cost;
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

Fraud may be discovered weeks or months after the original transaction.

## Store and Enterprise Scope

### Store-Level CNP Fraud

Store CNP Fraud Amount = Sum of Qualifying CNP Fraud Attributed to the Store

### Brand-Level CNP Fraud

Brand CNP Fraud Amount = Sum of Qualifying CNP Fraud Attributed to the Brand

### Channel-Level CNP Fraud

Channel CNP Fraud Amount = Sum of Qualifying CNP Fraud Attributed to the Channel

### Enterprise CNP Fraud

Enterprise CNP Fraud Amount = Sum of Consolidated Qualifying CNP Fraud After Approved Eliminations

### Centralized Merchant Accounts

When several stores share one merchant account, fraud should be attributed using the original transaction record.

### Centralized E-Commerce Platforms

Orders processed through one enterprise e-commerce account should be attributed to the proper store, brand, channel, and legal entity.

## Currency Conversion

Multi-currency CNP activity should be converted using an approved exchange-rate policy.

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

### Zero CNP Fraud

A zero result may indicate:

- no qualifying fraud;
- no reported fraud;
- no CNP sales;
- incomplete processor data;
- unresolved classifications;
- missing evidence;
- or delayed case recognition.

### Negative CNP Fraud

A negative result may indicate:

- chargeback reversal;
- representment recovery;
- customer repayment;
- platform reimbursement;
- processor correction;
- prior-period adjustment;
- or data-quality error.

### Missing Evidence

A transaction should not be classified as confirmed CNP Fraud when required evidence is missing.

### Duplicate Cases

Duplicate transaction, chargeback, or fraud-case records can materially overstate the KPI.

### Unmatched Cases

Cases that cannot be linked to the original order and payment transaction should be reported separately.

### Channel Misclassification

Transactions incorrectly labeled as card present or card not present can distort results.

## Aggregation Considerations

### Enterprise Total

Enterprise CNP Fraud Amount = Sum of Qualifying CNP Fraud Amounts

### Average CNP Fraud Amount

Average CNP Fraud Amount = CNP Fraud Amount ÷ CNP Fraud Transaction Count

### CNP Fraud Sales Ratio

CNP Fraud Sales Ratio = CNP Fraud Amount ÷ Qualifying CNP Card Sales × 100

### CNP Fraud Transaction Rate

CNP Fraud Transaction Rate = CNP Fraud Transaction Count ÷ Qualifying CNP Card Transaction Count × 100

### CNP Fraud Share of Chargebacks

CNP Fraud Share of Chargebacks = CNP Fraud Chargeback Amount ÷ Total Chargeback Amount × 100

### Rolling-Period Amount

A rolling-period result should sum qualifying fraud amounts across the full approved window.

It should not sum overlapping published totals.

## Operational Considerations

- Maintain approved enterprise, brand, market, store, legal entity, merchant account, processor, acquirer, issuer, customer, order, check, payment transaction, authorization, capture, settlement, chargeback case, fraud type, channel, device, currency, transaction date, discovery date, dispute date, resolution date, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define card-not-present channels and exceptions explicitly.
- Define attempted, declined, authorized, captured, settled, disputed, charged-back, recovered, and closed transactions separately.
- Define authorized amount, captured amount, settled amount, disputed amount, chargeback amount, gross exposure, fees, recoveries, and net loss separately.
- Define evidence standards and provisional versus confirmed fraud.
- Define website, mobile application, telephone, curbside, native delivery, marketplace, catering, stored-credential, wallet, and payment-link treatment.
- Define chip, CVV, address verification, 3-D Secure, tokenization, wallet authentication, device controls, and identity controls.
- Define account takeover, stolen credentials, card testing, triangulation, phishing, bots, and other fraud types.
- Define refunds, reversals, duplicate reimbursement, representment, recoveries, and platform guarantees.
- Define transaction-date, settlement-date, discovery-date, dispute-date, chargeback-date, and resolution-date reporting.
- Define centralized merchant-account and e-commerce attribution.
- Define currency conversion and processor fees.
- Define zero, negative, missing, unmatched, duplicate, late, recovered, and misclassified records.
- Define currency precision, rounding, targets, thresholds, and reporting frequency.
- Recalculate consolidated CNP Fraud from aligned transaction- and case-level amounts.
- Retain order records, payment records, processor records, authentication results, device data, customer reports, chargeback records, refund records, representment evidence, recovery records, delivery evidence, pickup evidence, investigation notes, and methodology changes for auditability.

## Potential Uses

- Measure financial exposure from illegitimate card-not-present credit-card transactions.
- Compare CNP Fraud across stores, brands, processors, merchant accounts, channels, markets, devices, and periods.
- Identify opportunities to improve authentication, transaction screening, device controls, velocity controls, order review, delivery verification, pickup verification, and dispute handling.
- Support fraud management, finance, e-commerce, digital ordering, delivery operations, customer service, cybersecurity, and merchant-processing teams.
- Reconcile point-of-sale, online ordering, mobile applications, delivery platforms, processors, banks, customer-service systems, and the general ledger.

## Interpretation Considerations

Higher CNP Fraud may reflect:

- higher CNP sales volume;
- stolen card credentials;
- account takeover;
- weak authentication;
- poor device controls;
- card testing;
- bot activity;
- delivery-address abuse;
- rapid digital growth;
- or improved fraud detection.

Lower CNP Fraud may reflect:

- stronger controls;
- lower CNP sales volume;
- stronger authentication;
- fewer fraudulent transactions;
- incomplete detection;
- unresolved cases;
- missing processor data;
- or classification changes.

A lower result does not automatically indicate stronger fraud control.

It may reflect:

- fewer CNP transactions;
- delayed chargebacks;
- incomplete integrations;
- missing evidence;
- unclassified fraud;
- or fraud absorbed by a marketplace.

A higher result does not automatically mean controls worsened.

It may reflect higher digital sales, broader data coverage, improved case matching, or a temporary attack campaign.

The KPI can create undesirable incentives if used alone, including:

- declining legitimate orders;
- creating excessive checkout friction;
- blocking valid customers;
- underreporting fraud;
- delaying case confirmation;
- or shifting cases to another category.

Results should be interpreted with:

- CNP sales volume;
- CNP transaction count;
- approval rate;
- decline rate;
- chargeback rate;
- Friendly Fraud;
- Gift Card Fraud;
- Total Chargebacks Fraud;
- refund rate;
- representment win rate;
- account-takeover incidents;
- authentication success rate;
- customer complaints;
- delivery-confirmation quality;
- and digital-sales growth.

Comparisons should use aligned fraud definitions, evidence standards, amount bases, transaction statuses, channels, authentication methods, reporting dates, currencies, and consolidation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned CNP Fraud Amount

CNP Fraud Amount = Sum of Fraudulent Credit Card Transactions

### CNP Fraud Transaction Count

CNP Fraud Transaction Count = Number of Qualifying Fraudulent Card-Not-Present Transactions

### Average CNP Fraud Amount

Average CNP Fraud Amount = CNP Fraud Amount ÷ CNP Fraud Transaction Count

### CNP Fraud Sales Ratio

CNP Fraud Sales Ratio = CNP Fraud Amount ÷ Qualifying CNP Card Sales × 100

### CNP Fraud Transaction Rate

CNP Fraud Transaction Rate = CNP Fraud Transaction Count ÷ Qualifying CNP Card Transaction Count × 100

### CNP Fraud Share of Chargebacks

CNP Fraud Share of Chargebacks = CNP Fraud Chargeback Amount ÷ Total Chargeback Amount × 100

### Net CNP Fraud Loss

Net CNP Fraud Loss = Gross CNP Fraud Exposure
+ Approved Fees and Secondary Costs
− Approved Recoveries

### CNP Fraud Recovery Rate

CNP Fraud Recovery Rate = Recovered CNP Fraud Amount ÷ Gross CNP Fraud Exposure × 100

### CNP Fraud Data-Completeness Percentage

CNP Fraud Data-Completeness Percentage = Cases With Valid Transaction, CNP Classification, Amount, Fraud Classification, Evidence, Status, Date, and Currency ÷ Total Candidate CNP Fraud Cases × 100

### CNP Transaction-Match Percentage

CNP Transaction-Match Percentage = CNP Fraud Cases Matched to an Original Order and Payment Transaction ÷ Total CNP Fraud Cases × 100

These supplementary measures are not part of the displayed source formula unless explicitly adopted.

## Relationship to Friendly Fraud

Friendly Fraud classifies disputes in which the customer later acknowledges making or authorizing the purchase.

CNP Fraud classifies fraudulent activity occurring in a card-not-present context.

A single transaction may qualify for both categories depending on the approved classification framework.

The methodology should define whether categories are mutually exclusive or overlapping.

## Relationship to Gift Card Fraud

A gift card may be purchased fraudulently through a card-not-present transaction.

Gift Card Fraud classifies the stored-value product or gift-card activity involved.

CNP Fraud classifies the payment channel or transaction context.

## Relationship to Total Chargebacks Fraud

CNP-related chargebacks may form part of Total Chargebacks Fraud.

Not all attempted or confirmed CNP fraud results in a chargeback.

The methodology should distinguish:

- attempted fraud;
- prevented fraud;
- settled fraud;
- chargeback-confirmed fraud;
- and net loss.

## Relationship to Profit Margin and Cash Flow

CNP Fraud can reduce Profit Margin and Operating Cash Flow through:

- chargeback loss;
- food and packaging cost;
- delivery cost;
- customer reimbursement;
- processor fees;
- fraud-screening fees;
- investigation cost;
- and delayed settlement.

Accounting and cash timing may differ from the original transaction date.

## Source Notes and Limitations

The source states:

With the growth of curbside pickup and native delivery, every brick and mortar restaurant has become a mobile online business which is dependent on credit card transactions where the card is not physically available for a chip verification. CNP fraud tracks chargebacks due to illegitimate credit card transactions.

The source formula reads:

CNP Fraud = Sum of fraudulent credit card transactions

It does not define:

- amount basis;
- transaction count;
- attempted versus completed fraud;
- chargeback-confirmed versus otherwise confirmed fraud;
- evidence standards;
- transaction statuses;
- online, mobile, telephone, curbside, delivery, marketplace, and other CNP channels;
- digital wallets and tokenized payments;
- 3-D Secure and other authentication controls;
- account takeover and stolen credentials;
- refunds;
- recoveries;
- reversals;
- representment;
- fees and secondary costs;
- reporting date;
- reporting period;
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
