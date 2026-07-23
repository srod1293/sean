# Food Cost Variance

[Restaurant Technology KPIs](../../README.md) / [Product KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Product
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Product KPI
- KPI: Food Cost Variance

## Faithful Source Transcription

### Description

The food cost variance Is the difference between actual food cost and expected food cost. Standard Price Is defined as the average price of Ingredient over time. Standard Quantity Is quantity expected to purchase, Including allocation for breakage.

### How Is It Calculated?

Food Cost Variance = (Actual Price x Actual Qty) − (Standard Price x Standard Qty)

The source capitalization in “Is,” “Ingredient,” and “Including,” the abbreviation “Qty,” and the use of “x” for multiplication are preserved above and normalized below.

## Source Calculation Classification

The displayed formula calculates the monetary difference between:

- actual extended food cost, defined as Actual Price multiplied by Actual Quantity; and
- standard extended food cost, defined as Standard Price multiplied by Standard Quantity.

It combines price and quantity effects into one total variance.

The formula does not separately identify:

- the effect of paying a different price from standard;
- the effect of purchasing a different quantity from standard;
- the effect of ingredient usage;
- the effect of recipe or portion variance;
- the effect of waste or spoilage;
- the effect of inventory changes; or
- the effect of product mix.

The source defines Standard Quantity as the quantity expected to purchase, including allocation for breakage. This suggests a purchasing basis, but the source does not explicitly state whether Actual Quantity is purchased, received, used, consumed, issued, or another quantity measure.

## Cleaned Operational Interpretation

### Definition

Food Cost Variance represents the difference between the actual extended cost and the standard extended cost of a qualifying ingredient, ingredient group, purchasing category, or approved food-cost population during a defined reporting period.

### Normalized Calculation

Actual Extended Food Cost = Actual Price × Actual Quantity

Standard Extended Food Cost = Standard Price × Standard Quantity

Food Cost Variance = Actual Extended Food Cost − Standard Extended Food Cost

The source combines these calculations as:

Food Cost Variance = (Actual Price × Actual Quantity) − (Standard Price × Standard Quantity)

### Result Type

When actual and standard values use the same currency and quantity basis, the result is a monetary amount.

Under the displayed subtraction order:

- a positive result means actual extended food cost exceeds standard extended food cost;
- a result of `0` means actual and standard extended food cost are equal; and
- a negative result means actual extended food cost is below standard extended food cost.

The source does not explicitly label positive values as unfavorable or negative values as favorable. Any favorable-versus-unfavorable convention should therefore be documented rather than assumed.

### Purchasing Basis Versus Usage Basis

The source states that Standard Quantity is the quantity expected to purchase, including allocation for breakage.

That wording may indicate a purchasing-cost measure:

Food Cost Variance = Actual Purchased Cost − Standard Expected Purchased Cost

An ingredient-usage measure would instead require quantity definitions based on usage, consumption, recipe requirement, theoretical consumption, inventory issue, or another operational basis.

Purchasing quantity and ingredient usage are not interchangeable because inventory can be purchased in one period and used in another.

The implementation should explicitly identify whether both Actual Quantity and Standard Quantity are based on:

- purchase orders;
- goods received;
- invoices;
- inventory receipts;
- inventory issues;
- theoretical ingredient usage;
- actual ingredient usage;
- consumption;
- production;
- sales-driven recipe requirements; or
- another approved quantity event.

### Unit Compatibility Requirement

For the displayed calculation to be mathematically meaningful:

- Actual Price and Standard Price should use the same currency-per-unit basis;
- Actual Quantity and Standard Quantity should use compatible quantity units;
- the actual and standard values should refer to the same ingredient or approved population;
- price and quantity should be aligned to the same reporting period and scope;
- pack sizes and unit conversions should be handled consistently; and
- each extended-cost calculation should produce values in the same currency.

For example, a price per case cannot be multiplied directly by a quantity in individual units unless an approved conversion is applied.

### Required Definition Decisions

Before implementation, document:

1. what ingredient, ingredient group, category, or food-cost population is measured;
2. what Actual Price means;
3. what Actual Quantity means;
4. how Standard Price is calculated;
5. what historical period is used for Standard Price;
6. what Standard Quantity means;
7. how breakage is estimated and included;
8. which purchasing, receiving, inventory, usage, and transaction statuses qualify;
9. the reporting period; and
10. the included locations, brands, suppliers, currencies, and ownership scope.

### Possible Actual-Price Definitions

The source does not define Actual Price. Possible implementation approaches include:

- purchase-order unit price;
- received unit price;
- invoice unit price;
- invoice price after supplier discounts;
- landed unit cost;
- weighted-average receipt price;
- latest purchase price;
- actual inventory cost;
- actual usage cost;
- cost after rebates or credits;
- tax-inclusive price;
- tax-exclusive price; or
- another approved unit-cost measure.

These approaches are not interchangeable.

The selected definition should specify treatment of:

- freight;
- fuel surcharges;
- handling;
- taxes;
- duties;
- supplier fees;
- rebates;
- credits;
- promotional allowances;
- early-payment discounts;
- invoice corrections; and
- retroactive price adjustments.

### Possible Actual-Quantity Definitions

The source abbreviates Actual Quantity as Actual Qty but does not define the underlying event.

Possible implementation approaches include:

- quantity ordered;
- quantity confirmed;
- quantity shipped;
- quantity received;
- quantity accepted;
- quantity invoiced;
- quantity paid;
- quantity issued from inventory;
- quantity consumed;
- quantity used in production;
- quantity theoretically required by sales;
- quantity wasted or broken; or
- another approved quantity measure.

The selected actual quantity should align with the selected actual price.

For example, invoice price should ordinarily be paired with invoiced quantity, while receipt price should ordinarily be paired with received quantity unless a documented reconciliation method is used.

### Standard-Price Definition

The source defines Standard Price as the average price of an ingredient over time.

The source does not define:

- the historical period;
- whether the average is simple or weighted;
- whether the average uses ordered, received, invoiced, or paid transactions;
- treatment of supplier rebates and credits;
- treatment of temporary promotions;
- treatment of outliers;
- currency conversion;
- pack-size conversion;
- whether the standard is fixed for a budget period or recalculated continuously; or
- the minimum observation count.

Possible averaging approaches include:

#### Simple Average

Standard Price = Sum of Included Ingredient Prices ÷ Number of Included Price Observations

#### Quantity-Weighted Average

Standard Price = Total Included Ingredient Cost ÷ Total Included Ingredient Quantity

These approaches can produce different standards.

The source states only that Standard Price is an average price over time and does not choose one method.

### Standard-Quantity Definition

The source defines Standard Quantity as the quantity expected to purchase, including allocation for breakage.

The implementation should define whether Standard Quantity is derived from:

- budgeted purchasing plans;
- forecast sales;
- recipe requirements;
- theoretical ingredient usage;
- par levels;
- inventory-replenishment rules;
- expected yield;
- expected waste;
- expected breakage;
- planned production;
- supplier minimums;
- case-pack requirements; or
- another approved planning method.

The expected quantity should use the same ingredient and unit basis as Actual Quantity.

### Breakage Allocation

The source explicitly states that Standard Quantity includes an allocation for breakage.

The source does not define breakage.

Possible interpretations include:

- physical breakage;
- spoilage;
- trim;
- preparation loss;
- handling loss;
- damaged goods;
- receiving loss;
- storage loss;
- production waste;
- normal yield loss; or
- another approved expected-loss category.

The implementation should document:

- which loss types are included;
- whether the allocation is a fixed quantity or percentage;
- the historical or engineering basis for the allocation;
- whether rates differ by ingredient, supplier, location, process, or season;
- how allocation changes are approved; and
- whether actual breakage is separately measured.

Expected breakage should not be used to conceal avoidable or exceptional loss.

### Aggregation Considerations

Food Cost Variance may be calculated at different levels.

#### Ingredient-Level Variance

Ingredient Food Cost Variance = Ingredient Actual Extended Cost − Ingredient Standard Extended Cost

#### Aggregate Variance as Sum of Ingredient Variances

Aggregate Food Cost Variance = Sum of Qualifying Ingredient Food Cost Variances

#### Aggregate Difference of Totals

Aggregate Food Cost Variance = Total Actual Extended Food Cost − Total Standard Extended Food Cost

When the same ingredient-level population and rules are used, the sum of ingredient variances should reconcile to the difference of totals.

Aggregation can become misleading when actual and standard populations differ, ingredients are substituted, units are inconsistent, or standards are missing.

### Price and Quantity Effect Decomposition

The source formula combines price and quantity effects.

One algebraic decomposition is:

Food Price Effect = (Actual Price − Standard Price) × Actual Quantity

Food Quantity Effect = Standard Price × (Actual Quantity − Standard Quantity)

Food Cost Variance = Food Price Effect + Food Quantity Effect

This decomposition is mathematically consistent with the displayed formula:

(Actual Price × Actual Quantity) − (Standard Price × Standard Quantity)

The source does not provide or require this decomposition. Other management-accounting conventions may use different quantity bases for the price effect, so the chosen convention should be documented and used consistently.

### Product-Mix and Substitution Considerations

Actual and standard calculations may involve different ingredients because of:

- approved substitutions;
- supplier substitutions;
- recipe changes;
- menu changes;
- stockouts;
- seasonality;
- quality problems;
- pack-size changes;
- brand changes; or
- purchasing decisions.

A direct actual-versus-standard comparison requires approved mappings between actual ingredients and their standard counterparts.

When no valid mapping exists, the occurrence should be excluded, separately classified, or assigned using an approved substitution rule.

### Inventory-Timing Considerations

Purchasing, receiving, invoicing, inventory usage, and sales may occur in different periods.

A purchasing-based variance can be affected by inventory buildup or depletion and may not match the food cost recognized in financial reporting.

The implementation should define:

- the event used to assign actual price and quantity to the reporting period;
- the event used to assign standard price and quantity;
- treatment of goods received but not invoiced;
- treatment of invoices received after the reporting period;
- treatment of purchase commitments;
- treatment of inventory transfers;
- treatment of beginning and ending inventory;
- treatment of returns to suppliers; and
- period-close adjustment rules.

### Pack-Size and Unit-of-Measure Considerations

Ingredients may be ordered, received, stored, and used in different units.

Examples include:

- case;
- pack;
- each;
- pound;
- ounce;
- kilogram;
- liter;
- gallon;
- portion; or
- recipe unit.

The implementation should maintain approved conversion factors and effective dates.

It should also define treatment of:

- variable-weight items;
- catch-weight products;
- drained weight;
- edible yield;
- trim yield;
- pack-size changes;
- supplier-specific configurations; and
- conversion-factor corrections.

Incorrect unit conversion can create large artificial variances.

### Currency Considerations

When multiple currencies are included, actual and standard costs should be converted using an approved foreign-exchange method.

Possible methods include:

- transaction-date rate;
- receipt-date rate;
- invoice-date rate;
- payment-date rate;
- period-average rate;
- period-end rate;
- budget rate; or
- another approved rate.

The implementation should distinguish food-cost variance from foreign-exchange variance when that distinction is important.

### Outlier and Data-Quality Considerations

The calculation can be distorted by:

- duplicate invoices;
- duplicate receipts;
- missing receipts;
- invoice quantity errors;
- invoice price errors;
- incorrect pack sizes;
- missing unit conversions;
- zero or negative quantities;
- zero or negative prices;
- returns and credits;
- test records;
- supplier master-data errors;
- ingredient mapping errors;
- stale standards;
- currency errors;
- manual overrides; and
- late-posted transactions.

Exception and exclusion rules should be documented and applied consistently.

### Operational Considerations

- Maintain approved ingredient, supplier, item, purchasing, receiving, invoice, inventory, recipe, and unit-of-measure identifiers.
- Define the calculation level, such as ingredient, supplier ingredient, purchasing category, recipe component, location, brand, or enterprise.
- Establish mappings for equivalent ingredients across suppliers, locations, brands, recipes, systems, and pack sizes.
- Define the authoritative actual-price source.
- Define the authoritative actual-quantity source.
- Align actual price and quantity to compatible events and units.
- Define the historical period and averaging method for Standard Price.
- Determine whether Standard Price is fixed, periodically refreshed, rolling, or continuously recalculated.
- Version Standard Price values and retain effective dates.
- Define the forecasting or planning method for Standard Quantity.
- Document expected breakage rates and their calculation basis.
- Version Standard Quantity and breakage assumptions.
- Define whether standards are established before the reporting period or may be revised retrospectively.
- Prevent hindsight changes to standards from obscuring operational performance.
- Define treatment of purchase-order changes, substitutions, partial receipts, backorders, short shipments, overages, and rejected goods.
- Define treatment of supplier returns, credits, rebates, discounts, allowances, and invoice corrections.
- Define treatment of freight, taxes, duties, fuel surcharges, handling, and landed-cost components.
- Define treatment of goods received but not invoiced and invoices not matched to receipts.
- Define treatment of inventory transfers, commissary movements, intercompany purchases, and central-kitchen production.
- Define treatment of beginning and ending inventory when the KPI is intended to align with financial food cost.
- Define treatment of waste, spoilage, trim, yield loss, theft, breakage, and production loss.
- Separate expected breakage included in standard quantity from exceptional actual loss where appropriate.
- Define treatment of recipe changes, menu changes, supplier changes, substitutions, and ingredient discontinuations.
- Maintain unit-of-measure and pack-size conversion factors with effective dates.
- Define treatment of catch-weight, variable-weight, drained-weight, and yield-adjusted ingredients.
- Use consistent currency and foreign-exchange rules.
- Define which purchasing, receiving, invoice, inventory, and usage statuses qualify.
- Determine treatment of cancelled, voided, duplicated, disputed, returned, rejected, fraudulent, test, and manually adjusted records.
- Define the reporting-period event and business date.
- Use consistent time-zone and period-close rules.
- Use consistent location, brand, supplier, purchasing-category, ownership, and currency scope.
- Prevent multiplication or comparison when price or quantity units are incompatible.
- Flag missing, zero, negative, stale, or exceptional standards and actual values.
- Reconcile actual extended food cost with purchasing, receiving, invoice, inventory, accounts-payable, and financial records.
- Reconcile standard extended food cost with budgets, forecasts, recipes, standards, and purchasing plans.
- Reconcile ingredient-level variances to aggregate variance.
- Apply the same ingredient, price, quantity, standard, breakage, unit, timing, status, currency, and scope rules across comparison periods.
- Retain ingredient mappings, supplier mappings, standards, averages, quantity plans, breakage assumptions, unit conversions, exclusions, source records, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Measure the difference between actual and standard extended food cost.
- Compare food-cost variance across periods, locations, brands, suppliers, ingredients, categories, and purchasing programs.
- Identify ingredients, suppliers, or locations with unusually large positive or negative variances.
- Support purchasing, sourcing, supplier negotiation, budgeting, forecasting, inventory, recipe, waste, and cost-control decisions.
- Distinguish price effects from quantity effects when a documented decomposition is used.
- Evaluate whether supplier, market-price, recipe, forecast, yield, breakage, or purchasing changes correspond with food-cost changes.
- Support reconciliation between purchasing, receiving, inventory, accounts-payable, and financial systems.
- Provide context for Basket Margin, Contribution Margin, Item Relative Profitability, Item Price Variance, Item Popularity, and Basket Popularity.
- Identify unexpected changes requiring product, procurement, finance, operations, integration, or data-quality review.

## Interpretation Considerations

A positive Food Cost Variance under the displayed formula means actual extended food cost is greater than standard extended food cost.

A negative result means actual extended food cost is less than standard extended food cost.

The result may change because of:

- supplier price changes;
- ingredient-market changes;
- purchasing quantities;
- forecast accuracy;
- sales volume;
- product mix;
- recipe changes;
- portioning;
- yield;
- breakage;
- waste and spoilage;
- inventory timing;
- substitutions;
- pack-size changes;
- discounts and rebates;
- freight and landed costs;
- currency conversion;
- stale standards;
- unit conversions;
- transaction timing; or
- data-quality issues.

A favorable total variance can contain an unfavorable price effect offset by a favorable quantity effect, or the reverse.

A large positive variance does not by itself identify whether the primary cause was price, quantity, mix, timing, breakage, waste, or data quality.

A small total variance can conceal large offsetting components.

A purchasing-based variance does not by itself establish actual food usage, recipe compliance, waste performance, or financial cost of goods sold.

These interpretation statements are mathematical or operational inferences and are not presented as verbatim source content.

## Relationship to Basket Margin

Basket Margin measures the share of basket price remaining after the approved basket-cost measure.

Food Cost Variance measures the difference between actual and standard extended food cost.

An increase in actual food cost relative to standard can reduce Basket Margin when basket prices and other costs remain unchanged.

The source does not define whether Basket Margin uses actual, standard, theoretical, or another cost basis.

## Relationship to Contribution Margin

Contribution Margin compares an approved item-price measure with an approved item-cost measure.

Food Cost Variance compares actual food cost with standard food cost.

Food-cost changes can affect item contribution margin, but the measures use different baselines and may be calculated at different aggregation levels.

## Relationship to Item Relative Profitability

Item Relative Profitability compares an item’s profitability with an approved average item benchmark.

Food Cost Variance can affect item profitability when ingredient-cost changes are attributed to the item.

The source does not define an allocation method from ingredient-level variance to menu items.

## Relationship to Item Price Variance

Item Price Variance measures the range between the highest and lowest qualifying selling prices of an item under the displayed source formula.

Food Cost Variance measures a difference between actual and standard food cost.

Selling-price variation and food-cost variation are separate concepts, though both may affect item and basket profitability.

## Relationship to Basket Popularity

Basket Popularity measures how often a defined basket combination occurs.

Popular baskets can amplify the financial effect of food-cost variance when they contain ingredients with large actual-versus-standard cost differences.

Popularity does not indicate whether the food-cost variance is favorable or unfavorable.

## Source Notes and Limitations

The source defines Food Cost Variance as Actual Price multiplied by Actual Quantity minus Standard Price multiplied by Standard Quantity. It also states that Standard Price is the average price of an ingredient over time and Standard Quantity is the quantity expected to purchase, including allocation for breakage.

It does not define:

- the ingredient, category, or food-cost population;
- Actual Price;
- Actual Quantity;
- whether actual quantity is ordered, shipped, received, invoiced, paid, used, or consumed;
- the historical period or averaging method for Standard Price;
- whether Standard Price is a simple or quantity-weighted average;
- treatment of rebates, credits, promotions, freight, taxes, duties, and landed-cost components;
- the planning method for Standard Quantity;
- the meaning and calculation of breakage;
- whether the measure is purchasing-based, usage-based, or financially recognized food cost;
- treatment of inventory changes and timing differences;
- treatment of recipes, yield, trim, waste, spoilage, theft, substitutions, and product mix;
- unit-of-measure and pack-size conversion rules;
- treatment of variable-weight and catch-weight ingredients;
- treatment of supplier changes and ingredient mappings;
- treatment of cancelled, voided, duplicated, disputed, rejected, returned, fraudulent, test, or adjusted records;
- treatment of missing, zero, negative, stale, or exceptional actual and standard values;
- favorable-versus-unfavorable sign conventions;
- price-versus-quantity decomposition;
- the reporting period;
- location, brand, supplier, purchasing-category, ownership, or currency scope;
- foreign-exchange rules;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
