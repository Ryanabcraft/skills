---
name: social-ad-design
description: "Static social ad and campaign creative: one-sentence concepts, category saturation check, dominant element readable at thumbnail size, two-second test, recompose per format with safe zones. Use for posts, ads and campaign stills, not web pages or video. Auto-trigger PT/EN: post, anúncio, criativo, campanha, ad, social."
---
# Social Ad Design

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

First actions, in order: pick a reference route tier below by the tools actually available, extract proof, write what is taken and not copied before designing.

## Concepts before layout
Brief, insight, then 6-10 concepts from different idea engines, each in one sentence. Check category saturation: a worn idea is rejected before pixels. Depth follows budget; declare it.

## Design gates
One dominant element readable at 200px, hierarchy in one glance, real product/photo honesty, no invented price or claim. Two-second test on the thumbnail only, fresh eye when available, otherwise thumbnail-only self-check stated as such. Recompose per format (1080x1080, 1080x1350, 1080x1920, 1920x1080), never mere resize; Stories keep lower 35% clear. Contrast, overlap, crop, safe zone and type size checked. At most three correction loops, then change the idea, not the polish. Credits adapted: Devilkil social-media-ad-design-skill (MIT). Never vendor ad databases or scraped references.

Reference route tiers, named in the proof:
- Tier A, browser available: view real ads whole, one style anchor, take pattern not brand assets. Meta Ad Library for category saturation, posts.design for current launch grammar, the brand's own live posts for voice. Standard job 2-3 references; small task 1-2.
- Tier B, no browser: use archived/catalog entries and text sources (catalog notes, case write-ups, platform specs). State plainly what was not viewed; never claim viewed/watched from a link, snippet, or description. Same counts as Tier A, labeled as text-only proof.
- Small task (one post or fix inside an existing brand): 1-2 references in either tier and a one-line take / do-not-copy. Do not inflate it into a corpus, and do not skip references on a new identity.
Catalog check, in order: `references/` beside this SKILL.md, then repo-root `references/`, then `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`; grep `social ad` in `by-subject.md`, `sources.md`, `archived.md`. If none is reachable, say the catalog was not checked. Catalog links are pointers, never proof of viewing and never assets to copy; propose a catalog entry on a miss.

## Execution defaults (start here, tune only with a reason)

- Canvas defaults: 1080x1350 (4:5 feed, default), 1080x1080 (1:1), 1080x1920 (9:16 story/reel cover), 1920x1080 (16:9). Design the 4:5 first, recompose the rest; never letterbox a square into vertical.
- Type floors at 1080 wide: headline at least about 64px, support at least about 36px, legal/terms at least about 24px and never carrying the offer. If it does not read at 200px thumbnail, cut words before shrinking type.
- Safe zones: keep headline, product, price and CTA inside the central safe area; 9:16 keeps top about 14% and bottom about 35% clear of essentials for platform UI; 4:5/1:1 keep about 6% margins. Check against the actual platform overlay when available; otherwise use these defaults and state the overlay was not checked.
- Hierarchy defaults: one dominant element (product, face, or headline) taking the largest area, one accent color by default (brand palette wins), one CTA verb; price/offer second, proof third, brand sign-off last and quiet.
- Vertical balance: weight distributed through the frame in thirds; headline+product stacked at top over a dead empty bottom fails. Anchor with product ground/shadow, CTA block, or deliberate negative space with a visual stop.
- Concepts: 6-10 one-sentence concepts from different engines (product truth, contrast, scale, metaphor, social proof, before/after, objection flip), saturation-checked against the category; pick by two-second thumbnail test, not by committee taste.
- Variants: ship 3 hooks of the winning concept changing one variable at a time (headline, dominant image, or offer framing) so results teach something; same layout with recolored background is not a variant.
- Image source order: (1) real product photo at real scale and color; (2) licensed stock, license/credit recorded, no implied endorsement or fake customer; (3) generated imagery only when labeled where the platform or honesty requires it, hands/faces/product details checked at 100%. Never fake UI, testimonial, rating, review screenshot, price, discount, or before/after.
- Illustration, concretely: one style system per piece (same line weight, palette, shading), subject-specific, not generic filler. Composition defaults: dominant visual about 40-60% of frame area, text block at most about 30%, headline about 7 words or fewer, margins about 6% (9:16: top 14% / bottom 35% clear). Thumbnail test: export 200px wide; dominant element and headline must read in 2 seconds, else cut words or enlarge the dominant element before adding detail. Blob/corporate-flat is valid when chosen deliberately and clean; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. Below the reference bar, switch to real photo, type, or a clean diagram; a weak illustration is worse than none.
- Contrast: text at least 4.5:1 over its actual background area, checked on the exported file; scrim/gradient only where it does not muddy the product.
- Export defaults: sRGB PNG for type-heavy stills, high-quality JPG for photo-heavy, exact pixel size per placement, filename carries concept/hook/format/version, thumbnail exported at 200px and inspected before delivery.
- Proof shown: reference tier and count, concept list with the rejected saturated ideas named, thumbnail test stills, safe-zone check (overlay, or stated not overlay-checked), exported files at final size. At most three correction loops, then change the idea.
- Research proportionality: small task = 1-2 references; standard = 2-3; flagship/new identity = 3+. Tier A counts viewed whole; Tier B counts catalog/text sources, labeled not viewed. Name tier and count in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order, using only tools actually available: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived/catalog entry that fits. Record failed attempts. No browser is not a stop by itself: proceed in Tier B with the deviation named. Stop only if the product, price, or claim cannot be verified honestly.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.

No excuses. Do it right the first time.
