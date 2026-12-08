# Product Discovery Catalogue — Architecture And Integration Principles

**Lab:** Product Innovation Lab (PIL) · SuperLab 01 — Discover  
**Owner:** SuccessLabs Academy  
**Status:** Approved catalogue scope and implementation brief; portal implementation is not implied.  
**Source of truth:** [SAP Product Tour Catalogue](./SuccessLabs_SAP_Product_Tour_Catalogue.md)

## 1. Purpose and scope

Enable self-directed discovery of enterprise products through official product tours, grounded in business stories, capabilities, processes and architecture. SAP is the initial content provider, not the foundation of the classification system. Keep learning vendor-neutral, extensible and suitable for guided exploration across industries.

## 2. Canonical taxonomy

| Primary enterprise domain | Seed product tours |
|---|---:|
| Agentic HCM | 7 |
| Agentic CX | 11 |
| Agentic Finance | 6 |
| Agentic Procurement | 8 |
| Agentic SCM | 21 |
| Agentic BTM | 18 |
| **Total** | **71** |

Agentic Leadership is excluded as a dedicated catalogue domain for now. Its six original product tours are redistributed to Finance, SCM and BTM. Do not remove Leadership from unrelated portal modules or alter existing global taxonomy. Every tour has one primary domain and may have secondary domain, stream and capability mappings; count unique tour IDs only.

### Navigation and categorization

```mermaid
flowchart TD
 A["Product Discovery Catalogue"] --> B["Enterprise domain"]
 B --> C["Existing architecture stream"]
 C --> D["Business capability"]
 D --> E["Technology provider"]
 E --> F["Product discovery experience"]
```

Reuse the portal's canonical stream identifiers and business capabilities. A provider is a filter and reference attribute, not an architectural domain. Map tours only after inspecting the existing portal taxonomy; flag uncertain mappings for administrator review. Do not invent stream identifiers or infer membership entitlements.

## 3. Master catalogue and data contract

| Field | Rule |
|---|---|
| Tour reference ID | Immutable, unique; preserve SAP-T001 through SAP-T071 |
| Product name | Preserve source label; allow verified renames with a history |
| Technology provider | Vendor-neutral reference field |
| Primary domain | Exactly one of the six active catalogue domains |
| Secondary domains | Optional cross-domain references, without duplicate records |
| Architecture stream | Existing canonical stream ID; review if unknown |
| Business capability | Existing capability mapping; review if unknown |
| Learning focus | Concise business and learning context |
| Official tour URL | Preserve the original URL as source provenance; never use it as the learner's navigation destination |
| Embed URL | Provider-authorized embeddable URL, if available; never assume source URL is embeddable |
| Inline viewer status | Supported / blocked / not yet checked / unavailable; store verification evidence and date |
| Experience type | Dedicated tour, self-guided demo, affiliate tour or scenario tour |
| Verification status | Distinguish landing page retrieved, link check, and full interactive journey tested |
| Last verified date | Actual date and verification method; do not fabricate |
| Source | Catalogue provenance and supporting official reference |

Additional official references without a verified dedicated tour belong in a separate section, excluded from the 71. Trial, video and webinar links are not automatically product tours. The current catalogue records official landing-page discovery, not end-to-end interactive QA.

## 4. Learning experience principles

- Start with an original business story, role, intended outcome and question.
- Invite discovery of product capabilities through official experiences rather than a sales pitch.
- Connect product discovery to processes, data, decisions, integrations and architecture.
- Offer a safe experiment or reflection prompt and allow comparative exploration across vendors and sectors.
- Keep the catalogue independent of membership entitlement; respect existing portal access controls.
- Use the Product Innovation Lab learning loop: frame, explore, create, validate, reflect.
- Distinguish guided tours from working product systems and hands-on configuration.
- Keep learners inside the portal: the tour is an in-portal experience, not an outbound link. Preserve domain, stream, filters and progress when the viewer is closed.

## 5. Lovable implementation prompt

Use this complete brief alongside the attached [Markdown catalogue](./SuccessLabs_SAP_Product_Tour_Catalogue.md). Apply it to the existing portal, not a new project.

**Role:** Act as a Senior Enterprise Architect, Learning Experience Architect and Full-Stack Developer.

### Preserve the existing portal

Inspect the current portal architecture, navigation, routes, database schema, membership controls and reusable UI components before implementation. Integrate the Product Discovery Catalogue into the existing Product Innovation Lab / discovery experience and relevant enterprise-domain pages, reusing the established taxonomy and UI. Do not create a separate application, duplicate existing modules, redesign unrelated pages, replace existing navigation or change membership entitlements. Minimize unnecessary Lovable credit consumption.

### Import and categorize

Use the attached Markdown file as the authoritative initial seed. Import all 71 numbered tour records and preserve their IDs, names, primary domains, learning focus, types and URLs. Reconcile domain counts against the table in section 2. Keep additional unverified reference rows separate from the numbered tour catalogue. Use the existing architecture-stream and business-capability registry for deeper mappings; maintain secondary cross-domain or stream mappings without creating duplicate product records. Flag ambiguous mappings for administrator review rather than adding invented streams.

