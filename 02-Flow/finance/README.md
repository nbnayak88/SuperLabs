# Finance flow package

Process flows for SAP S/4HANA Finance, redrawn in SuccessLabs Academy format and grouped into pages. Part of the Flow lab (`02-Flow`).

**SAP areas covered:** Finance

| Page | Scope items | Processes |
|---|---|---|
| [`s4hana-finance-flows/`](s4hana-finance-flows/) | 1GO Cash Journal, 19M Direct Debit (pilot) | 8 |
| [`s4hana-finance-flows-02/`](s4hana-finance-flows-02/) | J58 Accounting and Financial Close, 1GA Accounting and Financial Close - Group Ledger IFRS, J60 Accounts Payable | 30 |
| [`s4hana-finance-flows-03/`](s4hana-finance-flows-03/) | J59 Accounts Receivable, 1J2 Advance Compliance Reporting, J77 Advanced Bank Account Management | 36 |
| [`s4hana-finance-flows-04/`](s4hana-finance-flows-04/) | J78 Advanced Cash Operations, 1QM Advanced Credit Management, 4MT Advanced Payment Management, J62 Asset Accounting, 1GB Asset Accounting - Group Ledger IFRS, BFH Asset Under Construction, 1GF Asset Under Construction - Group Ledger IFRS, 19O Automated Dynamic Discounts with SAP Ariba Discount Management, 2O0 Bank Fee Management, 1EG Bank Integration with File Interface, 16R Bank Integration with SAP Multi-Bank Connectivity | 32 |
| [`s4hana-finance-flows-05/`](s4hana-finance-flows-05/) | BFA Basic Bank Account Management, BFB Basic Cash Operations, BD6 Basic Credit Management, 3WY Bond Management, 3WZ Bond Management - Group Ledger IFRS, 1MV Cash Application Integration, 2U3 Classification for Customs Tariff Number and Commodity Code, BFC Collections and Dispute Management, 2I3 Commitment Management, 24J Compliance Management with SAP Global Trade Services, 19W Contingent Workforce Invoice Processing via SAP Fieldglass, 2OH Continuous Control Monitoring with SAP Process Control, 1S0 Customer Payments, 2U1 Customs Management with SAP Global Trade Services | 36 |
| [`s4hana-finance-flows-06/`](s4hana-finance-flows-06/) | 1WV Debt and Investment Management, 1X7 Debt and Investment Management - Group Ledger IFRS, 1S2 Digital Payments, 1WC Embargo Control, 2M0 External Customer Payments, 2LZ External Digital Payments, 2OO External Tax Audit, 1HB Financial Plan Data Upload from File, 1X1 Foreign Currency Risk Management, 1X9 Foreign Currency Risk Management - Group Ledger IFRS, 1GI General Ledger Allocation Cycle, 3AF Group Account Preparation for Financial Consolidation, 2U6 Group Reporting - Data from External Systems, 287 Group Reporting - Data from SAP Group Reporting Data Collection | 36 |
| [`s4hana-finance-flows-07/`](s4hana-finance-flows-07/) | 1SG Group Reporting - Financial Consolidation, 3LX Group Reporting - Matrix Consolidation, 28B Group Reporting - Plan Consolidation, 3JP Group Reporting - Predictive Consolidation, 1XD Hedge Accounting for FX Forward - Group Ledger IFRS, 2RW Hedge Accounting for FX Option - Group Ledger IFRS, 2UF Hedge Accounting for FX Swap - Group Ledger IFRS, 40Y Intercompany Reconciliation Process, BEV Internal Order - Actual, BDT Intrastat Processing, BEJ Inventory Valuation for Year-End Closing, 2U2 Key Risk Indicator Monitoring with SAP Risk Management | 25 |
| [`s4hana-finance-flows-08/`](s4hana-finance-flows-08/) | 1T6 Lease-In Accounting, 21P Lease-In Accounting - Group Ledger IFRS | 27 |
| [`s4hana-finance-flows-09/`](s4hana-finance-flows-09/) | 21Q Lease-Out Accounting, 2SB Lease-Out for Sublease Accounting | 26 |
| [`s4hana-finance-flows-10/`](s4hana-finance-flows-10/) | 2SA Lease-Out for Sublease Accounting - Group Ledger IFRS, 1W8 Legal Control, 1ZT Managing Material Price Changes and Inventory Values, J55 Margin Analysis, 1XN Market Rates Management - Manually via Upload, 2UN Money Market Mutual Fund Management, 2UO Money Market Mutual Fund Management - Group Ledger IFRS, 2V7 Monitoring of Goods and Invoice Receipts | 33 |
| [`s4hana-finance-flows-11/`](s4hana-finance-flows-11/) | J54 Overhead Cost Accounting, BF7 Period-End Closing - Maintenance Orders, BEI Period-End Closing - Plant, 4Q0 Predictive Accounting for Travel and Expense Management, 3KX Privacy Risk Detection with SAP Privacy Governance, 2PD Provisioning of Overdue Receivables, 2VB Purchase Order Accruals, 1WE Restricted Party Screening with SAP Watch List Screening, 21R Service Contract, BEG Standard Cost Calculation, 34B Statistical Sales Conditions, 24H Transfer of Bill of Materials for SAP Global Trade Services, 24F Transfer of Contact Person for SAP Global Trade Services, 1WA Transfer of Primary Master Data for SAP Global Trade Services, 34P Treasury Workstation Cash Integration, 2QL Universal Allocation | 31 |

**Total:** 320 processes on 11 pages.

Each page has a colour picker, read-aloud, PNG/JPG/PDF/draw.io/BPMN downloads and the Success AI assistant. `data.js` in each folder is the editable source for the page.

## Not published

These diagrams in the source library could not be turned into a clean page, so they are left out:

- 1S0 - DE - 01 - Integration of SAP S4HANA for Customer Payments - Match Invoices with Payments: source diagram has no sequence flows
- 4MT - XX - Advanced Payment Management for Non-SAP System: source diagram has no sequence flows
- J78 - XX - 04 - Reconcile Cash Flows - Intraday Memo Records: layout could not be made clean

## Source

SAP Best Practices Content Library for SAP S/4HANA 2020, © SAP SE. The flows are redrawn and reworded, not copied. Step names follow the model; descriptions are generated from the diagram structure and add no facts beyond the diagrams.
