// SuccessLabs-authored, vendor-neutral discovery briefs. Not provider content.
export const DOMAIN_BRIEFS: Record<string, { context: string; capabilities: string[]; questions: string[] }> = {
  "Agentic HCM": {
    context: "Organisations need the right people, skills and records in place, with employees and managers able to act without waiting on HR.",
    capabilities: ["Worker and organisation data", "Hire-to-retire processes", "Time, pay and compliance", "Skills and talent development", "Employee and manager self-service"],
    questions: ["Which employee or manager decision should this improve first?", "Which system owns the worker record, and who consumes it?"],
  },
  "Agentic CX": {
    context: "Revenue depends on a consistent customer experience from first interest through order, service and renewal.",
    capabilities: ["Customer and account data", "Marketing and engagement", "Sales and order capture", "Service and case resolution", "Identity and consent"],
    questions: ["Where does the customer currently have to repeat information?", "Which hand-off between sales, fulfilment and service fails most often?"],
  },
  "Agentic Finance": {
    context: "Finance has to close accurately, control spend and report performance, including sustainability measures, with an audit trail.",
    capabilities: ["Accounting and close", "Consolidation", "Expenses and invoices", "Controls and audit", "Performance and sustainability reporting"],
    questions: ["Which manual reconciliation slows the close?", "What evidence would an auditor need from this process?"],
  },
  "Agentic Procurement": {
    context: "Procurement balances cost, supply risk and compliance while working with suppliers across the source-to-pay cycle.",
    capabilities: ["Category and spend analysis", "Sourcing", "Contracts", "Buying and invoicing", "Supplier collaboration"],
    questions: ["Where does spend bypass the agreed process?", "Which supplier data must be shared, and how is it kept accurate?"],
  },
  "Agentic SCM": {
    context: "Supply chains must plan, make, move and maintain while coping with disruption and sustainability obligations.",
    capabilities: ["Demand and supply planning", "Manufacturing", "Warehousing and transport", "Asset and field service", "Traceability and compliance"],
    questions: ["Which disruption would be noticed too late today?", "Which partner data does the plan depend on?"],
  },
  "Agentic BTM": {
    context: "Transformation connects processes, data, platforms and people so that change delivers a measurable business outcome.",
    capabilities: ["Process analysis", "Data and analytics", "Integration and APIs", "Application and automation development", "Adoption and governance"],
    questions: ["What business outcome justifies this change?", "Which integration or data dependency carries the most risk?"],
  },
};
