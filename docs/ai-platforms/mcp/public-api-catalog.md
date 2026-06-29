# Public API Catalog for AI MCP Context Strategy

## Purpose

This catalog organizes public APIs, open datasets, and public data sources that can provide useful context for AI-enabled workflows and MCP-style tools.

The goal is to help Enterprise AI Product Solution Architects identify public data sources that can support business analysis, workflow automation, decision support, research, monitoring, and industry-specific AI tools.

This catalog should be used with:

- AI use case intake
- MCP tool contract design
- Public API selection review
- Governance and risk assessment
- AI product workflow design
- Prototype and pilot planning

---

## How to Use This Catalog

Use this catalog when an AI use case requires outside context beyond user-provided prompts, uploaded files, or internal documentation.

For each potential data source, evaluate:

- Business relevance
- Data freshness
- Source credibility
- API access requirements
- Licensing and terms of use
- Rate limits
- Data quality
- Security and privacy risk
- Fit for MCP/tool integration
- Need for human review

---

## Public API Selection Principles

A public API should be considered useful for enterprise AI workflows when it helps answer at least one of the following questions:

- What is happening in the market?
- What external risk should we monitor?
- What financial, regulatory, labor, demographic, weather, or security signal affects this decision?
- Can this source improve the AI workflow’s grounding?
- Can this source reduce manual research?
- Can this source improve the quality of recommendations?
- Can this source be reused across multiple business workflows?

---

## Evaluation Criteria

| Criteria | Questions to Ask |
| --- | --- |
| Business relevance | Does this source support a real business decision or workflow? |
| Source authority | Is the source official, trusted, or widely used? |
| Data freshness | How often is the data updated? |
| Access model | Is the API open, key-based, rate-limited, or restricted? |
| Data format | Is the data available as JSON, CSV, XML, bulk download, or web pages? |
| Reliability | Is the source stable enough for repeated use? |
| Governance risk | Could this source produce misleading, incomplete, or sensitive outputs? |
| MCP fit | Can this source be wrapped into a clear AI-accessible tool? |
| Reuse potential | Can this source support more than one AI use case? |

---

## Catalog Summary

| Category | Example Sources | Enterprise AI Use |
| --- | --- | --- |
| Economic and market data | FRED, BEA, World Bank | Macro trends, market context, pricing pressure |
| Demographic and geographic data | U.S. Census Bureau | Trade-area analysis, site evaluation, market segmentation |
| Labor and workforce data | BLS, Census | Wage pressure, labor availability, workforce planning |
| Public company and financial filings | SEC EDGAR | Company research, vendor/customer analysis, competitive intelligence |
| Weather and operational context | National Weather Service | Demand planning, weather risk, operational readiness |
| Food, nutrition, and restaurant data | USDA FoodData Central, openFDA | Menu analysis, food data enrichment, recall monitoring |
| Security and vulnerability data | NVD, CISA KEV | Vendor risk, software exposure, security monitoring |
| Regulatory and compliance data | Federal Register, Regulations.gov, agency APIs | Rule-change monitoring, compliance readiness |
| Housing and real estate data | Census, HUD, FHFA | Site selection, housing market evaluation |
| Transportation and mobility data | DOT, Census, local open data | Access, mobility, logistics, trade-area planning |

---

# 1. Economic and Market Data

## 1.1 Federal Reserve Economic Data FRED

| Field | Details |
| --- | --- |
| Source | Federal Reserve Economic Data |
| Provider | Federal Reserve Bank of St. Louis |
| Data Type | Economic time series |
| Common Formats | API, JSON, XML |
| Access | API key typically required |
| Source URL | https://fred.stlouisfed.org/docs/api/fred/ |

### Useful For

- Economic trend analysis
- Inflation and interest rate context
- Consumer spending signals
- Regional economic analysis
- Pricing pressure analysis
- Executive briefings
- Market research

### Example AI Use Cases

- `market.summarize_macro_conditions`
- `finance.explain_interest_rate_context`
- `restaurant.assess_pricing_pressure`
- `supply_chain.monitor_economic_pressure`

### Example Prompt

> Summarize recent inflation, interest rate, and consumer spending trends that may affect restaurant pricing decisions.

