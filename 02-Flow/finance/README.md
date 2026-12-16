# Finance flow package

Process flows for SAP S/4HANA Finance, redrawn in SuccessLabs Academy format and organised by the 12 streams of the Finance Capability Academy. Part of the Flow lab (`02-Flow`).

| Stream | Page | Scope items | Processes |
|---|---|---|---|
| Pilot | [`s4hana-finance-flows/`](s4hana-finance-flows/) | 1GO Cash Journal, 19M Direct Debit | 8 |
| FI01 Autonomous Financial Close | [`fi01-autonomous-financial-close/`](fi01-autonomous-financial-close/) | J58 Accounting and Financial Close, 1GA Accounting and Financial Close - Group Ledger IFRS, 1GI General Ledger Allocation Cycle, 3AF Group Account Preparation for Financial Consolidation, 2U6 Group Reporting - Data from External Systems, 287 Group Reporting - Data from SAP Group Reporting Data Collection, 1SG Group Reporting - Financial Consolidation, 3LX Group Reporting - Matrix Consolidation, 3JP Group Reporting - Predictive Consolidation, 40Y Intercompany Reconciliation Process, BEJ Inventory Valuation for Year-End Closing, BF7 Period-End Closing - Maintenance Orders, BEI Period-End Closing - Plant, 4Q0 Predictive Accounting for Travel and Expense Management, 2PD Provisioning of Overdue Receivables, 2VB Purchase Order Accruals | 32 |
| FI02 Autonomous Payables | [`fi02-autonomous-payables/`](fi02-autonomous-payables/) | J60 Accounts Payable, 19O Automated Dynamic Discounts with SAP Ariba Discount Management, 2V7 Monitoring of Goods and Invoice Receipts | 16 |
| FI03 Intelligent Revenue Operations | [`fi03-intelligent-revenue-operations-01/`](fi03-intelligent-revenue-operations-01/) | J59 Accounts Receivable, 1QM Advanced Credit Management, BD6 Basic Credit Management, 1MV Cash Application Integration, BFC Collections and Dispute Management, 1S0 Customer Payments, 2M0 External Customer Payments | 34 |
| FI03 Intelligent Revenue Operations | [`fi03-intelligent-revenue-operations-02/`](fi03-intelligent-revenue-operations-02/) | 21R Service Contract | 11 |
| FI04 Digital Tax Enterprises | [`fi04-digital-tax-enterprises/`](fi04-digital-tax-enterprises/) | 1J2 Advance Compliance Reporting, 2OO External Tax Audit, BDT Intrastat Processing | 3 |
| FI05 Autonomous Treasury Operations | [`fi05-autonomous-treasury-operations-01/`](fi05-autonomous-treasury-operations-01/) | J77 Advanced Bank Account Management, J78 Advanced Cash Operations, 4MT Advanced Payment Management, 2O0 Bank Fee Management | 34 |
| FI05 Autonomous Treasury Operations | [`fi05-autonomous-treasury-operations-02/`](fi05-autonomous-treasury-operations-02/) | BFA Basic Bank Account Management, BFB Basic Cash Operations, 3WY Bond Management, 3WZ Bond Management - Group Ledger IFRS, 1WV Debt and Investment Management, 1X7 Debt and Investment Management - Group Ledger IFRS, 1S2 Digital Payments, 2LZ External Digital Payments | 28 |
| FI05 Autonomous Treasury Operations | [`fi05-autonomous-treasury-operations-03/`](fi05-autonomous-treasury-operations-03/) | 1X1 Foreign Currency Risk Management, 1X9 Foreign Currency Risk Management - Group Ledger IFRS, 1XD Hedge Accounting for FX Forward - Group Ledger IFRS, 2RW Hedge Accounting for FX Option - Group Ledger IFRS, 2UF Hedge Accounting for FX Swap - Group Ledger IFRS, 1XN Market Rates Management - Manually via Upload | 29 |
| FI05 Autonomous Treasury Operations | [`fi05-autonomous-treasury-operations-04/`](fi05-autonomous-treasury-operations-04/) | 2UN Money Market Mutual Fund Management, 2UO Money Market Mutual Fund Management - Group Ledger IFRS | 11 |
| FI06 Enterprise Financial Planning | [`fi06-enterprise-financial-planning/`](fi06-enterprise-financial-planning/) | 1HB Financial Plan Data Upload from File, 28B Group Reporting - Plan Consolidation | 2 |
| FI07 Cost and Profitability Excellence | [`fi07-cost-and-profitability-excellence/`](fi07-cost-and-profitability-excellence/) | 2I3 Commitment Management, BEV Internal Order - Actual, 1ZT Managing Material Price Changes and Inventory Values, J55 Margin Analysis, J54 Overhead Cost Accounting, BEG Standard Cost Calculation, 34B Statistical Sales Conditions, 2QL Universal Allocation | 12 |
| FI08 Enterprise Asset Accounting | [`fi08-enterprise-asset-accounting-01/`](fi08-enterprise-asset-accounting-01/) | J62 Asset Accounting, 1GB Asset Accounting - Group Ledger IFRS, BFH Asset Under Construction, 1GF Asset Under Construction - Group Ledger IFRS, 1T6 Lease-In Accounting | 24 |
| FI08 Enterprise Asset Accounting | [`fi08-enterprise-asset-accounting-02/`](fi08-enterprise-asset-accounting-02/) | 21P Lease-In Accounting - Group Ledger IFRS, 21Q Lease-Out Accounting | 25 |
| FI08 Enterprise Asset Accounting | [`fi08-enterprise-asset-accounting-03/`](fi08-enterprise-asset-accounting-03/) | 2SB Lease-Out for Sublease Accounting, 2SA Lease-Out for Sublease Accounting - Group Ledger IFRS | 28 |
| FI09 Financial Governance and Risk | [`fi09-financial-governance-and-risk/`](fi09-financial-governance-and-risk/) | 2U3 Classification for Customs Tariff Number and Commodity Code, 24J Compliance Management with SAP Global Trade Services, 2OH Continuous Control Monitoring with SAP Process Control, 2U1 Customs Management with SAP Global Trade Services, 1WC Embargo Control, 2U2 Key Risk Indicator Monitoring with SAP Risk Management, 1W8 Legal Control, 3KX Privacy Risk Detection with SAP Privacy Governance, 1WE Restricted Party Screening with SAP Watch List Screening, 24H Transfer of Bill of Materials for SAP Global Trade Services, 24F Transfer of Contact Person for SAP Global Trade Services, 1WA Transfer of Primary Master Data for SAP Global Trade Services | 12 |
| FI12 Connected Financial Enterprises | [`fi12-connected-financial-enterprises/`](fi12-connected-financial-enterprises/) | 1EG Bank Integration with File Interface, 16R Bank Integration with SAP Multi-Bank Connectivity, 19W Contingent Workforce Invoice Processing via SAP Fieldglass, 34P Treasury Workstation Cash Integration | 11 |

**Total:** 320 processes on 17 pages.

## Streams without flows

The SAP S/4HANA Content Library has no scope items that fit these streams, so no page is published. Nothing has been written to fill them.

- FI10 Financial Intelligence
- FI11 AI-Powered Finance Enterprises

## Not published

Processes whose source diagram had no sequence flows, no content, or could not be laid out cleanly are left out: 1S0-01 Match Invoices with Payments, 4MT Advanced Payment Management for Non-SAP System, 1Z1 SAP Digital Payments - PayPal, BKP-02 and BKP-03 Accelerated Customer Returns Management, J78-04 Reconcile Cash Flows - Intraday Memo Records, 1A0 Sourcing with SAP Ariba Sourcing.

Each page has a colour picker, read-aloud, PNG/JPG/PDF/draw.io/BPMN downloads and the Success AI assistant. `data.js` in each folder is the editable source for the page.

## Source

SAP Best Practices Content Library for SAP S/4HANA 2020, © SAP SE. The flows are redrawn and reworded, not copied. Step names follow the model; descriptions are generated from the diagram structure and add no facts beyond the diagrams.
