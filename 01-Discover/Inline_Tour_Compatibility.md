# Inline Tour Compatibility

**Checked:** 8 December 2026 · **Portal origin tested:** https://nbnayak88.github.io

**Inline-supported tours: 0 of 71.**

**Learner behaviour:** SAP-T001, T002, T003, T005 and T007 play a video in the portal, with a button for the original tour. The other 66 open the provider's page in a new tab, including SAP-T031, which returned "not found" on 8 December 2026.

| Status | Tours |
|---|---:|
| Permission not confirmed | 67 |
| Blocked by provider | 3 |
| Source page not found | 1 |

## Official videos in place of a tour (HCM pilot)

These play in YouTube's embedded player. They are videos, not the interactive tours, so the counts above are unchanged. They come from SAP's verified channels [SAP](https://www.youtube.com/@SAP) and [SAP Help and Learning](https://www.youtube.com/@SAPHelpandLearning), and were matched on title and description; nobody has reviewed their content in full.

| ID | Video |
|---|---|
| SAP-T001 | [Employee Central](https://youtu.be/IEHEEi7GTzs), [Employee Central Payroll](https://youtu.be/5Ve5LaRD4CQ) (time is not covered) |
| SAP-T002 | [Joule in SuccessFactors HCM](https://youtu.be/z-5r5aOkddY) |
| SAP-T003 | [Talent Management](https://youtu.be/zHY3_JF4xlY) |
| SAP-T004 | No suitable video found on those channels |
| SAP-T005 | [Enterprise Service Management](https://youtu.be/mFVYNqB1JkY) |
| SAP-T006 | No suitable video found on those channels |
| SAP-T007 | [Business Data Cloud people analytics](https://youtu.be/xnO1OJrqulc) |

Before production: check the [YouTube API Services policies](https://developers.google.com/youtube/terms/developer-policies) against the membership model and privacy notice. The player's own links can open YouTube in a new tab.

## Method and limits

- Response headers (`X-Frame-Options`, CSP `frame-ancestors`) were read for all 71 source addresses from a desktop Chrome browser. This is a point-in-time check from one location.
- One SAP page (SAP-T001) was loaded in a frame on the portal origin. The page and its demo preview rendered. Tour steps, mobile behaviour and the other pages were not tested.
- A missing blocking header is not permission. The [SAP website terms](https://www.sap.com/about/legal/terms-of-use.html) (revised 26 February 2026) limit use to non-commercial purposes, and no grant to frame the pages was found. This is not legal advice.
- No restriction was bypassed or proxied.

## Per tour

| ID | Product | Inline status | Evidence |
|---|---|---|---|
| SAP-T001 | SAP SuccessFactors Core HR, Time and Payroll | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T002 | SAP SuccessFactors HCM with Joule | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T003 | SAP SuccessFactors Talent Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T004 | SAP Fieldglass Contingent Workforce Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T005 | SAP SuccessFactors Enterprise Service Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T006 | WalkMe for SAP SuccessFactors HCM | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T007 | People Intelligence in SAP Business Data Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T008 | SAP Commerce Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T009 | SAP Sales Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T010 | SAP Service Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T011 | SAP Engagement Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T012 | SAP Order Management Services | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T013 | SAP SuccessFactors Incentive Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T014 | SAP Territory and Quota | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T015 | SAP Enterprise Service Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T016 | SAP Cloud ERP for Sales | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T017 | SAP Cloud ERP for Professional and Managed Services | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T018 | SAP Customer Identity and Access Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T019 | SAP Cloud ERP for Finance | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T020 | SAP Consolidation and Close | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T021 | SAP Green Ledger | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T022 | SAP Concur Travel and Expense | Blocked | Provider sends X-Frame-Options: SAMEORIGIN. |
| SAP-T023 | SAP Concur Invoice | Blocked | Provider sends X-Frame-Options: SAMEORIGIN. |
| SAP-T070 | SAP Sustainability Control Tower | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T024 | SAP Ariba Category Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T025 | SAP Ariba Sourcing | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T026 | SAP Ariba Buying and Invoicing | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T027 | SAP Fieldglass Services Procurement | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T028 | SAP Ariba Contract Intelligence by Icertis | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T029 | SAP Cloud ERP for Procurement | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T030 | SAP Business Network Commerce Automation | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T031 | SAP Signavio for Procurement Value Realization | Unavailable | Source page returns 404 (page not found). |
| SAP-T032 | SAP Integrated Business Planning | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T033 | SAP Extended Warehouse Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T034 | SAP Transportation Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T035 | SAP Field Service and Asset Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T036 | SAP Digital Manufacturing | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T037 | SAP Product Lifecycle Management for Discrete Manufacturers | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T038 | SAP Asset Performance Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T039 | SAP Cloud ERP for Manufacturing | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T040 | SAP Cloud ERP for Supply Chain | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T041 | SAP Business Network Asset Collaboration | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T042 | SAP Business Network Global Track and Trace | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T043 | SAP Business Network Supply Chain Collaboration | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T044 | SAP Business Network Planning Collaboration | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T045 | SAP Business Network Freight Collaboration | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T046 | SAP Green Token | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T047 | SAP Sustainability Footprint Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T048 | SAP Responsible Design and Production | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T049 | SAP Sustainability Data Exchange | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T050 | SAP S/4HANA for Product Compliance | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T051 | SAP Autonomous Asset Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T069 | SAP Project and Resource Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T052 | SAP Cloud ERP (Public Edition) | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T053 | SAP Cloud ERP Private | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T054 | SAP Business Data Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T055 | SAP Datasphere | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T056 | SAP HANA Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T057 | SAP Master Data Governance | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T058 | SAP Build Apps | Permission not confirmed | No blocking header found; no provider permission on record. Source address now redirects to the SAP Build page, so it may no longer be a tour. |
| SAP-T059 | SAP Build Code | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T060 | SAP Build Process Automation | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T061 | SAP Build Work Zone | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T062 | SAP Integration Suite | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T063 | Enterprise Automation with SAP | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T064 | Joule Studio | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T065 | SAP Signavio Process Transformation Suite | Blocked | Provider Content-Security-Policy frame-ancestors does not include this portal. |
| SAP-T066 | SAP GROW | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T067 | SAP Analytics Cloud | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T068 | SAP Enterprise Portfolio and Project Management | Permission not confirmed | No blocking header found; no provider permission on record. |
| SAP-T071 | Joule Work | Permission not confirmed | No blocking header found; no provider permission on record. |
