# Data Subject Request (DSR)

[Restaurant Technology KPIs](../../README.md) / [Marketing KPIs](README.md)

## Framework Position

- Guide: The Interactive Guide to Restaurant Technology KPIs
- Functional Category: Marketing
- Business-Maturity Level: Enterprise — From Growth to Greater Growth
- Source Label: Enterprise Level Marketing KPI
- KPI: Data Subject Request (DSR)

## Faithful Source Transcription

### Description

The Data Subject Request (DSR) metric tracks the number of customers who request their personal data be deleted from the restaurant and their partners (e.g. Loyalty providers).

### How Is It Calculated?

Data Subject Request (DSR) = Number of customers requesting personal data deletion

The source uses “Loyalty providers” as an example of restaurant partners. The source defines the KPI specifically around personal-data deletion requests and provides a counting statement rather than an arithmetic formula.

## Cleaned Operational Interpretation

### Definition

Data Subject Request represents the number of qualifying customers associated with personal-data deletion requests received during a defined reporting period for the restaurant and included partners.

### Source-Aligned Measurement

Data Subject Request (DSR) = Count of Qualifying Customers Requesting Personal-Data Deletion During the Reporting Period

The source refers to the number of customers rather than the number of requests. One customer may submit more than one request, so customer count and request count should not be treated as interchangeable without a documented rule.

### Required Definition Decisions

Before implementation, document:

1. what qualifies as a personal-data deletion request;
2. whether the KPI counts unique customers or individual requests;
3. which restaurant entities, brands, locations, systems, and partners are included;
4. how customer identity is verified and deduplicated;
5. which request status qualifies for inclusion;
6. which request timestamp controls reporting;
7. the reporting period; and
8. how duplicate, corrected, withdrawn, invalid, denied, cancelled, or reopened requests are treated.

### Potential Counting Approaches

The following are implementation options rather than source requirements:

1. **Unique Requesting Customers** — count each qualifying customer once during the reporting period.
2. **Deletion Requests Received** — count each qualifying deletion request received during the reporting period.
3. **Completed Deletion Requests** — count requests completed during the reporting period.
4. **Open Deletion Requests** — count qualifying requests that remain unresolved at a defined reporting date.

The source formula most directly supports Unique Requesting Customers, but the source does not explain how repeat requests from the same customer should be handled.

### Operational Considerations

- Define the approved channels through which deletion requests may be received.
- Maintain a unique identifier for each request.
- Define whether requests submitted through web forms, applications, email, telephone, mail, customer service, loyalty providers, or other partners are included.
- Define which restaurant entities, brands, locations, systems, and partner organizations are within scope.
- Maintain an approved inventory of included partners, including loyalty providers where applicable.
- Define how requests involving multiple restaurant systems or partners are represented.
- Establish customer-identity verification and identity-resolution rules.
- Determine whether one customer using multiple accounts, email addresses, phone numbers, devices, loyalty identifiers, or payment identities is counted once or multiple times.
- Define treatment of anonymous, guest, household, shared-account, former-customer, employee, vendor, and otherwise unidentified requesters.
- Define what event establishes that a request has been received.
- Determine whether incomplete or unverified submissions qualify.
- Define request-status categories such as received, under review, verified, in progress, completed, denied, withdrawn, cancelled, reopened, or duplicate.
- Determine which statuses are included in the KPI.
- Define treatment of requests corrected or resubmitted by the same customer.
- Define treatment of duplicate requests received through multiple channels or partners.
- Define whether one request covering multiple accounts, brands, systems, or partners counts once or multiple times.
- Define the timestamp used to assign a request to the reporting period, such as submission, receipt, verification, acceptance, or completion time.
- Use consistent time-zone and calendar-date rules.
- Define how transferred, escalated, or partner-routed requests are counted.
- Establish rules for requests received directly by partners but affecting restaurant-held data.
- Prevent double counting between restaurant, partner, customer-service, loyalty, privacy, and case-management systems.
- Reconcile request counts with approved privacy, customer-service, identity, loyalty, customer, and partner records.
- Apply the same request, customer, identity, status, timing, partner, and scope rules across comparison periods.
- Retain request definitions, status histories, source records, identity matches, partner communications, and methodology changes for auditability and trend interpretation.

## Potential Uses

- Monitor the number of customers requesting personal-data deletion.
- Track request volume across periods, brands, markets, channels, systems, and included partners.
- Support workload, staffing, case-management, and partner-coordination planning.
- Identify unexpected increases or decreases requiring privacy, operational, customer-experience, or data-quality review.
- Compare request volume with DSR Response Time.
- Evaluate whether process, product, policy, or partner changes correspond with changes in request volume.
- Support governance reviews of deletion-request intake and routing.

## Interpretation Considerations

A higher Data Subject Request result indicates that more qualifying customers requested personal-data deletion under the approved counting rules. A lower result indicates fewer qualifying customers.

The result may change materially based on:

- whether customers or requests are counted;
- identity verification and deduplication;
- request-channel coverage;
- included partners and systems;
- request-status rules;
- reporting-period length;
- duplicate and resubmission treatment; and
- process or system changes.

A change in request volume does not by itself explain customer sentiment, privacy risk, process quality, compliance, or operational performance. Volume should be reviewed with request status, completion outcomes, response time, backlog, channel, partner, and data-quality information.

These interpretation statements are operational inferences and are not presented as verbatim source content.

## Relationship to DSR Response Time

Data Subject Request measures deletion-request volume under the source definition.

DSR Response Time may measure how long the organization takes to respond to or process those requests.

The measures are related but not interchangeable. Request volume does not indicate processing speed, and response time does not indicate how many customers submitted requests.

The source does not define whether DSR Response Time begins at submission, receipt, verification, acceptance, or another event.

## Relationship to Customer Identity

The source counts customers requesting deletion, so customer identity and deduplication directly affect the result.

A request count can be measured without proving that all requests came from distinct customers, while a customer count requires an approved method for determining whether multiple requests belong to the same person.

## Source Notes and Limitations

The source defines Data Subject Request as the number of customers requesting personal-data deletion from the restaurant and its partners. It does not define:

- whether the KPI includes only deletion requests or other request types;
- what qualifies as a deletion request;
- whether customers or requests are counted;
- whether customers must be unique;
- customer identity-verification and deduplication rules;
- included restaurant entities, brands, locations, systems, or partners;
- the complete partner list;
- request-intake channels;
- qualifying request statuses;
- treatment of incomplete, unverified, duplicate, corrected, resubmitted, withdrawn, invalid, denied, cancelled, reopened, or completed requests;
- treatment of one request spanning multiple systems or partners;
- treatment of partner-received requests;
- the timestamp used for reporting;
- the reporting period;
- source-system requirements; or
- reporting frequency.

The operational and interpretation guidance above is not presented as verbatim source content.

No external research was used to supplement or validate the KPI.
