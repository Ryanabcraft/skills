# Frontend Design appendix: Libraries And References

> Style is not law (see core SKILL.md): style/material/layout/motion preferences here are defaults with tradeoffs; user, subject and brand decide and override them. Hard stops only: deception/dark patterns, inaccessible or broken results, invented facts, unsafe/unlawful instructions, others' rights.

Part of the frontend-design skill. The core SKILL.md decides when this appendix is mandatory; its rules carry the same weight as the core. Moved verbatim from the core to keep it near 300 lines; nothing was dropped.

## Libraries and references

Use these as starting points, not as a parts bin to empty into the page. Researching the subject's own best references and viewing the fitting ones before building is mandatory (see Plan before building); this library is the archived fallback when research is offline or a reference cannot be opened live, never a substitute for looking at the subject's real best work when it can be reached.

### Reference library: Discord company page, institutional storytelling

- Site: https://discord.com/company (studied on desktop; mobile behavior was not observed, do not claim it).
- Use when: institutional, community or brand-storytelling pages, about/history/team/culture, a long page that must feel alive without becoming a product pitch.
- What to study: one continuous near-black navy ground for the whole story; a narrow central reading column (about 700-760px) against wide media (1100-1500px), so text stays intimate while photos and objects get the stage; hero in heavy uppercase display type with no primary button, the story itself is the action; a tilted real-photo collage cut by the fold and soft matte 3D objects floating at the sides; a timeline of alternating cards with sequential focus, upcoming entries dimmed; a mascot band, three tall gradient number cards, video, arch-shaped portraits, an office carousel, then a final solid accent CTA block with the mascot overflowing its top edge and one white pill button; a dense footer closing on a giant outline wordmark.
- Type and color discipline: display weight about 800, uppercase, tight tracking, H1 roughly 72-84px, H2 52-64px, body 18-20px at 1.5 line height. About 85-90% of the page is dark neutral plus white; the brand accent (blurple there, the subject's own accent here) is rare and spent in large blocks, secondary hues are seasoning only, and gradients live inside the number cards, never as a generic section background.
- Media treatment: real photography plus soft matte 3D plus vector stickers; the mascot or signature character appears large, cut out, overlapping borders, never boxed in a card; photos get large radius (24-40px), slight rotation and overlap. Nav starts transparent, then shrinks on scroll into a floating logo pill plus action pill; its dropdown is a rounded violet panel with background blur and a 3D object overflowing it.
- Motion and spacing: restrained and functional, scroll reveal, timeline progress, nav transform; no marquee and no gratuitous parallax. Blocks breathe 120-200px apart, one subject per screen.
- Real material, rights-aware: Discord material (mascot, artwork, photos, wordmark) only through official or press assets, or in a clearly labeled demo/fan study with source credit; commercial use requires rights or permission, and blurple is never the default accent for an unrelated subject. Transfer the rhythm, column contrast, accent rationing and overflow staging to the subject's own identity.
 Search for the one piece the page needs, then adapt it to the user's content, palette and type. A component pasted blind keeps the demo text, the demo colors and the demo weight, and the page reads as a template again.

### Reference library: Ryan's portfolio, developer portfolio slide design

- Site: https://ryanabcraft.vercel.app (live portfolio, read 2026-12-23; structure and copy verified from the live page, visual principles from the approved petroleum-blue slide design).
- Use when: developer/creator portfolios that must read formal and factual for clients and family, not as an AI-generated showcase.
- What to study: petroleum-blue slide design, one accent rationed across numbered sections; formal direct copy, every claim factual and checkable (public repos, languages, certificates counted, never invented); structure in numbered chapters: introduction with proof numbers, projects as numbered cards with category, stack and real link, technologies only from real code, services only already delivered at least once, trajectory timeline with dates, certificates summarized with a dedicated full page, contact closing. Project cards show a small real artifact (terminal snippet, install command) instead of stock imagery.
- Transfer numbered-chapter rhythm, proof-number hero, formal copy discipline and one-accent rationing to the subject's own identity, using the subject's own real material. Ryan's name, projects, certificates, avatar and copy belong in Ryan's portfolio; another person's portfolio carries their own, never his passed off as theirs. A redesign preview that the owner rejects stays unpublished; the live portfolio is the reference, not the rejected draft.

### 21st.dev, animated components and elements

- Site: https://21st.dev
- What it is: a large community library of React and Tailwind components, many animated, each with a preview and a prompt or install command.
- Use when: a hero, card, button or section needs a motion idea fast and building from zero would take longer than adapting.
- How: search by the job, not by the effect. Open two or three candidates, pick the one whose structure fits the content, then strip it to the mechanism. Replace copy, colors, radius and type with the page plan. Delete demo props and unused variants before shipping.
- Watch out: community code varies in quality and license. Check the license on the component page, check keyboard focus and reduced motion yourself, and weigh the bundle. A heavy animated background on a weak phone is a cost, not a feature.

### Refero Styles, DESIGN.md library

- Site: https://styles.refero.design
- What it is: a library of DESIGN.md files taken from real professional sites, with colors, type, spacing and rules written for an AI to read, plus a full prompt.
- Use when: starting a page and the brief has no visual direction yet, or when the user points at a site and says he wants that level of finish.
- How: treat the DESIGN.md as a brief, not as a skin to clone. Read it, extract the system, then write the page plan from it in the subject's own materials. Borrow the discipline, spacing scale, type hierarchy, restraint, and use real subject material through the rights-aware route in the core; a third party's identity on a commercial page requires rights or permission.
- Watch out: a borrowed system that fights the subject loses. If the DESIGN.md says dense finance dashboard and the page is a clothing store, take the spacing discipline and leave the rest.

### Animate UI, animated minimalist icons

- Site: https://animate-ui.com
- What it is: animated icons and components in the shadcn style, installed piece by piece.
- Use when: an icon has to answer an action, like a check drawing itself, a bell ringing once, or a menu icon morphing to a close icon.
- How: pick icons for actions, not for decoration. One icon family per page, same stroke weight and size. Keep the animation short and tied to the state change, with a still final state that reads without motion.
- Watch out: check the current license before using it in anything sold. Animated icons everywhere turn into noise. Two or three places on a page is plenty.

### Bencho.dev, interactive components

- Site: https://bencho.dev
- What it is: interactive UI blocks that run live on the page, with parameters you can tune, so you feel the physics before taking the piece.
- Use when: choosing a micro-interaction and the feel matters more than the look, like spring stiffness, drag resistance or a slider balloon.
- How: play with the live block, tune the parameters until it feels right, then rebuild that behavior in the page's own code and style. The tuned numbers are the value here. Write them into the build request so the result matches what was felt, not a guess.
- Watch out: live demos hide cost. Check what the block pulls in, and simplify the physics for weak phones. A spring that stutters reads as broken.

### Details.so, inspiration

- Site: https://details.so
- What it is: a gallery of small details from real sites, footers, transitions and micro-interactions, sorted so you can study one piece at a time.
- Use when: the page works but feels flat, or before building, to collect two or three concrete details worth stealing as ideas.
- How: look at the detail, name why it works in one sentence, then apply that principle to the user's content. Inspiration is the principle, not the screenshot. If you cannot say why it works, do not use it.
- Watch out: do not rebuild another site's signature piece pixel for pixel. Take the idea, change the form, and keep the page's own identity.

### Icons: real set by default, emoji by choice

Icons are usually real vector artwork from a real set. Emoji and unicode symbols are legitimate choices when the user, brand or tone asks for them, with the tradeoff named: they render differently per platform and read casual, so keep them consistent in size and alignment and never let them carry meaning alone without a label. A gray box or letter-in-a-circle pretending to be a finished icon is unfinished work, not a style.

Where to get them, pick one family per page:

- **Lucide** (https://lucide.dev, ISC, Feather-derived icons MIT): clean 24px outline set, adjustable stroke. Default choice for product UI. Use the package (`lucide-react` and friends) or inline the SVG paths.
- **Phosphor** (https://phosphoricons.com, MIT): six weights from thin to fill and duotone. Use when the page needs a weight matched to its type, or a filled state for selected items.
- **Tabler Icons** (https://tabler.io/icons, MIT): very large outline set plus filled variants. Use when Lucide lacks the concept; same 24px grid and 2px stroke, so the two can mix in a pinch, but prefer one family.
- **Heroicons** (https://heroicons.com, MIT): outline, solid, mini and micro from the Tailwind team. Use in Tailwind projects, and use the mini/micro sizes at small sizes instead of shrinking the 24px outline until it thins out.
- **Simple Icons** (https://simpleicons.org, project CC0): brand marks only, GitHub, WhatsApp, Pix, payment and social logos. The drawing is free; the trademark is not. Use a brand mark only to refer to that brand, follow its guidelines, never redraw or recolor it into your own logo.
- **Iconify** (https://iconify.design): aggregator over many sets with one API and components. Convenient for finding a rare icon, but the license is per set, not per Iconify. Check the set the icon came from before shipping, and do not mix five sets because the search made it easy.
- **Official brand assets**: for a company, product or client logo, take the real logo file from the brand's own site, press kit or the assets the user supplied, with permission. A redrawn approximation of a real logo is worse than no logo.

Rules that keep icons looking designed:

- One family, one stroke weight, one size scale per page. Mixing outline, filled and duotone at random, or 1.5px stroke beside 2.5px stroke, reads as clip art. Selected states may switch outline to filled within the same family.
- Size from a small scale (16, 18, 20, 24px), optically aligned with adjacent text: icon box shares the text baseline area, gap consistent, never floating high or low. Hit region stays at least 44px even when the glyph is 20px.
- Color from theme tokens, `currentColor` by default, so icons follow light and dark themes and hover/press states. Brand marks keep brand color only where the brand guidelines allow.
- Inline SVG or component import, tree-shaken to the icons used. Never an icon font for a handful of icons, never a PNG screenshot of an icon, never hotlinking an icon CDN that can vanish.
- License check before anything sold: keep the license notice with distributed copies (MIT/ISC), record set and license in project notes. No license found means pick another set, not ship it anyway. Licenses change; recheck on the set's own site, not a roundup.
- Meaning: familiar symbol for familiar actions (search, close, back, share, trash), label beside the icon when the meaning is not universal, `aria-label` on icon-only buttons, decorative icons `aria-hidden`. If no icon in the set says it clearly, use text instead of a vague glyph.
- Animated icons (Animate UI above) are the exception for two or three action moments, same family discipline, still final state.

### Workflow with these libraries

- Start from the brief and the page plan, then search. Searching first turns the page into a pile of other people's demos.
- For each piece taken, record where it came from, its license or rights route, and its credit in the project notes. No license found for code means rebuild the idea from scratch; for visual material it means labeled demo with credit only, or ask/swap before commercial use.
- Adapt before judging. Swap in real content, real colors and real type, then look again. Many components only look good with their demo content.
- Budget the weight. Each animated component brings code and often a motion library. On mobile, test at 360px on a mid phone and cut what drops frames.
- Keep the reduced motion and keyboard paths from the micro-interactions section. Library code often skips both.