### Notes

FRED is best used for macroeconomic context. AI outputs should explain the business interpretation of the data instead of only returning raw time series values.

---

## 1.2 Bureau of Economic Analysis BEA API

| Field | Details |
| --- | --- |
| Source | BEA Data API |
| Provider | U.S. Bureau of Economic Analysis |
| Data Type | GDP, income, industry, trade, regional economic statistics |
| Common Formats | JSON, XML |
| Access | Free API key |
| Source URL | https://apps.bea.gov/api/signup/ |

### Useful For

- Industry analysis
- Regional economic analysis
- Consumer spending context
- GDP and income analysis
- Business expansion research
- Market sizing

### Example AI Use Cases

- `market.analyze_regional_growth`
- `finance.summarize_industry_conditions`
- `retail.assess_consumer_spending_context`

### Example Prompt

> Use public economic data to summarize whether this region shows positive demand signals for a new retail or restaurant location.

---

## 1.3 World Bank Indicators API

| Field | Details |
| --- | --- |
| Source | World Bank Indicators API |
| Provider | World Bank |
| Data Type | International economic and development indicators |
| Common Formats | API, JSON, XML |
| Access | Public API |
| Source URL | https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation |

### Useful For

- International market analysis
- Global economic comparisons
- Development indicators
- Country-level research
- Emerging market evaluation

### Example AI Use Cases

- `market.compare_country_indicators`
- `finance.summarize_global_market_context`
- `strategy.evaluate_international_expansion`

---

# 2. Demographic and Geographic Data

## 2.1 U.S. Census Data API

| Field | Details |
| --- | --- |
| Source | Census Data API |
| Provider | U.S. Census Bureau |
| Data Type | Population, demographics, housing, income, geography |
| Common Formats | API, JSON |
| Access | Public API, key recommended |
| Source URL | https://www.census.gov/data/developers/guidance/api-user-guide.html |

### Useful For

- Trade-area analysis
- Site selection
- Market segmentation
- Demographic profiling
- Housing analysis
- Customer context
- Territory planning

### Example AI Use Cases

- `market.compare_trade_area`
- `housing.evaluate_site_market`
- `restaurant.evaluate_location_context`
- `retail.assess_customer_demographics`

### Example Prompt

> Compare the demographics of these two trade areas and summarize which one may better support a fast-casual restaurant concept.

### Notes

Census data is highly valuable for business context, but geography selection must be handled carefully. AI tools should clearly state whether analysis is based on ZIP code, county, tract, city, metro area, or state.

---

## 2.2 Census Business and Economic Programs

| Field | Details |
| --- | --- |
| Source | Census available APIs |
| Provider | U.S. Census Bureau |
| Data Type | Business patterns, economic surveys, population, housing |
| Common Formats | API, JSON |
| Access | Public API |
| Source URL | https://www.census.gov/data/developers/data-sets.html |

### Useful For

- Business density analysis
- Competitive market context
- Regional industry composition
- Trade-area comparison
- Site selection

### Example AI Use Cases

- `market.compare_business_density`
- `restaurant.assess_trade_area_competition`
- `retail.evaluate_market_saturation`

---

# 3. Labor and Workforce Data

## 3.1 Bureau of Labor Statistics Public Data API

| Field | Details |
| --- | --- |
| Source | BLS Public Data API |
| Provider | U.S. Bureau of Labor Statistics |
| Data Type | Employment, wages, CPI, unemployment, labor market statistics |
| Common Formats | JSON, XLSX |
| Access | Public API, registration optional for expanded access |
| Source URL | https://www.bls.gov/bls/api_features.htm |

### Useful For

- Wage pressure analysis
- Labor availability
- Regional employment context
- Inflation and CPI monitoring
- Workforce planning
- Compensation benchmarking

### Example AI Use Cases

- `labor.assess_wage_pressure`
- `market.summarize_local_labor_conditions`
- `restaurant.evaluate_staffing_risk`
- `finance.monitor_cpi_trends`

### Example Prompt

> Summarize labor market and wage pressure trends for this region and explain how they may affect restaurant operating costs.

---

