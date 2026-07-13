# Public API MCP Context Patterns

This document explains how public APIs can be used with Model Context Protocol, or MCP, to provide external data and contextual enrichment for AI agent workflows.

Public APIs can become valuable AI context sources when wrapped by MCP servers as controlled, well-scoped tools. Instead of asking an AI assistant to rely only on pasted context, uploaded files, or static knowledge, an MCP server can retrieve relevant external data at the time of the task.

## Purpose

Use this document to decide:

* Which public APIs are useful as AI context sources
* When a public API should be wrapped as an MCP tool
* What types of workflows can benefit from public API context
* What governance, safety, and credential considerations are required
* Which public API MCP prototypes should be built first

## Core Concept

A public API provides data.

An MCP server exposes that API data to an AI assistant as a controlled tool.

The AI assistant uses the returned data as task-specific context.

```text
Public API = external data source
MCP server = controlled adapter
AI assistant = reasoning and workflow layer
```

The goal is not to connect every public API. The goal is to identify which APIs provide useful, repeatable, and safe context for business, research, operational, or technical workflows.

## How the Pattern Works

```text
User asks a question
        ↓
AI determines external context is needed
        ↓
AI calls an MCP tool
        ↓
MCP server calls the public API
        ↓
MCP server filters, normalizes, and summarizes the response
        ↓
AI uses the returned data as grounded context
        ↓
AI produces an answer, recommendation, brief, or next action
```

## Public API Context Categories

| Category                         | Example APIs                                    | Context Added                                                                  |
| -------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------ |
| Weather and environment          | Open-Meteo, OpenAQ                              | Weather, air quality, environmental conditions, operational disruption context |
| General knowledge                | Wikipedia, Wikimedia, Wikidata                  | Entity background, concept lookup, structured facts, citations                 |
| Academic and research            | OpenAlex, arXiv, Crossref, PubMed               | Papers, authors, citations, topics, publication metadata                       |
| Business and market intelligence | SEC EDGAR, FRED, World Bank, Census             | Company filings, economic indicators, demographics, market context             |
| Location enrichment              | OpenStreetMap Nominatim                         | Address lookup, geocoding, reverse geocoding, place context                    |
| Food and nutrition               | Open Food Facts, USDA FoodData Central, openFDA | Product lookup, nutrition, allergens, ingredients, recalls, enforcement data   |
| Developer and repository context | GitHub REST API                                 | Issues, pull requests, commits, releases, repository activity                  |
| Books and media metadata         | Google Books                                    | Book metadata, ISBN lookup, title and author search                            |
| Discovery catalogs               | Public APIs Directory                           | Discovery of additional APIs by category                                       |

## Recommended Starting APIs

For early MCP experiments, prioritize APIs that are read-only, low risk, and easy to test.

| Priority | API                         | Why Start Here                                                            |
| -------: | --------------------------- | ------------------------------------------------------------------------- |
|        1 | Open-Meteo                  | Simple, useful, no sensitive data, strong demo value                      |
|        2 | Wikipedia / Wikidata        | General entity and concept context, read-only research use                |
|        3 | GitHub REST API             | Directly useful for repository documentation and workflow analysis        |
|        4 | OpenAlex / arXiv / Crossref | Useful for research assistant and AI platform research workflows          |
|        5 | SEC EDGAR / FRED            | Useful for business intelligence and market context                       |
|        6 | Open Food Facts / USDA      | Useful for restaurant, menu, product, nutrition, and ingredient workflows |
|        7 | OpenStreetMap Nominatim     | Useful for location enrichment and geography-based workflows              |
|        8 | NASA APIs                   | Good low-risk demonstration source with engaging data                     |

## Example MCP Tool Names

A clean MCP server should expose business-friendly tools instead of generic API callers.

Preferred examples:

```text
weather.get_forecast
weather.get_daily_summary
wiki.search_pages
wiki.get_summary
wikidata.lookup_entity
research.search_openalex
research.search_arxiv
crossref.lookup_doi
github.get_repo_issues
github.get_recent_commits
sec.get_company_filings
fred.get_series_observations
food.lookup_barcode
usda.search_foods
fda.search_recalls
geo.geocode_address
nasa.get_apod
```

