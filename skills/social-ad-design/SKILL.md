---
name: social-ad-design
description: "Static social ad and campaign creative: one-sentence concepts, category saturation check, dominant element readable at thumbnail size, two-second test, recompose per format with safe zones. Use for posts, ads and campaign stills, not web pages or video. Auto-trigger PT/EN: post, anúncio, criativo, campanha, ad, social."
---
# Social Ad Design

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

First actions, in order: research and view best real references in the category, extract proof, write what is taken and not copied before designing.

## Concepts before layout
Brief, insight, then 6-10 concepts from different idea engines, each in one sentence. Check category saturation: a worn idea is rejected before pixels. Depth follows budget; declare it.

## Design gates
One dominant element readable at 200px, hierarchy in one glance, real product/photo honesty, no invented price or claim. Mandatory two-second test by a fresh eye on the thumbnail only. Recompose per format (1080x1080, 1080x1350, 1080x1920, 1920x1080), never mere resize; Stories keep lower 35% clear. Contrast, overlap, crop, safe zone and type size checked. At most three correction loops, then change the idea, not the polish. Credits adapted: Devilkil social-media-ad-design-skill (MIT). Never vendor ad databases or scraped references.

Reference catalog first: grep `social ad` in this repo's `references/` (`by-subject.md`, `sources.md`, `archived.md`) before researching; view/watch the fitting references whole, one style anchor, list take / do-not-copy, and propose a catalog entry on a miss. Catalog links are pointers, never proof of viewing and never assets to copy.


- posts.design (posts.design): daily feed of real launch posts, headers and OG images from 1,370+ brands; use for saturation check and current launch grammar before concepts. View whole pieces, take pattern not brand assets.

## Execution defaults (start here, tune only with a reason)

- Canvas defaults: 1080x1350 (4:5 feed, default), 1080x1080 (1:1), 1080x1920 (9:16 story/reel cover), 1920x1080 (16:9). Design the 4:5 first, recompose the rest; never letterbox a square into vertical.
- Type floors at 1080 wide: headline at least about 64px, support at least about 36px, legal/terms at least about 24px and never carrying the offer. If it does not read at 200px thumbnail, cut words before shrinking type.
- Safe zones: keep headline, product, price and CTA inside the central safe area; 9:16 keeps top about 14% and bottom about 35% clear of essentials for platform UI; 4:5/1:1 keep about 6% margins. Check against the actual platform overlay, not memory.
- Hierarchy defaults: one dominant element (product, face, or headline) taking the largest area, one accent color by default (brand palette wins), one CTA verb; price/offer second, proof third, brand sign-off last and quiet.
- Vertical balance: weight distributed through the frame in thirds; headline+product stacked at top over a dead empty bottom fails. Anchor with product ground/shadow, CTA block, or deliberate negative space with a visual stop.
- Concepts: 6-10 one-sentence concepts from different engines (product truth, contrast, scale, metaphor, social proof, before/after, objection flip), saturation-checked against the category; pick by two-second thumbnail test with a fresh eye, not by committee taste.
- Variants: ship 3 hooks of the winning concept changing one variable at a time (headline, dominant image, or offer framing) so results teach something; same layout with recolored background is not a variant.
- Photo/illustration honesty: real product at real scale and color, no invented price, discount, rating, or before/after; generated imagery labeled where the platform or honesty requires it, hands/faces/product details checked at 100%.
- Illustration quality gate: one illustration style system per piece, subject-specific, checked at final size. Blob/corporate-flat illustration is a valid style when chosen deliberately and executed cleanly; mixed styles without intent, broken anatomy/hands, or AI mush at final size fails. If illustration cannot meet the reference bar, use real photo, type, or a clean diagram instead; a weak illustration is worse than none.
- Contrast: text at least 4.5:1 over its actual background area, checked on the exported file; scrim/gradient only where it does not muddy the product.
- Export defaults: sRGB PNG for type-heavy stills, high-quality JPG for photo-heavy, exact pixel size per placement, filename carries concept/hook/format/version, thumbnail exported at 200px and inspected before delivery.
- Proof shown: concept list with the rejected saturated ideas named, thumbnail test stills, safe-zone overlay check, exported files at final size. At most three correction loops, then change the idea.
- Catalog location: `references/` beside this SKILL.md when installed (the installer copies it into every skill), else the repo-root `references/`, else fetch `https://raw.githubusercontent.com/Ryanabcraft/skills/main/references/<file>`. If none is reachable, say the catalog was not checked and do web research; never claim a catalog check that did not happen.
- Research proportionality: tiny fix, copy tweak, or one component inside an existing system = existing DESIGN.md/brand kit plus 1 viewed reference and a one-line proof; standard page/film = 2-3 references viewed whole; flagship/new identity = 3+ watched whole with grammar. Never zero research for a new visual identity, and never a 19-video corpus for a button. Tier is named in the proof; shrinking the tier to skip work on a big job is a failed run.
- Screenshot plan B, in order: (1) browser screenshot, (2) headless browser/Playwright capture, (3) download the media and extract frames with ffmpeg, (4) an archived reference already viewed that fits. Record each failed attempt. All four failing on a standard/flagship job keeps the stop-and-report block; only the small-task tier below may proceed, with the deviation named in the proof.
- Labeled demo exception to the real-material block: only when the person asks for a demo/mock/concept, or no real material exists yet, invented data/screens may be used if labeled beside the demo itself in readable type (example data, scripted demo, concept), never presented as real product, users, or results, and swapped for real material before publishing as real. Unlabeled invented material still blocks.
