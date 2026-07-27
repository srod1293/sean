# Break Even

[Restaurant Technology KPIs](../../README.md) / [Financials KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Financials
- Business-Maturity Level: Independent — From Survival to Stability
- Source Label: Independent Level Financials KPI
- KPI: Break Even

## Faithful Source Transcription

### Description

The Break Even Point is the point where a restaurant’s revenue equals the cost (both fixed and variable) over a period of time. It may be represented as the number of items that need to be sold or as a dollar amount of sales that needs to be achieved.

### How Is It Calculated?

Break Even Point (# of items sold) = Fixed Cost ÷ (Average Revenue Per Item − Average Cost Per Item)

## Source Calculation Classification

The displayed formula defines a unit-based break-even point:

Break Even Point (# of items sold) = Fixed Cost ÷ (Average Revenue Per Item − Average Cost Per Item)

The denominator is the average contribution per item:

Average Contribution Per Item = Average Revenue Per Item − Average Cost Per Item

A source-aligned operational reading is:

Break-Even Units = Fixed Costs ÷ Average Contribution Per Item

Example:

- Fixed costs: `$24,000`
- Average revenue per item: `$12`
- Average cost per item: `$7`
- Average contribution per item: `$5`
- Break-even units: `4,800`

The source also states that break even may be represented as a dollar amount of sales, but it does not display a sales-dollar formula.

A corresponding operational option is:

Break-Even Sales = Fixed Costs ÷ Contribution Margin Ratio

Contribution Margin Ratio = Revenue − Variable Costs ÷ Revenue

To avoid ambiguity, this should be written with parentheses:

Contribution Margin Ratio = (Revenue − Variable Costs) ÷ Revenue

The sales-dollar formula is not displayed in the source and should be labeled as an operational extension.

The source does not define:

- the reporting period;
- which costs are fixed;
- which costs are variable;
- whether labor is fixed, variable, or mixed;
- whether occupancy, utilities, royalties, technology, delivery commissions, and marketing are included;
- whether revenue is gross sales, net sales, collected sales, or accounting revenue;
- whether taxes, tips, gratuities, service charges, discounts, comps, refunds, and voids are included;
- how average revenue and average cost are calculated across different menu items;
- whether units mean items, checks, guests, meals, orders, or another unit;
- whether fractional units are rounded up;
- zero or negative contribution treatment;
- treatment of capacity limits;
- aggregation across stores and periods;
- rounding, target, threshold, or reporting frequency.

## Cleaned Operational Interpretation

### Definition

Break Even is the activity level at which qualifying revenue equals qualifying fixed and variable costs for a defined period and operating scope.

### Unit-Based Break-Even

Break-Even Units = Fixed Costs ÷ Average Contribution Per Unit

Average Contribution Per Unit = Average Revenue Per Unit − Average Variable Cost Per Unit

### Sales-Dollar Break-Even

Break-Even Sales = Fixed Costs ÷ Contribution Margin Ratio

Contribution Margin Ratio = (Qualifying Revenue − Qualifying Variable Costs) ÷ Qualifying Revenue

### Result Type

The result may be expressed as:

- items;
- orders;
- checks;
- guests;
- meals;
- revenue dollars;
- or another approved activity unit.

The selected unit should be explicit and consistent.

## Fixed Costs

Fixed costs are costs expected to remain substantially unchanged within the relevant operating range and reporting period.

Possible fixed costs include:

- base rent;
- property taxes;
- insurance;
- salaried management;
- software subscriptions;
- equipment leases;
- licenses;
- fixed utilities;
- accounting fees;
- security contracts;
- and another approved fixed expense.

A cost may be fixed for one period and variable or step-fixed for another.

### Step-Fixed Costs

Some costs remain fixed until activity crosses a threshold.

Examples include:

- adding a manager;
- adding a production line;
- renting additional storage;
- extending operating hours;
- or expanding delivery capacity.

Break-even analysis should identify the relevant operating range.

## Variable Costs

Variable costs change with the selected activity unit.

Possible variable costs include:

- food and beverage ingredients;
- packaging;
- transaction fees;
- delivery commissions;
- hourly labor tied directly to volume;
- sales royalties;
- credit-card fees;
- and another approved variable expense.

### Mixed Costs

A mixed cost contains both fixed and variable components.

Examples include:

- utilities with a base charge and usage charge;
- labor with minimum staffing plus volume-based hours;
- delivery platforms with fixed and percentage fees;
- or maintenance contracts with included and excess usage.

Mixed costs should be separated into approved fixed and variable components where practical.

## Revenue Basis

Possible revenue bases include:

- gross sales;
- net sales;
- collected sales;
- recognized revenue;
- menu-price revenue;
- or another approved basis.

The report should define treatment of:

- discounts;
- comps;
- promotions;
- refunds;
- voids;
- taxes;
- tips;
- gratuities;
- service charges;
- delivery fees;
- loyalty redemptions;
- gift cards;
- and marketplace activity.

Revenue and cost populations should use aligned products, channels, locations, and periods.

## Average Revenue and Cost Per Unit

### Average Revenue Per Unit

Average Revenue Per Unit = Qualifying Revenue ÷ Qualifying Units Sold

### Average Variable Cost Per Unit

Average Variable Cost Per Unit = Qualifying Variable Costs ÷ Qualifying Units Sold

### Average Contribution Per Unit

Average Contribution Per Unit = Average Revenue Per Unit − Average Variable Cost Per Unit

The source uses “Average Cost Per Item” without specifying whether this means variable cost only or total cost.

For break-even analysis, including fixed cost again in average cost would double-count fixed cost because fixed cost already appears in the numerator.

Therefore, the cleaned operational interpretation uses average variable cost per unit while preserving the source wording separately.

## Product Mix

Restaurants sell products with different prices and contribution margins.

A simple average can be misleading when product mix changes.

Possible methods include:

- actual weighted-average contribution;
- standard product-mix contribution;
- category-level break-even;
- channel-level break-even;
- location-level break-even;
- or another approved method.

### Weighted-Average Contribution

Weighted-Average Contribution Per Unit = Sum of Product Contribution Per Unit × Product Mix Percentage

The product-mix percentages should total `100%`.

### Composite Unit

A composite unit represents an approved bundle of products sold in expected proportions.

Composite-unit analysis may be more useful than treating every item as economically identical.

## Reporting Period

Possible periods include:

- day;
- week;
- fiscal period;
- month;
- quarter;
- year;
- rolling 28 days;
- or another approved interval.

Fixed costs, variable costs, revenue, and unit volume must refer to the same period.

### Partial Periods

Partial periods should use appropriately prorated fixed costs only when the methodology allows proration.

### Seasonality

Seasonal changes in price, demand, labor, utilities, and product mix may materially change break even.

## Fractional Units and Rounding

When the calculated unit break-even point is fractional, the operational minimum should ordinarily be rounded up to the next whole unit.

Example:

- Calculated break-even units: `4,800.2`
- Minimum whole units required: `4,801`

Rounding down would not fully recover fixed costs.

Currency values may use approved decimal precision.

## Zero and Invalid Values

### Zero Contribution Per Unit

When average revenue equals average variable cost, contribution per unit is zero and break-even units are undefined.

No finite sales volume can recover fixed costs under the current assumptions.

### Negative Contribution Per Unit

When average variable cost exceeds average revenue, each additional unit increases the loss.

Break even is not achievable without changing price, cost, mix, or fixed-cost assumptions.

### Zero Fixed Costs

When fixed costs are zero and contribution is positive, the unit break-even point is zero.

### Negative Fixed Costs

Negative fixed costs are generally invalid and may indicate:

- credits;
- subsidies;
- reversals;
- reclassifications;
- or data-quality errors.

### Missing Revenue or Cost

A break-even result should not be produced when required revenue, cost, or unit data is missing.

### Capacity Constraint

The calculated break-even volume may exceed practical capacity.

A mathematically valid result is not operationally achievable when seating, labor, equipment, production, storage, or operating hours cannot support it.

## Aggregation Considerations

### Store-Level Break Even

Store Break-Even Units = Store Fixed Costs ÷ Store Average Contribution Per Unit

### Enterprise Break Even

Enterprise Break-Even Units should be recalculated from aligned enterprise totals and weighted contribution assumptions.

Store break-even values should not simply be added or averaged when stores have different prices, costs, product mixes, and fixed-cost structures.

### Average of Store Break-Even Values

A simple average gives each store equal weight and does not reproduce enterprise break even.

### Rolling-Period Break Even

A rolling result should recalculate fixed costs, revenue, variable costs, and product mix across the full window.

It should not average overlapping published break-even values.

## Operational Considerations

- Maintain approved enterprise, brand, market, store, department, cost center, product, menu item, category, channel, order, check, guest, unit, revenue, fixed-cost, variable-cost, mixed-cost, currency, business date, and reporting-period identifiers.
- Preserve the source description and formula exactly in the faithful transcription.
- Define the activity unit.
- Define gross sales, net sales, collected sales, and recognized revenue separately.
- Define fixed, variable, mixed, and step-fixed cost treatment.
- Define labor, occupancy, utilities, royalties, technology, marketing, packaging, transaction-fee, and delivery-commission treatment.
- Define discounts, comps, promotions, refunds, voids, taxes, tips, gratuities, service charges, gift cards, loyalty, and marketplace treatment.
- Use variable cost in the contribution denominator to avoid double-counting fixed costs.
- Define product-mix weighting and composite-unit methodology.
- Align the reporting period across fixed costs, variable costs, revenue, and volume.
- Define zero contribution, negative contribution, zero fixed cost, missing data, and capacity treatment.
- Define fractional-unit rounding, currency precision, targets, thresholds, and reporting frequency.
- Recalculate consolidated break even from aligned totals and weighted assumptions.
- Retain cost classifications, allocation rules, menu prices, sales mix, unit counts, adjustments, exclusions, and methodology changes for auditability.

## Potential Uses

- Estimate the unit or sales level required to cover costs.
- Support pricing, menu engineering, cost control, budgeting, forecasting, and capacity planning.
- Compare break even by store, channel, daypart, menu category, and period.
- Assess the financial effect of rent, labor, ingredient, packaging, commission, and pricing changes.
- Evaluate whether expected demand can support the required break-even volume.
- Compare actual performance with the break-even threshold.
- Reconcile point-of-sale, inventory, labor, accounts-payable, general-ledger, and financial-planning systems.

## Interpretation Considerations

A lower break-even point generally indicates that fewer units or fewer sales dollars are required to cover costs.

A higher break-even point indicates that more activity is required.

The result may change because of:

- price;
- discounts;
- product mix;
- food cost;
- labor model;
- rent;
- utilities;
- royalties;
- delivery commissions;
- packaging;
- transaction fees;
- operating hours;
- and capacity.

A lower break-even point does not automatically indicate stronger performance.

It may reflect:

- reduced staffing;
- deferred maintenance;
- lower product quality;
- temporary concessions;
- or omitted costs.

A higher break-even point does not automatically indicate poor management.

It may reflect:

- a larger location;
- premium ingredients;
- higher service levels;
- expansion investment;
- or temporary startup costs.

The KPI can create undesirable incentives if used alone, including:

- classifying variable costs as fixed or excluding costs;
- reducing quality or staffing;
- overstating average revenue;
- using an unrealistic product mix;
- or ignoring capacity and demand constraints.

Results should be interpreted with:

- actual sales;
- sales forecast;
- gross profit;
- contribution margin;
- labor cost;
- prime cost;
- cash flow;
- capacity;
- demand;
- product mix;
- and profit margin.

Comparisons should use aligned periods, revenue definitions, cost classifications, activity units, product-mix assumptions, and currency rules.

These interpretation statements beyond the faithful source wording are operational inferences and are not presented as verbatim source content.

## Supplementary Measures

### Source-Aligned Break-Even Units

Break-Even Units = Fixed Costs ÷ (Average Revenue Per Item − Average Cost Per Item)

### Operational Break-Even Units

Break-Even Units = Fixed Costs ÷ Average Contribution Per Unit

### Average Contribution Per Unit

Average Contribution Per Unit = Average Revenue Per Unit − Average Variable Cost Per Unit

### Contribution Margin Ratio

Contribution Margin Ratio = (Qualifying Revenue − Qualifying Variable Costs) ÷ Qualifying Revenue

### Break-Even Sales

Break-Even Sales = Fixed Costs ÷ Contribution Margin Ratio

### Margin of Safety in Sales

Margin of Safety = Actual Sales − Break-Even Sales

### Margin of Safety Percentage

Margin of Safety Percentage = (Actual Sales − Break-Even Sales) ÷ Actual Sales × 100

### Units Above or Below Break Even

Units Above or Below Break Even = Actual Units Sold − Break-Even Units

### Break-Even Attainment Percentage

Break-Even Attainment Percentage = Actual Sales ÷ Break-Even Sales × 100

### Required Daily Sales

Required Daily Break-Even Sales = Break-Even Sales ÷ Qualifying Operating Days

### Fixed-Cost Coverage

Fixed-Cost Coverage = Total Contribution Margin ÷ Fixed Costs × 100

### Break-Even Data-Completeness Percentage

Break-Even Data-Completeness Percentage = Records With Valid Revenue, Variable Cost, and Unit Data ÷ Total Candidate Records × 100

These supplementary measures are not part of the displayed source formula unless explicitly adopted.

## Relationship to Gross Profit

Gross profit ordinarily subtracts cost of goods sold from revenue.

Break-even contribution may also include other variable costs, depending on the adopted methodology.

## Relationship to Labor Cost

Labor may be fixed, variable, or mixed.

The classification should reflect the operating model and relevant activity range.

## Relationship to Prime Cost

Prime cost combines major controllable food, beverage, and labor costs.

Break-even analysis separates fixed and variable components rather than relying only on a prime-cost total.

## Relationship to Cash Flow

Accounting break even does not automatically equal cash-flow break even.

Noncash expenses, debt payments, capital spending, timing differences, and working-capital changes may cause cash flow to differ.

## Relationship to Profit Margin

At break even, profit is approximately zero under the approved assumptions.

Sales above break even may produce profit when contribution remains positive and fixed costs do not increase.

## Source Notes and Limitations

The source states that the Break Even Point is where a restaurant’s revenue equals fixed and variable costs over a period of time.

It also states that break even may be represented as the number of items that need to be sold or as a dollar amount of sales that needs to be achieved.

The source formula reads:

Break Even Point (# of items sold) = Fixed Cost ÷ (Average Revenue Per Item − Average Cost Per Item)

It does not define:

- reporting period;
- activity unit;
- fixed, variable, mixed, and step-fixed cost treatment;
- labor classification;
- revenue basis;
- discounts, comps, refunds, voids, taxes, tips, gratuities, service charges, delivery fees, gift cards, loyalty, and marketplace treatment;
- product-mix weighting;
- whether average cost means variable cost or total cost;
- fractional-unit rounding;
- zero and negative contribution;
- capacity constraints;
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
