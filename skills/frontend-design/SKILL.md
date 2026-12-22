---
name: frontend-design
description: Give a web page a distinctive visual identity with art direction, palette, typography and layout, Apple-style fluid motion, springs and gestures, designed loading states (skeleton only where it fits), surface modes, button patterns and micro-interactions that answer every action in words and state, image-to-code, design guidelines audit, mandatory post-build browser testing, copy that does not sound AI-written, and adaptation to every device. Use when building a new UI or redesign that should not look templated.
---

# Frontend Design

One strong skill, adapted in own words from: Anthropic frontend-design (Apache 2.0), Leonxlnx/taste-skill (MIT), vercel-labs web-design-guidelines, google-labs-code/stitch-skills design-md (Apache 2.0), and microsoft/playwright-cli (Apache 2.0), and emilkowalski/skills apple-design, animate and emil-design-eng (MIT, © 2026 Emil Kowalski), themselves distilled from Apple WWDC fluid-interface talks, and Wikipedia WikiProject AI Cleanup, Signs of AI writing (CC BY-SA, summarized in own words). Product-page structure also draws design inspiration from Freefall (https://freefall.run/), summarized as principles only. Interface principles are also adapted in own words from Apple's Human Interface Guidelines (https://developer.apple.com/design/human-interface-guidelines/getting-started), summarized, with no Apple text or assets copied. Button state patterns (loading to check, hold and slide to confirm, shake on error, copied confirmation, disabled button that explains itself, speed-dial actions, spring switch, optional glass play button) are adapted in own words from Pedro Zanatta (@pedrozanatta1), "11 botões que não parecem feitos por IA", a short video the user supplied; success pulse, blur icon swap, list-end stretch, mask reveal, dimmed background and the Fitts, Hick and Doherty laws are adapted in own words from "10 dicas de design pro teu site", another short video the user supplied (nine tips shown, the tenth withheld behind a comment prompt and not used here); no frames, prompts or copy from either are reused. Surface modes and craft bans are adapted in own words from pbakaus/impeccable (Apache-2.0); spring split and expressive rationing from Material 3 Expressive guidance; concrete audit rules from vercel-labs web-interface-guidelines (MIT); worst-case data, choreography and layout-shift diagnostics from emilkowalski/skills (MIT); layered gate and self-score from Nutlope/hallmark (MIT). No code, kits, collections, CSVs or binaries from any of them are vendored. Credit stays here, the guidance below is rewritten, not copied. Never reuse a reference site's brand, mascot, artwork, photos, screenshots or copy.

## When to use

- Use this skill when the user asks for a new web page, a redesign or a UI that should have a distinct visual identity and not look like a templated default.

- This skill supplies design direction for any coding agent or builder. It adds the judgement that keeps a page from reading as generated.

- When instructions disagree, follow the user's brief first, then this skill, then tool or framework defaults.

## Ground the design in the subject

- Identify the subject, the audience and the primary job of the page before designing, and confirm it with the user if it is unclear.

- Let the subject's industry, materials and language drive palette, typography and layout. A toy page and a finance dashboard should not look alike.

- Build with the user's real content throughout, not with generic placeholder copy.

## Plan before building

- Brainstorm a short design plan first. Name 4 to 6 palette colors, one or two typefaces with clear roles, a layout concept and the principles that make the page unique.

- Review the plan against the brief. If any part reads like a default you would produce for any similar page, revise that part and say what changed and why.

- Spend boldness in one place. Let one element be memorable, keep everything around it quiet, and cut decoration that does not serve the brief.

### Surface mode: ambition follows the job

Name the mode before designing; it decides how much expression the surface earns. Adapted from impeccable, in own words.

- **Persuade** (landing, store, portfolio): identity and one memorable moment carry the page; the offer and next step still read in three seconds.
- **Operate** (app, dashboard, tool, checkout): the task is the design. Borrow only type, palette, density and one signature move from the brand world, never costume layout, exotic navigation or reinvented controls. Speed, state and recovery beat novelty; sparse desktop-tool styling imported into a consumer phone surface is a failed build.
- **Read** (article, docs, help): the frame serves the column, calm measure near 60-75 characters, navigation quiet, motion only where it explains.
- **Experience** (game, showcase, campaign): expression may lead, but loading, exit, reduced motion and weak-phone cost still gate it; a showcase that traps or janks fails.
- **Refine vs redesign:** refining preserves the existing identity, structure and working controls and fixes what is wrong; redesigning replaces them deliberately. Never mix the two halfway, and a missing DESIGN.md does not make an existing product a greenfield. The user's brief wins over any pattern warning in this skill.
- Anti-repetition: before building, name what the last builds looked like (layout topology, palette family, type voice, hero shape) and deliberately vary at least the topology or voice when the subject allows. Same centered hero, same card grid, same accent on every site is convergence, however polished each one is.

## Avoid the generic tells

- Do not default to a warm cream background with a serif display and a terracotta accent, a near black background with one acid accent, identical rounded cards with the same soft shadow, or a tracked out all caps eyebrow label above every heading.

- Do not accent a single word in a headline, use numbered markers unless the content is a real sequence, or add motion to every section on load. Use one orchestrated motion moment, and let motion that answers an action show what changed.

- Keep line lengths under 80 characters, use sentence case, name actions by what they do, and write error and empty states as direction, not mood.

- Craft bans, flag on sight: a card nested inside a card (always wrong; use spacing, a hairline or a plain region), gradient text, the purple/indigo-to-violet AI gradient, a centered hero followed automatically by three identical icon cards, the same corner radius on every element, nested corners that are not concentric (inner radius is outer radius minus padding, floor zero), pill radius as the default button shape, a side accent border on a rounded box, hard offset shadows outside a deliberate brutalist direction, mono type as costume, sparkline or progress ring as decoration, and gray secondary text sitting on a colored surface (tint it from that surface instead).
- Theme the browser surfaces too, from the same tokens: text selection, caret, focus ring, underline offset, tabular numbers where numbers align, and the scrollbar (rules below). A page themed everywhere except selection and caret still reads unfinished.
- One emphasized element per screen: the one headline, number or action that carries the weight gets the emphasis; emphasizing everything emphasizes nothing.

## Copy that does not sound AI-written

Design can be perfect and the page still reads generated if the words are. Adapted from Wikipedia's Signs of AI writing field guide. The signs are patterns in frequency, not banned words. One is fine. A cluster is the tell. Write like a person who knows the subject and is talking to one reader.

### Say the specific thing

- Specific facts beat inflated importance. Name the number, the date, the place, the price, what it does. Cut sentences that only claim significance: stands as a testament, plays a crucial role, marks a pivotal moment, reflects a broader trend, underscores its importance, leaves a lasting impact. If the fact is strong, it needs no announcement.
- No puffery and no promotional adjectives doing the selling: vibrant, renowned, groundbreaking, cutting-edge, seamless, robust, game-changer, nestled, boasts. Replace each with the fact that earned it, or delete it.
- No vague attribution. Experts say, studies show, many believe, it is widely regarded. Name who said it and where, or write it as your own claim and own it.
- Plain verbs. Prefer is, are, has, does over serves as, features, offers, represents, showcases, leverages, fosters, delves into, underscores. Avoid trailing participle gloss: highlighting, ensuring, reflecting, contributing to, enhancing. End the sentence at the fact.
- Watch the AI vocabulary cluster: delve, tapestry, testament, pivotal, crucial, intricate, meticulous, landscape, realm, foster, showcase, leverage, vibrant, seamless. One may be the right word. Three in a paragraph is a fingerprint.

### Sentence shapes to break

- Negative parallelism is the loudest tell: not just X but Y, it is not X, it is Y, not only X but also Y. Say the Y part plainly. Use the contrast once in a whole page at most, when the contrast is real.
- Rule of three: three adjectives, three benefits, three short phrases in every section. Real lists keep their real count. If a sentence lists three, cut one or add the fourth real one. Vary list length across the page.
- Em dash overuse. Default to comma, colon, parentheses or a full stop. At most one em dash pair in a section, never in back-to-back sentences, never as a dramatic pause before a sales line. En dash stays for ranges.
- No bold-everything. Bold is for a term being defined or a value the eye must find. Bold lead-in on every bullet, bold words mid-sentence and title case headings all read generated. Headings in sentence case.
- No summary closer that restates the section: in conclusion, overall, ultimately, whether you are X or Y. End on the last useful fact or the action.
- Vary sentence length. Short ones. Then a longer one that carries the detail a short one cannot. Uniform medium sentences are the rhythm of generated text.

### Voice

- Match the user's voice when they gave one. Words the user dictated for a public line go in verbatim, unpolished. Do not upgrade their wording into marketing.
- Register follows the brief. Formal public copy when requested: formal, direct, factual, no slang, and still no puffery, formal is not inflated. Chat and community copy can be short and plain in the user's own register.
- Minimal descriptions. No achievements list in a bio, no and etcetera, no etc. trailing a list. If the list matters, finish it. If it does not, cut it.
- Links live in link fields, buttons and link lists, not sprinkled through running text. A sentence should read clean with the links removed.
- Name actions by what they do. Error and empty states give direction, not mood. Placeholder text is never the label.
- Read the copy aloud once before shipping. Any sentence you would not say to the user in conversation gets rewritten or cut.


## Taste: pick a direction, commit to it

Taste is a chosen direction held consistently, not decoration added at the end. Before building, name one direction and let it decide palette, type, radius, density and motion. Mixing directions is what makes a page read as generated.

- **Taste / editorial:** strong typographic hierarchy, generous space, one dominant idea per screen, restrained color taken from the subject material. Default for portfolios, stores and services that want to look professional.
- **Brutalist:** raw structure shown on purpose, hard borders, mono or grotesque type, flat color, no soft shadows or rounded cards. Works for tools, music, streetwear and anything that should feel direct. Still needs readable contrast and real hierarchy, raw is not broken.
- **Minimalist:** few elements, each earning its place, neutral palette, one accent, lots of air. Risk is emptiness, so spacing and type size must carry the design.
- **Soft:** rounded shapes, pastel or warm tones, gentle shadows, friendly type, springy micro-interactions. Works for food, kids, beauty and community products. Risk is looking like a template, so keep one distinctive element.

- Make the offer and the next step clear in three seconds on the opening screen. One subject or typographic idea dominates, words grouped, at most one short paragraph before the action.
- Study two or three strong peers past the opening screen and on a phone. Borrow a relationship, spacing rhythm, type contrast, how they handle a price, then close them and build from the brief. Never rebuild a peer pixel for pixel.
- Critique the biggest issue first when reviewing. One structural fix beats ten cosmetic ones.
- Skip the routine tells: decorative rules, invented marks, repeated giant names, eyebrow labels, numbered markers with no sequence, card trios, badges and glow.

## Product page that shows the work

For a tool, app or agent landing page, structure the page as evidence, not adjectives. Inspiration: Freefall (https://freefall.run/), principles only. Build the subject's own identity, mascot, images and words.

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

## DESIGN.md as the brief

When a project will live past one page, or the user points at a reference site, write or read a `DESIGN.md` before coding. It is the design system in plain text an agent can follow across sessions.

- Structure: visual theme and atmosphere in two or three sentences, color palette with roles (background, surface, text, accent, danger), typography rules (families, scale, weights, line height), component styling (buttons, cards, inputs, radius, shadows), layout principles (spacing scale, container widths, breakpoints), and motion rules.
- Extracting from a reference: name the atmosphere first, then map colors to roles, then geometry and depth. Record values, not vibes. A hex with a role beats "nice blue".
- Use it as a brief, not a skin. Borrow the discipline, spacing scale, hierarchy, restraint. Do not copy another brand identity onto the user's page, and update the file when the design decision changes so the next session inherits the truth.
- Library starting points are in the Refero Styles entry below. Adapt the system to the subject before building anything.

## Image to code

When the user sends a screenshot, mockup or reference image and wants it built:

- Read the image in layers before writing code: layout grid and proportions, type sizes and weights relative to each other, color roles, spacing rhythm, then components. Note what is content and what is chrome.
- Rebuild structure with semantic HTML and the page system, not absolute positioned copies of pixels. The result must survive real text lengths and a 360px phone, which the image never shows.
- Match relationships, not exact pixels: heading roughly three times body size, card padding consistent, accent used in the same places. Chasing pixel equality wastes time and breaks on real content.
- Replace demo text and images with the user's real content early, then compare side by side. Differences that remain should be deliberate improvements, named to the user, not accidents.
- Never lift copyrighted artwork, logos or photos out of a reference image. Rebuild the layout, use licensed or original assets.

## Audit against web design guidelines

Before calling a page done, audit it like the Vercel web interface guidelines. Report findings terse, file and line when reviewing code, biggest issue first.

- Accessibility: semantic elements, labels on every input, alt text that says what the image shows, focus visible, contrast at least 4.5 to 1 for body text, keyboard reaches everything, no hover only actions.
- Forms: correct input types and autocomplete, errors next to the field in words, submit does not lose typed data, required marked in text not color alone.
- Animation: transform and opacity only, 150ms to 450ms for UI, reduced motion path, no animation blocking input, interruptible where possible.
- Typography and content: sentence case, no widows in headings when avoidable, long words wrap, numbers use tabular figures in tables and prices, dates and currency formatted for the locale.
- Images and performance: dimensions reserved, responsive sizes, lazy below the fold, no layout shift, fonts subset, nothing heavy that only decorates.
- Navigation and state: URL reflects meaningful state, back button works, current page marked, loading and empty and error states designed, not blank.
- Touch and layout: targets at least 44px, safe areas respected, no horizontal scroll, both system themes checked, dark and light, never forced light on a dark phone, theming through variables not scattered hex values.
- Forms and recovery, concrete: never block paste into any field, including codes and passwords; spellcheck off on codes, emails and usernames; on submit error, focus the first invalid field and keep every typed value; warn before losing unsaved changes on navigation or close; destructive actions offer undo where possible instead of a confirm dialog, and confirm with the amount/object restated where undo is impossible.
- Lists and media, concrete: virtualize or content-visibility lists past roughly fifty rows; no layout reads inside render or scroll handlers; video instead of GIF, with poster and still fallback; autoplay longer than five seconds gets a visible pause control and starts paused under reduced motion; dates, numbers and currency through locale formatting; brand names and codes marked not to translate; curly quotes and proper ellipsis in finished copy.
- Feedback ladder: pressed state first, then inline status near the affected content, then toast with undo, then alert only for critical or destructive choices, with verb buttons, never Yes/No. A modal for routine status and a toast as the only error are both wrong rungs.
- Anti-patterns to flag on sight: div buttons, placeholder as label, disabled submit with no reason, toast as the only error, carousel hiding the main content, modal for a simple confirm, a success check shown before the real result arrives, a hold or slide confirm with no keyboard path, an error shown by shake or color alone with no words, a copied action with no visible confirmation, a confirm gesture spent on a routine reversible action, a skeleton on every region including instant local content and button actions, a skeleton blinking on a sub-300ms wait, a refetch collapsing previous data into a skeleton, and a skeleton with no timed fallback that can stay forever, a card inside a card, gradient text, the purple AI gradient, centered hero plus three identical cards by default, one radius everywhere, non-concentric nested corners, a custom cursor or trail, particle/meteor/shader backgrounds, a spinning globe or icon cloud with invented data, dock magnification on touch, a decorative preloader, autoplay sound, scroll hijacking, an auto-advancing carousel, content reachable only on hover, liquid glass as default material, a shape-library costume, and vendored kits or collections pasted whole, a progress fill or percentage teleporting in fixed steps instead of interpolating fluidly between confirmed values, a popover/menu/dropdown/tooltip clipped by an overflow-hidden stage or leaving the viewport when open, pointer capture taken on pointerdown killing child clicks, a [hidden] element shown by a class display rule, focus() scrolling the page behind the sticky bar, an empty status line pushing layout when text arrives, a scrim that lightens in dark theme, blind-percentage sheet detents cutting buttons in half, and a closed-page audit offered as proof of open states, a small or far primary action the thumb must hunt for, a wall of equal choices with no recommended path, a silent wait past roughly 400ms with no feedback, a modal floating over an undimmed busy background, an icon hard-swapping with no morph, and a list hitting its end with a frozen hard stop, delivering a build untested or on code-reading confidence, click proof offered as drag proof, keyboard proof offered as touch proof, screenshots generated but never inspected, and declaring a gesture proven when the tool never simulated that input type.

## Alignment perfection: one grid, shared edges

Alignment is exact, not approximate. A content column pushed left with a large empty side, or edges that almost line up, reads as broken however good the rest looks.

- One shared container/grid for the page. Every section uses the same container, margins, `max-width` and column widths; no section invents its own width, padding or offset. A deliberate full-bleed band still aligns its inner content to the shared container.
- Shared edges inside a section: the section title, intro, list/content, cards and actions share the same left and right edges. An FAQ title and its questions, a heading and its grid, a label and its field start and end on the same lines unless the design system names the exception.
- Center a narrower column. When content is narrower than the page, center it (`margin-inline: auto`) so leftover space splits evenly on both sides. Never leave one orphan empty side. Asymmetry is allowed only when it is deliberate and balanced by real content on the other side, never by accident.
- One baseline and spacing scale: gaps, padding and section rhythm come from the scale, text baselines and control heights line up across columns, and icons, chevrons and trailing values share a right edge.
- Pixel alignment audit before shipping: screenshot every section on desktop and mobile, draw the shared left/right edges through the page, and check title, content and controls against them. Fix the container or token at the source, never nudge one section with a one-off margin.
- Misaligned edges are a failed build in the regression gate below. Do not ship or report done with a left-offset column, an orphan empty side, or section edges that drift.

## Visual QA in a real browser: testing is mandatory, not a favor

Testing after writing is an obligation, never optional and never a favor to the user. A build is not done, ready or verified until the tests below have actually run and passed; confidence from reading the code is not a test. Open the built page in a real browser, with Playwright CLI or the browser tool the agent has, and exercise it the way the user will on their device.

- Exercise every interactive element, not a sample: every button, tab, toggle, menu, dropdown, drawer, dial, palette, accordion, form, toast and gesture on the page gets used, in its open state where it has one, at 360px and 390px and on desktop, in light and in the settled dark theme. Scroll the whole page in both themes, tap controls rapidly and repeatedly, toggle the theme rapidly and let it settle. Console must end at zero errors and the page at zero horizontal overflow; screenshots are inspected, actually looked at, never just generated.
- Proof matches the input type. A drag gesture is proven only by dragging with that input: touch drags with touch input (touch events or pointerType touch), mouse drags with the mouse, keyboard paths with the keyboard. A click is never proof of a drag, and keyboard success is never proof of touch. For a drag-selection pill, record numeric positions at drag start, mid-drag and release, including dragged past both ends, proving the pill followed the finger 1:1, stayed inside both insets, changed selection and panel live, and snapped on release.
- When the tool cannot simulate real touch or a gesture, say plainly what was not proven, use the closest simulation plus code review of the gesture handlers (touch-action, pointer capture, thresholds, scroll competition), and never declare that path proven. The user's device test or screenshot beats a clean local audit every time: believe it, reproduce at that width and theme, fix the cause.
- Fix, then retest the same state that failed, plus a regression spot-check of behavior that worked before. Report bug by bug with proof counts: widths, themes, elements exercised, console errors, overflow. "Tested" with no counts is not a report.

- Screenshot desktop and mobile widths, at minimum 1280px, 390px and 360px, plus tablet when the layout has a middle state. Compare against the plan and any reference image.
- Check the actual pixels for: clipped header, horizontal overflow, overlapping text, images cropped wrong, buttons wrapping badly, empty space where content failed to load, contrast that looked fine in code.
- Interact, do not just load: open the menu, submit the form empty, toggle the theme, scroll the full page, tap every tab and button repeatedly and fast. States break more often than first paint. Watch for the blue tap-highlight flash, a focus box lingering after tap, and two panels' text overlapping mid-transition; none of the three may appear in any frame. Toggle the theme rapidly back and forth and screenshot mid-transition frames: every surface must change color together, same duration, same easing, no delay between header, background, cards and text. Then wait past the transition and screenshot the settled theme, and again after a reload, desktop and mobile, both themes: a page settled half light and half dark, light header and day toggle over a dark body with a black title and white cards, is a failure even when the transition looked synchronized.
- Read the console. Errors and failed requests are findings, even when the page looks fine.
- Test the OPEN state, every overlay, at 360px in the device theme: open every popover, menu, dropdown, tooltip, drawer/sheet, speed dial, command palette, accordion and modal, screenshot each one open and inspect it. Nothing clips at a card edge, leaves the viewport, covers its own close button or hides under the sticky bar. A closed-page audit is not proof; open states are where clipping lives. Add rapid repeated taps on the same controls, concurrent async completions racing (guard with token/parentNode checks so a late completion never writes into a removed or replaced node), and drags re-grabbed mid-flight resuming from the current offset, never teleporting back to the start. Test mouse and touch separately: pointer capture and hover paths break differently per input.
- Fix, re-screenshot the same widths, and only then report. When the user sends a phone screenshot that contradicts a clean local check, believe the screenshot and reproduce at that width.

## Apple-style fluid motion

The bar, adapted from Emil Kowalski's skills and Apple's fluid-interface talks: motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant. If it cannot be interrupted, it is not fluid, however pretty the curve.

### Decide before animating

- Frequency gate first. Actions used 100+ times a day, keyboard shortcuts and command palettes get no animation. Tens of times a day gets almost none. Occasional surfaces (modal, drawer, toast) get standard motion. Rare moments can carry delight.
- Name the purpose: feedback, spatial consistency, state change, explanation, or preventing a jarring swap. "Looks cool" on a frequent action means cut it.
- UI motion stays under 300ms: press feedback 100-160ms, tooltips and small popovers 125-200ms, dropdowns 150-250ms, modals and drawers up to 500ms. A 180ms dropdown feels faster than a 400ms one.
- Easing: entering or exiting uses strong ease-out `cubic-bezier(0.23, 1, 0.32, 1)`, moving on screen uses ease-in-out `cubic-bezier(0.77, 0, 0.175, 1)`, sheets use `cubic-bezier(0.32, 0.72, 0, 1)`, constant motion uses linear. Never ease-in for UI, it delays the exact moment the user watches.
- Respond on pointer-down, not release: pressable elements scale to about 0.97 in 100-160ms. Never enter from `scale(0)`, start near 0.95 with opacity. Popovers grow from their trigger, modals stay centered. Exit is usually faster and quieter than enter, along the same path it came from.
- Kill the browser's blue tap flash on every page: `-webkit-tap-highlight-color: transparent` on `html` (inherited by controls), plus `user-select: none` on buttons, tabs and other pressable chrome so a tap never paints a blue selection box. Press feedback is your own scale/color change, never the default highlight.
- Focus ring is keyboard only: style `:focus-visible`, never plain `:focus`, on buttons, tabs and links, so a tap or click leaves no lingering outline or blue box after release. Keep the ring clearly visible for keyboard users, removing it entirely is an accessibility failure.

### Springs, gestures and momentum

- Anything the user can touch (drag, swipe, sheet, drawer) uses a spring, not a fixed duration, because a spring re-targets mid-flight and carries velocity through the reversal instead of hitting a brick wall.
- Think in Apple's two numbers: damping and response. Default UI spring is critically damped, damping 1.0, response 0.3-0.4s, no overshoot. Bounce, damping near 0.8, only when the gesture itself carried momentum, a flick or throw. A menu that faded in must not bounce.
- Track 1:1 during the gesture with Pointer Events, glued to the grab point, feedback continuous, never only at the end. Keep a short position and time history so release velocity is known. Take `setPointerCapture` only after the drag threshold passes, never on pointerdown on a container: capture at pointerdown retargets the click and kills mouse clicks on children inside (buttons in a swipe row, chips in a rail, segments in a tab bar). A press under the threshold stays a plain click/tap on the child. Re-grabbing a moving element resumes from its current rendered offset and velocity, never teleports back to where the last drag started.
- On release, hand the finger's exact velocity to the spring, no seam. Project where momentum would land, deceleration near 0.998 for scroll feel, and snap to the target nearest the projected point, not nearest the release point. A flick throws, it does not drop.
- At boundaries, rubber-band: resistance grows the further past the edge the user drags. A hard stop reads as frozen, soft resistance reads as "nothing more here".
- Interrupt from the presentation value, the live on-screen transform, never the target value. Avoid CSS keyframes for gesture-driven motion, they cannot be grabbed and reversed cleanly. Split 2D motion into independent X and Y springs when velocities differ.
- Spatial consistency: things enter and exit through the same place, anchored to what opened them, hinting in the direction of the gesture. The user should always know where a surface went.
- Translucent material conveys hierarchy only where it helps, a toolbar or sheet over scrolling content, with a bright top edge and an opaque fallback. Blur is expensive on weak phones, so one material layer, never glass on everything. Glass is optional, never the default material: use it only when the user or brand asks for it or the content behind it earns it, and a solid or plain translucent surface is always an acceptable alternative. Sync haptics or sound with the visual moment only where the platform really offers them, never as decoration.
- Type follows size: large display text gets tighter tracking, near -0.02em, body text near 0, with optical sizing where the font supports it.
- Reduced motion replaces slides, springs and parallax with short opacity cross-fades or instant changes, and drops overshoot. Comprehension stays, travel goes.
- Spatial vs effects springs (Material 3 Expressive split, adapted): spatial properties (position, size, shape) may overshoot when the gesture or moment earns it; effects properties (color, opacity) are always critically damped and never bounce, in every register. A color that quivers past its target reads as a bug, not expression.
- Two motion registers: routine (navigation, forms, lists, settings) stays calm and critically damped; expressive is rationed to earned moments (onboarding, completion, the primary action, a rare celebration). Expressive everywhere tires by the third session and breaks the frequency gate above.
- Choreography budget: cast what moves together, what overlaps and what sequences before animating a group. One key moment per transition, secondary elements synced to it, stagger capped so the group settles fast, exits overlap siblings closing the gap instead of leaving a hole, then everything stops. If removing an animation changes nothing the user understands, remove it and list it as rejected.
- Interrupt test: grab, reverse or re-tap every animation halfway. It must retarget from the live on-screen value with no jump, no stuck half-state and no timer from the first run overwriting the second.

### Material by surface, not by effect

| Surface | Material | Rule |
|---|---|---|
| Persistent and scrolling (page, cards, lists, forms) | Solid, from tokens | Never glass, never animated blur |
| Transient light-dismiss (menu, popover, tooltip, sheet) | Solid first; translucency allowed | One layer, opaque fallback, contrast checked |
| Control floating over rich media | Optional glass (item 25) | Only when asked or media earns it, safe blur recipe |
| Whole page | Blur budget | At most one or two backdrop-filter regions, small and static, never animated, solid fallback always |

- Backdrop-filter re-reads everything behind it every frame; on a weak phone it is the most expensive decoration available. Count the regions before shipping; three blurred surfaces is a failed build.
- Elevation is a named ramp, not invented per component: a few steps, shadow offset plus blur (never a zero-offset halo), and in dark mode elevation reads through lighter surface plus hairline stroke more than shadow.

### Fluid everywhere, never abrupt, never nauseating

Every state change the user can see moves smoothly. An element that snaps from closed to open, hidden to shown, or one value to another with zero animation (0ms, a bare `display: none` toggle) reads as broken and cheap, however clean the rest of the page is. Smooth is the default; abrupt needs a reason.

- Cover every state change, not only the hero: accordion and FAQ expand/collapse, menus and dropdowns, modals, drawers and sheets, tooltips and popovers, tabs, toasts, page and route transitions, scroll reveal, hover, press, focus, loading to content, theme switch, list items entering, leaving and reordering, number and progress changes. If it appears, disappears, grows, shrinks or moves, it animates.
- Accordion/FAQ specifically: animate the panel height (grid-template-rows 0fr to 1fr, or measured height) together with opacity, 220ms to 320ms strong ease-out, content fading and sliding a few px as it opens; the plus/chevron icon rotates smoothly to its open state (plus to x, chevron flips) in the same duration, never snapping. Closing is slightly faster than opening. Rapid re-taps reverse from the current height, no jump to full or zero. `aria-expanded` flips immediately even while the panel is still moving.
- Menus, dropdowns and tooltips: fade plus small scale from the trigger (0.95 to 1) and a few px of travel, 125ms to 250ms. Modals and drawers: backdrop fades, panel scales/slides in, 250ms to 450ms, exit faster along the same path. Page transitions: crossfade or shared-element where the platform allows, never a white flash or hard cut between views.
- Scroll reveal: elements fade and rise a short distance once when they enter, staggered lightly within a group, then stay. Reveal is a one-time entrance, not a loop, and content must never stay invisible if the observer or script fails: a timed fallback reveals everything.
- Hover and press: color, shadow and scale ease in 120ms to 200ms, press answers on pointer-down. Nothing changes color instantly on hover.
- Not nauseating: smooth does not mean bouncy, long or everywhere at once. Keep UI motion 120ms to 450ms, overshoot only on small physical controls like the toggle, no strong parallax (the optional few-px single layer in item 40 is the ceiling), no spin or large travel on routine actions, no animation that blocks input or delays the result, no looping decoration competing with content. One memorable motion moment per page; the rest is quiet, fast and consistent. If the user notices the animation more than the content, it is too much.
- Frequency still matters for delight, not for smoothness: actions used 100+ times a day and keyboard-driven surfaces (command palette, shortcuts) get the shortest, plainest transition or none, because waiting on motion there is the annoyance. Occasional surfaces get standard motion, rare moments can carry delight. Even at high frequency, a visible open/close still eases briefly instead of snapping, unless it is keyboard-only.
- Reduced motion: replace travel, scale and height animation with a short opacity crossfade or instant change, keep the state change and the icon's final state. Never remove the content or the affordance, only the movement.

### Loading without lying

- Skeleton is not for everything. Every async wait gets a designed pending state so nothing looks frozen, but the indicator matches the wait. Skeleton everywhere is a failed build: blinking placeholders on fast actions, fake waiting, layout shift when the shape differs, content that was already on screen hidden again, and a fast app made to feel slow.
- Show the shell and everything already known immediately. A blank screen waiting on a fetch reads as broken. Only the not-yet-loaded region is pending, the rest of the page works.
- Match the indicator to what is known. Instant or local work, under roughly 300ms, gets nothing, or keeps the previous content: no skeleton blink. Known layout plus a real wait gets a skeleton placeholder in the exact shape and size of the content. Known progress gets a determinate bar or in-button progress. Unknown, shapeless work gets a small inline spinner with a specific label, not a full-screen blocker. A button action is carried by the button itself, loading to check (item 18), never by a page skeleton. A tab panel gets a skeleton only when its content really loads async and the layout is known; local panels swap instantly, and drag-selection live swaps never flash a skeleton per crossing.
- Do not flash a skeleton for a wait too short to notice, under roughly 300ms show nothing or keep the previous content. A skeleton that blinks is worse than none.
- A skeleton the wrong size is a layout shift with extra steps: same padding, gaps and line-height boxes as the real component, bar height from line-height not font-size, row count from page size or last visit, every line the typical item has. Render the real component in a loading state when possible so the two cannot drift.
- On refetch, filter or sort, keep previous data on screen with a quiet pending indicator instead of collapsing to a skeleton. Replace content progressively as it arrives, visible items first.
- Never fake progress: no bar inching forward to look busy, no stalling at 99%. If the estimate dies, switch to indeterminate. Error and empty states replace the skeleton in the same space, with a retry, so "almost there" never turns into a jump.
- Entrance work starts on entry, not on load: skeletons, counters, bars and reveals below the fold start only when they enter the viewport (IntersectionObserver, once), so the person actually sees the count/reveal instead of arriving at a finished, static number; content is never invisible if the observer fails.
- Progress fill is fluid, never teleporting in steps. Reported progress often arrives in coarse checkpoints (0, 10, 25, 60, 100); the rendered fill interpolates continuously between the last confirmed value and the newest checkpoint at display refresh, via `requestAnimationFrame` or a spring, or a CSS transition on `transform: scaleX` (origin left) whose duration matches the update interval and is never restarted from a stale value. The percentage number counts from the same interpolated value, tabular figures, no layout shift. Interpolating between real checkpoints is honest; inventing progress past the newest confirmed checkpoint is not: when real progress stalls, the fill eases to the checkpoint and waits there, it never creeps to 100 or parks at 99. Indeterminate work gets a continuous sweep, labeled as unknown. Transform and opacity only, never animating `width`/`top`/`left` for a fill, interruptible and reversible from the current rendered value. Reduced motion: fill and number still update to the real value, without sweep or shine. This applies to every fill: publish/upload bars, counters and bars (item 16), hold-to-fill percentage (item 2), stepper progress, and skeleton shimmer continuity.
- Anti-frozen rule: shell and known content appear immediately, only the pending region is pending, and the rest stays interactive. The pending region carries `aria-busy` and a spoken loading status. A skeleton never stays forever: a timed fallback turns a stuck wait into error or empty state with retry, in the same space, and shimmer stops under reduced motion. Screen readers get the status, not the placeholder shapes.
- Optimistic UI only where failure is cheap and reversible, with visible rollback on error.

## Three laws that size the decision

Named laws, applied as rules, not trivia. Check them before polishing motion; a beautiful animation on a tiny far button behind twelve choices that answers after two seconds still fails.

- **Fitts: big and near is fast.** Time to hit a target grows with distance and shrinks with size. The primary action is the largest target in its view, at least 44px and usually taller on phones, placed where the thumb or cursor already is: bottom of the sheet, end of the form, next to the content it acts on, never a small link in the far corner. Screen edges and corners are effectively infinite targets, so sticky bottom bars and edge-anchored actions are fast; destructive actions get the opposite treatment, smaller, farther, separated. Spacing between neighbors is part of the target: two 44px buttons touching are one error waiting.
- **Hick: fewer choices, faster decision.** Decision time grows with the number and complexity of options. Show the few that matter, name a recommended one, and disclose the rest progressively: two plans (monthly, annual) with the recommended marked beat eight equal plans; filters collapse behind one button; a menu past about seven items gets grouping or search. Equal visual weight on every option is the tell: hierarchy is how the design answers "which one" before the person must. Never hide the primary path inside the long list to make the list look complete.
- **Doherty: answer inside roughly 400ms.** Feedback under about 400ms keeps the person in flow; past that they feel the wait and start doubting. Press answers on pointer-down, local state changes land immediately, and anything slower shows its designed pending state at once (button loading, exact skeleton, determinate progress), never silence. Perceived speed is honest speed plus instant acknowledgment: optimistic UI where failure is cheap and reversible with visible rollback, previous data kept on refetch, and no artificial delay added to make work look substantial. A spinner appearing after a silent second is two failures, the wait and the silence.

## Micro-interactions the AI only does when asked

Working snippets in examples/micro-interacoes.html: the ten below, plus thirty-one component, button and pattern examples in the same file (41 live examples in total), all theme-token driven in light and dark. A button is where a person finds out whether the product is real: every press answers immediately, in state and in words, and the answer is never faked. Loading becomes a check only on real success, a gray button says why it is gray, an error shakes and also speaks, and a confirmation gesture is spent only where money or irreversibility earns it.

11. Fluid accordion: animated height (grid 0fr to 1fr) plus fade plus icon rotating in the same timing, one open at a time, rapid re-tap reverses from the current height with no jump, aria-expanded immediate. Never an abrupt display none snap.
12. Custom dropdown, Apple pull-down/pop-up style: pop-up shows the current value, checkmark on the selected item, grouped items, menu growing from the trigger, full keyboard (arrows, Home, End, Esc, Enter) with focus returned to the trigger. Native select on a designed page is a failed build.
13. Single bar: brand, section navigation and theme in one top bar. Header plus a second stacked bar is a failed build, merge them or use a bottom bar on mobile.
14. Elastic sky/night theme toggle with persistence: explicit choice beats the system, saved in localStorage with cookie fallback, read before first paint so reopening never flashes the wrong theme, label and aria-checked always agreeing with the settled page. The page swaps theme in one frame, only the toggle animates, so no section settles half light half dark.
15. Tabs with skeleton panels: exactly one panel visible at any frame, skeleton in the exact shape of the panel content only when that panel really loads async with known layout (local panels swap instantly, no skeleton), rapid taps land on the last tab because stale timers are cancelled by token. Hold-and-drag on the segmented/tab bar is drag-selection (item 4): the pill follows the pointer, the panel changes live as the pill passes each button, and release only snaps the pill into place. It never drag-scrolls the whole bar.
16. Counters and bars: animate on entering the viewport and settle on the final value, final value already in the HTML so no-script and reduced motion still show the real number, timed fallback so content never waits invisible. Number and bar share one interpolated value per frame; bars fill by `scaleX`, never stepped `width` jumps.
17. Drag-to-scroll overflow rail with Apple-like scrollbar: only a rail that actually overflows (section nav, chip row, carousel, card rail, wide table/code) drag-scrolls with hold-and-drag mouse, 1:1 glued, momentum on release, click-vs-drag threshold so a drag never activates the item under the release point, grab/grabbing cursor, edge fade showing overflow. Segmented controls and tab bars are not drag-scroll rails: dragging there is drag-selection, the pill follows the pointer, the panel changes live as it passes each segment, and release snaps (item 4). Page and inner scroll areas get the thin overlay themed scrollbar, never the default thick gray bar. Full rules in the drag-selection vs drag-scroll section below.
18. Loading to check, in the button: the primary button itself carries the wait, spinner plus in-progress verb, then a drawn check and the done word with one small success pulse, same box, no layout shift. The check appears only when the real operation succeeds, never on a timer that guesses; failure replaces it with the error and a retry in the same place. Full spec below.
19. Slide to confirm: a thumb dragged across a track confirms a consequential step like check-in or paying. Past roughly 85% it completes, before that it springs back and nothing happens. Keyboard path required, it is never the only way. Full spec below.
20. Shake on error, with words: a wrong code shakes the field group once, short and small, and the error is also written next to it and announced. Shake or red alone is a failed error state. Full spec below.
21. Copied for one second: copy actions flip the button to a check plus "Copied" for about one second, then return. Announced politely, and a failed copy says so instead of pretending. Full spec below.
22. Disabled button that explains itself: a gray submit is never a dead end. It stays reachable, and tapping, focusing or hovering it names the first missing thing and moves attention to that field. Full spec below.
23. Speed-dial actions: one round add button opens two to four labeled actions stacked above it, backdrop dims, the plus rotates into a close mark. More than four actions is a menu or a sheet, not a dial. Full spec below.
24. Button grows into the next screen: the tapped card or button expands into the detail view it opens, shared element, same image and title carried across, back reverses along the same path. Full spec below.
25. Optional glass play button over media: only when the user or brand asks for glass, or the media behind it earns it, never as a default. A premium translucent control floating over video or a photo, built with backdrop blur and saturation, a light border and an inner highlight, press morph included. No fragile refraction or distortion recipe. Full spec below.
26. Toast stack with undo: short stacked notices that speak, pause on hover/focus, and offer undo instead of a confirm dialog wherever the action can be taken back. Full spec below.
27. Mobile drawer/sheet with detents: the phone modal, rising from the bottom, stopping at named heights, closable without the gesture. Full spec below.
28. FLIP list plus optimistic rollback: items glide to their new places on reorder/filter/delete; optimistic changes show at once and visibly revert with a spoken error if the server refuses. Full spec below.
29. View Transitions: list becomes detail and theme swaps with continuity where supported, plain navigation where not, off under reduced motion. Full spec below.
30. Animated state icons: play becomes pause, menu becomes close, check draws, bell rings once, copy icon swaps through a short blur; the label changes with the glyph. Full spec below.
31. Command palette and honest tooltip: palette only for apps, docs and tool sites; tooltip explains, never stores the only copy of essential information. Full spec below.
32. Swipe actions with a visible equivalent: row swipe reveals archive/delete, and the same actions exist as visible buttons for keyboard, touch and assistive tech. Full spec below.
33. Directional tabs: panel slides from the side the chosen tab lives on, height settles without jump, full tabs keyboard pattern kept. Full spec below.
34. Real stepper: named steps, current step announced, validation per step, error returns to the step that owns it, progress is real. Full spec below.
35. Empty state with an exit: designed emptiness that says what is missing and offers the next action, never a blank region. Full spec below.
36. Upload dropzone: drag target lights up, choose-file button always present, real progress, per-file error in words. Full spec below.
37. OTP boxes: segmented code entry that advances, accepts a pasted whole code, and keeps one real accessible field semantics. Full spec below.
38. Contained reveal, bento and static noise: title/image reveal once and fast, bento as layout not six animations, subtle static grain or dot pattern instead of animated backgrounds. Full spec below.
39. Optional spotlight, border beam and logo marquee: one shine moment per screen, desktop hover declared, marquee pausable and still under reduced motion. Full spec below.
40. Optional rare moments: confetti for a real milestone only, pull-to-refresh in feeds only, dynamic-island status only for real live status, stacked cards three to five, parallax of a few px on one layer. Full spec below.
41. Fitts, Hick and Doherty in one view: a large near primary target, two choices with one recommended instead of a wall of plans, and an answer inside roughly 400ms with instant acknowledgment. Full spec in the three-laws section above.

General rules for all of these:

- Animate transform and opacity. Avoid animating width, height, top and left when a transform can do the same job, because layout animation janks on weak phones.
- Keep most of these between 150ms and 450ms. Confirmation holds are the exception and run longer on purpose.
- Use one easing family per page. A spring feel can come from cubic-bezier(0.34, 1.56, 0.64, 1) for small overshoot, or from a real spring in JS when velocity matters.
- Every animation needs a prefers-reduced-motion path. Reduce to a short fade or an instant state change, and never remove the state change itself.
- Keyboard and touch must reach the same result as the mouse. Hover only effects need a focus and tap equivalent.
- Do not stack all of these on one screen. Pick the two or three that answer real actions on that page. Motion that answers an action shows what changed. Decoration that moves on its own gets cut.
- Test on a mid phone at 360px wide. If it drops frames there, simplify before shipping.
- State is spoken, not only shown. Loading, success, error and copied states change the visible label and are announced with `aria-live` (polite for success and copied, assertive or `role="alert"` only for errors that block). Color, shake, a check glyph or a vibration never carry the result alone.
- Confirmation gestures are rationed. Hold-to-confirm and slide-to-confirm are for money leaving, irreversible deletion and similarly consequential steps, never for routine reversible actions like saving a draft, liking or navigating. Spending friction everywhere teaches people to push through it where it matters.
- Haptics are seasoning. A short vibration (`navigator.vibrate(10)` or the platform equivalent) may land exactly on the visual moment, a like popping, a confirm completing, only where the platform really supports it, never as the sole feedback, and never on error loops or routine taps. If support is unknown, the visual state must already be complete without it.
- Glass is optional. The glass or liquid-glass look (item 25) is never required and never the default: reach for it only when the user or brand asks, or rich content behind the control earns it. The safe recipe is blur, saturation, light border and inner highlight, with no fragile refraction or distortion recipe, and a solid or plain translucent control is always acceptable. Skipping glass is never a failed build.
- Open overlays are contained, always. A popover, menu, dropdown or tooltip inside a stage/card with `overflow: hidden` gets clipped at the card edge: the stage must not clip, each demo/element clips itself, and the overlay is contained in the viewport with `max-width`/`max-height` in `dvh`, flips up (or becomes a sheet) when there is no room below, scrolls internally when the menu is long, and the open card raises its z-index above neighbors. Test it open at 360px, not closed.
- `[hidden]` must actually hide. A class `display` rule beats the UA `[hidden]` style, so ship a global `[hidden]{display:none!important}` (or equivalent) and test hidden states are truly hidden in computed style, not just in markup.
- Focus never jumps the page. Programmatic focus uses `preventScroll` plus a deliberate ensure-visible step, so opening a sheet/menu does not scroll content behind the sticky bar; anchors get `scroll-padding-top` (bar height plus safe-area) on the scroller.
- Reserve the status line. Empty status/error text keeps its line height reserved (`min-height`), so the message arriving shifts layout by ~0, measured, not eyeballed. Same for counts, badges and inline reasons.
- Optional means optional, with a named motive: spotlight, border beam, marquee, confetti, pull-to-refresh, dynamic-island status, stacked cards, small parallax, drag-to-reorder and glass each need a reason on that screen, at most one shine moment per screen, and skipping any of them never fails a build. Hover-only optional effects declare desktop-only and keep a complete touch/keyboard page without them.
- Rejected as defaults, do not ship: custom cursor or trail, particles/meteors/shader backgrounds, spinning globe or icon cloud, dock magnification or tilt grids on touch, decorative preloader, autoplay sound, scroll hijacking, auto-advancing carousel, hover-only content, liquid glass as default, shape-library costumes, sparse desktop-tool styling on consumer mobile, and vendoring any kit, collection, CSV or binary whole. Merge principles adapted, with credit, or leave them out.
- Every gesture has a visible alternative: swipe, drag-reorder, pull-to-refresh, long-press and sheet drag never are the only path; buttons, menus and keyboard reach the same result, and system gestures (back, edge swipe, page scroll) are never repurposed.
- A modal dims the world behind it. Sheet, dialog, dial and palette open over a scrim (dedicated `--scrim` token, dark in both themes) that de-emphasizes the background so the eye lands on the one task; the background is inert while modal, focus is trapped only while truly modal and returns to the trigger, and tapping the scrim, Escape or a visible close all dismiss. A dialog floating over a fully lit busy page, competing with it, is a failed modal. Non-modal popovers dim nothing; they are light-dismiss and the page stays alive.
- A list end stretches, it does not freeze. Scrolling or dragging past the end of a list, rail or sheet meets growing rubber-band resistance and the content stretches a few px past the edge, then springs back on release, so "nothing more here" is felt, not guessed. The stretch is contained: it never reveals blank page, never pushes layout, never triggers refresh or navigation by itself, and re-grabbing resumes from the current offset. A hard frozen stop at the end reads as a bug; endless stretch reads as broken. Reduced motion: resistance without travel, the end simply stops.
- Never fake the result. No success check, copied label, paid state or progress percentage before the real operation confirms it. A demo may simulate, labeled as an example next to the demo; a product may not.

### 1. Elastic toggle, squash and stretch

- Use for switches and small toggles where the state flip should feel physical.
- The knob stretches along the travel direction while moving, then settles round at the end. Track color changes with the same timing.
- Implement with a button role switch and aria-checked. Animate knob translateX plus scaleX 1.35 mid travel, back to 1. Duration 280ms to 360ms, overshoot easing.
- The spring kick is small: the knob overshoots its resting spot by a few px and settles, like a light switch with a spring inside. State reads beyond color, knob position plus the named thing nearby (room, setting) and, where it helps, a word or icon for on and off. A row of switches keeps one track size and one alignment; only the state differs.
- Reduced motion: knob jumps, color still changes.

### 2. Hold to confirm, hold to delete fill

- Use for destructive or money actions that are too easy to tap by accident, like delete or paying. It replaces a confirm dialog when the action is reversible or low stakes. Keep a dialog, with the amount and recipient restated, for irreversible high stakes actions. Never spend it on routine reversible actions.
- A fill sweeps across the button while pressed, with the percentage or remaining time readable in the label while it fills, so the person sees exactly how close the point of no return is. The button says what holding does and for how long, in or under the label: hold to pay, hold for 1.5s. Release early and the fill drains back, nothing happens, no partial charge, no penalty state. Full fill triggers the action once, then the button becomes its result state, paid, deleted, with a check, and cannot fire again.
- Implement with pointerdown and pointerup plus requestAnimationFrame on a scaleX fill, percentage text updated from the same interpolated progress value every frame, so fill and number move fluidly together and never teleport in steps. Hold time 900ms to 1400ms for delete, about 1500ms when money leaves. Pointer capture so a finger sliding slightly does not cancel; pointercancel drains like a release. Announce with an aria-label that says hold to pay and the amount, completion announced politely. Keyboard path is mandatory: holding Enter or Space fills the same way with a keydown repeat guard, and an equivalent plain confirm button or dialog exists for people who cannot hold.
- A long press must not summon the system context menu or callout: `contextmenu` prevented on the control, `-webkit-touch-callout: none`, selection off. Re-pressing after a release resumes from the current fill value (or drains fully first, one deliberate choice), never teleports. Rapid repeated presses and a completion timer racing a re-press are guarded so the action fires once.
- Reduced motion: keep the hold time and the fill, remove any shake or scale. The fill is information, not decoration, so it stays.

### 3. Magnetic button

- Use on one primary call to action on a landing page, desktop only. Never on form submit buttons inside a task flow, and never on touch, where there is no cursor to attract.
- The button translates a fraction of the cursor offset inside a generous hit area, then springs back on leave. Cap movement at 6px to 10px so the label stays readable and clickable.
- Implement with pointermove on a wrapper, transform translate at 0.25 of offset, transition transform 200ms ease-out, reset on pointerleave. Disable under hover none media and reduced motion.
- Do not let the button run away from keyboard focus. Focus ring stays put.

### 4. Sliding tabs indicator with drag-selection

- Use for segmented controls and tab bars, like Day, Week, Month, Year. All segments fit and stay visible; this control selects one of a few closely related options, it is not an overflow rail.
- Scope is every instance on the page, not the one in the hero or demo. Before delivering, inventory every segmented control, tab bar, section nav with an active pill or indicator, filter pill group, toggle group and pagination pill on the page (header, sticky bars, cards, modals, footer, mobile menu included), and classify each one by what it controls, not by its shape: an in-page segmented/tab control with panels gets drag-selection with live panel change; header/site navigation (links to pages or sections, with a current-page marker) is not a tab bar and follows the nav precedence rule in the drag-selection vs drag-scroll section (fits = drag-select with navigation only on release/snap, overflows = drag-scroll with a static marker); a rail that overflows gets drag-scroll instead (next section); a plain link list with no selection state gets no fake pill, and a current-page pill alone does not turn a link list into a segmented control. Every drag-selection instance runs the same shared component/helper, one implementation parameterized per instance, never one-off copies that drift in clamp, threshold or snap. Drag-selection on the hero/demo instance while another instance on the same page only clicks is a failed build.
- The active pill slides to the new tab. The leading edge arrives first and the trailing edge catches up, which gives the stretch. Simple version slides a pill with transform and width from measured tab boxes.
- Hold-and-drag is drag-selection, never drag-scroll: press and drag horizontally and only the selection pill moves, following the pointer 1:1 (edge-clamped fully inside the track, see the containment rule below, width morphing to the segment under the pointer). The segmented/tab bar itself does not translate, does not scroll, and its labels do not move. Dragging the whole bar sideways is a failed build.
- Selection and panel change live during the drag, not on release, like Kore's official segmented control (Chat, Dev, Agentes, Canvas, Cérebro, Dot Studio, Jornada): each time the pill's center crosses into a new segment, that segment becomes selected at once (`aria-selected`, roving tabindex, weight or color) and its panel replaces the previous one under the finger, so dragging across three segments shows each panel in turn. Release only snaps the pill's geometry, with a spring, into the segment nearest the projected landing point (pointer position plus a capped slice of release velocity); if that snap target differs from the last live selection, selection and panel follow it on release too. Dragging back across a segment changes the panel back live, so ending where you started restores the original panel. `pointercancel` reverts pill, selection and panel to the pre-drag segment. For async panels, each live crossing starts that panel's load and cancels stale ones by token, so a fast drag settles on the last segment crossed and no earlier panel overwrites it; local content swaps instantly with no skeleton flash per crossing.
- Click and keyboard are preserved exactly: a press under the 4-6px threshold is a click/tap and selects the tapped segment; above it, the click fired at drag end is suppressed once in the capture phase so the release point does not double-select. Arrow keys (and Home/End) move focus and selection with roving tabindex, exactly as without drag. Drag-selection is an added pointer path, never a replacement.
- Pointer Events with `setPointerCapture` on the control, for mouse, pen and touch alike; `touch-action: pan-y` so a horizontal drag selects while a vertical swipe still scrolls the page. No text selection, no native drag ghost, no blue tap flash while dragging. Cursor is grab over the control and grabbing while the pill is held, if a cursor is shown at all.
- If the segments do not fit, do not turn the segmented control into a drag-scroll strip. Shorten labels, drop to fewer segments, or change the pattern. That is different from header/site nav: a nav that overflows at the current width becomes a drag-scroll rail, and its current-page pill becomes a static marker attached to its link inside the scrolling content, not a draggable selection (see the nav precedence rule below).
- Containment is a hard invariant on BOTH sides, Apple-style: the pill sits inside the track with the track's inset padding on the left AND the right (typically 2px to 4px, the same inset as at rest), and neither edge ever crosses its inset, at any frame. With track width `W`, inset `p` and the pill's current rendered width `w`: `p <= pillLeft` and `pillLeft + w <= W - p`, always. That holds with the pointer dragged far beyond either end, while the width morphs or stretches wider than the end segment it is approaching, during the release snap and its elastic overshoot into the first or last segment, on click slides, on cancel revert, and on resize mid-drag or mid-snap. A pill sticking out past either container edge for even one frame is a failed build.
- Clamp by the rendered edges, not by the center alone. Clamping the center to the first and last segment centers is not enough: when the pill is morphing or stretching wider than an end segment, a center clamped to that segment's center still pushes one edge past its inset, left at the first segment, right at the last. Recompute the clamp from the current rendered width every frame: center within `[p + w/2, W - p - w/2]`, equivalently `left = clamp(desiredLeft, p, W - p - w)`. If `w` would exceed `W - 2p`, shrink `w` to fit. The clamp lives in the one shared drag-selection helper, so every instance inherits it, and it runs in every code path that writes the pill's transform, width or scale, drag follow, width interpolation, snap spring, click slide, revert and resize handler, clamping the rendered value per frame (spring `onUpdate` or `requestAnimationFrame`), not only the target. An overshoot easing or spring must be capped or clamped so its overshoot never carries either edge past its inset, especially snapping into the first or last segment; reduce the overshoot near the ends if needed. `overflow: hidden` on the track is not the fix, it only clips the evidence and cuts the pill's shadow; containment comes from the clamp.
- Rubber-banding at the ends stays inside: past the first or last segment, resistance may slow the pill's approach to the inset or compress it inward (scaleX below 1 anchored at the inner edge, so the outer edge stays at the inset), never translate any part of it past the inset. The pointer may travel beyond the track; the pill does not.
- Implement by measuring offsetLeft and offsetWidth of the active tab, moving an absolute pill with transform translateX and scaleX, 300ms to 400ms on click and on snap; during the drag the pill tracks the pointer with no transition lag, and live selection updates aria state and panel without re-placing the pill onto the segment box, because that placement is the release snap. On resize, re-measure track, inset and segments and re-clamp immediately, even mid-drag or mid-snap, so a narrower track never leaves the pill outside. Keep roving tabindex and arrow key support from the tabs pattern.
- Tab panels are exclusive, including mid-transition: exactly one panel visible at any frame. Hide the outgoing panel (`hidden` or `display: none`) before or as the incoming one appears, never cross-fade two text panels stacked in the same space, overlapping words during the swap reads as a glitch. If a fade is wanted, fade the single panel's content out fast, swap while invisible, fade in. Rapid repeated taps must land on the last tapped tab with no stuck half-state, so cancel or ignore stale transition timers.
- Reduced motion: pill jumps to the active tab on click and on snap, no lift or overshoot; the pill still follows the pointer during a drag, because that movement is the user's own hand, and the panel still swaps live at each segment crossing, because that is state, not decoration.

### 5. Skeleton to content reveal

- Use only when content loads async, the wait is real, and the layout is known ahead, like cards and lists. Not for instant local content, not for a button action (the button carries it, item 18), not on refetch where previous data stays, and not as the default loading state for every region. Skeleton everywhere is a failed build.
- Gray blocks in the real layout shape, a soft shine passes, then content fades and rises a few pixels in place. Same size before and after, so nothing jumps.
- Implement skeleton blocks with a moving gradient, aria-busy true on the region plus a spoken loading status, then swap to content with opacity and translateY 6px to 0 over 300ms, staggered 40ms per item at most. Error and empty states replace the skeleton in the same space with a retry, and a timed fallback guarantees the skeleton never stays forever.
- Reduced motion: no shine sweep, content appears with a short fade. Screen readers get a loading status, not the skeleton.

### 6. Button morphs into progress, publish morph

- Use for publish, upload and save actions that take a second or more.
- The button shrinks into a progress bar, fills with real progress when available, then morphs back with a done state. Never fake progress past the real state. If progress is unknown, use an indeterminate sweep and say so in text.
- The fill is fluid/smooth, never teleporting 0 to 10 to 20 in visible steps. Real checkpoints may arrive coarse; render interpolates continuously between confirmed values at display refresh (`requestAnimationFrame`/spring, or a `scaleX` transition matched to the update interval, never restarted stale), percentage counting from the same interpolated value with tabular figures. Smoothing between checkpoints is honest, passing the newest confirmed checkpoint is faking: on a stall the fill eases to the checkpoint and waits, never creeps to 100 or parks at 99. A `setInterval` that adds a fixed chunk (p += 10) straight into the fill or label is a failed build.
- Implement by crossfading button and bar in the same box to avoid layout shift, fill as `transform: scaleX` origin left, transform/opacity only, never animating `width`/`top`/`left`. Interruptible and reversible from the current rendered value. Keep the label accessible with aria-live polite for done and error.
- The short form is loading to check (item 18): when the wait is brief and progress is unknowable, the button keeps its box, shows a spinner with the in-progress verb (Reserving, Sending), then a check that draws itself plus the done word (Reserved, Sent) for about a second before the next step. The check waits for the real response; a timer that shows success while the request may still fail is a failed build. On failure the same box shows the error in words and becomes the retry.
- Reduced motion: swap states with fades, fill and progress text still update to the real value without sweep or shine, check appears without drawing.

### 7. Menu that grows from its button, origin menu

- Use for overflow menus, context menus and small popovers.
- The menu scales up from the corner nearest the button that opened it, so the eye follows where it came from. Transform origin sits at that corner.
- Implement scale 0.9 to 1 plus opacity, 160ms to 220ms ease-out, transform-origin set from menu placement. Return focus to the button on close, close on Escape and outside click. Contained when open: `max-width: calc(100vw - 32px)`, `max-height` in `dvh` with internal scroll for long menus, flips above the trigger when there is no room below, never clipped by an overflow-hidden card/stage ancestor, open card z-index raised. Same containment for dropdowns and tooltips; a tooltip at a screen edge shifts inside instead of leaving the viewport, and its text wraps within a max-width instead of one nowrap line off-screen.
- Reduced motion: fade only, same focus behavior.

### 8. Expanding search

- Use in headers where search matters but space is tight.
- The magnifier button slides open into a field. Icon stays anchored, field grows, focus lands in the input, closing returns focus to the button.
- Implement width transition on the field wrapper or a scaleX reveal with the input fading in. Width animation is acceptable here because the header reflows once, but keep it 250ms to 350ms. Label the input for screen readers even when the placeholder is the only visible text.
- Reduced motion: field appears open, focus still moves.

### 9. Slider tooltip with weight, physics balloon

- Use on sliders where the value matters while dragging, like volume, price and size.
- The value balloon lags behind the thumb, tilts with drag velocity, then settles upright. Fast drag, more tilt. Slow drag, almost none.
- Implement in JS with a simple spring. Track thumb x, balloon x follows with stiffness and damping, rotation from velocity clamped to about 18 degrees. Update the value text every frame, aria-valuetext on the slider for assistive tech. The balloon is contained at both extremes: its center clamps so the whole bubble stays inside the track/card at min and max, measured with its real width, not assumed.
- Reduced motion: balloon sits above the thumb with no lag or tilt.

### 10. Liquid fill like, heart fill

- Use for like and favorite buttons where a small celebration fits the product. Not in dense professional tools.
- The heart fills from the bottom like liquid, surface wobbles once, then stops, with one pop, scale 1 to about 1.25 to 1, landing as the fill completes. Fill level, wobble and pop sell the effect, so keep it under 600ms total. The count beside it increments in the same moment, tabular figures so digits do not shift the row, and unliking reverses fill, pop and count. A tiny vibration may land on the pop where supported, never as the only feedback.
- Implement with an SVG heart, a clipped rect or path for the fill rising, plus the scale bounce. Toggle aria-pressed, label names the action and count, and keep the filled state visible without animation.
- Reduced motion: heart fills instantly, no wobble, no pop, count still updates.

### 18. Loading to check, in the button

- Use for a primary action with a real wait: reserve, send, confirm, save. The button is the status, no separate spinner floating elsewhere while the button looks idle.
- Sequence, same box, no layout shift: idle label, on press it answers on pointer-down, then spinner plus in-progress verb (Reserving), button disabled against double submit while keeping its label readable, then on real success a check that draws itself in about 300ms plus the done word (Reserved), held about a second, then the next step or back to idle. The check is earned by the response, never shown by a hopeful timer; if the request fails, the box shows the error in words and offers retry, it never flashes success first.
- A wait under roughly 300ms shows no spinner at all, the result lands directly; a spinner that blinks is worse than none. Known progress uses item 6 instead. Announce done and error with aria-live; the spinner is decorative to assistive tech, the words carry it.
- On success the button pulses once to confirm: a small scale settle (about 1.04 back to 1 over roughly 250ms) landing with the drawn check and the done word, in the success color. One pulse, earned by the real result, never looping, never before the response, never on failure. The pulse is punctuation on the words, not the message; the done word and announcement carry it alone.
- Reduced motion: states crossfade, check appears whole, words unchanged, no pulse.

### 19. Slide to confirm

- Use for a consequential step that deserves deliberate travel: check-in, paying, confirming a booking. Not for routine actions, and not as decoration on a form submit.
- A thumb with an arrow sits in a track labeled with the action (Slide to confirm). Dragging moves the thumb 1:1 glued to the pointer, the filled portion of the track grows behind it and the label fades as commitment grows. Past about 85% of the track, or released with forward momentum past roughly 70%, it completes: thumb springs to the end, track becomes the done state with a check and the result word. Released short, it springs back to the start and nothing has happened; there is no half-confirmed state.
- Pointer Events with setPointerCapture, thumb edge-clamped inside the track inset at every frame, touch-action pan-y so vertical page scroll still works, no text selection, no blue tap flash. Keyboard and switch path required: the control is focusable, arrow keys or Enter/Space complete it through an equivalent confirm, and the label says so for assistive tech. A slide with no keyboard path is a failed build.
- Reduced motion: the thumb still follows the hand, because that movement is the user's own; spring-back and completion settle without overshoot.

### 20. Shake on error, with words

- Use when a submitted value is rejected as a unit: a wrong code, a wrong PIN. The field group shakes once, short and small, about 8px side to side over 300ms to 400ms, then rests. Once per rejection, never a loop, never shaking the whole page.
- The shake is punctuation, not the message. The error is written next to the field in words (Wrong code, check and try again), the field gets aria-invalid and aria-describedby pointing at that text, focus stays or returns where the correction happens, and the entered value is handled deliberately: a code clears for re-entry, a form keeps what was typed. Red alone, shake alone, or a toast as the only error are failed builds.
- Reduced motion: no shake; the written error, border change and announcement carry it completely.

### 21. Copied for one second

- Use for copy actions: a code, a link, an install command. The button flips to a check plus Copied, in the success color, for about one second, then returns to its idle label. Same box, no width jump, label swap crossfades or the check draws quickly.
- The icon swaps through a short blur, not a hard cut: copy glyph blurs and fades as the check sharpens in (blur about 4px to 6px at the midpoint, roughly 200ms total), same box, no layout shift. Blur is the bridge between two glyphs that share no strokes; icons that morph geometrically (play to pause, menu to close) morph instead. Reduced motion: instant swap, words unchanged.
- Only on real success: if the clipboard write is rejected, the button says Copy failed and the text stays selectable by hand. Rapid re-taps restart the second cleanly, stale timers cancelled. Announce Copied politely; the visible flip alone leaves screen reader users guessing.
- Reduced motion: label swaps instantly, the one second hold stays, it is reading time, not decoration.

### 22. Disabled button that explains itself

- A gray submit with no explanation is a dead end and a failed build. The button looks disabled, muted surface, muted label, no press scale, but it stays reachable: not removed from the tab order, and tapping, clicking, focusing or hovering it answers with the first missing thing in words, next to the button (Fill in your email to continue), while the missing field is highlighted and, on activation, focus moves to it.
- Implement with aria-disabled="true" instead of the disabled attribute when the explanation must be reachable, guard the submit handler so nothing sends, and link the reason with aria-describedby. As fields are completed the reason updates to the next missing thing, and the moment the form is valid the button becomes fully enabled with its normal press feedback. Validation rules are stated before the attempt where they are knowable, format hints under fields, not only discovered through the gray button.
- The reason names the fix, not the failure: "Add your email" beats "Invalid form". One reason at a time, the first blocking one, in the order the fields appear.

### 23. Speed-dial actions

- Use when one creation action splits into two to four kinds: note, photo, audio. One round add button, bottom corner, thumb reach, safe-area padded. Tapping it rotates the plus into a close mark, dims the page behind with a scrim, and the labeled actions rise above it in a stack, staggered about 30ms apart, each a pill with icon plus word, at least 44px tall.
- Choosing an action closes the dial and starts that flow; tapping the scrim, the close mark or Escape closes without choosing and returns focus to the add button. aria-expanded on the button, actions are real buttons in tab order only while open, hidden from assistive tech while closed. More than four actions, or actions needing descriptions, is a menu, sheet or page, not a dial. The primary creation path is never only inside the dial when one kind dominates; that kind gets its own visible button.
- Reduced motion: actions fade in place, plus still becomes close, scrim still dims.

### 24. Button grows into the next screen

- Use when a card or button opens its own detail: a place into its rooms, a product into its page. The tapped element expands into the next screen, shared element: the same image, title and price travel and grow into their places in the detail view over about 350ms to 450ms, content fades in as it arrives, and back reverses along the same path to the same spot in the list, scroll position intact.
- Implement with the View Transitions API where available, or a FLIP transform from the element's box to the detail box; either way the geometry is measured, not guessed, and text never stretches distorted mid-flight, it crossfades. Where neither is possible, a short crossfade with a small rise is the honest fallback, never a hard cut. Focus moves to the detail heading on arrival and back to the card on return; the URL reflects the detail so back and share work.
- Reduced motion: crossfade only, same focus and URL behavior.

### 25. Optional glass play button over media

- Optional, never default. Use only when the user or brand asks for the glass look, or the content behind the control earns it; otherwise a solid or plain translucent control is always acceptable and skipping glass entirely is fine. When used, it is for a control floating over video or a rich photo: play, mute, expand. The premium look is material, not distortion: a translucent surface with backdrop blur (about 12px to 20px) plus saturation lift, a light hairline border, a bright inner top highlight, a soft shadow, and the glyph in a color that holds contrast over the busiest frame. Press answers with a small morph, scale near 0.94 and the blur or highlight deepening, release springs back.
- Do not build a fragile refraction or liquid-distortion recipe for this: displacement filters and layered SVG warps break across browsers, cost frames on weak phones and distort the glyph. Blur, saturation, border and highlight read as glass and survive real devices. One glass layer on the view, functional controls only, never glass cards over glass; where backdrop-filter is unsupported, an opaque tinted surface with the same border is the fallback, checked for contrast. Label the control in words for assistive tech; a beautiful unlabeled circle is a failed build.
- Reduced motion: press morph drops to a color change, state still obvious.

### 26. Toast stack with undo

- Use for saved, deleted, copied, sent and network-error outcomes. Prefer undo over confirmation: act, announce, offer Desfazer/Undo for a few seconds; confirm dialogs stay for irreversible or money actions.
- Stack at most three, newest nearest the thumb or corner, transform/opacity only, pause the timer on hover and focus, never steal focus, `aria-live` polite (assertive only for blocking errors), dismiss button reachable, and the same outcome also reflected inline where the thing changed. Toast as the only record of an error is a failed build. Toast surface and text keep contrast in both themes (an inverted surface that works in light can vanish in dark; check the settled dark frame). Scrims everywhere use a dedicated `--scrim` token that stays dark in both themes; deriving a scrim from an ink/text token lightens it in dark mode and the dimming disappears.

### 27. Mobile drawer/sheet with detents

- Use on phones for filters, details, actions and short forms instead of a small centered modal. Detents are named stops (peek, half, full) calculated from the content that must stay visible, not blind percentages: at the half detent the title, primary buttons and close are whole, never cut in half; the sheet has a fixed height per detent and content does not leak below or above it. Dragging tracks 1:1 with snap to the nearest detent by projected landing, rubber-band past the ends, re-grab resumes from the current offset. Focus on open uses preventScroll so the page behind does not jump under the sticky bar.
- Close without the gesture always: visible close, scrim tap, Escape, and browser/Android back where the platform allows. Focus moves in on open, is trapped only while truly modal, and returns to the trigger on close. Confirm before discarding unsaved input. Content behind a half detent stays readable context, not decoration.

### 28. FLIP list and optimistic rollback

- Reorder, filter and delete animate from measured old positions to new ones (FLIP: first, last, invert, play) with transform only; siblings close the gap while the leaving item exits, focus never lands on a removed node, long lists virtualize instead of animating hundreds of rows.
- Optimistic UI only where failure is cheap and reversible: show the result at once, and if the server refuses, revert visibly in place, restore the prior value and announce the failure with retry. Optimistic success with no rollback path is faking the result.

### 29. View Transitions, progressive

- Use for list-to-detail continuity, shared image/title, and theme change where the browser supports it; name few elements, keep the rest a short crossfade, focus and URL/title move with the view, back reverses the path.
- No support means plain navigation, never a broken wait. Reduced motion disables the transition entirely. A full-screen snapshot that janks on a weak phone loses to the crossfade; measure before keeping it.

### 30. Animated state icons

- Icons that carry state morph with it: play/pause, menu/close, check draw, bell once, chevron flip, heart fill. Same family, stroke weight matched to adjacent text, optical size aligned, still final state readable without motion.
- The accessible label changes with the state, animation stays under roughly 300ms and never loops for attention. Where two glyphs share no geometry (copy to check, link to copied, eye to eye-off), swap through a short blur crossfade, about 4px to 6px at the midpoint, instead of a hard cut; where they share strokes, morph the strokes. Blur on a whole card or page is decoration; blur as a 200ms bridge between two states of one small icon is the technique.
- Reduced motion: instant swap, label and state unchanged. Animated icons everywhere is noise; two or three stateful places per screen is plenty.

### 31. Command palette and honest tooltip

- Palette only where searching actions/pages is the job: apps, docs, dashboards, tool sites. On a landing or store page it is costume. Opens fast with almost no animation (frequency gate), arrows plus type-ahead, `aria-activedescendant` or roving focus, Escape closes and returns focus, empty results say so, every result is a real destination or action.
- Tooltip explains a control or term; essential information, prices, errors and the only path to an action never live only in a tooltip. Touch and focus get the same content as hover, dismissal is easy, and it never covers the control it explains on a small screen.

### 32. Swipe actions with a visible equivalent

- Row swipe reveals at most two actions per side, tracks 1:1, threshold with resistance, destructive action still confirms or offers undo, and the row springs back cleanly when released short.
- The identical actions exist as visible buttons or a menu on the row, reachable by keyboard and assistive tech, because a hidden gesture excludes people. Swipe as the only way to delete is a failed build.

### 33. Directional tabs

- Panel enters from the direction of the chosen tab relative to the previous one, exits the opposite way, height settles to the new panel without jump, exactly one panel visible at any frame (never two text panels cross-fading stacked).
- This layers on item 4, it does not replace it: drag-selection pill, live panel change, containment clamp, arrows/Home/End and roving tabindex all still hold. Rapid switching lands on the last tab; stale timers are cancelled by token.

### 34. Real stepper

- Steps are named in words, current step announced (`aria-current`), completed steps reachable back, future steps not fake-enabled. Validate per step, errors focus the first invalid field in that step, and submitting from a later step returns to the step that owns the error.
- Progress shown is steps actually completed, never a bar inching forward on a timer. Any stepper progress fill between steps interpolates fluidly by `scaleX` from the current rendered value, never teleporting step to step. On a phone the stepper compresses to current step plus count before it squeezes labels unreadable.

### 35. Empty state with an exit

- Empty, no-results, offline and first-run states are designed in the same space as the content: what is missing in plain words, why if known, and one clear next action (create, clear filters, retry, go back). First-run emptiness teaches the one action that fills it.
- Never a blank region, never invented sample data presented as the user's, and a labeled demo example stays labeled. Skeleton, empty and error replace each other in place without layout jump.

### 36. Upload dropzone

- Drag-over state lights the target and names what can be dropped; a choose-file button is always present for touch and keyboard; accepted types and size limits are stated before choosing, not after failing.
- Progress is the real transfer, per file, rendered fluidly: coarse transfer checkpoints interpolate continuously between confirmed values by `scaleX` at display refresh, percentage from the same value, never stepped jumps and never past the confirmed bytes. With cancel; errors are per file in words with retry; success is announced only after the server confirms. Paste-to-upload where it helps, never block paste anywhere else. Validate type and size before starting and say the limit in words; reset the file input value after each pick so choosing the same file again still fires change.

### 37. OTP boxes

- Segmented digits advance on entry, backspace returns, pasting the whole code fills every box, `autocomplete="one-time-code"` on the field, numeric keyboard on phones, and assistive tech hears one code field with a clear label, not six mysteries.
- Wrong code shakes once with the error written and announced (item 20), attempts remaining stated honestly, resend has a real cooldown shown in words. Never block paste; blocking paste in a code field is a failed build. Boxes are flexible width (`flex: 1 1 0; min-width: 0` with a max) aligned to the grid from 320px to desktop, never fixed pixels that wrap or overflow a 360px card. State color does not leak: a success-colored message reset to error (and back) clears the previous state's color/class, in OTP and every form status.

### 38. Contained reveal, bento, static noise

- Text reveal: title lines rise and fade once, fast, real text in the DOM from the start, never waiting on animation to be readable, blur only on large type and dropped on weak phones. Image reveal: the photo opens through a mask, a clip-path or mask inset easing from a slit or circle to the full frame over roughly 500ms to 800ms while the image itself settles from a slight scale, aspect-ratio reserved so nothing jumps, alt present from the start, and the reveal never delays seeing the photo: a slow mask over content the person came for is a preloader in costume. Mask reveal is for media entering once, not for every card in a list, and it is contained inside its own frame, never clipping neighbors. Reduced motion: photo simply present, no mask travel.
- Bento is a layout for genuinely unequal content, stacking in reading order on phones; six simultaneous animations inside it is a vitrine, not quality. One cell may carry the motion moment, the rest stay quiet.
- Static subtle noise or dot/grid pattern is the cheap anti-plastic texture: small static asset, low opacity, contrast rechecked over it. Animated grain, animated aurora and shader backgrounds are rejected defaults (see general rules).

### 39. Optional spotlight, border beam, logo marquee

- Optional, one shine moment per screen. Spotlight/card glow follows the pointer on desktop only, declared as such, throttled to animation frames, content fully readable with no hover; on touch it simply does not exist and nothing is hidden behind it.
- Border beam orbits one highlighted element that truly needs the eye (featured plan, running task); five beams is a Christmas tree. Pause offscreen and under reduced motion.
- Logo marquee only with real logos the user may show, pause on hover, focus and a visible control, still under reduced motion, duplicated track hidden from assistive tech. Text meant to be read never marquees.

### 40. Optional rare moments

- Confetti: once per real milestone (first publish, goal reached), short, never blocking the next step, off under reduced motion, never on routine clicks. If it fires weekly for the same person, it is too often. One loop at a time: a guard stops rapid re-taps stacking animation loops/canvases, and the canvas cleans up after itself.
- Pull-to-refresh: feeds and lists that genuinely change only, with a visible refresh button too, never hijacking page scroll elsewhere; the pull gesture itself must not scroll the page while it engages (`overscroll-behavior`/touch-action scoped to the feed), and releasing short does nothing. Dynamic-island status: only real live status (timer, upload, order) in a glanceable pill with one action, never a fake notch costume, never covering content.
- Stacked cards: three to five, sticky stack for storytelling steps, reading and focus order stay linear, skip path exists. Parallax: one layer, a few px, transform only, off under reduced motion; strong parallax is the nauseating classic and is rejected. Tilt and lens stay desktop-only curiosities, excluded on touch and never required to read or buy anything.

## Libraries and references

Use these as starting points, not as a parts bin to empty into the page. Search for the one piece the page needs, then adapt it to the user's content, palette and type. A component pasted blind keeps the demo text, the demo colors and the demo weight, and the page reads as a template again.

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
- How: treat the DESIGN.md as a brief, not as a skin to clone. Read it, extract the system, then write the page plan from it in the subject's own materials. Borrow the discipline, spacing scale, type hierarchy, restraint. Do not copy a brand's identity onto the user's page.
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

### Real icons, never placeholders

Icons are real vector artwork from a real set, never emoji, never a unicode symbol standing in for an icon, never a gray box, letter-in-a-circle or hand-drawn wobbly path invented on the spot. An emoji in a nav, button or feature card reads as placeholder and renders differently on every platform; it is a failed build on a designed page.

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
- For each piece taken, record where it came from and its license in the project notes. No license found means rebuild the idea from scratch, not copy the code.
- Adapt before judging. Swap in real content, real colors and real type, then look again. Many components only look good with their demo content.
- Budget the weight. Each animated component brings code and often a motion library. On mobile, test at 360px on a mid phone and cut what drops frames.
- Keep the reduced motion and keyboard paths from the micro-interactions section. Library code often skips both.

## Adapt to every device

Design for the device in the person's hand first, then let the layout grow. A page that only works on the desktop it was built on is not finished. Mobile, tablet and desktop get the same content and the same actions, arranged for the space and the input each one has.

### Start fluid, add breakpoints where the layout breaks

- Build fluid first. Use percentage widths, `minmax()` grids, `flex-wrap` and `max-width` containers so the layout stretches and shrinks without a breakpoint at every size.
- Add a breakpoint where the layout actually breaks, not at a device name. When columns get too narrow to read, when the nav stops fitting, when a card row turns into slivers, that width is the breakpoint.
- As a starting frame, check around 360px to 430px for phones, 768px to 1024px for tablets, and 1280px and up for desktop. Then move the breakpoints to where this page needs them.
- Never hide content on mobile to make it fit. Reorder it, stack it, or put secondary actions behind a clear control. If it matters on desktop, it matters on the phone.
- Tablet is not a big phone or a small desktop. Check both orientations. A two column layout that works in landscape can crush in portrait, and touch targets stay touch sized even when the screen is wide.

### Fluid type and spacing

- Scale type and spacing with `clamp()`, so sizes grow smoothly instead of jumping at breakpoints. Example: `font-size: clamp(1.75rem, 1.2rem + 2.5vw, 3rem)` for a display heading, `padding: clamp(1rem, 4vw, 3rem)` for section padding.
- Set a floor and a ceiling on every fluid size. Body text never goes below 16px on mobile, which also stops iOS from zooming into form fields. Display type stops growing before it eats the whole desktop screen.
- Keep line length readable at every size, roughly 45 to 75 characters. A paragraph that is fine on desktop and runs edge to edge on a wide monitor needs a `max-width`, not a smaller font.
- Use relative units, `rem` for type and spacing, so the page respects the font size the person set in their system.

### Touch, mouse and keyboard

- Make every touch target at least 44px by 44px, with space between targets so a thumb does not hit two at once. Small text links in a row need padding, not just bigger text.
- Hover is an enhancement, never the only way. Anything revealed on hover must also open on tap and on keyboard focus. Menus, tooltips and card actions included.
- Keep focus visible at every size. A focus ring that gets clipped by a card's `overflow: hidden` is a bug, same as a clipped header.
- Inputs need the right `type` and `inputmode`, so the phone shows the numeric, email or telephone keyboard. Labels stay visible, placeholder text is not a label.

### No horizontal overflow, no clipped header

- The page must never scroll sideways. Check `scrollWidth` against `clientWidth` at 360px and 390px. One wide table, one long unbroken word, one absolutely positioned decoration can push the whole page out.
- Give grids `minmax(0, 1fr)` instead of `1fr` when content can force the track wider than the screen. Long words, URLs and code get `overflow-wrap: anywhere` or their own scroll area.
- Wide tables and code blocks scroll inside their own container with `overflow-x: auto`, or wrap; a contained code scroll shows an edge fade so the overflow reads as intentional. The page itself does not scroll sideways. An overflowing nav rail likewise shows a fade on the edge that still has content; a rail cut flat with no fade reads as broken, not scrollable.
- Fixed and sticky headers must not clip or cover content. Reserve space for the header height, give every anchored section `scroll-margin-top` equal to header height plus breathing room (or `scroll-padding-top` on `html`), and test every anchor jump at 360px with the real font loaded: the section title must land fully below the header, never half-hidden under it. A header that eats the hero or section title on mobile is a failed build, however good the desktop looks.
- Account for the mobile browser chrome. Use `dvh` instead of `vh` for full height sections, so the address bar showing and hiding does not jump the layout.
- Respect safe areas on notched phones. Pad fixed bars and bottom actions with `env(safe-area-inset-bottom)` and friends, so buttons do not sit under the home indicator; the top bar pads `env(safe-area-inset-top)` too, and `scroll-padding-top` includes bar height plus safe-area so anchors and focus land below it.

### Navigation on small screens

- When the desktop nav stops fitting, switch to a real mobile pattern: a menu button that opens a panel, or a bottom bar for the few main actions. Do not shrink the desktop nav until the links are untappable.
- The menu button needs a label a screen reader can read, `aria-expanded` that tracks the panel, and a close path with Escape and a tap outside.
- Keep the primary action reachable without opening the menu. If the page exists to get a tap on one button, that button stays visible on mobile.
- Test the open menu at 360px. It must not overflow sideways, trap scroll badly, or hide its own close button under the header.

### Images and media

- Serve responsive images with `srcset` and `sizes`, so a phone does not download the desktop file. A 2000px hero on a 360px screen is wasted data and a slow first paint.
- Give every image a width and height or an `aspect-ratio`, so the layout does not jump while images load. Layout shift on a weak phone reads as broken.
- Use `object-fit: cover` with a deliberate focal point, `object-position`, so faces and products are not cropped out when the frame changes shape between phone and desktop.
- Lazy load below the fold images with `loading="lazy"`. The hero image loads eager and gets priority. Video gets a poster and never autoplays with sound.
- Icons and logos stay vector, SVG, so they are sharp at every size and weigh almost nothing.

### Performance on a weak phone

- Budget for a mid or weak Android phone on mobile data, not the desktop on fiber. That is the device most visitors use, and the one most visitors have.
- Keep the page light. Compress images, subset fonts to the weights actually used, and cut JavaScript that only decorates. Every library component from the libraries section pays rent here.
- Animate `transform` and `opacity` only, and keep blur, big shadows and backdrop filters rare. They are the first things to drop frames on weak GPUs.
- Respect `prefers-reduced-motion` and `prefers-reduced-data` where the platform exposes them. Less motion and lighter media for people who asked.
- Test with CPU throttling and a slow network profile. If the page is only smooth unthrottled, it is not smooth.
- Frame budget arithmetic: 60Hz leaves about 10ms of own work per frame, 90Hz about 7ms, 120Hz about 4ms. Never hardcode one refresh rate. Animate transform and opacity freely; width, height, top, left and margin force layout and paint every frame; shadow, filter, backdrop-filter, clip-path and border-radius paint. Substitute: pre-painted shadow layer faded by opacity, stacked layers cross-faded for color, child transformed inside an overflow-hidden frame.
- Interaction budget: visible feedback on the next frame after a tap, long tasks over roughly 50ms broken or yielded before non-urgent work, never await an animation before applying the result, heavy measurement kept out of the click handler. Target INP at or under 200ms; test at 4-6x CPU throttle because mid phones run script several times slower than a dev laptop.
- `will-change` is surgical: promote the element about to animate, remove it after; permanent promotion wastes GPU memory (layer cost grows with area and pixel ratio). Bound invalidation with containment on panels/cards, and `content-visibility` with intrinsic size for long lists, never on elements being animated.
- Layout-shift diagnosis: hunt on a slow, no-cache load and after interactions, not only first paint; reserve aspect-ratio and space for entrances, fonts and late content; an opacity-zero element with no reserved space is a shift waiting to happen. Prove the fix with before/after at the same width.
- Library ladder, cheapest first: CSS, then WAAPI/View Transitions, then a motion library's small feature pack, then GSAP for timeline/scroll choreography. Every added kilobyte of motion code pays rent on the weak phone; checkout and conversion surfaces add near zero.

### Respect the system theme, dark and light

- Respect the device theme by default. If the phone is in dark mode, the page opens dark. Never force a white or light page on a dark-mode phone, and never force dark on a light-mode phone, unless the user explicitly asks for one fixed theme.
- Drive both themes from the same variables. Define palette roles once (background, surface, text, muted, border, accent) and give each role a light value and a dark value under `@media (prefers-color-scheme: dark)`. No scattered hard-coded white backgrounds or black text that only work in one theme.
- Dark is designed, not inverted. Use deep tinted neutrals from the subject palette instead of pure black, keep surfaces a step lighter than the background, lower shadow and glow, and recheck accent and muted text contrast on dark. Body text keeps at least 4.5 to 1 in both themes.
- Set `color-scheme: light dark` in CSS and a `theme-color` that follows the chosen theme, updated on toggle and set before first paint from the stored choice, so scrollbars, form controls and browser chrome match the settled page instead of flashing the opposite theme.
- Add a manual toggle when the page is more than a one-screen piece. An explicit user choice overrides the system and must persist across reload and close/reopen; the system preference decides only on first visit or when no stored choice exists, never re-overriding a saved choice on later loads. The toggle writes the new choice immediately on activation, not on unload or after a delay. Label it for screen readers and keep the tap target at least 44px with no blue tap flash.
- Persist the choice with a real storage path, in this order: `localStorage` read and written inside `try/catch` (it throws or is blocked in some sandboxes and private modes), then a cookie fallback, then, if the platform sandbox blocks both, the supported artifact/app state mechanism for that platform. Test the write actually round-trips; a toggle that only flips in-memory state is not persistence. If no storage path works, never silently claim the choice persists: keep the toggle working for the session and report the limit plainly to the user.
- Images, logos and illustrations get checked in both themes. A logo that vanishes on dark, a white box around a transparent image, or a map or embed stuck light are theme bugs, same as clipped text.
- Verify both modes with screenshots at 360px and 390px before calling it done. A page checked only in the builder's theme is half checked. When the user reports the page forced white on their dark phone, believe the screenshot and fix the theme, not their settings.
- Theme switch is atomic and synchronized, one animation for the whole page. Every themed property on every surface (page background, header, nav, hero, cards, panels, text, muted text, borders, shadows, buttons, tabs, footer, toggle track, knob and icons) transitions with the same duration, the same easing and zero delay, driven by one shared token, for example `--theme-duration: 320ms` with one `--theme-easing`. The toggle knob travel uses that same duration, so knob, sun/moon, stars or clouds and page colors move together as a single motion.
- No stagger, ever: no per-element `transition-delay`, no animation-delay on themed surfaces, no JS timers flipping theme classes in steps, and no element snapping instantly while its neighbors fade. A header already white over cards still dark, or text changing after its background, reads as a glitch with delay between the parts, however nice each piece is alone. Audit for it: grep the CSS for every `transition` touching background, color, border or shadow and make them all reference the shared token; elements that had no color transition get the token too.
- Rapid toggling mid-transition reverses smoothly from the current blended values and lands fully in the last chosen theme, never a stuck half-theme. Reduced motion makes the switch instant, but still atomic: everything changes in the same frame.
- QA the switch itself, not only the end states: capture frames mid-transition, near 25%, 50% and 75%, at 390px and 360px, toggling dark to light and light to dark, plus a rapid double toggle. Every frame must show all surfaces at the same blend stage. If any frame shows one part already switched and another lagging, the theme transition is not done.
- Verify the final settled theme, not only the transition. A switch can animate in sync and still settle half light, half dark: light header with the day toggle showing, dark body, black title on the dark background, white cards. A mid-transition screenshot never shows that bug. Only the settled frame does.
- One source of truth for theme: a single `data-theme` attribute or class on the root element, and every surface derives from it through variables. No component keeps its own theme class, state or inline colors. The toggle's `aria-checked` or `aria-pressed` and its sun/moon icon derive from that same value, so the control never announces the opposite of what is on screen.
- Set the initial theme before first paint: a small inline script in the head, before any themed CSS paints, reads the stored choice through the same storage path the toggle writes to, falls back to the system preference only when nothing is stored, and sets the root attribute. No flash of the wrong theme, no flip after hydration, and no reading the choice only in a deferred or framework-mounted effect.
- If `@property` animates the themed variables, register every one of them the same way: same syntax, same inheritance, a valid initial value. Mixing registered and unregistered variables, or one wrong initial value, leaves some surfaces snapped or stuck in the other theme after the transition ends.
- Rapid double toggle and reload never land half-switched: the last toggle wins, no stale timer or `animationend` handler reapplies an earlier theme, the persisted value equals the settled value, and a reload restores exactly that theme on every surface.
- Check contrast in both settled themes: header, title, body text, cards, buttons and muted text, at least 4.5 to 1 each. Black title text surviving onto a dark background is a failed switch, not a styling detail.
- QA the settled state and persistence on desktop and mobile: choose the theme opposite the system preference, wait longer than the full transition, screenshot, reload, screenshot, then close and reopen the page or artifact and screenshot again. The settled theme, the toggle position, its icon and its `aria-checked` or `aria-pressed` must all still show the chosen theme after reload and reopen, with no flash of the system theme on the way in. Repeat in the other direction, at desktop width and at 390px and 360px. If the choice reverts to the system theme at any step, persistence is broken, however well the toggle animates.
- Full-page theme audit, every section, both themes settled. Checking the hero or page top is not a theme check: sections further down are where mixed themes hide. Every section and component color (background, surface, card, nav, text, muted text, border, button, form, footer) comes from the shared theme tokens. No section-specific hardcoded light or dark colors, no one-off white card or black text that only works in one theme; grep for hardcoded colors outside the token definitions and remove or tokenize them.
- Audit the whole page, not a viewport: full-page screenshots on desktop and mobile in both themes, scrolling through every section in each, after the transition has settled. Check contrast at least 4.5 to 1 everywhere, including lower sections, cards, nav, forms and footer, not only the hero. Then rapid-toggle back and forth, reload, and re-check persistence and the full page again in the settled theme.
- A mixed half-light, half-dark page anywhere (dark background with dark unreadable text, a light card or light nav surviving in dark theme, or the reverse) is a failed build. Do not ship it or report it done; fix the token or hardcoded color at the source and re-audit the full page in both themes.

### Verify before calling it done

- This verification is mandatory after every build or fix, not a favor and not skippable when the code looks right. No test run, no done.
- Test at 360px and 390px wide, at a tablet width in both orientations, and on desktop. Screenshot or measure each one. Do not claim mobile works from a desktop resize alone when a real check is possible.
- At each size check: no sideways scroll, header not clipped, nav usable, touch targets at least 44px, text readable without zoom, images not distorted or cropped wrong, primary action reachable.
- Test with the keyboard alone on desktop and with touch alone on mobile. Both paths reach every action.
- When the user sends a screenshot from their phone showing a cut or overflow, believe the screenshot over a clean local check. Reproduce at that width, fix the cause, and verify at that exact width before reporting.

## Controls are designed, never default

Every control on the page is part of the design. A generic browser-default button, a plain sun/moon icon in a gray circle, or a nav row dumped into the title area reads as unfinished, however good the rest looks.

- Design each control from the page system: track, knob, border, shadow, radius, icon and states (rest, hover, press, focus-visible, disabled) all specified, in both themes. If a control could be pasted unchanged into any other site, it is generic, redesign it.
- Theme toggle is an elastic sliding switch, not an icon button: rounded track with inner depth and a subtle theme gradient, knob that squash-and-stretches while travelling (scaleX near 1.35 mid-travel, round again at rest, 280ms to 360ms, overshoot easing), sun/moon glyph inside the knob that rotates or crossfades, small stars or rays in the track that swap with the theme. Press scales to 0.97, no blue tap flash, focus ring keyboard only, target at least 44px, reduced motion drops the stretch and keeps the state change.
- One header bar, never two stacked bars. A main header (brand, primary links, theme, call to action) with a second full-width nav bar stuck directly under it (section links in their own strip) reads as two headers glued together and looks wrong, however tidy each bar is alone. Never ship two stacked horizontal bars at the top of the page.
- Navigation has its own place, never the title area, and that place is inside the one header or merged with it: section nav (history, founders, pricing, features and the like) integrates into the single header bar (links beside the brand, or a compact second row inside the same header surface with no separate bar, border or background), or the header transforms on scroll into one sticky bar carrying brand plus section links with an elastic sliding indicator for the active section. On phones, a bottom bar for the few main actions is the alternative. Cramming section links beside or under the headline breaks hierarchy, and stacking a second bar under the header breaks it just as much.
- If a page genuinely needs both site nav and section nav, merge them into one bar: shrink or drop the less important set on scroll, keep one background, one border, one height rhythm. Two backgrounds, two borders or two sticky strips is a failed header; redesign it into one.
- Nav on mobile: contained horizontal scroll inside the single bar when links do not fit, page itself never scrolls sideways, active link scrolled into view, anchored sections keep `scroll-margin-top` for the one bar's height so titles land fully visible.
- Detail pass before shipping: spacing rhythm, shadow depth, border contrast, icon stroke weight, alignment of every control, hover/press/focus states actually seen in screenshots. Nothing left at browser default, nothing "close enough". Screenshot the controls themselves at 360px and 390px in both themes, not only the page top.

## Choosing, not collecting

- Name the action each animation answers before adding it. If there is no action, it is decoration and probably goes.
- One memorable motion moment per page beats ten small ones competing.
- When the user asks for an animation by name from this list, use the name they used and build that one properly instead of adding generic fades everywhere.

## Apple HIG principles, adapted for the web

Principles summarized in own words from Apple's Human Interface Guidelines (https://developer.apple.com/design/human-interface-guidelines/getting-started), foundations, patterns and components, including pull-down buttons (https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons), menus, buttons, color, typography, materials, motion, accessibility, toggles, segmented controls, tab bars, search fields, sheets, popovers, text fields and dark mode. Credit stays here; no Apple text, artwork, symbols or assets are copied. Apply the judgement to web pages, do not dress a site as iOS.

### Clarity, deference, depth

- Clarity first: text legible at real sizes, icons precise, adornment subtle, one obvious primary action per view. If a control needs a paragraph to explain, redesign the control.
- Deference: chrome serves content. Navigation, toolbars and panels stay quieter than the content they frame; color and weight go to the content and the primary action, not to every border and label.
- Depth with meaning: layers, translucency and shadow show hierarchy and where a surface came from, never decoration. One material layer over scrolling content, opaque fallback, legibility checked over the busiest background it will cross. Glass is optional, never the default, and glass on everything is a failed hierarchy, expensive on weak phones; solid surfaces are always acceptable.

### Color, type, layout foundations

- Semantic color roles, not raw values scattered in components: background levels (primary, secondary, tertiary), label levels (primary to quaternary), separator, link, accent, destructive. Each role gets light, dark and increased-contrast values; a role never changes meaning between screens. The same color never means two things: if accent means interactive, non-interactive text does not wear it.
- Never color alone: state, status and selection also carry shape, icon, checkmark or text, so color-blind readers and grayscale screenshots still parse. Contrast at least 4.5 to 1 for body text in both themes, aim higher for small custom-colored text.
- Type hierarchy from a small set of text styles (large title, title, headline, body, callout, subhead, footnote, caption), one or two families, regular to bold weights, no ultralight body text. Hierarchy survives user text scaling to 200%: layout stacks, columns drop, truncation is the last resort, icons grow with text. Body near 16-17px on phones, minimum sizes respected, thin weights get larger sizes.
- Layout: align to a consistent margin and spacing rhythm, group related controls, separate groups with space or a hairline separator, keep primary content and actions in the thumb and eye path. Hit regions at least 44x44px with real padding between neighbors; spacing between controls matters as much as their size.

### Controls: designed, familiar, one job each

- Buttons: one or two prominent buttons per view, prominence by style not by making one button bigger than its set. Verb labels, familiar icons for familiar actions, press state always, destructive never the primary/default, activity indicator inside the button when the action takes time, label changing to the in-progress verb, then a check and the done word only on real success. A disabled-looking button explains what is missing and stays reachable; hold and slide confirms are reserved for money and irreversible steps and always have a keyboard path.
- Toggles choose between two opposing states of something named nearby; state difference obvious beyond color (fill, knob position, checkmark, icon change). Outside a settings list, a toggle button with a background change reads better than a bare switch. More than two mutually exclusive options is not a toggle: radio group up to about five, segmented control for closely related choices (about five segments on phone, equal widths, text or icons not mixed, noun labels), pop-up/pull-down menu beyond that. Dragging a segmented control moves the selection pill under the pointer, the panel changes live as the pill passes each segment, and release snaps the pill (drag-selection); it never drag-scrolls the whole control.
- Tab bars navigate sections, they never perform actions on the current view; that is a toolbar's job. Keep the bar visible across sections, label every tab (icon plus word), few tabs, no overflow More tab hiding content, badges only for critical new information, never disable or hide a tab because its section is empty; explain the empty state instead. A tab bar with a sliding indicator uses drag-selection like a segmented control (pill follows the pointer, panel changes live as it passes each tab, release snaps); an overflowing row of destinations is nav or chips and drag-scrolls instead.
- Search: placeholder names the scope, results refine as the person types, suggestions and recents before typing, most relevant first, scope filters default broad and refine on demand, clear button in the field. Place search where its scope is obvious: dedicated tab for discovery, inline above the list it filters, toolbar when global.
- Forms and text fields: field size hints at expected input length, persistent label plus placeholder hint (placeholder alone disappears), right keyboard/inputmode, clear button, validation timed to the field (email on blur, username/password live), formatted numbers and currency per locale, tab order logical, prefer choosing from a list over typing when the options are known.
- Feedback: every action answers immediately, press state on pointer-down, acknowledgment inside roughly 400ms (Doherty), progress where work takes time, result stated in words and announced, one small success pulse landing with the check and done word on real success only. A wrong code may shake once, a copy may flip to Copied for a second, a like may pop with a tiny vibration, and in every case the words and state are complete without the motion or the vibration. Motion, sound or haptics never carry essential information alone. Auto-dismissing messages give enough time and an explicit dismiss; warnings that must not be missed are alerts, not toasts or popovers.
- Sheets and popovers: one at a time, never stacked or cascading. A sheet is a brief, focused task with Cancel/Close and Done paired, swipe or drag to dismiss with a grabber when resizable, medium detent for progressive disclosure on phones, full screen for complex flows. A popover holds a small amount of related functionality, points at its trigger, does not cover it, closes on outside tap or selection, saves work on accidental dismissal, animates size changes, and becomes a sheet on compact screens instead of squeezing. Open containment is part of the component: max size in dvh, flip when no room below, internal scroll, never clipped by an overflow-hidden ancestor, verified open at 360px.

### Dropdowns: custom pull-down, never the native select look

The browser's native `<select>` popup, unstyled option list, system highlight bar and mismatched font, breaks any designed page, worst in dark theme where it flashes a light native menu. On a designed page, a dropdown is a custom pull-down/pop-up button built from the page system. Native select is acceptable only in unstyled utility/admin forms where the platform picker is the honest choice, never as the designed control.

- Trigger is a designed button: current value as its label, chevron or up/down glyph that rotates or flips while open, press state, focus-visible ring, at least 44px tall, same radius, border, surface and type as sibling controls. A filter trigger names its scope (All categories) so the closed control still says what it controls.
- Menu grows from the trigger: anchored to it, transform-origin at the trigger edge, fade plus scale 0.95 to 1 and a few px travel, 150ms to 250ms strong ease-out, exit faster along the same path. Material surface from theme tokens with hairline border and soft shadow, legible in both themes, never a native white list on a dark page.
- Items: verb or noun labels that say what happens, important or frequent first, related items grouped with separators, icons only when they clarify and uniformly within a group (all or none), unavailable items dimmed but present, ellipsis when choosing needs more input, destructive items in red text with a confirmation step after choosing.
- Selection state is explicit: checkmark on the current value in a pop-up (mutually exclusive choices), checkmarks on every active attribute in a pull-down, never color alone. Choosing closes the menu and performs the action or sets the value, and the trigger label updates immediately.
- Length discipline: fewer than three items is not a menu, use buttons or a toggle. Long menus get grouping, a submenu only one level deep for a repeated term (Sort by ...), or search inside the menu when the list is genuinely long. Primary actions of the view never hide inside a pull-down; a More/ellipsis menu holds secondary items only, balanced against discoverability.
- Keyboard and touch parity: opens on Enter/Space/arrow keys, arrows move a visible highlight, type-ahead jumps, Enter/Space selects, Escape closes and returns focus to the trigger, outside tap closes without changing the value, highlight follows hover without stealing keyboard position. `aria-haspopup`, `aria-expanded`, `role=menu`/`listbox` and `aria-selected`/`aria-checked` match the visual state at every frame.
- Position never breaks: menu flips above the trigger near the viewport bottom, stays inside 360px width, scrolls internally past a max height with the selected item scrolled into view on open, and never covers its own trigger on desktop. On phones, a long or important choice list may become a bottom sheet with the same items, checkmarks and animation language.

### Best practices digest, page by page

Read the HIG page for the component in front of you before building it; each page's best practices are the checklist. The web-relevant core, summarized:

- **Alerts:** sparingly, only essential and actionable, never merely informative, never on launch, never for common undoable actions. Title says what happened, where and why, no bare "Error", no code numbers alone. Buttons are one or two verb words naming the result (Erase, Convert, Delete), OK only for purely informational, Cancel always titled Cancel and never the default, likely choice trailing/top, Escape cancels. Choices related to an intentional action belong in an action sheet, not an alert.
- **Action sheets:** choices after an intentional action, sparingly, short one-line title, message only if needed, destructive prominent at top, Cancel at bottom, no more than four buttons total, never scrolling.
- **Context menus:** hidden by default, so every item also exists in the main interface. Relevant frequent commands only, few items, consistent everywhere or nowhere, unavailable items hidden (unlike regular menus, where they dim), most-used nearest the reveal point, at most about three groups, destructive last in red, preview shows the actual target, submenus one level.
- **Menus:** verb labels, no articles, unavailable dimmed but menu still opens, ellipsis when more input is needed, icons sparingly and uniform per group, important first, groups with separators, length watched, submenu for a repeated term one level deep, checkmark for attributes in effect, one item to clear all toggled attributes.
- **Pull-down vs pop-up:** pull-down performs a command related to its button and closes; pop-up picks one mutually exclusive value and shows it. Fewer than three items is not a menu. Primary actions never hide in a menu. Destructive menu items are red and confirm after choosing.
- **Buttons:** 44px hit region minimum, primary action large and near the thumb or next step (Fitts), press state always, one or two prominent per view, prominence by style not size alone, verb labels, familiar icons, destructive smaller, farther and never primary, in-button progress with in-progress label, ellipsis when it opens another view. Choices stay few with one recommended (Hick); a wall of equal options is a decision the design refused to make.
- **Toggles, segmented, tab bars, toolbars:** toggle for two opposing states, state obvious beyond color; segmented for closely related choices, equal widths, about five on phone, text or icons not mixed, drag swaps the panel live per segment crossed and release snaps; tab bar navigates sections and never acts, labeled, visible, no overflow; toolbar acts on current content, few items, logical groups (max about three), overflow into a More menu only when needed, one prominent trailing action, concise title naming the view not the app, standard Back/Close, text-labeled actions separated from symbol actions.
- **Lists and tables:** text scans best in rows, succinct row text, selection feedback matches purpose (persistent highlight for navigation, brief highlight plus checkmark for options), descriptive column headings, sortable headings toggle direction, resizable columns, alternating rows in wide tables, disclosure chevron for hierarchy vs info button for details, never both index and trailing controls fighting for the same edge, long lists show relevant first with a way to more.
- **Progress and loading:** determinate whenever duration is known, honest pace (no 90% in five seconds then stalling), indicator keeps moving or explains the stall, indeterminate becomes determinate when possible, never switch spinner to bar mid-task, specific label or none, consistent location, Cancel/Pause when safe, warn when canceling loses work. Show a designed pending state immediately so nothing looks frozen, matched to the wait (nothing or previous content under roughly 300ms, skeleton only for known layout plus a real wait, determinate progress when known, small labeled spinner when shapeless, the button itself for button actions), let people do other things while loading, refresh automatically and also on demand.
- **Sliders and steppers:** familiar direction (min leading, max trailing), filled track to the thumb, end icons naming min/max meaning, live feedback as value changes, tick marks and labels for accuracy, exact value field plus stepper for wide ranges, stepper always beside the value it changes, text entry paired when big jumps are likely.
- **Search and data entry:** placeholder names scope, search as they type, suggestions and recents, relevant first, scope default broad. Never ask for data the system can supply, prefill reasonable defaults, choices over typing, paste and drag supported, dynamic validation with immediate feedback, required data clear before proceeding, secure fields for sensitive data, password never prepopulated.
- **Modality, sheets, popovers:** modal only with clear benefit, task simple short and titled, obvious dismiss, confirm before closing loses work, one modal at a time, full screen for complex or media tasks, never an app within the app. Sheet: Cancel and Done paired, grabber and swipe dismiss, medium detent for progressive disclosure. Popover: small related functionality, points at trigger without covering it, outside tap closes and saves, one at a time, sheet instead on compact screens.
- **Notifications and badges:** concise and valuable, never repeated for the same thing, never instructions to remember, errors are alerts not notifications, in-foreground updates insert quietly, no sensitive content, short contextual title, actions that save opening the app and never a mere Open button, badge only for unread count and never the only channel for essential information.
- **Onboarding and settings:** teach by doing, contextual tips over one big flow, brief and skippable, reasonable defaults so setup is postponable, permission asked in context with the benefit shown, experience before rating or purchase prompts. Settings: defaults serve most people, few settings, task-specific options live in the task, system settings respected and never duplicated, infrequent general options in the settings area.
- **Color, materials, dark mode:** semantic roles with light/dark/increased-contrast values, same color same meaning, never color alone, test in bright and dim surroundings and on real devices, artwork and translucency checked against nearby colors. Material separates foreground from background and keeps place; glass/translucency is optional, never default, and when used only for controls and navigation over content, sparingly, regular variant when legibility is at risk, clear only over rich media with a dimming layer when bright. Dark is designed with base and elevated levels, not inverted, white images softened so they do not glow, respect the system appearance instead of inventing an app-specific one.
- **Typography and accessibility:** readable default sizes, avoid light weights, hierarchy by size weight and color together, few typefaces, layout adapts to 200% text by stacking and dropping columns, truncation last, icons scale with text. Contrast 4.5 to 1 body, larger text and bold 3 to 1 floor, information never by color alone, captions/transcripts for media, controls sized and spaced for limited dexterity, simple gestures with non-gesture alternatives, keyboard alone reaches everything, no time-boxed elements without explicit dismiss, reduced motion honored.
- **Images and icons:** vector for icons and flat artwork, high-resolution raster for photos, color profile included, tested on real devices, safe zone around foreground content, subtle depth only, text in the foreground layer. One icon family, familiar symbols for common actions, weight matched to adjacent text.
- **Motion:** purposeful, brief, precise, follows the gesture, cancelable, optional, never the only channel for important information, frequent interactions get the least, reduced motion swaps travel for fades.

### Motion and accessibility, HIG bar

- Motion is purposeful, brief and precise, follows the gesture that caused it, and never overshadows content. Frequent interactions get the least motion; nobody waits for an animation to finish before acting again, and every animation is interruptible or cancelable. Reduced motion replaces travel, scale and bounce with short fades and keeps every state change readable.
- Accessible by construction: intuitive familiar interactions, perceivable through more than one sense, adaptable to text size, contrast, transparency and motion settings. Audit with keyboard only, screen reader labels on every control, 200% text, increased contrast and reduced motion before calling a page done, not after a complaint.

### HIG checklist, pass every applicable line

Condensed from the same HIG pages above, in own words. Check each line against the built page; a missed line is a defect, not a preference.

- [ ] Pull-down vs pop-up chosen right: pull-down runs a command tied to its button and closes; pop-up picks one mutually exclusive value and the trigger shows it. Never use one where the other belongs.
- [ ] Menu has at least three items; fewer is buttons or a toggle, not a menu.
- [ ] Primary actions stay outside menus, visible in the view. Menus hold secondary items; overflow/More holds the least-used ones.
- [ ] Destructive items are red, separated, never the default, and confirm after choosing when the result cannot be undone.
- [ ] Full keyboard path: open, arrows, type-ahead, Enter/Space to choose, Escape closes and returns focus to the trigger. Aria state (`aria-haspopup`, `aria-expanded`, menu/listbox roles, selected/checked) matches the visual state at every frame.
- [ ] Hit regions at least 44x44px with spacing between neighbors, on every control, not only buttons.
- [ ] Contrast holds in light, dark and increased-contrast: body text at least 4.5 to 1, large or bold text at least 3 to 1, state never by color alone.
- [ ] Layout survives 200% text: stacks and drops columns, icons grow with text, truncation is the last resort, nothing clips or overlaps.
- [ ] Bars stay few: one bar carries brand, navigation and actions; related controls grouped, groups separated by space or hairline; overflow goes to a More menu only when the bar truly cannot fit, never a second stacked strip.
- [ ] Glass is optional, never required or default: solid or plain translucent surfaces always pass. If glass is used (user or brand asked, or content behind it earns it), it sits only on the functional layer, controls and navigation floating over content, content surfaces stay opaque, legibility checked over the busiest background, opaque fallback present, safe blur recipe only with no fragile refraction.
- [ ] Animation has a purpose named before it ships: feedback, spatial consistency, state change or explanation. Interruptible or cancelable, never blocks input, frequent actions get the least. Reduced motion swaps travel/scale/bounce for short fades and keeps every state readable.
- [ ] Feedback is immediate and complete: press state on pointer-down, progress for anything that takes time, result stated in words. Loading, error and empty states are designed in place, with direction and a retry or next step, never blank space or a bare spinner with no label.
- [ ] Familiarity and agency: familiar controls do familiar things, labels say what happens, nothing surprising or irreversible without warning. Undo is offered for destructive or mistaken actions wherever the platform allows, instead of a confirm dialog for every small thing.
- [ ] Sheets and feedback ladder: sheet detents named, close without gesture, focus in/out correct; feedback climbs pressed, inline, toast with undo, alert only when critical; every gesture has a visible alternative and system gestures are not repurposed.
- [ ] Material budget: persistent surfaces solid, translucency transient only, at most one or two static backdrop-filter regions with solid fallback, elevation from the named ramp.

## Drag-selection vs drag-scroll, and Apple-like scrollbars

Two different gestures that look alike and must never be swapped. Drag-selection belongs to in-page segmented controls and tab bars with panels: the bar stays put, the selection pill follows the pointer, the panel changes live as the pill passes each button, and release snaps the pill into its segment. Drag-scroll belongs only to rails that actually overflow: chip rows, carousels, card rails, wide table or code containers, and header/site nav at widths where it overflows. There the content itself moves under the pointer. A segmented control that drag-scrolls as a whole bar, and an overflowing chip rail whose drag selects items, are both failed builds. Decide by what the control controls, not by its shape, and for nav also by whether it fits at the current width. A plain rail that currently fits does not drag-scroll, no rubber-banding a bar that has nowhere to go.

Header/site navigation is not a tab bar unless it controls panels in place. Separate site nav (links to other pages or sections, plus a current-page marker) from an in-page tab bar with panels: the tab bar swaps panels live during the drag; site nav never navigates mid-drag. If the nav fits at the current width, an active-page pill may drag-select: the pill follows the pointer edge-clamped inside the nav, the link under it highlights live, `aria-current` stays on the real current page until release, and navigation happens only on release/snap (`pointercancel` reverts pill and highlight, no navigation). If the nav overflows at the current width, it becomes a drag-scroll rail instead: the contents scroll, and any current-page pill is a static marker attached to its link inside the scrolling content, not a draggable selection. Choose the mode by whether it fits at the current breakpoint and reclassify on resize, re-measuring fit and re-clamping or re-attaching the pill; never run both gestures on the same nav at the same width. A current-page pill by itself does not transform a link list into a segmented control, and in-page segmented/tab controls with panels always swap panels live during the drag, at every width.

Audit before delivering: enumerate every segmented control, tab bar, section nav with an active pill/indicator, filter pill group, toggle group and pagination pill on the page, and classify each one. Practically everything in-page that picks one of a few visible, mutually exclusive options with a pill/indicator and panels gets drag-selection with live panel change, all through the same shared component/helper so no instance drifts. Header/site nav is classified separately by fit at the current width: fits = drag-select with highlight live and navigation only on release/snap, overflows = drag-scroll with the current-page pill as a static marker on its link; reclassify on resize and never run both gestures at the same width. An overflowing rail gets drag-scroll even when an item is highlighted. A plain link list with no selection state gets no fake pill, and a current-page pill alone does not make it a segmented control. Applying drag-selection to only the hero/demo instance while the rest only click is a failed build.

An overflowing rail that only moves with wheel, trackpad or touch is broken for mouse users: they hold, drag, and it just clicks. Every overflowing rail supports hold-and-drag with the mouse, and every scrollbar on the page is thin, overlay-styled and themed. The default thick gray Windows-style bar, or a gray bar on a dark page, is a failed build.

### Drag-selection: segmented controls and tab bars

Full mechanics in micro-interaction 4. The short version: hold and drag, only the pill moves, glued to the pointer and edge-clamped fully inside the track's inset padding on both sides at every frame (pointer far past either end, width morph wider than an end segment, elastic snap overshoot into the first/last segment and resize included; clamping the center to the end segment centers alone is not enough while the width morphs, rubber-band resistance compresses or slows inside the inset, never translates past it, and `overflow: hidden` is not the fix). The clamp lives in the shared helper every instance uses. Selection plus panel change live each time the pill passes a button; release only snaps the pill into the nearest segment (projected by release velocity); a short press still clicks, arrow keys still work, and the bar itself never translates or scrolls.

### Drag-scroll: hold-and-drag on overflowing rails only

- Scope: section nav, chip rows, carousels, card rails, and wide table or code containers, and only while they actually overflow their container. Segmented controls and tab bars are explicitly out of scope: their drag is drag-selection. No exceptions for "it also has arrows" or "the wheel works" on a rail that overflows; equally, no drag-scroll on a rail that fits.
- Cursor tells the story: `cursor: grab` on hover over the strip, `cursor: grabbing` while dragging, restored on release. Interactive children keep their own pointer cursor only when they are not part of the drag surface; the strip itself never shows a plain arrow over draggable overflow.
- Mechanics: Pointer Events with `setPointerCapture`, content tracked 1:1 glued to the grab point (scroll offset moves exactly with the pointer, no lag, no smoothing during the drag). Keep a short position and time history (last ~100ms) so release velocity is real, not guessed.
- Release carries momentum: inertia glide decelerating near 0.998 per millisecond, stopping at the edges. Grabbing again mid-momentum interrupts instantly and re-glues 1:1 from the current position, no jump, no fighting the glide.
- Edges rubber-band: dragging past either end meets growing resistance instead of a hard frozen stop, and releasing springs back to the edge. Soft resistance reads as "nothing more here"; a hard stop reads as broken.
- Click versus drag threshold, about 4-6px: below it, the press is a click or tap and activates the chip, link or card normally. Above it, the gesture is a drag-scroll, and the click fired at drag end is suppressed once, in the capture phase, so dragging across a rail never activates the item under the release point. A rail that selects or navigates when you drag it is a failed build, and so is a segmented control whose whole bar moves when you drag it.
- No native drag ghosts: links and images inside the strip have `draggable="false"` (and `dragstart` prevented), text selection is off while dragging (`user-select: none` on the strip, restored after if the content needs selecting), and the blue tap flash stays off like every other control.
- Touch keeps native scrolling: do not fight it. Custom drag handles mouse and pen pointer types; touch uses the browser's own scroll with `touch-action: pan-x pan-y` set so horizontal strip scroll and vertical page scroll both still work from the same surface. A strip that traps vertical page scroll on a phone is a failed build.
- Keyboard path unchanged: arrow keys move between items where the pattern calls for it, focus scrolls the focused item into view, roving tabindex and aria state behave exactly as without drag. Drag-scroll is an added mouse path, never a replacement. On segmented/tab controls the same rule protects click and keyboard from drag-selection.
- Reduced motion: no momentum glide and no rubber-band spring travel; the drag itself still tracks 1:1 and stops where released.
- Overflow must be discoverable: a fade or gradient at the edge that still has content, or the next item peeking cut off, so people see there is more. The active or selected item is scrolled into view on load and on activation, never left hidden past the edge.

### Apple-like scrollbar: thin, overlay, themed

- Look: thin overlay style, rounded thumb, transparent track, no arrows, no chunky gutter. The thumb appears or strengthens on hover and while scrolling and fades back when idle where the platform allows; at rest it is quiet, never a permanent heavy bar competing with content.
- Colors come from theme tokens in both themes: thumb from a muted/border role, stronger on hover, track transparent. Never the default gray bar on dark, never a light bar flashing on a dark page, never a thick Windows-style bar anywhere. Set `color-scheme` per theme so native parts match before custom styles apply.
- Implementation, both engines: Firefox gets `scrollbar-width: thin` and `scrollbar-color: <thumb> transparent`; Chromium and Safari get `::-webkit-scrollbar` at about 8-10px, transparent track, rounded thumb inset with a transparent border and `background-clip: padding-box` so the visible thumb reads thinner than the hit area.
- Scope is everywhere scroll happens: the page scrollbar and every inner scroll area, dropdown menus, modals and sheets, code blocks, tables, sidebars, chip rows. One styled page bar with a default gray bar inside the dropdown is a failed build.
- Overflowing nav and chip rails usually hide the bar entirely (`scrollbar-width: none` plus `::-webkit-scrollbar { display: none }`) and rely on drag-scroll plus edge fade instead; hiding is allowed there because drag, fade and keyboard carry the affordance. A segmented/tab control has no scrollbar to hide: all segments fit, and its drag moves the pill, not the bar.
- Respect people who need a visible scrollbar: do not fully hide the page scrollbar on desktop, keep the thumb discoverable on hover and while scrolling, and never make the thumb so faint it cannot be found. Quiet is the goal, invisible is a defect.

## Worst-case data and the layered gate

- Break it with data before users do: very long and unbreakable names, one-letter names, missing fields, huge counts and prices, zero items, one item, hundreds of items, non-Latin scripts, emoji in user text, slow and failed responses. Report what broke and what held; fix layout to wrap, stack or truncate with the full value reachable, never clip essential content silently.
- Gate in layers. **Floor, never ships broken:** contrast, focus visible, keyboard path, reduced motion, no invented facts, phone layout intact, theme settled. **Reflex:** alignment grid, one bar, drag pill containment, skeleton rationing, honest buttons, designed states. **Craft:** surface mode respected, one emphasized element, choreography budget, anti-repetition vs recent builds, optional effects each with a motive.
- Self-score before delivering, 1-5 each: philosophy (does it fit the subject), hierarchy, execution, specificity (real content, not filler), restraint, variety (not the last build again). Any axis under 3 means revise that axis, not ship with a note. Score honestly; a generous self-score is how templated work ships.
- Quarter-size check: shrink screenshots to a quarter and confirm hierarchy, alignment edges and the one emphasized element still read. If it only works full-size, it does not work.

## Regression gate: pass before deliver

A new site, redesign or fix must not regress theme or animation. Run this checklist on the built page, in a real browser, before reporting done; running it is mandatory, never a favor. Every applicable item must pass; a failed item means fix, retest the same state, and re-check, not deliver with a note. Do not report done, ready or verified while any item is unchecked, failing, or merely believed from reading the code.

- [ ] Tests actually executed, proof matches input: every interactive element exercised open where applicable at 360px, 390px and desktop, light and settled dark, whole page scrolled both themes, rapid repeated taps, rapid theme toggles settled, console zero errors, page overflow zero, screenshots inspected. Drags proven by dragging with the same input type (touch drag by touch, never by click; touch never by keyboard), drag pill positions recorded start/mid/end including past both ends. Anything the tool could not simulate is named as not proven, with closest simulation plus handler code review, never declared proven.
- [ ] Settled full page, both themes: toggle to light, wait past the transition, scroll every section top to bottom; repeat in dark. No half-light/half-dark surface, section, card, nav or footer anywhere.
- [ ] Toggle agrees and persists: toggle position, icon and `aria-checked`/`aria-pressed` match the settled theme; choice survives reload and close/reopen, both directions, with no flash of the system theme.
- [ ] Contrast: header, titles, body, muted text, cards, buttons and footer at least 4.5 to 1 in both settled themes, lower sections included.
- [ ] Elastic detailed toggle: designed sliding switch, knob squash-and-stretch, sun/moon and track detail swap with the theme, never a plain icon in a gray circle.
- [ ] Sliding exclusive tabs, drag-selection and skeletons, every instance: first write the audit list of every pill instance on the page (segmented controls, tab bars, section navs with an active pill/indicator, filter pill groups, toggle groups, pagination pills), each classified drag-selection, drag-scroll or plain links, then test each drag-selection instance, not just one. On each: the indicator slides on click, exactly one panel is visible at every frame even under rapid taps where panels exist, and hold-and-drag moves only the pill: it follows the pointer and selection plus panel/content change live as the pill passes each button, mid-drag, before release, for in-page panel controls; header/site nav is the exception: when it fits, the pill drag-selects and highlights the crossed link live but navigates only on release/snap (cancel reverts, `aria-current` unchanged mid-drag), and when it overflows at that width it is not a drag-selection instance at all, it drag-scrolls with the current-page pill as a static marker on its link, reclassified on resize, never both gestures at the same width; release only snaps the pill into its segment. The whole bar never translates or scrolls, a short press still clicks the tapped segment, arrow keys and Home/End still move selection, dragging back across a button changes the panel back live, and cancel reverts pill, selection and panel. An instance that only clicks while another drag-selects is a failed build. Pill containment on both sides, checked with bounding boxes, not eyeballed, on every instance: drag the pointer far past the first segment and hold, then far past the last and hold, release into each end segment so the snap overshoots, click-slide to each end, and resize narrower mid-drag; at every sampled frame, including mid width-morph (pill wider than the end segment) and mid-snap freeze frames, `pillRect.left >= trackRect.left + inset - 0.5` and `pillRect.right <= trackRect.right - inset + 0.5`. One frame outside either inset is a failed build. Where content loads async, skeletons match the real layout size and swap without a jump; local panels swap instantly with no skeleton flash, including during drag-selection crossings.
- [ ] Loading states matched, nothing frozen, no skeleton everywhere: trigger every async region and check the indicator fits the wait. Instant/local actions show no skeleton blink, known-layout real waits show an exact-shape skeleton that swaps without a jump, known progress is determinate, honest and fluid (sample the fill mid-animation: intermediate values exist, no step jump larger than a few percent per frame at 60Hz, percentage counting from the same interpolated value, never past the newest confirmed checkpoint), shapeless work shows a small labeled inline spinner, refetch/filter keeps previous data with a quiet pending cue instead of collapsing to skeleton, and button actions load inside the button to a check only on real success. Shell and known content are present immediately, only the pending region is pending, the rest stays interactive, `aria-busy` plus a spoken status announce the wait, error/empty replace the skeleton in the same space with retry, and a timed fallback means no skeleton stays forever. Skeleton on every region, or a fast app made to feel slow by placeholders, is a failed build.
- [ ] Motion where content calls for it: counters count and bars fill fluidly frame by frame (publish/upload/hold/stepper fills sampled mid-animation show intermediate values, no teleporting fixed steps), hero has its motion moment when the brief or content calls for them; each animation answers an action or state, reduced-motion path included.
- [ ] No abrupt state change anywhere: open and close every accordion/FAQ, menu, dropdown, modal, drawer, tooltip and tab, trigger toasts, switch pages, scroll the reveals, hover and press controls. Every one eases smoothly (accordion height plus fade plus rotating icon included); a single 0ms snap open/closed is a failed build. Motion stays quiet and fast, 120ms to 450ms, no bounce or travel on routine actions, nothing blocking input; if the animation is noticed more than the content, it fails the other way.
- [ ] Press feedback, no blue flash: every pressable element shows its own scale/color feedback on pointer-down; no blue tap highlight, no selection box, no lingering focus outline after tap.
- [ ] One header bar, never two stacked: exactly one bar at the top carrying brand, links, theme and call to action, with section nav integrated into that same bar or merged into one sticky bar on scroll; never a second full-width nav strip under the header, never section links crammed into the title area. Every anchor lands with its title fully below the one bar, active state correct, at desktop and mobile widths.
- [ ] Custom dropdowns, no native select look: every dropdown is a designed pull-down/pop-up button, trigger label shows current value with rotating chevron, menu grows animated from the trigger in theme tokens both themes, checkmark on the selected item, grouped items, destructive in red with confirmation, full keyboard path (arrows, type-ahead, Escape returns focus), flips or sheets instead of overflowing at 360px. A native `<select>` popup or unstyled option list on a designed page is a failed build.
- [ ] HIG control discipline: one or two prominent buttons per view, toggles only for two opposing states with non-color state cues, segmented controls about five segments equal width, tab bar navigates and never acts, search refines as typed with scope named, one sheet/popover at a time, hit regions at least 44px, semantic color roles with light/dark/increased-contrast values, hierarchy survives 200% text.
- [ ] HIG best practices for every component used: alerts sparing and actionable with verb buttons and Cancel never default, action sheets at most four buttons, context menu items also in main interface, lists/tables selection feedback and succinct rows, determinate honest progress, sliders with live feedback and exact value path, search refining as typed, data never asked when the system knows it, one modal/sheet/popover at a time, notifications concise with no sensitive content, onboarding skippable with good defaults, settings few and task options in context. A component that ignores its page's best practices is a failed build.
- [ ] Alignment perfection, pixel-audited: one shared container/grid, same margins, `max-width` and column widths in every section; each section title and its list/content share the same left and right edges; a column narrower than the page is centered with no orphan empty side; baselines and spacing follow one scale. Screenshot every section on desktop and mobile and check edges against the shared grid. Misaligned edges, a left-offset column or a drifting section width is a failed build.
- [ ] Screenshots at 360px, 390px and desktop: full page or every section, both themes, controls included; no sideways scroll, clipped header, overlap or unreadable text at any width.
- [ ] Drag-scroll, overflowing rails only: hold-and-drag each overflowing section nav, chip row, carousel, card rail and wide table/code container with the mouse. The content moves 1:1 glued to the grab point, glides with momentum on release, rubber-bands at the edges, and can be re-grabbed mid-glide. Cursor is grab on hover and grabbing while dragging. A press under the threshold still clicks and activates; a drag across the rail never activates the item under the release point. No native drag ghost, no text selection, no blue flash while dragging. Touch still scrolls natively without trapping vertical page scroll, keyboard and focus-into-view still work, reduced motion drops the glide but keeps 1:1 drag. Overflow shows an edge fade or peeking item, active item scrolled into view. A rail that only clicks when dragged is a failed build, and so is the opposite swap: a segmented/tab bar that drag-scrolls whole instead of drag-selecting its pill, a fitting plain rail that rubber-bands with nowhere to go, or a header/site nav running both gestures at the same width, navigating mid-drag, or keeping a draggable pill while it overflows instead of a static current-page marker; test the same nav at a fitting width and an overflowing width, and after resizing across that breakpoint.
- [ ] Apple-like scrollbar, page and inner areas: thin overlay bar, rounded thumb, transparent track, themed from tokens in both light and dark, strengthening on hover/scroll and fading when idle where the platform allows. Check the page bar plus dropdown menu, modal, code block, table and sidebar. No default thick or gray scrollbar anywhere, no light bar on dark. Overflowing nav/chip rails may hide the bar only with drag-scroll plus edge fade present. Page scrollbar stays discoverable on desktop hover, never fully hidden.
- [ ] Real icons, one family: every icon is real vector artwork from one set (Lucide, Phosphor, Tabler or Heroicons), same stroke weight and size scale, optically aligned with its text, colored from theme tokens in both themes; brand marks from Simple Icons or official brand assets only, used to refer to that brand under its guidelines, license recorded. No emoji as icon, no unicode symbol, gray box, letter-in-a-circle or invented wobbly path anywhere; icon-only buttons carry `aria-label`, decorative icons are `aria-hidden`.
- [ ] Buttons answer, honestly: press every primary button and watch the full state chain in its own box, idle, press, loading with in-progress verb, then check plus done word only after the real result, error in words with retry on failure. No success check, copied label, paid state or percentage before the operation confirms it, no spinner blink on sub-300ms waits, no double submit while loading. Hold and slide confirms appear only on money or irreversible steps, fill or travel shows how close the point of no return is, releasing early does nothing, and both complete by keyboard alone. A gray disabled button is reachable by tap and tab and names the first missing thing, moving focus to that field; it never sits silent. Errors shake at most once and are always written and announced; copy flips to Copied for about a second and announces; like pop, count and any vibration land together and the state reads without them. Speed dial opens two to four labeled actions over a scrim and closes by scrim, close mark and Escape with focus returned. Glass is optional and never the default, so its absence never fails this gate; where glass controls over media are used because the user or brand asked or the media earns it, they use the safe blur, saturation, border and highlight recipe with an opaque fallback, no fragile refraction recipe, contrast checked over the busiest frame, label in words, and a solid alternative would have been equally acceptable.
- [ ] Surface mode and craft bans: mode named (persuade/operate/read/experience) and ambition matches it; no card in card, gradient text, purple AI gradient, automatic centered hero plus three cards, one radius everywhere, non-concentric nested corners; browser surfaces (selection, caret, scrollbar) themed from tokens.
- [ ] Three laws hold: primary action is the largest, nearest target (Fitts, at least 44px, thumb/next-step placement, destructive smaller and farther); choices are few with one recommended and the rest disclosed progressively (Hick, no wall of equal plans/options); every action acknowledges inside roughly 400ms (Doherty, press state on pointer-down, designed pending state at once for slower work, no silent wait, no artificial delay). Success pulses once with check and word on real success only; icon swaps morph or blur-bridge, never hard-cut; modal dims the background with a dark scrim in both themes; list ends stretch with rubber-band resistance and spring back, contained, never a frozen stop.
- [ ] New patterns behave: toast speaks and undo works, sheet closes without gesture and returns focus, FLIP list keeps focus and optimistic rollback announces, view transition degrades plainly, palette/tooltip/swipe/stepper/empty/upload/OTP each pass keyboard, touch, error and reduced-motion paths; optional effects are one per screen with a motive and the page is complete without them.
- [ ] Open states contained, tested open at 360px in the device theme: every popover, menu, dropdown, tooltip, drawer/sheet, speed dial, palette and accordion opened and screenshotted; nothing clipped by an overflow-hidden stage/card, nothing leaving the viewport, long menus scroll internally, overlays flip when no room below, open card above neighbors. Pointer capture only after drag threshold (child clicks work with mouse and touch separately), `[hidden]` computed display is none, focus() does not jump the page behind the bar, empty status lines reserve height (shift ~0 measured), scrim stays dark in dark theme, toast contrast holds both themes, sheet detents keep buttons whole, slider bubble contained at min/max, OTP row fits 320px, code/nav overflow shows fade, skeleton/counters start on viewport entry, upload resets input and validates size, copy failure speaks, success color never leaks into error, confetti single-loop, pull-to-refresh does not scroll the page, hold summons no context menu, theme-color follows the chosen theme, bar respects safe-area. Rapid repeated taps and racing async completions leave one clean state; re-grabbed drags resume from current offset.
- [ ] Rejected defaults absent: no custom cursor, particles/shader background, spinning globe, touch dock magnification, decorative preloader, autoplay sound, scroll hijack, auto carousel, hover-only content, default liquid glass, or vendored kit pasted whole.
- [ ] Worst-case data and self-score: long/unbreakable/missing/huge/zero data tested, quarter-size hierarchy reads, six-axis self-score recorded with no axis under 3, anti-repetition vs recent builds checked.
- [ ] Performance budget: frame and interaction budgets checked throttled 4-6x, backdrop-filter regions counted at most two and static, no layout-property animation where transform works, layout shift hunted slow/no-cache and after interaction.
- [ ] Rich brief, rich result: if the brief expected a rich, animated page, a plain, boring, no-animation result is a failed build, however clean the code. Go back and build the motion and detail the brief asked for.

The user's screenshot beats builder QA. If a user screenshot shows a mixed theme, missing animation, blue flash, overlap, clipped header, misaligned edges with an orphan empty side, a segmented bar that drags whole instead of its pill, one segmented/tab instance that only clicks while another drag-selects, a selection pill sticking out past either side of its track's edge or inset, an overflowing rail that will not drag-scroll, a default thick gray scrollbar, emoji and placeholder icons, a success check that appears before the result, a gray button that will not say why, a confirm gesture with no keyboard path, a skeleton blinking on instant content or covering regions that were already loaded, a screen that looks frozen while it waits, a publish/upload fill teleporting in steps instead of flowing smooth, a toast with no undo, a sheet that only closes by dragging, a swipe-only delete, gradient text or a card inside a card, a menu/dropdown/tooltip clipped or off-screen when open, buttons inside a drag row dead to mouse clicks, a sheet detent cutting its buttons in half, a status message shoving the layout down, a tiny far primary button, a wall of equal choices, a silent two-second wait, a modal over an undimmed page, a list frozen at its end, a drag pill or rail that will not drag under a real finger on mobile however clean the click and keyboard tests looked, or a build delivered untested, the gate has failed on their device: believe it, reproduce at that width and theme, fix the cause, and re-run the whole checklist before reporting again. Never argue a clean local check against their screenshot.
