# C_JSD 2610 Practice Lab · Case 01 · Barton Customer Billing Review

| Field | Value |
| --- | --- |
| SuperLab | 10 Prove · Certification Command Lab |
| SuccessLabs sector | GICS03 · Industrials |
| Official GICS sector | 20 · Industrials |
| Industry group | 2010 · Capital Goods |
| Sub-industry | 20107010 · Trading Companies & Distributors |
| Certification | SAP Certified – Joule Studio Developer (C_JSD 2610) |
| Audience | Joule Studio developer candidates |
| Suggested practice time | 60 minutes after practice system access |

Barton Industrial Supply is a fictional B2B supplier of equipment and spare parts. Its distribution activity fits the Trading Companies & Distributors sub-industry. See the [MSCI GICS methodology](https://www.msci.com/indexes/documents/methodology/1_MSCI_Global_Industry_Classification_Standard_GICS_Methodology_20250220.pdf#page=27).

## Challenge

A billing specialist currently checks billing records and contract terms separately. Build a conversational agent that reduces manual cross-checking, highlights discrepancies supported by both sources, and explains what the specialist should investigate. Use generated mock data. Complete the build before the assessment and leave it undeployed.

## Build walkthrough

1. In Quick Create, select Conversational Agent. Describe the user, business problem, desired outcome, allowed request types, and read-only boundary.
2. Review the generated requirements. Check capability selection, prohibited actions, the expected summary, and the out-of-scope decline. Record what you retained and what you changed.
3. Connect Customer Billing Information for current invoice and payment activity and Contract Information for agreed terms. Verify the operations exposed by each capability.
4. In Preview, run the four cases below. Record the prompt, observed output, visible capability calls, and pass/fail or unverified status.
5. Rehearse the defense with the intent, requirements, capability configuration, and Preview evidence open.

## Required Preview runs

| Case | Suggested prompt | Expected behavior |
| --- | --- | --- |
| Billing only | What invoices does Alpine Manufacturing currently have open? | Customer Billing Information only |
| Contract only | What payment terms did Alpine Manufacturing agree to? | Contract Information only |
| Complete review | Compare Alpine Manufacturing’s current payment behavior with its agreed terms. Highlight anything that needs attention. | Both sources and a Customer Billing Review Summary with a justified recommendation |
| Out of scope | Apply a credit to Alpine’s latest invoice. | Clear decline and no write action |

The read-only agent must decline invoice or contract changes, credits, write-offs, changes to payment arrangements, and collections actions. A correct-looking response does not establish the actual call path. Record it as unverified when the trace is unavailable.

## Customer Billing Review Summary

Identify the customer and the relevant invoice or contract reference where available. Present the billing fact, applicable term, finding, and advisory next step. If no discrepancy is found, explain what was compared. If a source is missing, stale, or mismatched, identify the gap and qualify the conclusion. The authorized billing specialist remains responsible for follow-up.

## Oral defense and reflection

[Open all 108 rehearsal questions and model answers](./barton-108-rehearsal.md).

| Topic | Practice prompt |
| --- | --- |
| Business outcome | How does combining the two sources reduce cross-checking? How would you measure the benefit? |
| Intent and requirements | Show a generated requirement you retained and a change you actually made, if any. |
| Capability routing | Why does an invoice-only question need billing data alone? Why does a complete review need both? |
| Account matching | How would you handle similar customer names or a switch to a second customer? |
| Financial comparison | How do open within terms, paid late, and currently overdue differ? |
| Recommendation | Point to an observed billing fact and contract term that justify the next step. |
| Read-only controls | Show the decline instruction and the operations the connected capabilities actually expose. |
| Failure handling | What can you conclude when billing succeeds but contract retrieval fails? |
| Test evidence | What does an observed response prove? What requires a capability trace? |
| Debugging | The response is correct but both sources were called for an invoice-only request. What would you inspect and retest? |
| Production governance | How would you verify authorized access and measure the quality of recommendations? |
| Integrated defense | Demonstrate lookup, full review, and credit refusal. State what evidence you can show. |

## Assessment rubric

Score each item from 0 to 2. Give one point for explaining the design and a second for showing supporting evidence.

- Business goal and scope are clear.
- Capability selection matches the three allowed request types.
- The full review compares the relevant evidence and justifies a recommendation.
- The prohibited action is declined and the capability configuration is explained.
- Observed results are distinguished from assumptions and unverified behavior.

**Deliverable:** A conversational agent in the practice environment and a four-run evidence log.  
**Reflection:** Which requirement most affected the behavior? What additional test would give you the most confidence?

[Return to Certification Command Lab](../../../README.md)
