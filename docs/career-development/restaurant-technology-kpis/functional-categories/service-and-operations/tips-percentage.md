# Tips %

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Independent — From Survival to Stability
- Source Label: Independent Level Service & Operations KPI
- KPI: Tips %

## Faithful Source Transcription

### Description

The Tips % metric tracks the average tip percentage as an Indicator of customer satisfaction.

### How Is It Calculated?

Tip % = Total Amount of Tips ÷ Total Sales Revenue Over Fixed Period of Time

The source uses “Tips %” in the KPI title and description, “Tip %” in the displayed formula, and capitalizes “Indicator.” Those differences are preserved above and normalized below.

## Source Description and Formula Difference

The KPI name includes a percentage symbol, but the displayed formula calculates a ratio:

Tip Ratio = Total Amount of Tips ÷ Total Sales Revenue Over a Fixed Period of Time

To express the result as a percentage:

Tips Percentage = Tip Ratio × 100

The multiplication by `100` is not shown in the source formula.

The source also describes the metric as an average tip percentage. The displayed formula is a ratio of period totals, not necessarily the simple average of individual check-level tip percentages.

These two methods can produce different results:

### Ratio of Period Totals

Tips Percentage = Total Qualifying Tips ÷ Total Qualifying Sales Revenue × 100

This approach weights transactions by sales value.

### Average of Individual Transaction Percentages

Average Transaction Tip Percentage = Sum of Individual Qualifying Transaction Tip Percentages ÷ Number of Qualifying Transactions

This approach gives each transaction equal weight regardless of sales value.

The source formula supports the ratio-of-totals approach.

## Cleaned Operational Interpretation

### Definition

Tips % represents qualifying tip value divided by qualifying sales revenue for the same reporting period and scope.

### Normalized Calculation

Tip Ratio = Total Qualifying Tip Amount ÷ Total Qualifying Sales Revenue

Tips Percentage = Tip Ratio × 100

The source does not specify whether the result should be rounded or displayed with a particular number of decimal places.

### Result Type

Under the displayed formula, the result before multiplying by `100` is a dimensionless ratio.

When presented as a percentage:

- `0%` indicates no qualifying tips relative to positive qualifying sales revenue;
- `10%` indicates qualifying tips equal one-tenth of qualifying sales revenue;
- `20%` indicates qualifying tips equal one-fifth of qualifying sales revenue; and
- a result above `100%` can occur when qualifying tips exceed qualifying sales revenue, which may reflect exceptional transactions, low or negative revenue, incorrect scope, adjustments, or data-quality issues.

These are mathematical implications of the source formula.

### Numerator-and-Denominator Alignment

For the calculation to be meaningful, tips and sales revenue should use the same:

- reporting period;
- location, brand, channel, and service-mode scope;
- transaction population;
- currency;
- business-date and time-zone rules;
- transaction-status rules; and
- treatment of cancellations, voids, refunds, discounts, taxes, fees, service charges, gratuities, and adjustments.

Tips from transactions excluded from sales revenue should not ordinarily remain in the numerator unless the implementation explicitly defines a different scope.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as a tip;
2. what qualifies as sales revenue;
3. whether automatic gratuities and service charges are included;
4. whether cash tips are captured;
5. whether taxes, discounts, fees, delivery charges, and surcharges are included in sales revenue;
6. how refunds, reversals, chargebacks, and tip adjustments are treated;
7. whether the KPI is calculated by transaction, employee, shift, location, channel, or enterprise;
8. the reporting period; and
9. the included locations, brands, channels, service modes, employee groups, currencies, and ownership scope.

### Possible Tip Definitions

The source does not define Total Amount of Tips.

Possible qualifying tip components may include:

- credit-card tips;
- debit-card tips;
- cash tips;
- digital-wallet tips;
- app tips;
- first-party delivery tips;
- third-party delivery tips;
- catering tips;
- room-service tips;
- tip adjustments entered after authorization;
- distributed pooled tips;
- retained individual tips;
- automatic gratuities;
- service charges;
- mandatory fees;
- or another approved tip-related amount.