Avoid generic tools like:

```text
call_api(url)
fetch_any_url(url)
run_http_request(method, url, body)
```

Generic tools are harder to secure, harder to govern, and easier to misuse.

## Use Case 1: AI Research Assistant

### APIs

* OpenAlex
* arXiv
* Crossref
* PubMed
* Wikipedia
* Wikidata
* Google Books

### Example MCP tools

```text
research.search_papers
research.get_paper_metadata
research.find_related_authors
crossref.lookup_doi
wiki.lookup_entity
books.search_title
```

### Potential use

Use public research APIs to support AI-generated research briefs, literature scans, technical background summaries, or source-backed analysis.

### Example prompt

```text
Use available research and public knowledge tools to create a short research brief on AI agents, MCP, and enterprise workflow automation. Include key concepts, relevant sources, and implementation considerations.
```

## Use Case 2: Business and Market Intelligence Assistant

### APIs

* SEC EDGAR
* FRED
* World Bank
* U.S. Census
* Wikidata
* GitHub

### Example MCP tools

```text
sec.get_company_filings
fred.get_economic_series
worldbank.get_country_indicator
census.get_demographics
wikidata.lookup_entity
github.get_repo_activity
```

### Potential use

Use public business, economic, demographic, and company data to add context to strategic planning, market analysis, vendor research, or executive summaries.

### Example prompt

```text
Use public company, economic, and demographic data to summarize the market context for this proposed initiative. Identify risks, opportunities, and data limitations.
```

## Use Case 3: Restaurant, Menu, Nutrition, and Food Safety Assistant

### APIs

* Open Food Facts
* USDA FoodData Central
* openFDA
* OpenStreetMap
* Census

### Example MCP tools

```text
food.lookup_product
usda.search_foods
fda.search_food_recalls
geo.geocode_address
census.get_market_demographics
```

### Potential use

Use public food, nutrition, ingredient, recall, and location data to support restaurant technology workflows, menu enrichment, nutrition review, allergen context, or food safety monitoring.

### Example prompt

```text
Use public food and nutrition APIs to add context to this menu item or product. Summarize nutrition, ingredient, allergen, and recall-related considerations.
```

## Use Case 4: Store Operations and Location Context Assistant

### APIs

* Open-Meteo
* OpenAQ
* OpenStreetMap Nominatim
* Census

### Example MCP tools

```text
weather.get_forecast
air_quality.get_conditions
geo.geocode_address
census.get_demographic_profile
```

### Potential use

Use public location, weather, air quality, and demographic data to support rollout planning, field operations, travel planning, installation windows, or market-level analysis.

### Example prompt

```text
Use public location and weather context to identify potential operational risks for this store or market over the next several days.
```

## Use Case 5: GitHub Documentation and AI Enablement Assistant

### APIs

* GitHub REST API
* Public APIs Directory
* Wikipedia
* Wikidata

### Example MCP tools

```text
github.list_open_issues
github.search_repository
github.get_recent_commits
github.get_file
publicapis.search_catalog
wiki.lookup_ai_term
```

### Potential use

Use public and GitHub data to support repository maintenance, documentation indexing, open issue review, AI workflow cataloging, and public API discovery.

### Example prompt

```text
Review this repository’s open issues, recent commits, and documentation files. Identify outdated AI platform guidance, missing links, or opportunities to add new public API context sources.
```

## MCP Tool Response Design

MCP tools should return clean, limited, source-aware context.

Recommended response shape:

```json
{
  "source_api": "Open-Meteo",
  "retrieved_at": "YYYY-MM-DDTHH:MM:SSZ",
  "request_parameters": {
    "latitude": 28.5383,
    "longitude": -81.3792,
    "date": "YYYY-MM-DD"
  },
  "summary": "Short summary of the returned data.",
  "key_fields": {
    "example_field": "example_value"
  },
  "source_url_or_identifier": "API endpoint, entity ID, DOI, filing accession number, or related identifier",
  "limitations": [
    "Describe data limitations here."
  ]
}
```

The MCP server should filter and normalize the API response before returning it to the AI assistant. The AI assistant should not have to interpret large, raw, inconsistent API payloads when a smaller structured response is enough.