# 4. Public Company and Financial Filing Data

## 4.1 SEC EDGAR APIs

| Field | Details |
| --- | --- |
| Source | EDGAR APIs |
| Provider | U.S. Securities and Exchange Commission |
| Data Type | Company filings, submissions, XBRL financial data |
| Common Formats | JSON, XBRL, filing documents |
| Access | Public |
| Source URL | https://www.sec.gov/search-filings/edgar-application-programming-interfaces |

### Useful For

- Public company summaries
- Vendor research
- Customer research
- Competitor analysis
- Risk factor analysis
- Financial performance summaries
- Executive briefings
- Sales account planning

### Example AI Use Cases

- `finance.summarize_public_company`
- `sales.prepare_account_briefing`
- `vendor.review_public_company_risk`
- `strategy.compare_competitors`

### Example Prompt

> Summarize this public company’s latest filing and identify business risks relevant to an enterprise SaaS vendor evaluation.

### Notes

SEC filings are authoritative but dense. AI workflows should cite filing source, filing type, filing date, and summarize limitations. Human review is recommended for investment, legal, or financial decisions.

---

# 5. Weather and Operational Context

## 5.1 National Weather Service API

| Field | Details |
| --- | --- |
| Source | NWS API |
| Provider | National Weather Service |
| Data Type | Forecasts, alerts, observations, weather metadata |
| Common Formats | JSON-LD |
| Access | Public |
| Source URL | https://www.weather.gov/documentation/services-web-api |

### Useful For

- Weather risk monitoring
- Demand planning
- Store operations
- Delivery operations
- Event planning
- Travel disruption monitoring
- Emergency readiness

### Example AI Use Cases

- `operations.monitor_weather_risk`
- `restaurant.assess_weather_demand_impact`
- `delivery.evaluate_weather_disruption`
- `field_ops.prepare_weather_readiness_brief`

### Example Prompt

> Summarize weather risks for this market over the next few days and explain potential impacts to restaurant operations and delivery demand.

---

# 6. Food, Nutrition, Restaurant, and Recall Data

## 6.1 USDA FoodData Central API

| Field | Details |
| --- | --- |
| Source | FoodData Central API |
| Provider | USDA |
| Data Type | Food and nutrient data |
| Common Formats | REST API |
| Access | API key |
| Source URL | https://fdc.nal.usda.gov/api-guide |

### Useful For

- Menu data enrichment
- Nutrition context
- Ingredient analysis
- Food product lookup
- Restaurant product metadata
- Food-tech prototypes

### Example AI Use Cases

- `restaurant.enrich_menu_item_nutrition`
- `food.compare_ingredient_profiles`
- `menu.generate_nutrition_context`

### Example Prompt

> Enrich these menu items with available public nutrition context and flag items that may need manual validation.

### Notes

FoodData Central is useful for nutrition context but should not be treated as a replacement for brand-approved nutrition, allergen, or regulatory documentation.

---

## 6.2 openFDA API

| Field | Details |
| --- | --- |
| Source | openFDA |
| Provider | U.S. Food and Drug Administration |
| Data Type | Public FDA data for drugs, devices, and foods |
| Common Formats | API, JSON |
| Access | Public API, key optional/encouraged depending on usage |
| Source URL | https://open.fda.gov/apis/ |

### Useful For

- Recall monitoring
- Food safety context
- Drug/device event research
- Compliance research
- Public health monitoring

### Example AI Use Cases

- `regulatory.monitor_food_recalls`
- `health.summarize_fda_public_signals`
- `restaurant.check_public_recall_context`

### Example Prompt

> Check public FDA data for recent recall signals related to this product category and summarize business relevance.

---

# 7. Security and Vendor Risk Data

## 7.1 National Vulnerability Database NVD API

| Field | Details |
| --- | --- |
| Source | NVD Vulnerability APIs |
| Provider | National Institute of Standards and Technology |
| Data Type | CVE vulnerability data |
| Common Formats | API, JSON |
| Access | Public API, API key recommended |
| Source URL | https://nvd.nist.gov/developers/vulnerabilities |

### Useful For

- Vendor risk review
- Software vulnerability checks
- Third-party security assessment
- Security monitoring
- Product risk context

