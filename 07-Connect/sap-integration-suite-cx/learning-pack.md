# Learning Pack — 20-hour CX Integration Sprint

**Outcome:** independently explain, design, simulate, secure and troubleshoot an integrated Lead-to-Cash scenario. This is a **proposed** applied sprint, not the official duration of all SAP Learning journeys.

| Time | Studio | Deliverable |
|---|---|---|
| 3 hours | Discover & Understand | Inventory of products, APIs, events and prepackaged content |
| 4 hours | Architecture & Design | BPMN, application and integration diagrams, ADR |
| 6 hours | Hands-on Build | iFlow/message mapping and authentication demonstration |
| 3 hours | Testing & Troubleshooting | Positive, negative, security, retry and idempotency test evidence |
| 2 hours | Governance & Assurance | Credential lifecycle, monitoring model and runbook |
| 2 hours | Teach & Demonstrate | 10-minute capstone demo and peer feedback |

## 20 topics
1. **Event-driven architecture** — An event describes a significant business-state change; publishers emit notifications or data events; brokers distribute them to subscribed consumers.
2. **API-managed integration** — API-led integration exposes stable reusable business interfaces with authentication, traffic control, policies, logging and developer access.
3. **Open Connectors and adapters** — Standard protocols and third-party connectors reduce bespoke connectivity across SAP, non-SAP, cloud and hybrid systems.
4. **SAP Cloud ALM events and alerts** — Cloud ALM consolidates operational signals, alerts and outbound event actions for supported services.
5. **AI for Integration and Integration for AI** — AI for Integration improves integration design and operations; Integration for AI governs connections, APIs, events and context needed by agents.
6. **SAP Cloud Integration lifecycle** — Discover, Design, Monitor and Inspect are complementary activities from integration content reuse to production assurance.
7. **SAP BTP cockpit and provisioning** — BTP accounts define regional, authorization and service boundaries; entitlements enable but do not automatically instantiate capabilities.
8. **Instances, subscriptions and technical identities** — Subscriptions expose SaaS applications; Cloud Foundry service instances expose service plans; service keys contain sensitive technical credentials.
9. **Discover reusable integration content** — Use the SAP Integration Suite discovery catalog and SAP Business Accelerator Hub to identify documented integration packages and APIs.
10. **Graphical message mapping** — Field mappings and transformation functions implement structural and semantic conversions including concat, compare, if and XML contexts.
11. **Runtime security, persistence and operations** — Security Material, Keystore, PGP keys, runtime roles, JMS queues, data stores and variables enable secure and resilient execution.
12. **SAP Customer Experience portfolio** — Customer Data Solutions, Commerce Cloud, Emarsys, Sales Cloud and Service Cloud support a connected customer lifecycle.
13. **Integrated Lead-to-Cash value stream** — Lead-to-Cash spans attraction and lead qualification through quote, order, fulfillment, invoicing and collection.
14. **CX integration mechanisms** — Cloud Integration, prepackaged content, open APIs and UI/data mash-ups serve different application and UX needs.
15. **Standard integration discovery and documentation** — SAP Help Portal and Business Accelerator Hub supply product/version-specific interfaces, setup and supported scenarios.
16. **SAP-managed Lead-to-Cash integration** — Supported Sales Cloud V2 to S/4HANA Cloud Public Edition integration for physical goods can handle quote simulation, sales order creation and synchronization.
17. **SAP integration knowledge ecosystem** — Architecture guidance, SAP Business Accelerator Hub and practitioner community provide strategic direction, reusable content and implementation learning.
18. **Enterprise integration engineering guidelines** — Design for availability, resilience, resource consumption, loose coupling, graceful failure, readability and standard content reuse.
19. **SAP Learning journeys and ISA-M** — Technical development, CX-to-S/4HANA integration and Integration Solution Advisory Methodology provide complementary capabilities.
20. **CX learning ecosystem and capstone** — Connect product-specific CX skills to a practical 20-hour sprint and evidence-based capstone.

## CX business value stream
Contact → Lead → Opportunity → Quote → Order → Delivery → Invoice → Cash. Use Emarsys, Customer Data Solutions, Sales Cloud, Commerce Cloud, Service Cloud and S/4HANA only where the chosen scenario requires them. SAP-managed integration availability is product/version/scope-specific.

## Architecture decision hierarchy
1. SAP-managed supported integration
2. SAP-delivered prepackaged content
3. Controlled standard-content extension
4. Custom flow when fit-gap justifies it

## Useful distinctions
- BTP entitlement ≠ application subscription ≠ service instance.
- Process Integration Runtime `api` ≠ SAP API Management.
- Process Integration Runtime `integration-flow` is for appropriate runtime invocation; Event Mesh `message-client` is for supported messaging connectivity.
- Cloud Integration JMS queues ≠ Event Mesh queues.
- One Domain Model supports shared business semantics, not one universal SAP database.
- API gateway, integration orchestration and UI mash-ups solve different problems.

## Original data provenance
Tenant screenshot showed 43 entitlements, 11 resource entries: 2 subscriptions (SAP Integration Suite and Cloud Application Event Hub), 8 service instances and 1 environment. The 8 instances had 21 total keys. Another screenshot showed 26 security artifacts, 9 keystore entries, 5 user roles and zero Cloud Integration message queues/data stores; these are historical screenshot observations, not live facts.