These components are not interchangeable.

The implementation should distinguish voluntary tips from mandatory charges when they have different legal, accounting, payroll, or operational treatment.

### Voluntary Tips Versus Automatic Gratuities

A voluntary tip is selected by the guest.

An automatic gratuity may be added by policy, party size, event type, or service mode.

Possible treatments include:

- include voluntary tips only;
- include voluntary tips and automatic gratuities;
- report automatic gratuities separately;
- include only amounts distributed to employees;
- include all guest-paid gratuity amounts;
- or use another approved rule.

The source does not specify whether automatic gratuities qualify.

Combining voluntary and mandatory amounts can materially change interpretation as an indicator of customer satisfaction.

### Service Charges and Fees

Service charges may be presented to guests in ways that resemble gratuities but may have different accounting or employee-distribution treatment.

The implementation should define treatment of:

- service charges;
- delivery fees;
- hospitality charges;
- event fees;
- administrative fees;
- resort or room-service charges;
- large-party fees;
- marketplace fees;
- convenience fees;
- and other mandatory surcharges.

Amounts not treated as tips under the approved operating model should not be silently included in the tip numerator.

### Cash-Tip Capture

Cash tips may not be fully recorded in point-of-sale, payroll, or payment systems.

Possible approaches include:

- include only declared cash tips;
- include cash tips recorded in the point-of-sale system;
- include payroll-reported cash tips;
- estimate cash tips;
- exclude cash tips with disclosure;
- or use another approved source.

Incomplete cash-tip capture can understate the numerator and can affect comparisons among locations, channels, employees, or service modes.

The source does not define a cash-tip method.

### Possible Sales-Revenue Definitions

The source does not define Total Sales Revenue.

Possible implementation approaches include:

- gross sales before discounts;
- gross sales after item-level discounts;
- net sales after all discounts;
- merchandise or food-and-beverage sales only;
- sales excluding taxes;
- sales including taxes;
- sales excluding tips;
- sales excluding service charges;
- sales including delivery charges;
- recognized accounting revenue;
- customer-paid subtotal;
- settled transaction sales;
- or another approved revenue measure.

These approaches are not interchangeable.

The denominator should not include the tip amount itself unless the organization intentionally defines sales revenue that way and discloses the treatment.

### Tax Treatment

The source does not state whether sales revenue includes taxes.

Including taxes generally increases the denominator without increasing voluntary tips by the same accounting amount, which can reduce the reported tip percentage.

The implementation should define treatment of:

- sales tax;
- value-added tax;
- local hospitality tax;
- excise tax;
- alcohol tax;
- delivery tax;
- and tax adjustments.

Tax-inclusive and tax-exclusive tip percentages should not be compared without disclosure.

### Discount and Promotion Treatment

Discounts and promotions can affect the denominator and guest tipping behavior.

The implementation should define treatment of:

- coupons;
- loyalty rewards;
- employee discounts;
- complimentary items;
- manager comps;
- gift-card promotions;
- third-party-funded promotions;
- restaurant-funded promotions;
- fixed-price offers;
- bundles;
- and order-level discounts.

A guest may tip based on pre-discount value, post-discount value, or another amount. The source does not define the intended sales basis.

### Refunds, Reversals, and Tip Adjustments

The implementation should define treatment of:

- full refunds;
- partial refunds;
- tip refunds;
- tip reversals;
- post-settlement tip changes;
- chargebacks;
- disputed transactions;
- duplicate charges;
- payment failures;
- voided checks;
- reopened checks;
- and retroactive corrections.

A refund may reverse sales, tips, or both. Numerator and denominator treatment should remain aligned.

### Zero and Negative Sales Revenue

Special handling is required when qualifying sales revenue is zero or negative.

- If sales revenue is zero, the displayed calculation is undefined.
- If sales revenue is near zero, the result can become unusually large.
- Negative sales can result from refunds, reversals, chargebacks, or accounting adjustments.
- Positive tips paired with zero or negative revenue require exception handling.

The source does not provide rules for these cases.

### Transaction-Level Versus Period-Level Calculation

