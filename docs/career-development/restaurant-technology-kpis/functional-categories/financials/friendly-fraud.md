# Friendly Fraud

[Restaurant Technology KPIs](../../README.md) / [Financials KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Financials
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Financials KPI
- KPI: Friendly Fraud

## Faithful Source Transcription

### Description

Tracks the amount of credit card chargebacks due to customer forgetting they made the purchase.

### How Is It Calculated?

Friendly Fraud = Sum of chargebacks where customer acknowledges they made a purchase

## Source Calculation Classification

The displayed formula defines an additive chargeback measure:

Friendly Fraud = Sum of Qualifying Chargebacks

A source-aligned operational reading is:

Friendly Fraud Amount = Sum of Chargeback Amounts Where the Customer Acknowledges Making the Purchase

Example:

- Qualifying chargeback 1: `$42.50`
- Qualifying chargeback 2: `$78.00`
- Qualifying chargeback 3: `$29.50`
- Friendly Fraud Amount: `$150.00`

The source describes an amount, not a transaction count.

The source does not define:

- whether the measure uses disputed amount, chargeback amount, settled loss, or net loss;
- whether chargeback fees are included;
- what evidence qualifies as customer acknowledgment;
- whether acknowledgment must be written, recorded, processor-coded, or otherwise verified;
- whether the customer must explicitly state that they forgot the purchase;
- treatment of canceled disputes;
- treatment of representment wins and losses;
- treatment of pre-arbitration and arbitration;
- treatment of partial chargebacks;
- treatment of duplicate disputes;
- treatment of multiple chargebacks tied to one order;
- treatment of refunds issued before or after the dispute;
- treatment of processor recoveries;
- reporting period;
- dispute-date, chargeback-date, acknowledgment-date, resolution-date, or settlement-date basis;
- store, brand, channel, processor, legal-entity, or enterprise scope;
- treatment of card-present and card-not-present transactions;
- treatment of delivery platforms and marketplace orders;
- treatment of taxes, tips, gratuities, service charges, and delivery fees;
- currency conversion;
- zero and negative values;
- aggregation across stores and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Friendly Fraud Amount measures the total qualifying chargeback amount for disputes in which the customer acknowledges that they made or authorized the underlying purchase.

### Source-Aligned Calculation

Friendly Fraud Amount = Sum of Qualifying Chargeback Amounts

### Optional Count Calculation

Friendly Fraud Chargeback Count = Number of Qualifying Friendly-Fraud Chargebacks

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
- dollars per sales channel;
- or another approved currency and scope.

## Qualification Criteria

A chargeback should qualify only when the approved evidence indicates that the customer acknowledges making or authorizing the purchase.

Possible acknowledgment evidence includes:

- written customer statement;
- recorded customer-service communication;
- email confirmation;
- text-message confirmation;
- signed declaration;
- processor case note;
- issuer communication;
- dispute withdrawal;
- or another approved evidence type.

The organization should define:

- required evidence;
- approval authority;
- case-review standard;
- documentation retention;
- and dispute-status requirements.

## Chargeback Amount Basis

Possible amount bases include:

### Disputed Amount

The amount initially disputed by the customer.

### Chargeback Amount

The amount removed or withheld by the processor or acquirer.

### Gross Friendly-Fraud Exposure

Gross Friendly-Fraud Exposure = Sum of Qualifying Chargeback Amounts Before Recoveries

### Net Friendly-Fraud Loss

Net Friendly-Fraud Loss = Qualifying Chargeback Amounts
+ Chargeback Fees
+ Arbitration Fees
− Recovered Amounts
− Representment Recoveries
− Customer Repayments

The source does not specify which basis applies.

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

The methodology should state which stages are included.

### Open Cases

Open cases may be reported separately from resolved cases.

### Won Representments

A representment win may reduce or eliminate net Friendly-Fraud loss.

### Lost Representments

A representment loss may become a finalized Friendly-Fraud loss.

### Reversed Chargebacks

Reversed chargebacks should not remain in net loss unless another approved rule applies.

### Partial Recoveries

Partial recoveries should reduce net loss by the recovered amount.

## Transaction Scope

Possible qualifying payment methods include:

- credit cards;
- debit cards processed through card networks;
- digital wallets backed by cards;
- marketplace card transactions;
- and another approved card-based method.

The source specifically refers to credit card chargebacks.

### Card-Present Transactions

Possible card-present channels include:

- point of sale;
- tableside payment;
- kiosk;
- drive-thru;
- and another in-person channel.

### Card-Not-Present Transactions

Possible card-not-present channels include:

- online ordering;
- mobile applications;
- telephone orders;
- catering portals;
- delivery marketplaces;
- and another remote-payment channel.

Friendly Fraud can occur in either channel, but the source does not define channel treatment.

## Order and Customer Matching

The chargeback should be linked to the underlying:

- order;
- check;
- payment transaction;
- processor transaction;
- customer;
- store;
- brand;
- sales channel;
- and business date.

Matching may use:

- processor transaction identifier;
- authorization code;
- payment token;
- order identifier;
- check identifier;
- timestamp;
- amount;
- last four digits;
- customer account;
- delivery address;
- or another approved identifier.

## Refunds and Credits

### Pre-Dispute Refunds

A chargeback filed after a completed refund may indicate:

- settlement delay;
- duplicate reimbursement;
- customer misunderstanding;
- or abuse.

### Post-Dispute Refunds

Refunds issued after a chargeback should be reviewed to prevent duplicate customer reimbursement.

### Merchant Credits

Merchant credits and processor recoveries should be matched to the original case.

## Fees

Possible fees include:

- chargeback fee;
- retrieval fee;
- representment fee;
- pre-arbitration fee;
- arbitration fee;
- processor administration fee;
- and another approved dispute fee.

Fees should be reported separately or included only under a clearly labeled net-loss definition.

## Reporting Date Basis

Possible date bases include:

- original transaction date;
- dispute-opened date;
- chargeback-posted date;
- customer-acknowledgment date;
- representment date;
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

Chargeback activity may occur weeks or months after the original sale.

## Store and Enterprise Scope

### Store-Level Friendly Fraud

Store Friendly Fraud Amount = Sum of Qualifying Friendly-Fraud Chargebacks Attributed to the Store

### Brand-Level Friendly Fraud

Brand Friendly Fraud Amount = Sum of Qualifying Friendly-Fraud Chargebacks Attributed to the Brand

### Enterprise Friendly Fraud

Enterprise Friendly Fraud Amount = Sum of Consolidated Qualifying Friendly-Fraud Chargebacks After Approved Eliminations

### Centralized Merchant Accounts

When several stores share one merchant account, chargebacks should be attributed using the original transaction record.

### Marketplace Transactions

Marketplace disputes may be:

- handled by the restaurant;
- handled by the platform;
- deducted from remittances;
- absorbed by the platform;
- or handled under another agreement.

The selected treatment should be documented.

## Currency Conversion

Multi-currency chargebacks should be converted using an approved exchange-rate policy.

The methodology should define:

- source currency;
- settlement currency;
- reporting currency;
- exchange-rate source;
- exchange-rate date;
- processor conversion fees;
- and treatment of exchange differences.

## Zero and Invalid Values

### Zero Friendly Fraud

A zero result may indicate:

- no qualifying cases;
- no reported cases;
- incomplete processor data;
- unresolved classification;
- or missing acknowledgment evidence.

### Negative Friendly Fraud

A negative result may indicate:

- recovery;
- reversal;
- customer repayment;
- processor correction;
- prior-period adjustment;
- or data-quality error.

### Missing Evidence

A chargeback should not be classified as Friendly Fraud when required acknowledgment evidence is missing.

### Duplicate Cases

Duplicate processor records or repeated case imports can materially overstate the KPI.

### Unmatched Chargebacks

Chargebacks that cannot be linked to an original transaction should be reported separately.

## Aggregation Considerations

### Enterprise Total

Enterprise Friendly Fraud Amount = Sum of Qualifying Friendly-Fraud Chargeback Amounts

### Average Friendly-Fraud Amount

Average Friendly-Fraud Amount = Friendly Fraud Amount ÷ Friendly-Fraud Chargeback Count

### Friendly-Fraud Sales Ratio

Friendly-Fraud Sales Ratio = Friendly Fraud Amount ÷ Qualifying Card Sales × 100

### Friendly-Fraud Share of Chargebacks

Friendly-Fraud Share of Chargebacks = Friendly Fraud Amount ÷ Total Chargeback Amount × 100

### Rolling-Period Amount

A rolling-period result should sum qualifying chargebacks across the full approved window.

It should not sum overlapping published totals.

## Operational Considerations

- Maintain approved enterprise, brand, market, store, legal entity, merchant account, processor, acquirer, issuer, customer, order, check, payment transaction, authorization, chargeback case, reason code, channel, currency, transaction date, dispute date, acknowledgment date, resolution date, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define the required evidence for customer acknowledgment.
- Define disputed amount, chargeback amount, gross exposure, fees, recoveries, and net loss separately.
- Define open, won, lost, reversed, recovered, pre-arbitration, arbitration, and closed statuses.
- Define card-present, card-not-present, digital-wallet, marketplace, delivery, catering, and other channel treatment.
- Define refunds, credits, duplicate reimbursement, partial disputes, partial recoveries, and multiple disputes.
- Define dispute-date, chargeback-date, acknowledgment-date, resolution-date, and settlement-date reporting.
- Define shared merchant-account attribution.
- Define currency conversion and processor fees.
- Define zero, negative, missing, unmatched, duplicate, late, and reversed records.
- Define currency precision, rounding, targets, thresholds, and reporting frequency.
- Recalculate consolidated Friendly Fraud from aligned case-level amounts.
- Retain processor records, issuer notices, customer acknowledgments, order evidence, delivery evidence, receipts, refund records, representment documents, recovery records, case notes, and methodology changes for auditability.

## Potential Uses

- Measure chargeback exposure associated with customers who acknowledge making a purchase.
- Compare Friendly Fraud across stores, brands, processors, channels, markets, and periods.
- Identify opportunities to improve transaction descriptors, receipts, customer communication, digital-order confirmation, delivery evidence, and dispute handling.
- Support representment, customer-service, fraud-management, finance, and merchant-processing operations.
- Reconcile point-of-sale, online ordering, delivery, processor, bank, customer-service, and general-ledger systems.

## Interpretation Considerations

Higher Friendly Fraud may reflect:

- unclear card-statement descriptors;
- customers forgetting purchases;
- household-member purchases;
- delayed settlement;
- poor receipt visibility;
- weak order confirmation;
- recurring billing confusion;
- delivery disputes;
- or classification changes.

Lower Friendly Fraud may reflect:

- clear descriptors;
- stronger customer communication;
- better receipts;
- improved dispute handling;
- fewer chargebacks;
- incomplete evidence;
- unclassified cases;
- or missing processor data.

A lower result does not automatically indicate stronger fraud control.

It may reflect:

- incomplete case classification;
- unresolved disputes;
- missing customer acknowledgments;
- or chargebacks recorded under another category.

A higher result does not automatically mean intentional customer abuse.

It may reflect genuine confusion, forgotten purchases, family purchases, or unclear transaction descriptors.

The KPI can create undesirable incentives if used alone, including:

- pressuring customers to withdraw valid disputes;
- misclassifying unauthorized transactions;
- excluding unresolved cases;
- delaying case recognition;
- or ignoring customer-service failures.

Results should be interpreted with:

- Total Chargebacks Fraud;
- Card Not Present Fraud;
- chargeback count;
- total chargeback amount;
- card sales;
- refund rate;
- representment win rate;
- dispute-recovery rate;
- transaction descriptor quality;
- customer-service contacts;
- and delivery-confirmation quality.

Comparisons should use aligned qualification rules, evidence standards, amount definitions, lifecycle statuses, reporting dates, currencies, channels, and consolidation methods.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Friendly Fraud Amount

Friendly Fraud Amount = Sum of Chargebacks Where the Customer Acknowledges Making the Purchase

### Friendly-Fraud Chargeback Count

Friendly-Fraud Chargeback Count = Number of Qualifying Friendly-Fraud Chargebacks

### Average Friendly-Fraud Amount

Average Friendly-Fraud Amount = Friendly Fraud Amount ÷ Friendly-Fraud Chargeback Count

### Friendly-Fraud Sales Ratio

Friendly-Fraud Sales Ratio = Friendly Fraud Amount ÷ Qualifying Card Sales × 100

### Friendly-Fraud Share of Chargebacks

Friendly-Fraud Share of Chargebacks = Friendly Fraud Amount ÷ Total Chargeback Amount × 100

### Net Friendly-Fraud Loss

Net Friendly-Fraud Loss = Friendly-Fraud Chargeback Amount
+ Approved Fees
− Approved Recoveries

### Friendly-Fraud Recovery Rate

Friendly-Fraud Recovery Rate = Recovered Friendly-Fraud Amount ÷ Gross Friendly-Fraud Exposure × 100

### Friendly-Fraud Data-Completeness Percentage

Friendly-Fraud Data-Completeness Percentage = Cases With Valid Transaction, Amount, Classification, Evidence, Status, Date, and Currency ÷ Total Candidate Friendly-Fraud Cases × 100

### Transaction-Match Percentage

Transaction-Match Percentage = Friendly-Fraud Cases Matched to an Original Payment Transaction ÷ Total Friendly-Fraud Cases × 100

These supplementary measures are not part of the displayed source formula unless explicitly adopted.

## Relationship to Card Not Present Fraud

Card Not Present Fraud classifies disputes by transaction channel or fraud context.

Friendly Fraud classifies disputes by the customer’s later acknowledgment of the purchase.

A case may be card-not-present and also qualify as Friendly Fraud, depending on the approved classification framework.

The methodology should define whether categories are mutually exclusive or overlapping.

## Relationship to Total Chargebacks Fraud

Total Chargebacks Fraud represents a broader chargeback population.

Friendly Fraud is one possible component of that population.

When categories are mutually exclusive and collectively exhaustive:

Total Chargebacks Fraud Amount = Friendly Fraud Amount
+ Other Approved Chargeback-Fraud Categories

## Relationship to Refunds

Refunds are merchant-initiated credits.

Chargebacks are disputes processed through the payment network.

A refund and chargeback tied to the same transaction can create duplicate reimbursement if not reconciled.

## Relationship to Profit Margin and Cash Flow

Friendly-Fraud losses, chargeback fees, and delayed settlements can reduce Profit Margin and Operating Cash Flow.

Accounting and cash timing may differ from the original transaction date.

## Source Notes and Limitations

The source states:

Tracks the amount of credit card chargebacks due to customer forgetting they made the purchase.

The source formula reads:

Friendly Fraud = Sum of chargebacks where customer acknowledges they made a purchase

It does not define:

- amount basis;
- transaction count;
- evidence standards;
- dispute lifecycle;
- chargeback fees;
- representment;
- recoveries;
- reversals;
- partial disputes;
- duplicate disputes;
- refunds;
- card-present and card-not-present treatment;
- marketplace transactions;
- reporting date;
- reporting period;
- store, brand, channel, processor, and enterprise scope;
- centralized merchant-account attribution;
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
