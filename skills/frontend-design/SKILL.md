# Frontend Design

Adapted in own words from the Anthropic frontend design skill at https://github.com/anthropics/skills/tree/main/skills/frontend-design

The original skill is Apache 2.0 licensed and gives guidance for distinctive, intentional visual design when building a new UI or reshaping an existing one.

## When to use

- Use this skill when Ryan asks for a new web page, a redesign or a UI that should have a distinct visual identity and not look like a templated default.

- Use it alongside the Muse artifact builder, which builds the page. This skill supplies the design direction, and the artifact builder supplies the delivery.

## Overlap with Muse

- Muse already builds web pages and apps with the artifact tools. This skill does not replace that builder. It adds the design judgement that keeps a page from reading as generated.

- When the two disagree, follow Ryan's brief first, then this skill, then the artifact defaults.

## Ground the design in the subject

- Identify the subject, the audience and the primary job of the page before designing, and confirm it with Ryan if it is unclear.

- Let the subject's industry, materials and language drive palette, typography and layout. A toy page and a finance dashboard should not look alike.

- Build with Ryan's real content throughout, not with generic placeholder copy.

## Plan before building

- Brainstorm a short design plan first. Name 4 to 6 palette colors, one or two typefaces with clear roles, a layout concept and the principles that make the page unique.

- Review the plan against the brief. If any part reads like a default you would produce for any similar page, revise that part and say what changed and why.

- Spend boldness in one place. Let one element be memorable, keep everything around it quiet, and cut decoration that does not serve the brief.

## Avoid the generic tells

- Do not default to a warm cream background with a serif display and a terracotta accent, a near black background with one acid accent, identical rounded cards with the same soft shadow, or a tracked out all caps eyebrow label above every heading.

- Do not accent a single word in a headline, use numbered markers unless the content is a real sequence, or add motion to every section on load. Use one orchestrated motion moment, and let motion that answers an action show what changed.

- Keep line lengths under 80 characters, use sentence case, name actions by what they do, and write error and empty states as direction, not mood.

## Micro-interactions the AI only does when asked

Source: a 34 second video Ryan sent on 2026-12-21, "10 animações que a IA SÓ FAZ se você pedir". Full transcript in the repo at docs/transcricao-video.md. Working snippets in examples/micro-interacoes.html in the repo.

General rules for all ten:

- Animate transform and opacity. Avoid animating width, height, top and left when a transform can do the same job, because layout animation janks on weak phones.
- Keep most of these between 150ms and 450ms. Confirmation holds are the exception and run longer on purpose.
- Use one easing family per page. A spring feel can come from cubic-bezier(0.34, 1.56, 0.64, 1) for small overshoot, or from a real spring in JS when velocity matters.
- Every animation needs a prefers-reduced-motion path. Reduce to a short fade or an instant state change, and never remove the state change itself.
- Keyboard and touch must reach the same result as the mouse. Hover only effects need a focus and tap equivalent.
- Do not stack all ten on one screen. Pick the two or three that answer real actions on that page. Motion that answers an action shows what changed. Decoration that moves on its own gets cut.
- Test on a mid phone at 360px wide. If it drops frames there, simplify before shipping.

### 1. Elastic toggle, squash and stretch

- Use for switches and small toggles where the state flip should feel physical.
- The knob stretches along the travel direction while moving, then settles round at the end. Track color changes with the same timing.
- Implement with a button role switch and aria-checked. Animate knob translateX plus scaleX 1.35 mid travel, back to 1. Duration 280ms to 360ms, overshoot easing.
- Reduced motion: knob jumps, color still changes.

### 2. Hold to confirm, hold to delete fill

- Use for destructive actions that are too easy to tap by accident, like delete. It replaces a confirm dialog when the action is reversible or low stakes. Keep a dialog for irreversible high stakes actions.
- A fill sweeps across the button while pressed. Release early and the fill drains back, nothing happens. Full fill triggers the action once.
- Implement with pointerdown and pointerup plus requestAnimationFrame or a CSS transition on a scaleX fill. Hold time 900ms to 1400ms. Announce progress to assistive tech with aria-label text that says hold to delete, and support keyboard hold with keydown repeat guard.
- Reduced motion: keep the hold time, remove any shake or scale. The fill is information, not decoration, so it stays.

