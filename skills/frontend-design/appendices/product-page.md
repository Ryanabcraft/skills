# Frontend Design appendix: Product Page

> Style is not law (see core SKILL.md): style/material/layout/motion preferences here are defaults with tradeoffs; user, subject and brand decide and override them. Hard stops only: deception/dark patterns, inaccessible or broken results, invented facts, unsafe/unlawful instructions, others' rights.

Part of the frontend-design skill. The core SKILL.md decides when this appendix is mandatory; its rules carry the same weight as the core. Moved verbatim from the core to keep it near 300 lines; nothing was dropped.

## Product page that shows the work

For a tool, app or agent landing page, structure the page as evidence, not adjectives. Inspiration: Freefall (https://freefall.run/). Build with the subject's own identity, mascot, real images and words, material through the rights-aware route in the core.

### Hero: verb, proof, honest demo

- Headline is the action in plain verbs, short enough to read at a glance: what the person does, what the product does back. One supporting sentence names who it is for, platform, price or license when those decide the click. No category poetry.
- Show the product working in the hero, a real interface, a short loop, or the core object in use, not an abstract gradient or a floating dashboard mock with fake charts. The first screen should answer "what happens when I use it".
- A mascot or companion earns its place only when it carries state: it points at the next action, changes shape, color or pose with status, and returns at the close as a recognizable full stop. Pair color with shape, icon or text, never color alone. A cute character that only decorates is cut or shrunk.
- Label invented demo data where it appears, next to the demo, in readable type: example with made-up data, scripted demo, preview. Honesty beside the claim builds more trust than a footnote. Never let a staged demo imply a real customer, result or testimonial.
- Compatibility is a quiet strip under the hero: models, platforms, formats or integrations as plain names or real logos, only ones that actually work today. Planned support is labeled planned, in the FAQ or roadmap, not in the strip.

### Steps, safety and status

- How it works is a real sequence, so numbers are earned here: three to five steps, each one action, each with the actual UI crop or state that proves it. Crop tight to the relevant control or log, legible at 360px, alt text naming what the crop shows.
- Put the safety step inside the sequence, not buried in legal text: what it asks before, how to stop it, what never leaves the device. Show the confirmation UI itself. Trust is a feature with a screenshot.
- If the product acts on its own, design a glanceable status affordance and show it on the page: where it is about to act, what state it is in, how to interrupt. Shape plus color plus short text, readable without studying it.
- Use cases are tasks in the user's words, one line each, grouped by job. A list of seven real requests beats seven feature names. Keep the made-up-data label on the group when examples are invented.

### People, accessibility and dignity

- When accessibility is the point, show the actual people and situations: named scenario, the barrier in plain words, the exact task that becomes possible, a real photo with meaningful alt text. Specific beats generic inclusion copy.
- Photograph people with dignity, doing the task, looking at the camera or the work, never as pity imagery. No inspiration framing, no hero-overcoming copy. The product removes a barrier, the person was never the problem.
- Accessibility claims on the page must hold on the page: keyboard path, focus visible, contrast, reduced motion, captions or transcript for demo video, alt text that says what each photo shows. A page selling access that fails its own audit is the loudest anti-pattern.

### Comparison without rigging it

- Compare only when the reader is really choosing between named alternatives. Lead with the deciding number, price, limit or time, visualized at the same scale, then a table of decision rows: price, limits, models or features, platforms, privacy, setup, license.
- Keep it honest or do not publish it: competitor strengths stated fairly, unknown cells marked not stated instead of invented, prices and limits dated and sourced, your own limits in the same table. A rigged table reads as fear.
- Table on mobile becomes stacked comparison cards or a contained horizontal scroll with a sticky first column. Never shrink type below readable, never let the page scroll sideways for a table.

### Proof, FAQ and install

- Open-source or technical proof is concrete: repository link, license, what the parts are, tests that run offline, stars only if current. Show the structure a developer would inspect, not a badge wall.
- FAQ answers the objections that block install, in the order people ask them: cost and keys, what data leaves the device, safety and stopping, platforms not yet supported, setup requirements. Plain answers, limits included, no marketing dodge.
- Install offers routes by audience, download, one command, from source, each with prerequisites and warnings before the button: unsigned build steps, required versions, what the command checks. A warning discovered after download is a broken promise.
- Close by repeating the hero action and the one primary button, mascot or product state returning in its done pose. No new claims in the footer.
