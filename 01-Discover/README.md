# Product Discovery Lab (PDL)

**Lab intent:** Discover  
**Lab number:** 01  
**GitHub folder:** `01-Discover`  
**Official lab name:** Product Discovery Lab  
**Acronym:** PDL  
**Notion reference:** https://app.notion.com/p/c40ce6de608982de9c4181deb8b456af  
**Planned subdomain:** https://discover.successlabsacademy.com

**SuccessLabs Academy** — *Architecting Experiences for a Better World*

## Purpose

The **Product Discovery Lab** operationalizes the intent **Discover** through applied, evidence-based learning, experimentation, and reusable enterprise delivery practices.

## Learning and delivery loop

1. Frame the challenge, intended outcomes and stakeholders.
2. Explore alternative approaches and conduct safe experiments.
3. Create a tangible artifact, demonstration or working prototype.
4. Validate against explicit acceptance criteria and obtain feedback.
5. Reflect, iterate, and capture transferable evidence of mastery.

## Reusable activity contract

Every future activity should define: challenge, target audience and level, prerequisites, duration, inputs, steps, output artifact, assessment rubric, measurable outcomes, and reflection prompts.

## Extension points

Add `activities/`, `templates/`, `simulations/`, `assessments/`, `content-packs/`, and `examples/` as real assets are built. Domain, sector, product and vendor context should be supplied through interchangeable content packs.

## Prototype

**GitHub Pages:** https://nbnayak88.github.io/SuperLabs/01-Discover/  
**Production site:** https://discover.successlabsacademy.com  
**Source:** the private `nbnayak88/stratify-paths` repository

This folder holds the built prototype (`index.html`, `assets/`, `data/`). Do not edit those files by hand.

### Rebuild

```sh
./prototype-build/build.sh /path/to/stratify-paths
```

Then commit and push this folder.

### How the prototype differs from production

- No backend: polls, surveys and collaboration notes are saved only in the visitor's browser.
- Admin passcode is `prototype`. It protects nothing.
- Hash URLs (`#/labs`), Comfortaa font, current SuccessLabs logo.
- Marked `noindex` and labelled "Prototype".
- Adds the Product Discovery Catalogue (`prototype-build/overrides/src/components/DiscoveryCatalogue.tsx`), fed by `labs/catalogues/sap-product-tours.md` in the source repository. Not yet in production.
- Five HCM entries play official SAP videos from YouTube in an in-portal viewer (video data goes to YouTube). The other 66 open the provider's tour page in a new tab. No interactive tour is embedded yet: see [Inline Tour Compatibility](./Inline_Tour_Compatibility.md). Enable one in `prototype-build/overrides/src/data/tour-embed-status.ts` only after the provider authorises it.

## Product Discovery Catalogue

The Product Discovery Lab maintains a vendor-neutral discovery catalogue for the six active Agentic enterprise domains, seeded with **71 distinct SAP tour references**.

| Resource | Purpose |
|---|---|
| [Product Tour Catalogue](./SuccessLabs_SAP_Product_Tour_Catalogue.md) | Official tour links, unique IDs, domain-wise reference tables and source notes |
| [Architecture And Integration Principles](./Product_Discovery_Catalogue_Principles.md) | Taxonomy, learning experience, data model, governance and the complete Lovable implementation prompt |

The catalogue is a reference resource, not a claim that an existing portal integration or all interactive journeys have been tested. Other SuperLabs and any existing product-tour applications remain unchanged.

## Featured Learning Activity

- [OmniVerse Energy — Talent Intelligence Hub Enhanced Product Journey](https://nbnayak88.github.io/SuperLabs/01-Discover/activities/omniverse-energy-talent-intelligence-hub/) — seven original missions and 21 learning positions, with direct links to the official SAP journeys. [Walkthrough and source evidence](./activities/omniverse-energy-talent-intelligence-hub/WALKTHROUGH.md). Independent learning prototype; no SAP interface replication or embedding.

## Scope and status

The prototype above is for design and testing. It is not a certification or production deployment. Other activities described here are still to be built.

[← SuperLabs 20 directory](../README.md)
