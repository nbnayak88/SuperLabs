import { useMemo, useRef, useState } from "react";
import { useLocation, useNavigate, useSearchParams } from "react-router-dom";
import { ArrowUpRight, LayoutGrid, PlayCircle, Search, Table2, X } from "lucide-react";
import catalogueMd from "../../labs/catalogues/sap-product-tours.md?raw";
import { DOMAINS, parseCatalogueMarkdown, type CatalogueImportItem } from "@/lib/productCatalogue";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { TourViewer } from "@/components/TourViewer";
import { TOUR_EMBED } from "@/data/tour-embed-status";
import { TOUR_VIDEOS } from "@/data/tour-videos";

// Verified tour pages only; "Additional official references" are not counted as tours.
const TOURS = parseCatalogueMarkdown(catalogueMd).items.filter((i) => i.is_tour);
const ALL = "All domains";
const short = (domain: string) => domain.replace(/^Agentic\s+/, "");

// Plays inside the portal only with a video or an authorised embed. Everything else opens the provider's page.
const playsInline = (id: string) => Boolean(TOUR_VIDEOS[id]?.length || (TOUR_EMBED[id]?.status === "supported" && TOUR_EMBED[id]?.embedUrl));

function Launch({ tour, onOpen }: { tour: CatalogueImportItem; onOpen: (id: string) => void }) {
  if (!playsInline(tour.ref_id)) {
    return (
      <Button asChild size="sm" className="h-8 whitespace-nowrap px-3 text-xs">
        <a data-launch={tour.ref_id} href={tour.url} target="_blank" rel="noopener noreferrer" aria-label={`Explore Product Tour: ${tour.product_name} (opens in a new tab)`}>
          Explore Product Tour
          <ArrowUpRight className="h-3.5 w-3.5" aria-hidden="true" />
        </a>
      </Button>
    );
  }
  return (
    <Button size="sm" data-launch={tour.ref_id} onClick={() => onOpen(tour.ref_id)} aria-label={`Explore Product Tour: ${tour.product_name}`} className="h-8 whitespace-nowrap px-3 text-xs">
      Explore Product Tour
      <PlayCircle className="h-3.5 w-3.5" aria-hidden="true" />
    </Button>
  );
}

