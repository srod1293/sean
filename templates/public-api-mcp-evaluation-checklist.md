# Public API MCP Evaluation Checklist

Use this checklist before wrapping a public API as an MCP tool for an AI agent workflow.

The goal is to confirm that the API adds useful context, can be queried safely, respects usage limits, and supports a repeatable business, research, operational, or technical workflow.

## 1. API Summary

**API name:**

**Date reviewed:**

**Reviewer / owner:**

**API documentation link:**

**Primary workflow or use case:**

```text
Describe what this API will help the AI agent understand, retrieve, or analyze.
```

## 2. Context Category

Select the primary category.

* [ ] Weather or environmental data
* [ ] General knowledge or entity lookup
* [ ] Academic or research data
* [ ] Business or market intelligence
* [ ] Economic indicators
* [ ] Company filings or public disclosures
* [ ] Location, geography, or geocoding
* [ ] Food, nutrition, allergens, or ingredients
* [ ] Food safety, recalls, or regulatory data
* [ ] Developer or repository context
* [ ] Books, media, or metadata
* [ ] Public API discovery
* [ ] Other:

## 3. Why This API Is Useful

Check all that apply.

* [ ] The data changes over time.
* [ ] The data improves decision quality.
* [ ] The data supports repeatable workflows.
* [ ] The data is difficult or inefficient to manually retrieve.
* [ ] The data can enrich AI-generated summaries, briefs, or recommendations.
* [ ] The data supports business, operational, research, or technical analysis.
* [ ] The data is low-risk and appropriate for read-only access.
* [ ] The workflow cannot be handled well with pasted context alone.

**Reason this API should be considered:**

```text
Explain why this API adds meaningful context for the AI workflow.
```

## 4. Example AI Use Cases

List potential workflows this API could support.

| Use Case | User / Team | Expected AI Output | Value |
| -------- | ----------- | ------------------ | ----- |
|          |             |                    |       |
|          |             |                    |       |
|          |             |                    |       |

## 5. Candidate MCP Tool Design

Define narrow, business-friendly MCP tools.

Avoid generic tools like:

```text
call_api(url)
fetch_any_url(url)
run_http_request(method, url, body)
```

Preferred MCP tool names:

| Tool Name | Purpose | Required Inputs | Expected Output |
| --------- | ------- | --------------- | --------------- |
|           |         |                 |                 |
|           |         |                 |                 |
|           |         |                 |                 |

Example:

```text
weather.get_forecast(latitude, longitude, date)
wiki.get_summary(topic)
github.get_repo_issues(owner, repo)
sec.get_company_filings(ticker, filing_type)
```

## 6. API Access Requirements

Check all that apply.

* [ ] No API key required
* [ ] API key required
* [ ] OAuth required
* [ ] Token required
* [ ] User-Agent required
* [ ] Attribution required
* [ ] Rate limits apply
* [ ] Commercial use restrictions may apply
* [ ] Caching restrictions may apply
* [ ] Usage policy review required

**Access notes:**

```text
Document API keys, rate limits, attribution requirements, user-agent requirements, or usage restrictions.
```

## 7. Credential Handling

Complete this section if the API requires credentials.

**Credential names required:**

```text
Example:
NASA_API_KEY
FRED_API_KEY
GITHUB_TOKEN
USDA_API_KEY
CENSUS_API_KEY
```

**Secret safety checklist:**

* [ ] No real credentials will be committed to GitHub.
* [ ] `.env` files are ignored.
* [ ] `.env.example` contains placeholders only.
* [ ] Tokens are limited in scope.
* [ ] Tokens can be rotated if exposed.
* [ ] Production credentials are not used for testing.
* [ ] API keys are stored in an approved secrets manager or local environment.

## 8. Data Sensitivity

Check any data concerns.

* [ ] Public data only
* [ ] Public but regulated data
* [ ] Public company data
* [ ] Public health or safety data
* [ ] Public demographic data
* [ ] Public economic data
* [ ] Repository metadata
* [ ] Location data
* [ ] No sensitive data expected
* [ ] Sensitivity needs further review

