# Simulation Library · SL02 pilot

Live entry: https://nbnayak88.github.io/SuperLabs/02-Flow/simulations/

This is one discovery catalog, not a duplicate simulation engine. Each registration points to its original canonical interactive page. The pilot includes four existing, live destinations in four enterprise domains (HCM, Finance, Supply Chain and BTM). The General Ledger was previously functionally validated; the three other titles were opened and inspected, not re-certified end to end.

## Register a simulation

1. Publish the original simulation in its owning academy/case repository.
2. Check that the canonical launch URL works; record the source repository, path and blob SHA.
3. Append one stable ID to [registry/simulations.json](../../registry/simulations.json). Use existing lab IDs and context tags; leave unknown metadata null. Never copy the simulation.
4. Where available, add the simulation's own public context-specific social image URL; otherwise the card uses a format icon. Add Open Graph/Twitter metadata to the original page (not the JavaScript-only card).
5. Run `python scripts/validate_simulations.py` from the repository root; optional `--check-links` performs live URL validation. Existing phase 4 registry CI also runs integrity validation.
6. The gallery reads the registry directly and paginates at 24 cards. No edits to the gallery or LIME 12 are needed for new SL02 registrations. Other labs can use the same registry and add lab-scoped galleries later.

## Context links

Use `?domain=finance`, `?architecture=application`, `?sector=energy`, `?format=bpmn` and combinations thereof. `from=application-flow` restores the originating LIME 12 lab route. Context tags are editorial discovery metadata, not certification or vendor claims.

## Sharing

The library has a 1200×630 dark lime branded social image and static Open Graph/Twitter tags. Copying an individual card link points to the simulation's canonical page, so its own metadata controls preview content. Apps may crop, cache or omit previews; in particular Instagram and YouTube publishing normally requires a separately uploaded visual. No automatic social publishing is included.

## Scale

The registry supports SL01–SL20, search, context filters and duplicate detection. This pilot does not claim 1,000 inventoried items; onboarding the remaining assets requires source discovery, metadata validation and link checks.
