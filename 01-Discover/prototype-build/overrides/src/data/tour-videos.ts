// Official videos from SAP's own verified YouTube channels, played in YouTube's embedded player.
// These are videos, NOT the interactive product tours. Matched on title and description, 8 December 2026.
export interface TourVideo { id: string; label: string; title: string; channel: "SAP" | "SAP Help and Learning"; published?: string }
const HELP = "SAP Help and Learning" as const;
export const TOUR_VIDEOS: Record<string, TourVideo[]> = {
  "SAP-T001": [
    { id: "IEHEEi7GTzs", label: "Core HR", title: "Employee Central in SAP SuccessFactors | 2H 2024 Release Highlights", channel: HELP, published: "November 2024" },
    { id: "5Ve5LaRD4CQ", label: "Payroll", title: "Employee Central Payroll in SAP SuccessFactors | 1H 2025 Release Highlights", channel: HELP, published: "June 2025" },
  ],
  "SAP-T002": [{ id: "z-5r5aOkddY", label: "Joule", title: "AI in SAP SuccessFactors HCM, featuring Joule + Microsoft 365 Copilot", channel: "SAP", published: "August 2024" }],
  "SAP-T003": [{ id: "zHY3_JF4xlY", label: "Talent", title: "Talent Management in SAP SuccessFactors | 1H 2025 Release Highlights", channel: HELP, published: "May 2025" }],
  "SAP-T005": [{ id: "mFVYNqB1JkY", label: "Service management", title: "Enterprise Service Management in SAP SuccessFactors | 1H 2025 Release Highlights", channel: HELP }],
  "SAP-T007": [{ id: "xnO1OJrqulc", label: "People analytics", title: "SAP Business Data Cloud Demo: How SAP AI Predicts Attrition & People Costs", channel: "SAP" }],
};
