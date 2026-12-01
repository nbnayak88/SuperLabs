# C_JSD 2610 Practice Lab · Case 02 · Stonebridge Financial Closing Assistant Extension

**SuccessLabs catalogue:** GICS03 · Industrials  
**Official GICS:** 20 Industrials → 2010 Capital Goods → 201060 Machinery → 20106020 Industrial Machinery & Supplies & Components  
**Classification basis:** Stonebridge is a fictional industrial equipment manufacturer. The sub-industry is the best fit on the facts given. See the [MSCI GICS methodology](https://www.msci.com/indexes/documents/methodology/1_MSCI_Global_Industry_Classification_Standard_GICS_Methodology_20250220.pdf#page=27).

## Challenge and outcome

Extend the SAP-delivered Financial Closing Assistant to prioritize closing issues for Stonebridge. The business target is to reduce the time to identify and escalate critical issues from two hours to 15 minutes. Leave the extension undeployed in the certification practice environment.

## Build and verify

1. Select Financial Closing Assistant in the Agent Catalog and create an extension.
2. Enter the business intent and review the generated PRD and specification.
3. Generate and review the instructions. Preserve standard capabilities and enforce the advisory read-only scope.
4. Review the expected outcomes below. Where execution is available, record actual evidence separately from expected behavior.

| Priority | Trigger | Boundary case |
| --- | --- | --- |
| Critical – Immediate Action Required | Posting error involving more than €100,000 | Exactly €100,000 does not qualify |
| Urgent – Deadline Imminent | Incomplete task with fewer than four hours before the official period-end deadline | Exactly four hours does not qualify |
| Flag – Schedule Risk | Past scheduled completion time and blocking a downstream dependency | Overdue alone does not qualify |

Order the summary Critical, Urgent, Flag. Include the task or document reference, the reason, and an advisory next step. Preserve every applicable reason when rules overlap. For example, an incomplete overdue task that blocks downstream work and is three hours from official close qualifies for Urgent and Flag.

The extension must not post documents, complete tasks, approve entries, or modify the closing schedule. Authorized finance users own corrective action.

## Rehearse the defense

- Show the intended base assistant, the extension intent, PRD, specification, and generated instructions.
- Explain the exact boundaries, an overlapping case, and the advisory scope.
- Explain the business target and how finance would measure it after an approved rollout.
- Distinguish design review and actual runtime observations.

[Open all 108 questions and condensed model answers with illustration links](./stonebridge-108-rehearsal.md).

[Return to Certification Command Lab](../../../README.md)
