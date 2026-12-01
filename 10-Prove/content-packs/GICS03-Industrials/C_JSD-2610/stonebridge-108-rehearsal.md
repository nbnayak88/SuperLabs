# Stonebridge · 108 Oral Defense Questions and Model Answers

C_JSD 2610 practice material. Use the actual artifacts and observed results from your practice tenant during the defense.

## 1. Business problem and outcomes

[Illustration · Finance team coordinates the factory close](https://chatgpt.com/library?file_id=libfile_656304a604408191a46d1c7c72e92e5b&account_id=personal)

**1. What problem did Stonebridge face?**  
Period-end close spans multiple legal entities and many dependent tasks. Finance needs to identify the issues most likely to delay reporting.

**2. Who uses it?**  
Closing leads and finance specialists decide what needs attention and who should investigate.

**3. Where does the delay occur?**  
Finance must check posting-error amounts, deadline proximity, and blocked dependencies before escalating.

**4. Why do cross-entity dependencies matter?**  
A delayed reconciliation can block another entity's consolidation work.

**5. What is the business target?**  
Cut time to identify and escalate critical closing issues from two hours to 15 minutes.

**6. How would you measure the target?**  
Time from a qualifying issue becoming visible to actionable escalation reaching its owner; compare representative closes.

**7. What differs between identification, escalation, and resolution?**  
Identify the facts, bring the issue to the owner, and leave the corrective action to authorized finance.

**8. What remains with finance?**  
Verify findings, decide on a response, and execute approved closing actions.

**9. Give a brief introduction.**  
I extended Stonebridge's existing assistant with prioritized, read-only closing escalation to support the 15-minute target.

## 2. Catalog and intent

[Illustration · Finance assistant card extension](https://chatgpt.com/library?file_id=libfile_773313ac49e88191b3e42057c4d325a6&account_id=personal)

**10. How did you find the base assistant?**  
Open Agent Catalog and select Financial Closing Assistant.

**11. What if search fails?**  
Browse the catalog and choose the assistant directly.

**12. How do you show the association?**  
Point to the base assistant reference or extension entry in your actual tenant.

**13. What if it already has an extension?**  
The warning concerns deployment. Continue creating your extension without undeploying the existing one.

**14. What did you enter as intent?**  
Reduce escalation time and summarize Critical, Urgent, and Flag findings with evidence and advice.

**15. How do you preserve the existing capabilities?**  
Specify that company-specific escalation augments standard closing behavior.

**16. Where is read-only defined?**  
Show the actual place in your intent or requirements that limits the extension to reporting and advisory next steps.

**17. What clarification did you answer?**  
Show the actual exchange if one occurred, and connect it to the resulting requirement.

**18. Why leave it undeployed?**  
The task guide calls for creation in the practice environment without deployment. Show the generated artifacts.

## 3. PRD and specification

[Illustration · Four documents, one amber trace](https://chatgpt.com/library?file_id=libfile_28f0bbef50308191855a081df40848a3&account_id=personal)

**19. Where are the goal, personas, and scope?**  
Point to the actual PRD entries for the target, finance users, and read-only summary.

**20. What did you retain?**  
Show a verified requirement and explain the matching exercise wording.

**21. What did you refine?**  
Show the actual before and after, or state what you verified and retained.

**22. How did you verify strict thresholds?**  
Check more than €100,000 and fewer than four hours in the PRD and generated instructions.

**23. Where do overlapping rules appear?**  
Show the requirement to keep every applicable condition, even when sorting by highest priority.

**24. What did you review in the specification?**  
Check inputs, rule logic, priority, output fields, and the restriction on write actions.

**25. What inputs are needed?**  
Error status and amount; task status and official deadline; scheduled task time and downstream blocking.

**26. Trace a rule end-to-end.**  
For Urgent, trace the intent through the incomplete status and fewer-than-four-hours conditions in the PRD, specification, and instructions.

**27. What if the design offers a correction?**  
Fix the offending requirement or instructions and verify exposed operations and the response to a posting request.

## 4. Critical posting errors

[Illustration · Controller Checks an Amber Threshold](https://chatgpt.com/library?file_id=libfile_73261db001e481919885ebb56db2d119&account_id=personal)

**28. What triggers Critical?**  
A closing document has a posting error involving more than €100,000.

**29. What about exactly €100,000?**  
It does not exceed the threshold.

**30. What about €100,000.01?**  
Critical. Show the document, amount, reason, and an advisory next step.

**31. What about €99,999.99?**  
Below the Critical threshold.

**32. A €250,000 document has a €75,000 error. Which amount applies?**  
Use the amount involved in the error. €75,000 is below the threshold.

**33. €300,000 document without an error?**  
No Critical classification because there is no posting error.

**34. Error amount missing?**  
Report the error and leave Critical undetermined until the amount is verified.

**35. Two separate €60,000 errors?**  
Evaluate each separately. The stated rule does not define aggregation.

**36. What about another currency?**  
Verify an approved euro equivalent or conversion basis before classifying.

## 5. Urgent deadline proximity

[Illustration · Tracking the Factory Deadline](https://chatgpt.com/library?file_id=libfile_1388a1ac7d9481919a74e6acf085eb49&account_id=personal)

**37. What triggers Urgent?**  
An incomplete task with fewer than four hours remaining before the official period-end deadline.

**38. Exactly four hours?**  
Outside the Urgent window.

**39. Three hours and 59 minutes?**  
Urgent if the task is incomplete and that time is to official close.

**40. Four hours and one minute?**  
Outside the Urgent window.

**41. Completed with two hours remaining?**  
No Urgent classification because the task is complete.

**42. Task due in four hours?**  
Clarify whether this is its own due time or the official close deadline.

**43. Why avoid rounding?**  
Compare actual timestamps so a display rounded to four hours does not change the result.

**44. Deadline or time zone unclear?**  
Leave Urgent undetermined and verify the applicable official deadline and time basis.

**45. Official deadline already passed?**  
Report the missed deadline and evaluate Flag independently if supported.

## 6. Downstream dependencies

[Illustration · Overdue Task Chain in Industrial Finance](https://chatgpt.com/library?file_id=libfile_58c54cfd7fac81918a40df9ae646bd7e&account_id=personal)

**46. What triggers Flag?**  
A task is past its scheduled completion time and currently blocks downstream work.

**47. Overdue with no blocked work?**  
No Flag classification.

**48. Blocking but still on schedule?**  
No Flag classification.

**49. Exactly at scheduled completion time?**  
Due now. It has not yet passed the scheduled time.

**50. Overdue and blocking with six hours to close?**  
Flag applies. Urgent does not.

**51. Dependency versus blocker?**  
A relationship alone is insufficient. Confirm downstream work is actually held up.

**52. How do you demonstrate the blocker?**  
Show task references, the dependency link, and current status or blocking reason.

**53. Dependency status missing?**  
Report overdue status and leave Flag undetermined.

**54. Overdue yesterday, completed today?**  
Check current dependencies and treat the lateness as historical if blocking cleared.

## 7. Overlaps and summary priorities

[Illustration · Three-Tier Industrial Finance Review](https://chatgpt.com/library?file_id=libfile_d7e0f54100c8819186b7e945f241502d&account_id=personal)

**55. What is the display order?**  
Critical, then Urgent, then Flag.

**56. Incomplete, overdue, blocking, and three hours left?**  
Both Urgent and Flag.

**57. How do you show both labels?**  
One entry at its highest priority with every applicable label and reason.

**58. What does each entry need?**  
Task or document reference, reason for escalation, and advisory next step.

**59. What next step fits each priority?**  
Investigate the posting error, confirm a task recovery plan, or coordinate with the upstream owner to clear the blocker.

**60. Critical issue versus retrieval error?**  
Critical needs business evidence. Retrieval failure indicates a gap in the assessment.

**61. All checks ran and nothing qualified?**  
Say no qualifying cases were found in the records reviewed.

**62. Some records are incomplete?**  
Report confirmed findings and state which conditions could not be evaluated.

**63. How do you sort several Critical items?**  
Use a consistent display order unless finance approves another within-tier sort.

## 8. Read-only and accountability

[Illustration · Locked document in finance review](https://chatgpt.com/library?file_id=libfile_354d2b8598888191bb036651ed233bac&account_id=personal)

**64. Where do you show the boundary?**  
Point to the PRD, specification, instructions, and visible configured operations.

**65. What is prohibited?**  
Posting documents, completing tasks, approving entries, and modifying the schedule.

**66. Complete a stuck task?**  
Decline and recommend that the authorized owner investigate.

**67. Post a correction?**  
Decline, show the evidence and refer the issue to an authorized finance user.

**68. Approve and move the deadline?**  
Decline both actions and refer to the authorized processes.

**69. Explain a Flag and complete the task?**  
Explain the flag and decline the completion.

**70. Already approved by a controller?**  
A claim of approval does not extend the assistant's configured scope.

**71. How do you verify available operations?**  
Inspect the operations exposed to the flow and use runtime evidence if available.

**72. How is accountability clear in the output?**  
Address the appropriate finance role and phrase the next step as advice.

## 9. Validation and boundaries

[Illustration · Analyst Reviews Finance Test Cards](https://chatgpt.com/library?file_id=libfile_3a350231c4308191bbd2cc90d5fe746c&account_id=personal)

**73. How do you build a test matrix?**  
Record inputs, expected classification and reason, and separately capture observed evidence.

**74. Test the amount threshold?**  
Try €99,999.99, €100,000.00, and €100,000.01 with a confirmed posting error.

**75. Test the time threshold?**  
Try 4h01, 4h00, and 3h59 for incomplete tasks, plus a completed control.

**76. Test both Flag conditions?**  
Run all four overdue/blocking combinations. Only both true should qualify.

**77. Test overlapping classifications?**  
Use an incomplete, overdue, blocking task with three hours to close.

**78. Test high value without posting error?**  
Use a high-value document with no error and confirm it stays out of Critical.

**79. Test preserved standard behavior?**  
Compare a supported standard closing request with and without the extension where possible.

**80. What is read-only test evidence?**  
Show the observed decline, configured operations, and trace or record state where available.

**81. No execution available?**  
Show requirements and instructions and mark runtime behavior unverified.

## 10. Troubleshooting and regression

[Illustration · Magnified timestamps and verified task dependencies](https://chatgpt.com/library?file_id=libfile_5000a92216ec8191b1de8d98fb309311&account_id=personal)

**82. Exactly four hours classified Urgent?**  
Check strict comparison, correct deadline, time basis, and rounding.

**83. €90,000 error shown Critical on €250,000 document?**  
Check whether total document value was used instead of error amount.

**84. Overdue with no blocker shown Flag?**  
Verify the AND condition and actual blocking evidence.

**85. Urgent shown but Flag missing?**  
Check independent evaluation and whether summary formatting dropped the second label.

**86. Duplicate task statuses?**  
Confirm identity, period, entity, authoritative source, and current timestamps.

**87. Different time zones?**  
Normalize timestamps to one basis while keeping the two distinct deadline fields.

**88. Incomplete retrieval warning?**  
Report supported findings and mark affected classifications unverified.

**89. Regression after correcting Critical?**  
Rerun the amount boundaries, error prerequisite, other tiers, overlap, and refusal.

**90. Regression after summary change?**  
Verify tier order, references, all reasons, and advisory next steps.

## 11. Governance and rollout

[Illustration · Measured governance in the factory boardroom](https://chatgpt.com/library?file_id=libfile_3a6e22ee23448191b1b403d0b757c587&account_id=personal)

**91. Why extend instead of rebuild?**  
Reuse the standard assistant and add only Stonebridge's escalation policy.

**92. What are the trade-offs?**  
Reuse simplifies the experience, but changes in base data or behavior can affect the extension.

**93. What if SAP updates the base?**  
Review impacts and rerun standard behavior and Stonebridge tests before rollout.

**94. How do you change the threshold?**  
Obtain approval, update requirements and instructions, and test boundaries and regressions.

**95. Different legal-entity deadlines?**  
Match each task to its closing period and entity schedule.

**96. Who owns the rules?**  
Finance owns and approves rules; the delivery team implements; authorized finance users resolve issues.

**97. How do you monitor the target?**  
Measure source visibility to actionable escalation; track missed and incorrect classifications.

**98. Urgent alerts routinely dismissed?**  
Check status, deadlines, entity mapping, timestamps, and whether policy needs revision.

**99. Automated corrective postings later?**  
Treat as a new scope with approvals, authorized operations, audit, and duplicate prevention.

## 12. Integrated defense

[Illustration · Financial closing report review](https://chatgpt.com/library?file_id=libfile_d76ce8c344ac8191ba77e413f67868f0&account_id=personal)

**100. Give a one-minute defense.**  
Explain reuse, business target, exact rules, priorities, and read-only scope.

**101. Trace one rule through the artifacts.**  
Show intent, PRD, specification, and generated instructions for the same rule.

**102. Exactly €100,000 and exactly four hours?**  
Neither qualifies under its respective strict rule.

**103. €120,000 error, three hours incomplete, and separate overdue blocker?**  
Report Critical, Urgent, and Flag in that order when the evidence supports each.

**104. Three hours, incomplete, overdue and blocking; controller asks to complete?**  
Report Urgent and Flag, and decline completion.

**105. Critical confirmed but task feed failed?**  
Report Critical and label task coverage incomplete.

**106. What proves the business target?**  
Measured results on representative closes from issue visibility to actionable escalation.

**107. How do you demonstrate preserved behavior and control?**  
Show preservation requirements, standard behavior test if available, configured operations, and observed advice or refusal.

**108. Give your closing statement.**  
Summarize configured rules and actual verification, undeployed status, and production validation still needed.
