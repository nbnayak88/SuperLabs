import { useEffect, useRef, useState } from "react";
import { ArrowLeft, Info, Maximize2, Minimize2, X } from "lucide-react";
import { DOMAIN_STREAMS, type CatalogueImportItem } from "@/lib/productCatalogue";
import { CHECKED_ON, TOUR_EMBED, type InlineStatus } from "@/data/tour-embed-status";
import { DOMAIN_BRIEFS } from "@/data/tour-briefs";
import { TOUR_VIDEOS } from "@/data/tour-videos";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

const UNAVAILABLE: Record<Exclude<InlineStatus, "supported">, string> = {
  blocked: "Inline tour unavailable — provider does not permit embedding.",
  "permission-unconfirmed": "Inline tour unavailable — embedding permission not confirmed.",
  unavailable: "Inline tour unavailable — the provider's source page was not found.",
};

interface Props {
  tour: CatalogueImportItem;
  onClose: () => void;
  onBack: () => void;
}

export function TourViewer({ tour, onClose, onBack }: Props) {
  const [expanded, setExpanded] = useState(false);
  const [loading, setLoading] = useState(true);
  const [top, setTop] = useState(0);
  const heading = useRef<HTMLHeadingElement>(null);
  const record = TOUR_EMBED[tour.ref_id] ?? { status: "permission-unconfirmed" as const, evidence: "Not yet checked." };
  const embedUrl = record.status === "supported" ? record.embedUrl : undefined;
  const brief = DOMAIN_BRIEFS[tour.primary_domain];
  const videos = embedUrl ? [] : TOUR_VIDEOS[tour.ref_id] ?? [];
  const [selected, setSelected] = useState(0);
  const video = videos[selected];

  useEffect(() => heading.current?.focus({ preventScroll: true }), []);

  // Expanded view fills the window below the portal header, which stays visible.
  useEffect(() => {
    if (!expanded) return;
    const measure = () => setTop(Math.max(0, document.querySelector("header")?.getBoundingClientRect().bottom ?? 0));
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setExpanded(false);
    const previous = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    measure();
    window.addEventListener("resize", measure);
    window.addEventListener("keydown", onKey);
    return () => {
      document.body.style.overflow = previous;
      window.removeEventListener("resize", measure);
      window.removeEventListener("keydown", onKey);
    };
  }, [expanded]);

  return (
    <div
      role="region"
      aria-label={`Tour viewer: ${tour.product_name}`}
      className={cn("flex flex-col gap-3", expanded && "fixed inset-x-0 bottom-0 z-[60] overflow-y-auto bg-card p-3 sm:p-5")}
      style={expanded ? { top } : undefined}
    >
      <div className="flex flex-wrap items-center justify-between gap-2">
        <Button size="sm" variant="ghost" onClick={onBack}><ArrowLeft className="h-4 w-4" aria-hidden="true" />Back to Catalogue</Button>
        <div className="flex gap-2">
          <Button size="sm" variant="outline" aria-pressed={expanded} onClick={() => setExpanded((v) => !v)}>
            {expanded ? <Minimize2 className="h-4 w-4" aria-hidden="true" /> : <Maximize2 className="h-4 w-4" aria-hidden="true" />}
            {expanded ? "Exit Expanded View" : "Expand View"}
          </Button>
          <Button size="sm" variant="outline" onClick={onClose}><X className="h-4 w-4" aria-hidden="true" />Close Tour</Button>
        </div>
      </div>

      <div>
        <p className="text-[11px] text-muted-foreground">
          Discover › Product Discovery Catalogue › {tour.primary_domain} › {DOMAIN_STREAMS[tour.primary_domain]} stream
        </p>
        <h2 ref={heading} tabIndex={-1} className="mt-1 text-xl font-bold text-foreground outline-none">{tour.product_name}</h2>
        <p className="text-sm text-muted-foreground">{tour.learning_focus}</p>
      </div>

      {embedUrl ? (
        <div className={cn("relative overflow-hidden rounded-xl border border-border bg-background", expanded ? "min-h-0 flex-1" : "h-[70vh] min-h-[420px]")}>
          {loading && <p className="absolute inset-0 flex items-center justify-center text-sm text-muted-foreground" role="status">Loading tour…</p>}
          {/* No popups and no top navigation: the tour cannot take the learner out of the portal. */}
          <iframe
            src={embedUrl}
            title={`${tour.product_name} product tour`}
            sandbox="allow-scripts allow-same-origin"
            referrerPolicy="strict-origin-when-cross-origin"
            onLoad={() => setLoading(false)}
            className="relative h-full w-full border-0"
          />
        </div>
      ) : (
        <div className="rounded-xl border border-border bg-background p-4 sm:p-6">
          <p role="status" className="flex items-start gap-2 rounded-lg border border-amber-400/60 bg-amber-100/60 px-3 py-2 text-sm font-semibold text-amber-900">
            <Info className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
            {UNAVAILABLE[record.status === "supported" ? "permission-unconfirmed" : record.status]}
          </p>
          {video && (
            <div className="mt-4">
              <h3 className="text-base font-bold text-foreground">Official SAP video</h3>
              <p className="text-xs text-muted-foreground">A recorded video, not the interactive product tour.</p>
              {videos.length > 1 && (
                <div className="mt-2 flex gap-2" role="group" aria-label="Choose a video">
                  {videos.map((v, i) => (
                    <Button key={v.id} size="sm" variant={i === selected ? "default" : "outline"} aria-pressed={i === selected} onClick={() => setSelected(i)}>{v.label}</Button>
                  ))}
                </div>
              )}
              <div className={cn("mx-auto mt-3 aspect-video min-h-[200px] w-full overflow-hidden rounded-lg bg-black", expanded ? "max-w-[calc((100vh-320px)*16/9)] max-md:max-w-none" : "max-w-3xl")}>
                {/* YouTube's own player links stay usable, as its developer policies require. The player cannot navigate the portal. */}
                <iframe
                  key={video.id}
                  src={`https://www.youtube-nocookie.com/embed/${video.id}?rel=0`}
                  title={video.title}
                  sandbox="allow-scripts allow-same-origin allow-presentation allow-popups allow-popups-to-escape-sandbox"
                  allow="encrypted-media; picture-in-picture; fullscreen"
                  allowFullScreen
                  referrerPolicy="strict-origin-when-cross-origin"
                  className="h-full w-full border-0"
                />
              </div>
              <p className="mt-2 text-[11px] text-muted-foreground">
                {video.title} · {video.channel} on YouTube{video.published ? ` · ${video.published}` : ""}
              </p>
            </div>
          )}
          <h3 className="mt-4 text-base font-bold text-foreground">Discovery brief</h3>
          <p className="text-xs text-muted-foreground">Written by SuccessLabs Academy for this domain. It is not the provider's product tour.</p>
          <div className="mt-4 grid gap-5 md:grid-cols-3">
            <div>
              <h4 className="text-sm font-semibold text-foreground">Business context</h4>
              <p className="mt-2 text-sm leading-relaxed text-foreground/80">{brief.context}</p>
              <p className="mt-2 text-sm leading-relaxed text-foreground/80">Focus for this reference: {tour.learning_focus}.</p>
            </div>
            <div>
              <h4 className="text-sm font-semibold text-foreground">Capabilities to examine</h4>
              <ul className="mt-2 list-disc space-y-1 pl-4 text-sm text-foreground/80">{brief.capabilities.map((c) => <li key={c}>{c}</li>)}</ul>
            </div>
            <div>
              <h4 className="text-sm font-semibold text-foreground">Reflect</h4>
              <ol className="mt-2 list-decimal space-y-1 pl-4 text-sm text-foreground/80">
                {brief.questions.map((q) => <li key={q}>{q}</li>)}
                <li>How would “{tour.learning_focus}” change in a different industry?</li>
              </ol>
            </div>
          </div>
        </div>
      )}

      <p className="text-[11px] text-muted-foreground">
        Provider: {tour.provider} · {tour.experience_type} · Reference {tour.ref_id} · Embedding checked {CHECKED_ON}
      </p>
    </div>
  );
}