### Example AI Use Cases

- `security.check_vendor_vulnerabilities`
- `vendor.assess_software_risk`
- `security.summarize_cve_exposure`
- `it.review_dependency_risk`

### Example Prompt

> Check whether this vendor or software product has known public vulnerabilities and summarize severity, affected versions, and recommended review steps.

### Notes

NVD data should be treated as security intelligence, not final security determination. Human security review is required before making risk acceptance, remediation, or customer communication decisions.

---

## 7.2 CISA Known Exploited Vulnerabilities Catalog

| Field | Details |
| --- | --- |
| Source | KEV Catalog |
| Provider | Cybersecurity and Infrastructure Security Agency |
| Data Type | Known exploited vulnerabilities |
| Common Formats | CSV, JSON |
| Access | Public download |
| Source URL | https://www.cisa.gov/resources-tools/resources/kev-catalog |

### Useful For

- Exploited vulnerability monitoring
- Security prioritization
- Vendor risk review
- Patch urgency assessment
- Executive security summaries

### Example AI Use Cases

- `security.monitor_known_exploited_vulnerabilities`
- `vendor.prioritize_patch_risk`
- `security.prepare_vulnerability_briefing`

### Example Prompt

> Determine whether any vulnerabilities associated with this vendor appear in the CISA Known Exploited Vulnerabilities catalog and summarize why they matter.

---

# 8. Regulatory and Compliance Data

## 8.1 Federal Register API

| Field | Details |
| --- | --- |
| Source | Federal Register API |
| Provider | National Archives / Federal Register |
| Data Type | Rules, proposed rules, notices, presidential documents |
| Common Formats | API, JSON |
| Access | Public |
| Source URL | https://www.federalregister.gov/developers/documentation/api/v1 |

### Useful For

- Regulatory change monitoring
- Compliance readiness
- Policy tracking
- Industry rule-change summaries
- Executive risk briefings

### Example AI Use Cases

- `regulatory.monitor_rule_changes`
- `compliance.summarize_policy_updates`
- `strategy.assess_rule_change_impact`

### Example Prompt

> Monitor recent federal rule changes related to this industry and summarize potential business impact.

---

## 8.2 Regulations.gov API

| Field | Details |
| --- | --- |
| Source | Regulations.gov API |
| Provider | eRulemaking Program |
| Data Type | Rulemaking dockets, documents, comments |
| Common Formats | API, JSON |
| Access | API key |
| Source URL | https://open.gsa.gov/api/regulationsgov/ |

### Useful For

- Rulemaking research
- Comment period monitoring
- Regulatory impact analysis
- Compliance planning
- Public policy research

### Example AI Use Cases

- `regulatory.track_comment_periods`
- `compliance.summarize_open_dockets`
- `strategy.monitor_policy_development`

---

# 9. Housing, Real Estate, and Site Market Data

## 9.1 HUD User Data

| Field | Details |
| --- | --- |
| Source | HUD User Data |
| Provider | U.S. Department of Housing and Urban Development |
| Data Type | Housing, fair market rents, income limits, market data |
| Common Formats | Datasets, downloads, APIs where available |
| Access | Public |
| Source URL | https://www.huduser.gov/portal/datasets/pdrdatas_landing.html |

### Useful For

- Housing market context
- Site selection
- Affordability analysis
- Market demand analysis
- Public-sector planning

### Example AI Use Cases

- `housing.evaluate_site_market`
- `market.summarize_housing_affordability`
- `real_estate.compare_market_context`

---

## 9.2 FHFA House Price Index Data

| Field | Details |
| --- | --- |
| Source | FHFA HPI |
| Provider | Federal Housing Finance Agency |
| Data Type | House price index data |
| Common Formats | Downloads, datasets |
| Access | Public |
| Source URL | https://www.fhfa.gov/data/hpi |

### Useful For

- Housing market trend analysis
- Real estate research
- Market comparison
- Site evaluation
- Economic context

### Example AI Use Cases

- `housing.compare_price_trends`
- `real_estate.summarize_market_momentum`
- `market.evaluate_growth_signals`

---