**Data sensitivity notes:**

```text
Document what kind of data the API returns and whether any restrictions apply.
```

## 9. Reliability and Quality Review

Check all that apply.

* [ ] API is actively maintained.
* [ ] API documentation is clear.
* [ ] API has known rate limits.
* [ ] API has stable endpoints.
* [ ] API returns structured data.
* [ ] API responses may be incomplete.
* [ ] API responses may be delayed or stale.
* [ ] API reliability needs testing.
* [ ] Data should be verified against another source for high-impact decisions.

**Reliability notes:**

```text
Document known limitations, quality concerns, update frequency, or reliability risks.
```

## 10. MCP Response Design

The MCP tool should return clean, limited, source-aware context.

Recommended response fields:

* `source_api`
* `retrieved_at`
* `request_parameters`
* `summary`
* `key_fields`
* `source_url_or_identifier`
* `limitations`

Example response structure:

```json
{
  "source_api": "Example API",
  "retrieved_at": "YYYY-MM-DDTHH:MM:SSZ",
  "request_parameters": {
    "example": "value"
  },
  "summary": "Short summary of the returned data.",
  "key_fields": {
    "example_field": "example_value"
  },
  "source_url_or_identifier": "API endpoint, entity ID, DOI, filing accession number, or other identifier",
  "limitations": [
    "Describe data limitations here."
  ]
}
```

**Response design notes:**

```text
Describe what fields the MCP server should return to the AI assistant.
```

## 11. Rate Limiting, Caching, and Error Handling

Check what the MCP server needs to handle.

* [ ] Rate limiting
* [ ] Request timeout
* [ ] Retry logic
* [ ] Caching
* [ ] API downtime
* [ ] Quota exhaustion
* [ ] Invalid request parameters
* [ ] Empty results
* [ ] Partial results
* [ ] Authentication failure
* [ ] Attribution or source metadata

**Operational notes:**

```text
Document how the MCP server should handle API reliability, limits, and errors.
```

## 12. Safer Alternatives

Before building the MCP tool, consider whether a simpler option is enough.

| Alternative               | Could This Work? | Notes |
| ------------------------- | ---------------- | ----- |
| Pasted context            |                  |       |
| Uploaded files            |                  |       |
| Static documentation      |                  |       |
| ChatGPT Project files     |                  |       |
| Claude Project knowledge  |                  |       |
| Existing connector or app |                  |       |
| Copilot Studio connector  |                  |       |
| Manual lookup             |                  |       |

## 13. Approval Decision

Select one.

* [ ] Approved for experimentation
* [ ] Approved for read-only prototype
* [ ] Approved for regular use
* [ ] Approved with restrictions
* [ ] Needs additional review
* [ ] Not approved

**Decision rationale:**

```text
Explain why this API is approved, restricted, or rejected.
```

**Required follow-up actions:**

```text
List any documentation, testing, implementation, security, or governance actions needed before use.
```

## 14. Prototype Recommendation

Should this API become an MCP prototype?

* [ ] Yes, high-value first prototype
* [ ] Yes, but later
* [ ] Maybe, needs more research
* [ ] No

**Prototype scope:**

```text
Define the smallest useful MCP tool or workflow that should be built first.
```

**Suggested first tool:**

```text
Example:
weather.get_forecast
wiki.get_summary
github.get_repo_issues
food.lookup_barcode
```

## 15. Post-Test Review

Complete this section after testing.

**What worked well?**

```text
Capture useful behavior, clean outputs, and successful use cases.
```

**What failed or needs improvement?**

```text
Capture errors, confusing results, missing fields, rate-limit problems, or API issues.
```

**Should this API remain in the MCP catalog?**

* [ ] Yes
* [ ] No
* [ ] Needs more testing

**Recommended next step:**

```text
Document the next action.
```