## Best Practices

### 1. Start read-only

Use public APIs first for retrieval, lookup, and summarization.

Avoid write-capable tools until there is a clear governance model.

### 2. Use narrow tool schemas

Prefer:

```text
weather.get_forecast(latitude, longitude, date)
```

Avoid:

```text
call_api(url)
```

Narrow tools are easier to document, test, secure, and approve.

### 3. Protect API keys

Do not commit real API keys, tokens, or credentials to GitHub.

Use:

```text
.env
.env.*
!.env.example
```

Example placeholder file:

```text
.env.example
```

Example contents:

```text
NASA_API_KEY=
FRED_API_KEY=
GITHUB_TOKEN=
USDA_API_KEY=
CENSUS_API_KEY=
```

### 4. Add rate limiting and caching

The MCP server should handle:

* API rate limits
* retries
* request timeouts
* caching
* error handling
* API downtime
* quota exhaustion

The AI model should not be responsible for managing API limits.

### 5. Include source metadata

Each tool response should include:

* source API
* retrieval timestamp
* request parameters
* source identifier or URL
* data limitations
* whether the result is current, historical, or approximate

### 6. Respect API terms

Before using an API in an MCP workflow, review:

* rate limits
* authentication requirements
* attribution requirements
* license terms
* commercial use restrictions
* caching rules
* usage policies

### 7. Avoid unnecessary storage

Do not store API responses unless needed.

If storing data, document:

* why it is stored
* where it is stored
* how long it is retained
* whether it contains sensitive data
* how it can be refreshed or deleted

## Public API MCP Evaluation Questions

Before wrapping a public API as an MCP tool, answer:

* What business or workflow problem does this API help solve?
* Is the workflow repeatable enough to justify integration?
* Is the API read-only or action-capable?
* Does the API require credentials?
* Are there rate limits or attribution requirements?
* Does the API return sensitive or regulated data?
* Can the MCP tool return a narrow, structured response?
* Is the data reliable enough for the intended decision?
* Does the output require human review?
* Is there an easier alternative, such as pasted context or uploaded files?

## Recommended Repository Placement

Use documentation first, then add implementation later.

Recommended future structure:

```text
docs/
└── ai-platforms/
    ├── public-api-mcp-context-patterns.md
    ├── public-api-catalog.md
    ├── public-api-selection-guide.md
    └── mcp-integration-patterns.md

templates/
├── public-api-mcp-evaluation-checklist.md
└── mcp-server-evaluation-checklist.md

mcp-servers/
└── public-apis/
    ├── open-meteo/
    ├── wikipedia/
    ├── github/
    ├── sec-edgar/
    └── food-data/
```

Do not create real MCP server implementation folders until there is a specific prototype to build.

## Recommended First Prototype

The safest first prototype is Open-Meteo.

### Why Open-Meteo first?

* Low implementation risk
* Read-only
* No sensitive business data
* Useful for operational planning examples
* Easy to test
* Good demonstration value

### Example first tools

```text
weather.get_forecast
weather.get_daily_summary
weather.get_hourly_conditions
```

### Example use case

```text
Provide weather-related operational context for a store, market, trip, installation, or field support plan.
```

## Decision Rule

Use a public API MCP when:

* The data changes over time
* The data improves the quality of the AI output
* The workflow is repeatable
* The API can be queried safely
* The MCP tool can be narrowly scoped
* The context helps support a decision, recommendation, or analysis

Do not use a public API MCP when:

* The information can be pasted once
* The workflow is not repeatable
* The API adds little value
* The API requires risky credentials
* The output needs authoritative internal data instead
* The tool would be too broad or difficult to govern

## Related Documents

* [AI Platform Feature Comparison & Usage Guide](ai-platform-feature-comparison-and-usage-guide.md)
* [MCP Integration Patterns](mcp-integration-patterns.md)
* [AI Platforms Documentation Index](README.md)
* [AI Platform Decision Checklist](../../templates/ai-platform-decision-checklist.md)
* [MCP Server Evaluation Checklist](../../templates/mcp-server-evaluation-checklist.md)