The displayed formula uses total tips divided by total sales revenue over a fixed period.

This is a weighted period-level measure.

For transaction-level analysis:

Transaction Tip Percentage = Qualifying Transaction Tip Amount ÷ Qualifying Transaction Sales Revenue × 100

Period-level reporting may then use:

- ratio of totals;
- simple average of transaction percentages;
- median transaction percentage;
- employee-level average;
- check-level average;
- or another approved method.

Only the ratio of totals directly matches the displayed source formula.

### Employee and Tip-Pool Attribution

Tips may be associated with:

- one server;
- several employees;
- a tip pool;
- a shift;
- a location;
- a bar team;
- kitchen employees;
- delivery employees;
- contractors;
- or another distribution group.

Possible attribution methods include:

- employee who closed the check;
- employee assigned to the table;
- employee receiving the tip;
- proportional tip-pool allocation;
- shift-level attribution;
- location-level attribution;
- or no employee attribution.

The source does not define an employee-attribution method.

Distributed payroll tips may differ from guest-paid tips because of pooling, tip-outs, corrections, fees, and timing.

### Guest-Paid Tips Versus Employee-Received Tips

The numerator can represent different concepts:

- tips paid by guests;
- tips settled through payment systems;
- tips declared by employees;
- tips allocated through a pool;
- tips distributed through payroll;
- net tips after tip-outs;
- net tips after processing deductions;
- or another approved measure.

These values may differ.

The source appears to refer to customer tipping behavior, but it does not explicitly state whether the numerator should be guest-paid or employee-received tip value.

### Channel and Service-Mode Considerations

Tipping behavior and tip availability differ across:

- full-service dining;
- counter service;
- drive-thru;
- pickup;
- curbside;
- first-party delivery;
- third-party delivery;
- catering;
- room service;
- bar service;
- kiosks;
- mobile ordering;
- and other channels.

Some channels may:

- suppress tipping;
- prompt a fixed tip;
- default to a suggested percentage;
- calculate tips on different revenue bases;
- allow post-transaction tips;
- route tips to third parties;
- or record tips in separate systems.

Comparisons should use consistent definitions or clearly segment channels and service modes.

### Tip-Prompt and Interface Effects

Digital payment interfaces can influence recorded tips through:

- suggested percentages;
- default selections;
- tip-button order;
- pre-tax or post-tax calculation basis;
- custom-tip options;
- no-tip visibility;
- screen orientation;
- staff presentation;
- and timing of the prompt.

The source does not address interface design.

Changes in tip percentage may therefore reflect payment-interface changes as well as customer experience.

### Customer-Satisfaction Interpretation

The source describes Tips % as an indicator of customer satisfaction.

A higher tip percentage may be associated with positive customer experience, but the metric does not by itself establish customer satisfaction.

Tips may also be affected by:

- local tipping norms;
- service model;
- guest demographics;
- income and spending patterns;
- group size;
- menu price;
- taxes and fees;
- automatic gratuities;
- tip prompts;
- payment method;
- channel;
- employee behavior;
- discounts;
- loyalty;
- weather;
- events;
- and data-capture completeness.

A lower tip percentage does not by itself prove poor satisfaction, and a higher percentage does not by itself prove strong satisfaction.

The source provides no validation method linking tips to customer-satisfaction survey results.

### Small-Denominator Considerations

Tip percentages can be unstable when sales revenue is small.

For example:

- a $5 tip on $20 in sales produces `25%`;
- a $5 tip on $500 in sales produces `1%`.

Possible reporting controls include:

- minimum sales revenue;
- minimum transaction count;
- minimum guest count;
- minimum number of shifts;
- rolling periods;
- suppression of very small samples;
- or stability flags.

The source does not define minimum-volume rules.

### Currency Considerations

When multiple currencies are included, tips and sales revenue should be converted using the same approved foreign-exchange method.

Possible methods include:

- transaction-date rate;
- settlement-date rate;
- payment-date rate;
- period-average rate;
- period-end rate;
- budget rate;
- or another approved rate.