# 10. Transportation, Mobility, and Logistics Data

## 10.1 U.S. Department of Transportation DataHub

| Field | Details |
| --- | --- |
| Source | DOT DataHub |
| Provider | U.S. Department of Transportation |
| Data Type | Transportation datasets |
| Common Formats | Datasets, APIs where available |
| Access | Public |
| Source URL | https://data.transportation.gov/ |

### Useful For

- Mobility analysis
- Logistics context
- Transportation planning
- Site accessibility
- Delivery and field operations research

### Example AI Use Cases

- `logistics.assess_transportation_context`
- `market.evaluate_accessibility`
- `operations.monitor_transportation_risk`

---

# 11. Restaurant and Hospitality AI Use Case Mapping

## Restaurant Menu Risk Analyzer

| Need | Potential Public Context Source |
| --- | --- |
| Local market context | Census Data API |
| Wage/labor pressure | BLS Public Data API |
| Inflation and consumer cost pressure | FRED, BLS CPI |
| Weather-driven demand risk | National Weather Service API |
| Food/nutrition enrichment | USDA FoodData Central |
| Recall monitoring | openFDA |
| Vendor/software risk | NVD, CISA KEV |

### Possible MCP Tools

- `restaurant.analyze_menu_risk`
- `restaurant.assess_pricing_pressure`
- `restaurant.evaluate_market_context`
- `restaurant.monitor_food_recall_context`
- `restaurant.check_vendor_technology_risk`

---

## Restaurant Trade-Area Comparison

| Need | Potential Public Context Source |
| --- | --- |
| Population and household profile | Census Data API |
| Income and demographic profile | Census Data API |
| Labor availability | BLS |
| Economic conditions | BEA, FRED |
| Housing and growth context | Census, HUD, FHFA |
| Mobility and access | DOT DataHub, local open data |

### Possible MCP Tools

- `market.compare_trade_area`
- `restaurant.evaluate_location_context`
- `housing.evaluate_site_market`

---

# 12. Cross-Industry AI Use Case Mapping

## Finance / Public Company Briefing

| Need | Potential Public Context Source |
| --- | --- |
| Company filings | SEC EDGAR |
| Macro context | FRED, BEA |
| Labor and inflation context | BLS |
| Industry and economic indicators | BEA, Census |

### Possible MCP Tools

- `finance.summarize_public_company`
- `sales.prepare_account_briefing`
- `strategy.compare_competitors`

---

## Security / Vendor Risk Review

| Need | Potential Public Context Source |
| --- | --- |
| CVE vulnerability data | NVD |
| Known exploited vulnerabilities | CISA KEV |
| Public company/vendor context | SEC EDGAR |
| Regulatory/security notices | Agency websites and public bulletins |

### Possible MCP Tools

- `security.check_vendor_vulnerabilities`
- `vendor.assess_software_risk`
- `security.prepare_vendor_risk_summary`

---

## Regulatory Change Monitor

| Need | Potential Public Context Source |
| --- | --- |
| Published federal rules and notices | Federal Register |
| Rulemaking dockets and comments | Regulations.gov |
| Industry agency updates | Agency-specific sites |
| Public company disclosure impacts | SEC EDGAR |

### Possible MCP Tools

- `regulatory.monitor_rule_changes`
- `compliance.summarize_policy_updates`
- `strategy.assess_rule_change_impact`

---

## Supply Chain and Commodity Pressure Monitor

| Need | Potential Public Context Source |
| --- | --- |
| Economic indicators | FRED, BEA |
| Inflation indicators | BLS CPI |
| Weather risk | National Weather Service |
| Transportation data | DOT DataHub |
| Food product context | USDA sources |

### Possible MCP Tools

- `supply_chain.assess_commodity_pressure`
- `operations.monitor_external_disruption`
- `finance.summarize_cost_pressure`

---

# 13. Public API to MCP Tool Design Pattern

Use this pattern when turning a public API into an AI-accessible tool.

## Pattern

```text
Public Data Source
        ↓
API / Dataset Access
        ↓
MCP Tool Wrapper
        ↓
AI Reasoning Layer
        ↓
Business Output
        ↓
Human Review / Action