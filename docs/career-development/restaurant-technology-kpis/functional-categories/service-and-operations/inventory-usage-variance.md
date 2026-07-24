# Inventory Usage Variance

[Restaurant Technology KPIs](../../README.md) / [Service & Operations KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Service & Operations
- Business-Maturity Level: Multi-Unit — From Plateau to Growth
- Source Label: Multi-Unit Level Service & Operations KPI
- KPI: Inventory Usage Variance

## Faithful Source Transcription

### Description

Comparing the theoretical usage over the actual usage to better understand is portion control correct, is there wastage, theft, etc. At minimum, stores should be doing this on a weekly basis, and high value items might be compared on a daily basis. A common practice is to bonus store managers based on the variance % to ensure they are incentivised to control this value.

### How Is It Calculated?

Variance = Theoretical / Actual

Theoretical = Quantity of sales x Recipe

Actual = Opening Count + Deliveries - Returns +/- Transfers - Closing Count

The source wording, slash notation, `x`, `+/-`, and spelling “incentivised” are preserved above and normalized below.

## Source Calculation Classification

The displayed Variance formula calculates a theoretical-to-actual usage ratio:

Theoretical-to-Actual Usage Ratio = Theoretical Usage ÷ Actual Usage

To express the source ratio as a percentage:

Theoretical-to-Actual Usage Percentage = Theoretical Usage ÷ Actual Usage × 100

The multiplication by `100` is not shown in the source formula.

When the source ratio is used:

- `1.00` or `100%` indicates theoretical usage equals actual usage;
- a result below `1.00` or below `100%` indicates actual usage exceeds theoretical usage;
- a result above `1.00` or above `100%` indicates theoretical usage exceeds actual usage; and
- the calculation is undefined when Actual Usage equals zero.

The displayed formula is a ratio rather than an arithmetic variance difference.

A separate quantity variance may be calculated as:

Inventory Usage Variance Quantity = Actual Usage − Theoretical Usage

A separate percentage variance may be calculated as:

Inventory Usage Variance Percentage = (Actual Usage − Theoretical Usage) ÷ Theoretical Usage × 100

Those difference-based formulas are operational interpretations and are not shown verbatim in the source.

The source also provides component calculations:

Theoretical Usage = Quantity of Sales × Recipe

Actual Usage = Opening Count + Deliveries − Returns ± Transfers − Closing Count

The displayed formulas do not define:

- the item or ingredient grain;
- the authoritative unit of measure;
- whether sales quantity means menu items, portions, transactions, or another unit;
- recipe quantity, yield, or version rules;
- the meaning of Returns;
- whether inbound and outbound transfers are recorded separately;
- treatment of production, waste, spoilage, theft, employee meals, comps, refunds, voids, or substitutions;
- physical-count requirements;
- reporting-period boundaries;
- treatment of zero or negative actual or theoretical usage;
- or aggregation across items and locations.

## Cleaned Operational Interpretation

### Definition

Inventory Usage Variance compares the quantity or value of inventory that should have been consumed according to qualifying sales and approved recipes with the quantity or value of inventory that was actually consumed according to opening inventory, receipts, returns, transfers, and closing inventory.

### Source-Aligned Ratio

Theoretical-to-Actual Usage Ratio = Qualifying Theoretical Usage ÷ Qualifying Actual Usage

Theoretical-to-Actual Usage Percentage = Qualifying Theoretical Usage ÷ Qualifying Actual Usage × 100

### Difference-Based Operational Variance

Inventory Usage Variance Quantity = Qualifying Actual Usage − Qualifying Theoretical Usage

Inventory Usage Variance Percentage = (Qualifying Actual Usage − Qualifying Theoretical Usage) ÷ Qualifying Theoretical Usage × 100

Under the difference-based convention:

- a positive variance indicates actual usage exceeds theoretical usage;
- zero indicates actual usage equals theoretical usage; and
- a negative variance indicates actual usage is less than theoretical usage.

The implementation should label the ratio and difference-based measures distinctly because their direction and numeric scale differ.

### Result Types

The source ratio is ordinarily a nonnegative decimal or percentage when both theoretical and actual usage are nonnegative.

Examples:

- Theoretical Usage `95`, Actual Usage `100` produces a source ratio of `0.95` or `95%`;
- Theoretical Usage `100`, Actual Usage `100` produces `1.00` or `100%`;
- Theoretical Usage `105`, Actual Usage `100` produces `1.05` or `105%`.

The difference-based quantity variance uses the item’s approved unit of measure.

Examples:

- Actual Usage `100`, Theoretical Usage `95` produces a quantity variance of `5`;
- Actual Usage `100`, Theoretical Usage `100` produces `0`;
- Actual Usage `95`, Theoretical Usage `100` produces `-5`.

The difference-based percentage ordinarily has no fixed upper or lower bound.

The source does not specify rounding or decimal precision.

### Interpretation Direction

The source states that comparison can help evaluate:

- portion control;
- wastage;
- theft;
- and related inventory-control concerns.

A variance does not by itself establish the cause.

Actual usage above theoretical usage may also reflect:

- inaccurate opening or closing counts;
- unrecorded deliveries;
- unrecorded transfers;
- incorrect recipe quantities;
- recipe-yield loss;
- production waste;
- spoilage;
- employee meals;
- complimentary items;
- test products;
- sampling;
- substitutions;
- missed sales;
- unit-of-measure errors;
- or transaction timing.

Actual usage below theoretical usage may also reflect:

- overcounted closing inventory;
- understated opening inventory;
- recorded sales that were not fulfilled;
- voided or refunded items remaining in sales quantity;
- incorrect recipes;
- favorable portioning;
- unrecorded returns;
- delayed depletion;
- or data-integration errors.

Root cause requires supporting evidence.

### Theoretical Usage

The source defines:

Theoretical = Quantity of sales x Recipe

A normalized item-level calculation is:

Theoretical Ingredient Usage = Sum of Qualifying Sold Menu-Item Quantity × Approved Recipe Quantity per Menu Item

When several menu items consume the same ingredient:

Total Theoretical Ingredient Usage = Sum of Theoretical Ingredient Usage Across All Qualifying Menu Items

Theoretical usage represents expected depletion under approved recipes, yields, portions, and qualifying sales.

### Quantity of Sales

The implementation should define the sales quantity used in theoretical usage.

Possible units include:

- menu-item quantity sold;
- order-line quantity;
- portion count;
- serving count;
- batch-equivalent quantity;
- weight sold;
- volume sold;
- transaction count;
- or another approved quantity.

Transaction count should not be substituted for item quantity when transactions contain different item quantities.

The sales population should define treatment of:

- completed sales;
- fulfilled orders;
- paid orders;
- cancelled orders;
- rejected orders;
- voids;
- refunds;
- partial refunds;
- remakes;
- replacements;
- complimentary items;
- employee meals;
- training orders;
- test orders;
- loyalty redemptions;
- catering;
- subscriptions;
- and marketplace orders.

### Recipe Quantity

Recipe quantity represents the approved amount of an inventory item expected to be consumed for one qualifying unit of a sold menu item.

Possible recipe components include:

- ingredient quantity;
- preparation yield;
- cook-loss factor;
- trim-loss factor;
- batch yield;
- portion size;
- garnish;
- condiment;
- packaging;
- and another approved component.

The source does not define whether the recipe uses gross input quantity, net edible quantity, finished yield, or standard portion quantity.

### Recipe Versioning

Recipes may change because of:

- menu updates;
- portion changes;
- supplier changes;
- reformulation;
- inflation response;
- local variation;
- limited-time offers;
- substitutions;
- equipment changes;
- or another operational decision.

The implementation should maintain effective-dated recipe versions.

Each sale should be matched to the recipe version active for that location, brand, channel, menu item, and business date.

Using a current recipe for historical sales can restate theoretical usage incorrectly.

### Recipe Yield

A recipe may convert raw inventory into a prepared component or finished product.

Possible yield considerations include:

- trim loss;
- cook loss;
- thaw loss;
- evaporation;
- drainage;
- batch residue;
- portioning loss;
- and quality rejection.

A possible yield-adjusted calculation is:

Theoretical Raw Usage = Theoretical Finished Quantity ÷ Approved Yield Percentage

This is an implementation example and is not shown in the source.

Yield factors should not be added silently when the approved recipe already includes gross input quantities.

### Actual Usage

The source defines:

Actual = Opening Count + Deliveries − Returns +/- Transfers − Closing Count

A normalized calculation with transfers separated is:

Actual Usage = Opening Inventory + Deliveries − Returns to Supplier + Inbound Transfers − Outbound Transfers − Closing Inventory

The calculation measures inventory depletion during the reporting period after accounting for inventory entering and leaving the item-location population.

### Opening Count

Opening Count should represent qualifying inventory available at the beginning of the reporting period.

The implementation should define whether it uses:

- physical count;
- perpetual system balance;
- reconciled balance;
- prior-period closing count;
- first valid snapshot;
- or another approved value.

Opening Count should use the same:

- item identifier;
- location;
- unit of measure;
- inventory status;
- valuation basis when value is used;
- and business-time boundary

as Closing Count.

### Closing Count

Closing Count should represent qualifying inventory available at the end of the reporting period.

Possible sources include:

- physical count;
- perpetual system balance;
- reconciled balance;
- final valid snapshot;
- or another approved value.

A count taken after period close may require transactions between the period end and count timestamp to be reversed.

The source does not define count timing.

### Deliveries

Deliveries may include:

- supplier receipts;
- warehouse receipts;
- commissary receipts;
- emergency purchases;
- direct-store deliveries;
- production receipts;
- or another approved inbound transaction.

The implementation should define whether deliveries are counted when:

- shipped;
- received;
- accepted;
- put away;
- quality approved;
- invoiced;
- or available for use.

A delivery that is rejected, damaged, or quarantined should not automatically increase usable inventory.

### Returns

The source subtracts Returns but does not define the term.

Possible meanings include:

- returns to supplier;
- warehouse returns;
- commissary returns;
- customer returns;
- product sent back from another location;
- or another transaction.

Returns to a supplier ordinarily reduce available inventory.

Customer-returned food may not be reusable and may instead require waste treatment.

The implementation should define the return type and inventory effect.

### Transfers

The source uses `+/- Transfers`.

A normalized calculation separates:

- inbound transfers, which increase the item-location inventory population; and
- outbound transfers, which decrease it.

Actual Usage = Opening Inventory + Deliveries − Returns + Inbound Transfers − Outbound Transfers − Closing Inventory

Transfers should use:

- matched sending and receiving location identifiers;
- matched item identifiers;
- matched units of measure;
- approved dispatch and receipt timestamps;
- and defined treatment of in-transit loss or timing differences.

An outbound transfer in one period and inbound receipt in another can distort both locations unless timing rules are defined.

### Production and Prepared Inventory

Restaurant inventory may move through several states:

- raw ingredient;
- prepared component;
- batch;
- finished product;
- held product;
- and waste.

Production can consume one inventory item and create another.

The implementation should define whether production transactions are:

- incorporated through recipe depletion;
- recorded as transfers between inventory states;
- included as receipts of prepared items;
- or handled through another approved method.

Double counting can occur when the same production is included in both recipe depletion and inventory-state transfers.

### Waste and Spoilage

Waste may include:

- preparation waste;
- overproduction;
- spoilage;
- expiration;
- damage;
- contamination;
- quality rejection;
- dropped product;
- returned product;
- and another approved category.

The source suggests that variance can help identify wastage but does not include a separate waste term in the Actual Usage formula.

Recorded waste may be:

- included in Actual Usage through inventory depletion;
- compared as a known explanation for variance;
- excluded from unexplained variance;
- or reported separately.

A possible reconciliation is:

Actual Usage = Theoretical Usage + Recorded Waste + Recorded Non-Sales Usage + Unexplained Usage Variance

This is an operational reconciliation and is not shown in the source.

### Theft and Unexplained Loss

The source lists theft as a possible concern.

Variance should not be labeled theft without supporting investigation.

Unexplained usage can also arise from:

- count error;
- recipe error;
- transfer timing;
- delivery error;
- unit conversion;
- missed waste;
- missed sales;
- system integration;
- or another cause.

Possible classifications include:

- explained operational usage;
- recorded waste;
- count adjustment;
- suspected loss;
- confirmed theft;
- unresolved variance;
- or another approved category.

### Portion Control

Theoretical usage relies on approved recipe portions.

Actual usage above theoretical usage may be consistent with overportioning, but the conclusion requires evidence such as:

- portion audits;
- scale checks;
- recipe observations;
- batch-yield checks;
- station audits;
- or another approved control.

Actual usage below theoretical usage may indicate underportioning, but it may also reflect count or recipe errors.

### Units of Measure

Inventory and recipe systems may use:

- each;
- case;
- pack;
- pound;
- ounce;
- gram;
- kilogram;
- gallon;
- liter;
- milliliter;
- portion;
- batch;
- or another unit.

Theoretical and actual usage must be converted to the same authoritative unit before comparison.

The implementation should maintain effective-dated conversion factors for:

- purchase unit;
- storage unit;
- recipe unit;
- count unit;
- transfer unit;
- sales unit;
- and reporting unit.

Incorrect conversion can create large false variances.

### Item and Ingredient Identity

The implementation should maintain approved identifiers for:

- inventory item;
- ingredient;
- prepared component;
- menu item;
- recipe;
- supplier item;
- warehouse item;
- point-of-sale item;
- and location-specific item.

One ingredient may have several supplier identifiers or pack sizes.

Several ingredient identifiers may represent approved substitutes for one recipe component.

Identity mappings should be effective-dated and auditable.

### Substitutions

An approved substitute may replace the recipe item.

Possible treatments include:

- update the active recipe;
- map the substitute to the original ingredient equivalent;
- calculate theoretical usage using the substitute quantity;
- report substitution usage separately;
- or another approved rule.

Using the original recipe while consuming a substitute can create artificial variance for both items.

### Complimentary Items and Employee Meals

Complimentary items, employee meals, samples, and promotional giveaways consume inventory.

Possible treatments include:

- include them in qualifying sales quantity at zero revenue;
- record them as approved non-sales usage;
- include them in theoretical usage through a separate transaction type;
- or another approved method.

Excluding them from theoretical usage while allowing inventory depletion will create positive difference-based variance.

### Voids, Refunds, Remakes, and Replacements

A void or refund does not always mean inventory was not consumed.

Possible cases include:

- order voided before preparation;
- order voided after preparation;
- refund after consumption;
- remake after an error;
- replacement item;
- partial refund;
- chargeback;
- or another event.

The implementation should define whether each event affects:

- sales quantity;
- theoretical usage;
- actual usage;
- waste;
- or service-recovery usage.

### Count Accuracy

Physical-count quality directly affects Actual Usage.

Possible count controls include:

- standardized count sheets;
- item-location sequence;
- count-unit definitions;
- blind counts;
- recount thresholds;
- manager review;
- timestamp capture;
- photo evidence;
- dual counts for high-value items;
- and reconciliation to system balances.

A count error can create variance in one period and reverse it in the next.

### Perpetual Inventory

Perpetual inventory can estimate opening and closing balances between physical counts.

Accuracy depends on complete and correct recording of:

- receipts;
- sales depletion;
- recipes;
- production;
- transfers;
- returns;
- waste;
- adjustments;
- and units of measure.

The implementation should disclose whether results use physical counts, perpetual balances, or a combination.

### Negative Inventory

Negative system inventory may result from:

- missed receiving;
- delayed posting;
- overselling;
- incorrect recipe depletion;
- duplicate depletion;
- transfer mismatch;
- unit conversion error;
- or another issue.

Negative opening or closing counts can produce misleading Actual Usage.

Negative balances should be investigated and handled under an approved policy rather than silently accepted.

### Reporting Period

The source recommends:

- at least weekly comparison for stores; and
- possible daily comparison for high-value items.

The implementation should define:

- business date;
- reporting-period start and end;
- time zone;
- overnight operations;
- count cutoff;
- transaction cutoff;
- and late-arriving data.

Possible periods include:

- day;
- business day;
- week;
- fiscal week;
- month;
- fiscal period;
- or another approved interval.

### Daily and Weekly Cadence

Daily calculation may improve timeliness for high-value items but can increase sensitivity to:

- transfer timing;
- delivery timing;
- count error;
- production timing;
- overnight operations;
- and incomplete transaction posting.

Weekly calculation may smooth daily timing differences but can delay detection.

The source does not define which items qualify as high value or how daily and weekly results should be reconciled.

### High-Value Items

Possible high-value classifications may use:

- purchase cost;
- inventory value;
- usage value;
- theft risk;
- margin impact;
- scarcity;
- supplier lead time;
- or another approved criterion.

The item population and thresholds should be documented and reviewed.

### Period-Boundary Alignment

Opening count, deliveries, returns, transfers, closing count, sales quantity, and recipe version must align to the same reporting period.

A transaction posted after the cutoff but belonging to the reporting period can shift variance between periods.

The implementation should define:

- business-time attribution;
- late-posting policy;
- restatement policy;
- and preliminary versus final reporting.

### Zero Actual Usage

When Actual Usage equals zero, the source ratio is undefined.

Possible outputs include:

- not applicable;
- no actual usage;
- null;
- suppressed;
- or another approved status.

A zero actual usage value should be investigated when theoretical usage is positive.

### Zero Theoretical Usage

When Theoretical Usage equals zero:

- the source ratio equals zero when Actual Usage is positive;
- the difference-based percentage using Theoretical Usage as denominator is undefined; and
- positive Actual Usage may indicate non-sales usage, recipe omission, waste, theft, count error, or another cause.

The implementation should not force an undefined percentage to zero.

### Negative Actual or Theoretical Usage

Negative usage may result from:

- count corrections;
- returns exceeding available inventory;
- transfer timing;
- reversal transactions;
- recipe sign errors;
- sales reversals;
- or another data issue.

Negative values are not ordinarily interpretable under the source ratio without additional classification.

They should be flagged or reported separately.

### Value-Based Variance

Usage may be converted to value:

Theoretical Usage Value = Theoretical Usage Quantity × Approved Unit Cost

Actual Usage Value = Actual Usage Quantity × Approved Unit Cost

Usage Variance Value = Actual Usage Value − Theoretical Usage Value

The valuation basis may use:

- standard cost;
- weighted-average cost;
- actual cost;
- replacement cost;
- or another approved basis.

Value-based calculations are supplementary and are not displayed in the source.

### Aggregation Considerations

Inventory Usage Variance can be aggregated in several ways.

#### Ratio of Totals

Aggregate Source Ratio = Total Theoretical Usage ÷ Total Actual Usage

#### Difference of Totals

Aggregate Usage Variance Quantity = Total Actual Usage − Total Theoretical Usage

#### Percentage from Totals

Aggregate Usage Variance Percentage = (Total Actual Usage − Total Theoretical Usage) ÷ Total Theoretical Usage × 100

#### Average of Item Percentages

Average Item Variance Percentage = Sum of Item Variance Percentages ÷ Number of Included Items

These methods can produce materially different results.

A simple average gives each item equal weight regardless of usage or value.

A ratio or percentage from totals weights items by quantity, which may be inappropriate when different units are combined.

For multi-item aggregation, value-based conversion or category-specific reporting may be required.

The source does not define an aggregation method.

### Manager Incentives and Bonuses

The source states that a common practice is to bonus store managers based on the variance percentage so they are incentivised to control the value.

The source does not define:

- the bonus formula;
- target;
- threshold;
- cap;
- floor;
- item population;
- measurement frequency;
- controllable versus uncontrollable causes;
- quality safeguards;
- audit process;
- or dispute process.

Incentive design should not encourage:

- delayed receiving;
- suppressed waste records;
- manipulated counts;
- unrecorded transfers;
- reduced portions below standard;
- avoidance of legitimate comps or remakes;
- exclusion of unfavorable items;
- or shifting transactions between periods.

Inventory Usage Variance should not be the sole performance measure when managers do not control supplier shortages, recipe configuration, system integration, accounting treatment, or other material drivers.

### Operational Considerations

- Maintain approved inventory-item, ingredient, recipe, menu-item, supplier-item, location, warehouse, commissary, channel, transaction, and reporting-period identifiers.
- Define whether the headline KPI uses the source ratio, a quantity difference, a percentage difference, a value difference, or several separately labeled measures.
- Define the sign convention and interpretation direction.
- Define the item and item-location grain.
- Define the authoritative reporting unit of measure.
- Maintain effective-dated unit conversion factors.
- Define qualifying sales quantity and order statuses.
- Define treatment of cancellations, voids, refunds, remakes, replacements, comps, employee meals, training orders, samples, promotions, loyalty redemptions, catering, and marketplace activity.
- Maintain effective-dated recipes by location, brand, channel, menu item, and business date.
- Define recipe quantities, yields, trim loss, cook loss, batch yield, portion size, packaging, garnish, and condiments.
- Define approved substitute treatment.
- Define Opening Count and Closing Count sources and timestamps.
- Define whether physical counts, perpetual inventory, or reconciled balances are authoritative.
- Define delivery recognition.
- Define Returns.
- Separate inbound and outbound transfers.
- Define production and prepared-inventory treatment.
- Define waste, spoilage, damage, expiration, quality-hold, theft, and non-sales usage classifications.
- Prevent double counting between recipe depletion, production, transfers, and inventory-state changes.
- Define count-control, recount, approval, and correction procedures.
- Define treatment of negative inventory and negative usage.
- Define treatment of zero Actual Usage and zero Theoretical Usage.
- Define the reporting period, business date, time zone, count cutoff, transaction cutoff, and late-arriving-data policy.
- Define daily monitoring criteria for high-value items and weekly store reporting.
- Define value-based costing when variance value is reported.
- Define location, brand, channel, legal-entity, ownership, warehouse, commissary, and currency scope.
- Prevent duplicate transactions across inventory, point-of-sale, recipe, production, purchasing, receiving, transfer, waste, delivery, marketplace, and accounting systems.
- Reconcile opening inventory, receipts, returns, transfers, closing inventory, theoretical usage, actual usage, waste, and adjustments.
- Reconcile sales quantities with point-of-sale, order-management, delivery, marketplace, loyalty, and accounting records.
- Define whether aggregation uses ratios of totals, differences of totals, percentage from totals, item averages, value weighting, or another approved method.
- Do not aggregate incompatible physical units without conversion.
- Flag undefined ratios and percentages.
- Flag impossible or extreme results for review.
- Define manager-incentive targets, safeguards, approvals, audits, caps, and dispute procedures separately from KPI calculation.
- Monitor changes in recipes, counts, units, sales definitions, transaction timing, source-system coverage, and item populations.
- Apply the same item, recipe, unit, sales, inventory-flow, timing, cost, scope, and aggregation rules across comparison periods.
- Retain recipes, counts, transaction records, conversions, exclusions, adjustments, root-cause classifications, overrides, incentive rules, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Compare expected inventory consumption with actual inventory depletion.
- Identify items or locations with repeated excess usage.
- Support portion-control, recipe, yield, waste, theft, count, receiving, transfer, and data-quality review.
- Prioritize daily monitoring of approved high-value items.
- Support weekly store-level inventory-control review.
- Quantify usage variance in physical units or value.
- Separate recorded waste and approved non-sales usage from unexplained usage.
- Evaluate whether recipe, portion, supplier, menu, promotion, training, equipment, or process changes correspond with variance changes.
- Provide context for Inventory Turnover Rate, Inventory Runouts, Inventory to Sales, Waste, Food Cost Variance, Contribution Margin, Order Accuracy by Channel, and Equipment Reliability.
- Support reconciliation among inventory, point-of-sale, recipe, production, purchasing, receiving, transfer, waste, delivery, marketplace, and accounting systems.
- Identify changes requiring operations, procurement, supply chain, finance, accounting, training, menu, technology, integration, security, or data-quality review.

## Interpretation Considerations

A source ratio below `1.00` indicates actual usage exceeds theoretical usage.

A source ratio of `1.00` indicates actual usage equals theoretical usage.

A source ratio above `1.00` indicates theoretical usage exceeds actual usage.

Under the difference-based convention:

- a positive variance indicates actual usage exceeds theoretical usage;
- zero indicates equality; and
- a negative variance indicates actual usage is below theoretical usage.

The result may change because of:

- portioning;
- waste;
- spoilage;
- theft;
- recipes;
- yields;
- substitutions;
- sales quantity;
- voids;
- refunds;
- remakes;
- comps;
- employee meals;
- deliveries;
- returns;
- transfers;
- production;
- count accuracy;
- unit conversions;
- transaction timing;
- reporting-period boundaries;
- item mix;
- costing;
- and data quality.

A variance does not by itself prove incorrect portion control, wastage, or theft.

A favorable-looking result does not prove good control if closing counts are overstated, waste is unrecorded, portions are below standard, or sales and recipes are incomplete.

An unfavorable-looking result may reflect legitimate production loss, approved samples, emergency substitutions, count corrections, or timing differences.

Daily results may be volatile when counts and inventory movements are not synchronized.

Weekly results may be more stable but less timely.

Manager incentives can affect recording behavior and should include independent controls.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source Theoretical-to-Actual Usage Percentage

Theoretical-to-Actual Usage Percentage = Theoretical Usage ÷ Actual Usage × 100

### Usage Variance Quantity

Usage Variance Quantity = Actual Usage − Theoretical Usage

### Usage Variance Percentage

Usage Variance Percentage = (Actual Usage − Theoretical Usage) ÷ Theoretical Usage × 100

### Usage Variance Value

Usage Variance Value = Actual Usage Value − Theoretical Usage Value

### Recorded Waste Percentage

Recorded Waste Percentage = Recorded Waste Usage ÷ Theoretical Usage × 100

### Unexplained Usage Quantity

Unexplained Usage Quantity = Actual Usage − Theoretical Usage − Recorded Waste − Approved Non-Sales Usage

### Count Adjustment Percentage

Count Adjustment Percentage = Absolute Value of Inventory Count Adjustments ÷ Theoretical Usage × 100

### Items Outside Approved Tolerance

Items Outside Approved Tolerance Rate = Number of Qualifying Items Outside Approved Variance Tolerance ÷ Number of Qualifying Items Reviewed × 100

These are supplementary implementation options and are not part of the displayed source calculation unless explicitly adopted.

## Relationship to Inventory Turnover Rate

Inventory Turnover Rate measures how frequently inventory is sold, used, and replaced relative to average inventory.

Inventory Usage Variance compares expected usage with actual depletion.

High turnover can coexist with unfavorable usage variance when inventory is depleted faster than recipes and sales explain.

Low turnover can coexist with favorable usage variance when demand is weak or inventory is excessive.

The measures are related but not interchangeable.

## Relationship to Inventory Runouts

Inventory Runouts counts qualifying inventory-unavailability episodes.

Actual usage above theoretical usage can contribute to unexpected runouts when replenishment is based on theoretical demand.

Runouts can also distort usage calculations through substitutions, cancelled items, missed sales, and emergency transfers.

A runout does not by itself establish unfavorable usage variance.

## Relationship to Inventory to Sales

Inventory to Sales compares average inventory value with net sales.

Inventory Usage Variance compares expected and actual depletion.

Persistent excess actual usage can reduce inventory holdings and alter the Inventory to Sales Ratio.

A favorable aggregate Inventory to Sales Ratio can still coexist with large item-level usage variances.

## Relationship to Waste

Waste records known discarded, spoiled, damaged, expired, or otherwise unusable inventory under its approved definition.

The source identifies wastage as one possible explanation for usage variance.

Recorded waste can explain part of the difference between theoretical and actual usage.

Unrecorded waste can remain within unexplained variance.

The measures should be reconciled rather than treated as duplicates.

## Relationship to Food Cost Variance

Food Cost Variance compares actual food cost with expected or standard food cost under its approved definition.

Inventory Usage Variance focuses on quantity or usage differences.

Purchase-price changes can create Food Cost Variance without changing physical usage.

Usage differences can create food-cost impact even when unit prices are stable.

The measures should be analyzed together at aligned item, location, period, and cost bases.

## Relationship to Contribution Margin

Contribution Margin measures revenue remaining after approved variable costs.

Excess actual inventory usage can reduce contribution margin through higher variable cost.

Inventory Usage Variance does not directly measure revenue, selling price, or total variable cost.

The source does not define a combined formula.

## Relationship to Order Accuracy by Channel

Order Accuracy by Channel measures complaint-associated order accuracy.

Remakes, replacements, missing items, substitutions, and incorrect portions can affect inventory usage.

An order-accuracy issue may create actual usage without corresponding net sales or may require additional theoretical classification.

The measures can provide context for one another but are not interchangeable.

## Relationship to Equipment Reliability

Equipment Reliability may measure equipment availability or dependable performance.

Equipment problems can increase usage variance through:

- spoilage;
- cook loss;
- batch failure;
- temperature loss;
- production interruption;
- and emergency preparation.

The underlying cause should be classified rather than attributed automatically to portion control or theft.

## Source Notes and Limitations

The source defines Variance as Theoretical divided by Actual, Theoretical as Quantity of sales multiplied by Recipe, and Actual as Opening Count plus Deliveries minus Returns, plus or minus Transfers, minus Closing Count.

It states that the comparison can help evaluate portion control, wastage, theft, and related concerns; recommends at least weekly store review; suggests daily comparison for high-value items; and states that managers are sometimes bonused based on the variance percentage.

It does not define:

- whether Variance is intended as a decimal or percentage;
- whether multiplication by `100` is required;
- whether a difference-based variance should also be calculated;
- the sign convention for a difference-based variance;
- what qualifies as inventory;
- the inventory-item or item-location grain;
- the authoritative unit of measure;
- sales-quantity definition;
- qualifying sales and order statuses;
- recipe quantity;
- recipe yields;
- recipe versioning;
- treatment of substitutions;
- treatment of voids, refunds, remakes, replacements, comps, employee meals, samples, promotions, training orders, or marketplace activity;
- Opening Count source or timing;
- Closing Count source or timing;
- delivery-recognition rules;
- the meaning of Returns;
- inbound-versus-outbound transfer rules;
- production and prepared-inventory treatment;
- treatment of recorded waste, spoilage, damage, expiration, theft, and approved non-sales usage;
- physical-count requirements;
- perpetual-inventory treatment;
- unit conversion;
- treatment of negative inventory;
- treatment of zero or negative theoretical or actual usage;
- the reporting period;
- business-date, time-zone, and cutoff rules;
- late-arriving data and restatement;
- what qualifies as a high-value item;
- daily-versus-weekly reconciliation;
- value-based costing;
- location, brand, channel, warehouse, commissary, legal-entity, ownership, or currency scope;
- aggregation across items, locations, categories, or periods;
- tolerance thresholds;
- bonus targets, caps, safeguards, audit controls, or dispute procedures;
- source-system requirements;
- reconciliation requirements;
- minimum data-quality requirements;
- or reporting precision.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