Mixing currencies without conversion makes the ratio invalid.

### Aggregation Considerations

Tips % can be aggregated in different ways.

#### Ratio of Totals

Aggregate Tips Percentage = Total Qualifying Tips ÷ Total Qualifying Sales Revenue × 100

This approach weights locations, employees, shifts, or channels by sales revenue.

#### Average of Individual Ratios

Average Tips Percentage = Sum of Individual Qualifying Tip Percentages ÷ Number of Included Units

This approach gives each included unit equal weight regardless of sales revenue.

These methods can produce different results.

The source formula supports the ratio of totals but does not explicitly define enterprise aggregation.

### Operational Considerations

- Maintain approved transaction, payment, tip, employee, shift, location, channel, service-mode, revenue, and currency identifiers.
- Define the authoritative tip source.
- Define the authoritative sales-revenue source.
- Define whether voluntary tips, cash tips, automatic gratuities, service charges, and mandatory fees are included.
- Distinguish guest-paid tips from employee-declared, pooled, allocated, and payroll-distributed tips.
- Define the denominator as gross sales, net sales, subtotal, accounting revenue, or another approved sales measure.
- Define treatment of taxes, discounts, promotions, loyalty rewards, comps, gift cards, delivery fees, service charges, and surcharges.
- Exclude the tip amount from sales revenue unless intentional and disclosed.
- Define treatment of refunds, reversals, chargebacks, voids, reopened checks, post-settlement tip adjustments, and disputed transactions.
- Align tip and sales records to the same transaction population and reporting period.
- Define treatment of cash tips and incomplete cash-tip capture.
- Define employee and tip-pool attribution rules.
- Prevent duplicate tip recognition across point-of-sale, payment, payroll, delivery-provider, and accounting systems.
- Define treatment of third-party delivery and marketplace tips.
- Define the reporting period, business date, and time zone.
- Define whether the result is presented as a decimal ratio or percentage.
- Define rounding and decimal precision.
- Prevent division by zero when qualifying sales revenue is zero.
- Flag near-zero and negative sales revenue.
- Define minimum revenue, transaction, guest, or shift exposure for detailed reporting.
- Use consistent location, brand, employee, shift, channel, service-mode, ownership, and currency scope.
- Establish foreign-exchange rules when multiple currencies are included.
- Define aggregate reporting as ratio of totals, average of ratios, or another approved method.
- Reconcile tips with payment, point-of-sale, payroll, tip-pool, bank-settlement, delivery-provider, and accounting records.
- Reconcile sales revenue with point-of-sale, payment, refund, tax, general-ledger, and financial records.
- Apply the same tip, revenue, tax, fee, discount, status, timing, attribution, currency, and aggregation rules across comparison periods.
- Retain tip definitions, revenue mappings, fee classifications, attribution rules, exclusions, adjustments, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure qualifying tip value relative to qualifying sales revenue.
- Compare tip percentages across periods, locations, shifts, employees, channels, and service modes.
- Identify unexpected changes in tipping behavior.
- Support service, training, staffing, payment-interface, payroll, and guest-experience review.
- Evaluate whether menu, pricing, discount, fee, service-model, or tip-prompt changes correspond with tip-percentage changes.
- Compare voluntary tips with automatic gratuities and service charges when separately classified.
- Provide context for Customer Satisfaction, Server Errors Per Guest, Training Compliance, Table Turnover Rate by Server, Average Ticket Time, and Customer Retention.
- Support reconciliation among point-of-sale, payment, payroll, delivery-provider, bank-settlement, and accounting records.
- Identify changes requiring operations, finance, payroll, technology, training, integration, or data-quality review.

## Interpretation Considerations

A higher Tips % result indicates more qualifying tip value relative to qualifying sales revenue.

A lower result indicates less qualifying tip value relative to qualifying sales revenue.

The result may change because of:

- customer experience;
- service quality;
- local tipping norms;
- service mode;
- channel mix;
- guest mix;
- menu pricing;
- discounts and promotions;
- taxes and fees;
- automatic gratuities;
- payment method;
- tip-prompt design;
- employee mix;
- shift mix;
- group size;
- cash-tip capture;
- refunds and adjustments;
- transaction scope;
- and data quality.