### Catalogue user experience

- Provide a section called **Product Discovery Catalogue** inside the existing portal.
- Domain navigation with dynamically calculated counts from unique records.
- Search product names and capabilities; filter by domain, architecture stream, provider and experience type.
- Grid view and compact table view, with an accessible and responsive layout.
- Product detail showing architectural learning context, primary and secondary mappings, experience type and source.
- **Explore Product Tour** opens an inline tour viewer within the existing portal page or its internal route. Do not navigate to the provider website, open a new tab, or expose an outbound-launch button to learners.
- Separate official reference-only entries, trials and webinars from verified tour records.
- Reuse shared components and existing routes where possible.

### Mandatory inline tour viewer — no external navigation

Replace the message “Tours open on the provider's site; access and availability may vary” with **“Explore product tours directly within the portal. Availability depends on provider embedding support.”**

- Open a responsive, full-width embedded viewer within the existing portal shell when the learner selects a tour. Preserve the portal header, catalogue context, back-to-catalogue action and filters. Provide an accessible close/back control and, where practical, an in-portal expand control.
- Use the provider's official, authorized embed URL or supported embedding mechanism. A source URL may be framed only if the provider permits it. Do not bypass X-Frame-Options, Content Security Policy frame-ancestors, authentication, licensing or other restrictions; do not reverse-proxy pages to defeat these controls.
- Configure permitted frame sources and safe iframe capabilities consistent with the portal's security policy. Prevent the embedded experience from navigating the parent portal or launching external windows. Use the minimum capabilities required by each supported provider; never ask users for provider credentials in the portal's own UI.
- Display a loading state and a clear unavailable/blocked state. Cross-origin iframe load events alone do not prove the tour is usable. Verify each catalogued tour in the actual portal origin, including chapter navigation, mobile rendering, and whether user interactions remain inside the portal. Record outcomes per tour.
- If embedding is unsupported, show an in-portal, independently authored discovery brief with business context, capability overview and reflection questions. Clearly label it **“Inline tour unavailable — provider does not permit embedding.”** Keep it distinct from the official interactive tour. Do not send learners off-site, simulate a working provider tour, copy proprietary screenshots or claim full tour availability. Retain the original provider link as source metadata for governance and administrator review.
- Keep all 71 tour references, but report the tested inline-supported count separately; never claim all 71 are embeddable without evidence. Show the provider and source attribution inside the viewer.
- Integrate the viewer into existing routes and reusable UI; do not create a separate app or duplicate the catalogue.

### Vendor-neutral extensibility

Design the catalogue to accept future providers such as Oracle, Microsoft, Workday, Salesforce, ServiceNow, UKG and SmartRecruiters. Maintain stable identifiers, vendor-independent business capability classification and source provenance. Do not hardcode SAP-specific data structures into the generic catalogue.

### Administration and governance

Authorized administrators can import updated Markdown catalogues, add/edit/categorize entries, reassign stream mappings, review unclassified products and export Markdown, CSV and JSON. Reimporting the same file must be idempotent: upsert by existing immutable ID and detect duplicate normalized URLs. Preview changes, distinguish additions and updates, and never silently delete existing records absent from an import. Preserve existing authorization rules and validate import fields and URLs.

### Branding

Reuse the existing SuccessLabs Academy design system, including LIME 12 lime-to-green gradient where appropriate. Keep a professional, responsive, accessible interface with title-case headings and minimal clutter. Do not introduce a new visual standard or unrelated navigation.

### Acceptance criteria

- [ ] All 71 unique tour IDs imported exactly once.
- [ ] Domain counts: HCM 7, CX 11, Finance 6, Procurement 8, SCM 21, BTM 18.
- [ ] No additional Agentic Leadership category within the catalogue.
- [ ] Every original URL and ID preserved.
- [ ] No duplicate normalized URLs; cross-domain search does not inflate total count.
- [ ] Stream assignments reference existing portal stream IDs; unresolved cases flagged.
- [ ] Separate verified tour pages from reference-only entries and accurately label verification limits.
- [ ] Search, filters, grid/table views and the inline tour viewer work without opening external sites or new tabs.
- [ ] All 71 entries have a recorded inline eligibility status; supported tours have been tested on the actual portal origin.
- [ ] Tour interaction, back/close and responsive viewing keep learners inside the portal; blocked tours show the labeled in-portal alternative, never an external redirect.
- [ ] Administrator imports are idempotent; exports preserve all mapped fields.
- [ ] Existing portal features, routes, access controls and membership experience remain unaffected.
- [ ] Support future vendors without taxonomy redesign.

First inspect the existing portal and choose the lowest-impact integration approach. Implement only within the agreed catalogue scope. Report the changes, validation results, unresolved mappings and any dependencies before claiming completion.

## 6. Maintenance

Update the master catalogue in this folder as new official experiences are discovered. Keep a consistent ID history and documented verification status. Inspect changed or redirected URLs; retain source provenance. Record domain counts after every import. No recurring automation or paid service is authorized by this brief.

[Back to Discover](./README.md)
