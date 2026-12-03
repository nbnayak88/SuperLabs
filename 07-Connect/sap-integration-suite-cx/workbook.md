# ConnectLab Hands-on Workbook

## Lab A — Event contract design
Design a `Customer.Created` or `SalesOrder.Created` event with `id`, `type`, `source`, `time` and business data; document handling for duplicate deliveries and sequence gaps.

## Lab B — API management decision
Compare: partner-facing governed API vs Cloud Integration management API. Identify OAuth roles, rate limiting, analytics and where transformation belongs.

## Lab C — BTP foundation walkthrough
Inspect global account/subaccount, entitlements, subscriptions, CF organization and spaces, Process Integration Runtime service plans and service identities. **Never copy real keys or credentials into evidence.**

## Lab D — Graphical mapping simulation
In a **simplified illustrative rule**, when order type equals SOR set description to `Livesession` + input description, otherwise `Livesession`. Confirm actual compare function configuration and XML queue contexts before treating this as SAP runtime behavior.

| Case | Type | Description | Expected simulated description |
|---|---|---|---|
| 01 | SOR | Industrial Equipment | LivesessionIndustrial Equipment |
| 02 | OTHER | Maintenance | Livesession |
| 03 | sor | Equipment | Livesession (case-sensitive demonstration) |
| 04 | SOR | empty | Livesession |
| 05 | omitted | Industrial Equipment | Examine missing-node handling in SAP |

Sample **illustrative** XML:

```xml
<A_BusinessSolutionOrder>
  <A_BusinessSolutionOrderType>
    <BusinessSolutionOrder>500001</BusinessSolutionOrder>
    <BusSolnOrdType>SOR</BusSolnOrdType>
    <BusSolnOrdDescription>Industrial Equipment</BusSolnOrdDescription>
  </A_BusinessSolutionOrderType>
</A_BusinessSolutionOrder>
```

## Lab E — Queue resilience
Calculate outage backlog = arrival rate × outage minutes; backlog clearance under continuing arrivals = backlog ÷ (processing rate − arrival rate), only if processing capacity exceeds arrival rate. Then design queue storage bounds, retries, poison-message handling and reconciliation.

## Lab F — Lead-to-Cash simulation
For a fictional industrial pump order calculate total = quantity × price, and evaluate stock and available credit. This simplified educational decision does **not** implement SAP ATP, complex credit exposure, BOM explosion, substitute products, taxes, delivery dates or pricing procedures.

## Lab G — Security / monitor
Evaluate authentication error 401 vs authorization 403; keystore vs OAuth credential alias vs PGP keys; certificate expiry, Message Processing Logs and Cloud ALM outbound alerting.

## Lab H — Capstone artifact checklist
- [ ] One-page business case and success criteria
- [ ] Source/target application and system-of-record matrix
- [ ] Sequence and integration architecture diagrams
- [ ] Standard content fit-gap and design decision record
- [ ] iFlow or simulated transformation with example data
- [ ] Auth, data protection and failure handling
- [ ] 10 test cases plus evidence and unresolved issues
- [ ] Monitoring dashboard concept and operational runbook
- [ ] 10-minute knowledge transfer presentation

## Reflection
Which integration mechanisms are truly required? What can be reused? Which failure would be most harmful? Which assumptions remain unverified?