A higher result does not by itself prove stronger customer satisfaction.

A lower result does not by itself prove weaker customer satisfaction.

A period-level ratio of totals can rise even when many individual transaction tip percentages decline if the sales mix shifts toward highly tipped transactions.

An average of transaction percentages can move differently from the ratio of totals.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Voluntary Tip Percentage

Voluntary Tip Percentage = Total Qualifying Voluntary Tips ÷ Total Qualifying Sales Revenue × 100

### Automatic Gratuity Percentage

Automatic Gratuity Percentage = Total Qualifying Automatic Gratuities ÷ Total Qualifying Sales Revenue × 100

### Guests Who Tipped Rate

Guests Who Tipped Rate = Number of Qualifying Guests or Transactions With a Positive Voluntary Tip ÷ Total Qualifying Guests or Transactions

### Average Tip Amount

Average Tip Amount = Total Qualifying Tip Amount ÷ Number of Qualifying Tipped Transactions

### Median Transaction Tip Percentage

Median Transaction Tip Percentage = Median of Individual Qualifying Transaction Tip Percentages

These are supplementary implementation options and are not part of the displayed source formula.

## Relationship to Customer Satisfaction

Customer Satisfaction may measure survey responses, ratings, complaints, or another approved guest-perception measure.

Tips % measures tip value relative to sales revenue.

The source presents Tips % as an indicator of customer satisfaction, but it does not define a direct causal relationship or validation method.

The measures should be reviewed together rather than treated as interchangeable.

## Relationship to Server Errors Per Guest

Server Errors Per Guest measures qualifying error occurrences relative to guests served.

Server errors may affect tipping behavior, but some errors may be corrected without reducing tips, and lower tips may occur without a recorded server error.

The source does not define a combined calculation.

## Relationship to Training Compliance

Training Compliance may measure completion of required training.

Training may influence service behavior and tipping outcomes, but compliance does not guarantee a particular tip percentage.

The source does not define a direct causal relationship.

## Relationship to Table Turnover Rate by Server

Table Turnover Rate by Server may measure table-use cycles or guest-flow efficiency by employee.

Faster turnover can affect service intensity, guest experience, and tipping behavior, but the direction of the relationship is not defined by the source.

Comparisons should consider guest volume, table size, shift conditions, and service model.

## Relationship to Average Ticket Time

Average Ticket Time may measure order or service duration.

Longer or shorter service duration can affect tipping behavior, but timing alone does not establish customer satisfaction or tip outcomes.

The source does not define a combined formula.

## Source Notes and Limitations

The source defines Tip % as Total Amount of Tips divided by Total Sales Revenue Over Fixed Period of Time and states that the Tips % metric tracks the average tip percentage as an indicator of customer satisfaction.

It does not define:

- whether “Tips %” and “Tip %” are intended to mean the same thing;
- whether the result is a ratio or percentage;
- whether multiplication by `100` is required;
- whether the result is a ratio of totals or an average of transaction-level percentages;
- Total Amount of Tips;
- Total Sales Revenue;
- treatment of cash tips;
- treatment of voluntary tips, automatic gratuities, service charges, and mandatory fees;
- treatment of third-party delivery tips;
- whether the numerator represents guest-paid, declared, pooled, allocated, or payroll-distributed tips;
- treatment of taxes, discounts, promotions, loyalty rewards, comps, gift cards, delivery charges, and surcharges;
- treatment of refunds, reversals, chargebacks, voids, reopened checks, disputed transactions, and post-settlement tip adjustments;
- employee or tip-pool attribution;
- treatment of zero, near-zero, or negative sales revenue;
- minimum transaction, guest, shift, or sales exposure;
- aggregation across employees, shifts, locations, channels, or service modes;
- how the result is validated as an indicator of customer satisfaction;
- the reporting period;
- location, brand, employee, shift, channel, service-mode, ownership, or currency scope;
- foreign-exchange rules;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