export function DiscoveryCatalogue() {
  const [query, setQuery] = useState("");
  const [domain, setDomain] = useState(ALL);
  const [view, setView] = useState<"grid" | "table">("grid");

  // The open tour is an internal route (?tour=ID): browser Back closes the viewer and stays in the portal.
  const [params, setParams] = useSearchParams();
  const location = useLocation();
  const navigate = useNavigate();
  const section = useRef<HTMLElement>(null);
  const openTour = TOURS.find((t) => t.ref_id === params.get("tour") && playsInline(t.ref_id));
  const open = (id: string) => {
    setParams({ tour: id }, { state: { fromCatalogue: true }, preventScrollReset: true });
    requestAnimationFrame(() => section.current?.scrollIntoView({ block: "start" }));
  };
  const close = (returnTo: "card" | "top") => {
    const id = openTour?.ref_id;
    if ((location.state as { fromCatalogue?: boolean } | null)?.fromCatalogue) navigate(-1);
    else setParams({}, { replace: true });
    setTimeout(() => {
      if (returnTo === "top") section.current?.scrollIntoView({ block: "start" });
      else {
        const button = [...(section.current?.querySelectorAll<HTMLElement>(`[data-launch="${id}"]`) ?? [])].find((e) => e.offsetParent);
        button?.focus();
      }
    }, 80);
  };

  // Tab counts follow the search, so each tab shows what it will actually list.
  const matches = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return TOURS;
    return TOURS.filter((t) =>
      [t.ref_id, t.product_name, t.learning_focus, t.primary_domain, t.experience_type].join(" ").toLowerCase().includes(q),
    );
  }, [query]);
  const shown = domain === ALL ? matches : matches.filter((t) => t.primary_domain === domain);
  const count = (d: string) => (d === ALL ? matches.length : matches.filter((t) => t.primary_domain === d).length);

  return (
    <section ref={section} aria-labelledby="catalogue-heading" className="mt-8 scroll-mt-24 rounded-2xl border border-border bg-card p-4 shadow-sm sm:p-5">
      {openTour && <TourViewer key={openTour.ref_id} tour={openTour} onClose={() => close("card")} onBack={() => close("top")} />}
      {/* Kept mounted while a tour is open, so filters, view and scroll position survive. */}
      <div className={cn(openTour && "hidden")}>
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h2 id="catalogue-heading" className="text-2xl font-bold text-foreground">Product Discovery Catalogue</h2>
          <p className="mt-1 text-sm text-muted-foreground">
            {TOURS.length} SAP product tours across {DOMAINS.length} enterprise domains
          </p>
        </div>
        <div className="flex gap-1 rounded-lg border border-border p-1" role="group" aria-label="Catalogue view">
          {([["grid", "Grid", LayoutGrid], ["table", "Table", Table2]] as const).map(([id, label, Icon]) => (
            <Button key={id} size="sm" variant={view === id ? "default" : "ghost"} aria-pressed={view === id} onClick={() => setView(id)} className="h-8 px-3 text-xs">
              <Icon className="h-3.5 w-3.5" aria-hidden="true" />
              {label}
            </Button>
          ))}
        </div>
      </div>

      <div className="relative mt-4">
        <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" aria-hidden="true" />
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          aria-label="Search product tours"
          placeholder="Search tours by product, learning focus or ID…"
          className="h-10 w-full rounded-lg border border-input bg-card pl-9 pr-9 text-sm text-foreground placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-ring/30"
        />
        {query && (
          <button onClick={() => setQuery("")} aria-label="Clear search" className="absolute right-2 top-1/2 -translate-y-1/2 rounded p-1 hover:bg-muted">
            <X className="h-3.5 w-3.5 text-muted-foreground" />
          </button>
        )}
      </div>

      <div className="mt-3 flex flex-wrap gap-1" role="group" aria-label="Filter by domain">
        {[ALL, ...DOMAINS].map((d) => (
          <button
            key={d}
            onClick={() => setDomain(d)}
            aria-pressed={domain === d}
            className={cn(
              "rounded-lg px-3 py-1.5 text-xs font-medium transition-all sm:text-sm",
              domain === d ? "bg-gradient-to-r from-cyan-600 to-blue-600 text-white shadow" : "text-muted-foreground hover:bg-muted hover:text-foreground",
            )}
          >
            {short(d)} <span className="opacity-75">({count(d)})</span>
          </button>
        ))}
      </div>

      <p className="mt-3 text-xs text-muted-foreground" aria-live="polite">
        Showing {shown.length} of {TOURS.length} tours
      </p>

      {shown.length === 0 ? (
        <div className="py-10 text-center text-sm text-muted-foreground">
          <p>No tours match this search and domain.</p>
          <Button variant="outline" size="sm" className="mt-3" onClick={() => { setQuery(""); setDomain(ALL); }}>Reset filters</Button>
        </div>
      ) : view === "grid" ? (
        <ul className="mt-2 grid max-h-[640px] gap-3 overflow-y-auto p-1 sm:grid-cols-2 lg:grid-cols-3">
          {shown.map((t) => (
            <li key={t.ref_id} className="flex flex-col rounded-xl border border-border bg-card p-4 shadow-sm">
              <div className="flex items-center justify-between gap-2 text-[11px] text-muted-foreground">
                <span className="rounded-full bg-secondary px-2 py-0.5 font-semibold text-secondary-foreground">{short(t.primary_domain)}</span>
                <span className="font-mono">{t.ref_id}</span>
              </div>
              <h3 className="mt-2 text-sm font-bold leading-snug text-foreground">{t.product_name}</h3>
              <p className="mt-1 flex-1 text-xs leading-relaxed text-muted-foreground">{t.learning_focus}</p>
              <div className="mt-3 flex flex-wrap items-center justify-between gap-2">
                <span className="text-[11px] text-muted-foreground">{t.experience_type}</span>
                <Launch tour={t} onOpen={open} />
              </div>
            </li>
          ))}
        </ul>
      ) : (
        <div className="mt-2 max-h-[640px] overflow-auto rounded-xl border border-border bg-card">
          <table className="w-full min-w-[760px] text-left text-xs">
            <thead className="sticky top-0 bg-muted text-muted-foreground">
              <tr>
                {["ID", "Product", "Domain", "Learning focus", "Type", "Action"].map((h) => (
                  <th key={h} scope="col" className={cn("px-3 py-2 font-semibold", h === "Action" && "hidden sm:table-cell sm:sticky sm:right-0 sm:bg-muted")}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {shown.map((t) => (
                <tr key={t.ref_id} className="border-t border-border align-middle">
                  <td className="whitespace-nowrap px-3 py-2 font-mono text-muted-foreground">{t.ref_id}</td>
                  <td className="px-3 py-2 font-semibold text-foreground">
                    {t.product_name}
                    <div className="mt-2 sm:hidden"><Launch tour={t} onOpen={open} /></div>
                  </td>
                  <td className="px-3 py-2 text-muted-foreground">{short(t.primary_domain)}</td>
                  <td className="px-3 py-2 text-muted-foreground">{t.learning_focus}</td>
                  <td className="px-3 py-2 text-muted-foreground">{t.experience_type}</td>
                  <td className="hidden bg-card px-3 py-2 shadow-[-6px_0_8px_-8px_rgba(0,0,0,0.4)] sm:sticky sm:right-0 sm:table-cell"><Launch tour={t} onOpen={open} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <p className="mt-3 text-[11px] text-muted-foreground">
        Explore product tours directly within the portal. Availability depends on provider embedding support.
        Where a tour cannot play here, it opens on the provider's site in a new tab.
      </p>
      </div>
    </section>
  );
}