### 3. Magnetic button

- Use on one primary call to action on a landing page, desktop only. Never on form submit buttons inside a task flow, and never on touch, where there is no cursor to attract.
- The button translates a fraction of the cursor offset inside a generous hit area, then springs back on leave. Cap movement at 6px to 10px so the label stays readable and clickable.
- Implement with pointermove on a wrapper, transform translate at 0.25 of offset, transition transform 200ms ease-out, reset on pointerleave. Disable under hover none media and reduced motion.
- Do not let the button run away from keyboard focus. Focus ring stays put.

### 4. Sliding tabs indicator

- Use for segmented controls and tab bars, like Dia, Semana, Mês, Ano.
- The active pill slides to the new tab. The leading edge arrives first and the trailing edge catches up, which gives the stretch. Simple version slides a pill with transform and width from measured tab boxes.
- Implement by measuring offsetLeft and offsetWidth of the active tab, moving an absolute pill with transform translateX and scaleX, 300ms to 400ms. Keep roving tabindex and arrow key support from the tabs pattern.
- Reduced motion: pill jumps to the active tab.

### 5. Skeleton to content reveal

- Use when content loads async and the layout is known ahead, like cards and lists. Not for instant local content.
- Gray blocks in the real layout shape, a soft shine passes, then content fades and rises a few pixels in place. Same size before and after, so nothing jumps.
- Implement skeleton blocks with a moving gradient, aria-busy true on the region, then swap to content with opacity and translateY 6px to 0 over 300ms, staggered 40ms per item at most.
- Reduced motion: no shine sweep, content appears with a short fade. Screen readers get a loading status, not the skeleton.

### 6. Button morphs into progress, publish morph

- Use for publish, upload and save actions that take a second or more.
- The button shrinks into a progress bar, fills with real progress when available, then morphs back with a done state. Never fake progress past the real state. If progress is unknown, use an indeterminate sweep and say so in text.
- Implement by animating the button width and border radius down to a bar, or crossfading button and bar in the same box to avoid layout shift. Keep the label accessible with aria-live polite for done and error.
- Reduced motion: swap states with fades, progress text still updates.

### 7. Menu that grows from its button, origin menu

- Use for overflow menus, context menus and small popovers.
- The menu scales up from the corner nearest the button that opened it, so the eye follows where it came from. Transform origin sits at that corner.
- Implement scale 0.9 to 1 plus opacity, 160ms to 220ms ease-out, transform-origin set from menu placement. Return focus to the button on close, close on Escape and outside click.
- Reduced motion: fade only, same focus behavior.

### 8. Expanding search

- Use in headers where search matters but space is tight.
- The magnifier button slides open into a field. Icon stays anchored, field grows, focus lands in the input, closing returns focus to the button.
- Implement width transition on the field wrapper or a scaleX reveal with the input fading in. Width animation is acceptable here because the header reflows once, but keep it 250ms to 350ms. Label the input for screen readers even when the placeholder is the only visible text.
- Reduced motion: field appears open, focus still moves.

### 9. Slider tooltip with weight, physics balloon

- Use on sliders where the value matters while dragging, like volume, price and size.
- The value balloon lags behind the thumb, tilts with drag velocity, then settles upright. Fast drag, more tilt. Slow drag, almost none.
- Implement in JS with a simple spring. Track thumb x, balloon x follows with stiffness and damping, rotation from velocity clamped to about 18 degrees. Update the value text every frame, aria-valuetext on the slider for assistive tech.
- Reduced motion: balloon sits above the thumb with no lag or tilt.

### 10. Liquid fill like, heart fill

- Use for like and favorite buttons where a small celebration fits the product. Not in dense professional tools.
- The heart fills from the bottom like liquid, surface wobbles once, then stops. Fill level and wobble sell the effect, so keep it under 600ms total.
- Implement with an SVG heart, a clipped rect or path for the fill rising, plus a slight scale bounce 1 to 1.15 to 1. Toggle aria-pressed and keep the filled state visible without animation.
- Reduced motion: heart fills instantly, no wobble.

## Bibliotecas e referências

Source: a 45 second video Ryan sent on 2026-12-21, "Vibecoders legais não escondem nada, Parte 1, Melhores bibliotecas". The video has music and no speech, so the notes come from the on-screen text and the screens shown. Written notes in the repo at docs/transcricao-video-2.md.

