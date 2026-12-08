// Adapts a COPY of stratify-paths for GitHub Pages. Usage: node apply.mjs <work-dir>
import fs from "node:fs";
import path from "node:path";
const dir = process.argv[2];
const edit = (file, pairs) => {
  const p = path.join(dir, file);
  let s = fs.readFileSync(p, "utf8");
  for (const [from, to] of pairs) {
    const next = s.replace(from, to);
    if (next === s) throw new Error(`Pattern not found in ${file}: ${from}`);
    s = next;
  }
  fs.writeFileSync(p, s);
};
// Hash routing so deep links and refresh work on GitHub Pages
edit("src/App.tsx", [[/BrowserRouter/g, "HashRouter"]]);
edit("src/pages/NotFound.tsx", [['href="/"', 'href="#/"']]);
// Relative data path (site lives in a sub-folder)
edit("src/hooks/usePCFData.ts", [['fetch("/data/pcf-framework.xlsx")', "fetch(`${import.meta.env.BASE_URL}data/pcf-framework.xlsx`)"]]);
// Current SuccessLabs logo (the Lovable-hosted asset is not available off Lovable)
edit("src/pages/Index.tsx", [
  ['import slaLogo from "@/assets/sla_logo_v2.png.asset.json";', 'import slaLogo from "@/assets/sla-logo.png";'],
  ["src={slaLogo.url}", "src={slaLogo}"],
  ['className="h-10 w-auto shrink-0"', 'className="h-12 w-12 shrink-0"'],
]);
// Comfortaa
edit("src/index.css", [
  [/@import url\('https:\/\/fonts\.googleapis\.com[^']*'\);/, "@import url('https://fonts.googleapis.com/css2?family=Comfortaa:wght@300..700&family=DM+Mono:wght@400;500&display=swap');"],
  ["--font-sans: 'DM Sans'", "--font-sans: 'Comfortaa'"],
]);
// CSS requires @import before other rules
const css = path.join(dir, "src/index.css");
const s = fs.readFileSync(css, "utf8");
const imp = s.match(/@import url\([^)]*\);\n?/)[0];
fs.writeFileSync(css, imp + s.replace(imp, ""));
edit("tailwind.config.ts", [["'DM Sans'", "'Comfortaa'"]]);
// Prototype page head: keep it out of search results
edit("index.html", [
  [/<title>[^<]*<\/title>/, '<title>Discover Lab (Prototype)</title>\n    <meta name="robots" content="noindex" />'],
  [/<meta name="author"[^>]*>/, '<meta name="author" content="SuccessLabs Academy" />'],
  [/\s*<meta (property|name)="(og:image|twitter:image|twitter:site)"[^>]*>/g, ""],
  ["</body>", '<div style="position:fixed;left:12px;bottom:12px;z-index:60;font:600 11px Comfortaa,sans-serif;background:#0f172a;color:#fff;padding:6px 10px;border-radius:999px;pointer-events:none">Prototype · notes stay in this browser; videos load from YouTube</div>\n  </body>'],
]);
// Product Discovery Catalogue: after the tab content (Quote of the Day), before the PCF framework. Discover only.
edit("src/components/RILHero.tsx", [
  ['import { ProductTour } from "@/components/ProductTour";', 'import { ProductTour } from "@/components/ProductTour";\nimport { DiscoveryCatalogue } from "@/components/DiscoveryCatalogue";'],
  ["{/* Scroll hint */}", '{LAB_IDENTITY.slug === "discover" && <DiscoveryCatalogue />}\n\n        {/* Scroll hint */}'],
]);