Use these as starting points, not as a parts bin to empty into the page. Search for the one piece the page needs, then adapt it to Ryan's content, palette and type. A component pasted blind keeps the demo text, the demo colors and the demo weight, and the page reads as a template again.

### 21st.dev, animated components and elements

- Site: https://21st.dev
- What it is: a large community library of React and Tailwind components, many animated, each with a preview and a prompt or install command.
- Use when: a hero, card, button or section needs a motion idea fast and building from zero would take longer than adapting.
- How: search by the job, not by the effect. Open two or three candidates, pick the one whose structure fits the content, then strip it to the mechanism. Replace copy, colors, radius and type with the page plan. Delete demo props and unused variants before shipping.
- Watch out: community code varies in quality and license. Check the license on the component page, check keyboard focus and reduced motion yourself, and weigh the bundle. A heavy animated background on a weak phone is a cost, not a feature.

### Refero Styles, DESIGN.md library

- Site: https://styles.refero.design
- What it is: a library of DESIGN.md files taken from real professional sites, with colors, type, spacing and rules written for an AI to read, plus a full prompt.
- Use when: starting a page and the brief has no visual direction yet, or when Ryan points at a site and says he wants that level of finish.
- How: treat the DESIGN.md as a brief, not as a skin to clone. Read it, extract the system, then write the page plan from it in the subject's own materials. Borrow the discipline, spacing scale, type hierarchy, restraint. Do not copy a brand's identity onto Ryan's page.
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
- How: look at the detail, name why it works in one sentence, then apply that principle to Ryan's content. Inspiration is the principle, not the screenshot. If you cannot say why it works, do not use it.
- Watch out: do not rebuild another site's signature piece pixel for pixel. Take the idea, change the form, and keep the page's own identity.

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
- Wide tables and code blocks scroll inside their own container with `overflow-x: auto`. The page itself does not.
- Fixed and sticky headers must not clip or cover content. Reserve space for the header height, test anchor jumps with `scroll-margin-top`, and check the top of the page at 360px with the real font loaded. A header that eats the hero title on mobile is a failed build, however good the desktop looks.
- Account for the mobile browser chrome. Use `dvh` instead of `vh` for full height sections, so the address bar showing and hiding does not jump the layout.
- Respect safe areas on notched phones. Pad fixed bars and bottom actions with `env(safe-area-inset-bottom)` and friends, so buttons do not sit under the home indicator.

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

- Budget for a mid or weak Android phone on mobile data, not the desktop on fiber. That is the device Ryan tests on, and the one most visitors have.
- Keep the page light. Compress images, subset fonts to the weights actually used, and cut JavaScript that only decorates. Every library component from the libraries section pays rent here.
- Animate `transform` and `opacity` only, and keep blur, big shadows and backdrop filters rare. They are the first things to drop frames on weak GPUs.
- Respect `prefers-reduced-motion` and `prefers-reduced-data` where the platform exposes them. Less motion and lighter media for people who asked.
- Test with CPU throttling and a slow network profile. If the page is only smooth unthrottled, it is not smooth.

### Verify before calling it done

- Test at 360px and 390px wide, at a tablet width in both orientations, and on desktop. Screenshot or measure each one. Do not claim mobile works from a desktop resize alone when a real check is possible.
- At each size check: no sideways scroll, header not clipped, nav usable, touch targets at least 44px, text readable without zoom, images not distorted or cropped wrong, primary action reachable.
- Test with the keyboard alone on desktop and with touch alone on mobile. Both paths reach every action.
- When Ryan sends a screenshot from his phone showing a cut or overflow, believe the screenshot over a clean local check. Reproduce at his width, fix the cause, and verify at that exact width before reporting.

## Choosing, not collecting

- Name the action each animation answers before adding it. If there is no action, it is decoration and probably goes.
- One memorable motion moment per page beats ten small ones competing.
- When Ryan asks for animation by name from this list, use the name he used in Portuguese and build that one properly instead of adding generic fades everywhere.

## Limitations and availability here

- This is guidance only. No code, template or design system was copied here.

- The artifact builder still controls the final page structure. Apply this skill by writing a clear design plan into the build request, then reviewing the result against that plan.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
