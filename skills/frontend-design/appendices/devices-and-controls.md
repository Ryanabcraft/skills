# Frontend Design appendix: Devices And Controls

> Style is not law (see core SKILL.md): style/material/layout/motion preferences here are defaults with tradeoffs; user, subject and brand decide and override them. Hard stops only: deception/dark patterns, inaccessible or broken results, invented facts, unsafe/unlawful instructions, others' rights.

Part of the frontend-design skill. The core SKILL.md decides when this appendix is mandatory; its rules carry the same weight as the core. Moved verbatim from the core to keep it near 300 lines; nothing was dropped.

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
- Set a floor and a ceiling on every fluid size. Body text never goes below 16px on mobile, which also stops iOS from zooming into form fields. Routine display type stops growing before it eats the whole desktop screen; the giant-type hero below is the deliberate exception, not the default heading size.

### Giant typography hero (recipe)

Use when the subject earns one huge word, name or number as the image itself (brand, portfolio, event, product launch, stat-led story). One giant element per screen, never repeated section after section.

- Scale: `font-size: clamp(3.5rem, 14vw, 11rem)` for a short word/name, `clamp(4rem, 18vw, 14rem)` for a hero number; line-height 0.9-1.0, letter-spacing -0.03em to -0.02em, weight contrast against a small mono/eyebrow label and one short paragraph. Long words shrink by character count (`clamp` with smaller vw) so nothing clips at 360px; test the longest real word, not a placeholder.
- Word as image: the giant word may bleed off one edge, sit behind/over real material (photo, product, screenshot) with contrast checked, or fill with the subject's real image clipped to the glyphs (`background-clip: text` with a real photo, solid-color fallback). Number as hero: real metric only, unit and source beside it, counts up fluidly on entry.
- Composition: giant type plus at most one supporting line and one action in the first screen; the rest of the page returns to normal scale so the giant moment stays rare. Alignment still on the shared grid: bleed is deliberate and balanced, never an orphan offset.
- Motion: letters/words rise with stagger 30-60ms, blur 8-12px to 0, spring settle; on scroll it may scale down or hand off to the nav wordmark (shared-element feel). Reduced motion: static, fully legible.
- Failures: giant type with invented claim, clipped descenders, contrast lost over busy photo, same giant name repeated every section, hero so big the action falls below the fold on a 360px phone.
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
- Library ladder, cheapest first: modern CSS (anchor positioning, @starting-style, sibling-index stagger, cross-document View Transitions, all @supports-gated), then WAAPI/View Transitions, AutoAnimate for lists, anime.js v4 or a motion library's small feature pack, then GSAP (free plugins incl. SplitText/Flip/Draggable/DrawSVG/MorphSVG) + Lenis for timeline/scroll choreography; Base UI primitives for React product surfaces, Fontsource variable fonts self-hosted, OKLCH+color-mix tokens. Recipes/licenses/fallbacks in libraries-and-references appendix. Every added kilobyte of motion code pays rent on the weak phone; checkout and conversion surfaces add near zero.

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
- One header bar by default; two stacked bars when the user or product structure asks, with clear hierarchy. A main header (brand, primary links, theme, call to action) with a second full-width nav bar stuck directly under it (section links in their own strip) reads as two headers glued together and looks wrong, however tidy each bar is alone. Never ship two stacked horizontal bars at the top of the page.
- Navigation has its own place, never the title area, and that place is inside the one header or merged with it: section nav (history, founders, pricing, features and the like) integrates into the single header bar (links beside the brand, or a compact second row inside the same header surface with no separate bar, border or background), or the header transforms on scroll into one sticky bar carrying brand plus section links with an elastic sliding indicator for the active section. On phones, a bottom bar for the few main actions is the alternative. Cramming section links beside or under the headline breaks hierarchy, and stacking a second bar under the header breaks it just as much.
- If a page genuinely needs both site nav and section nav, merge them into one bar: shrink or drop the less important set on scroll, keep one background, one border, one height rhythm. Two backgrounds, two borders or two sticky strips is a failed header; redesign it into one.
- Familiar commerce controls keep their expected place, and that place is platform-relative (ux-design's Jakob thresholds decide how strong the expectation is): on a store website, account and cart sit visible at the header's top-right, clear icon plus count badge with whitespace around them, never text-only and never hidden inside the menu; on an app or app-like bottom-nav surface, the cart is a bottom tab instead, following the platform pattern. Differentiate with brand, color, photography and content, not by relocating controls people already know how to find, unless the user asks or a measured gain pays for the relearning. (Adapted in own words from @falandocomdaniel, TikTok 2026-12-01, citing NN/g 2004 and Baymard; no frames or copy reused.)
- Nav on mobile: contained horizontal scroll inside the single bar when links do not fit, page itself never scrolls sideways, anchored sections keep `scroll-margin-top` for the one bar's height so titles land fully visible.
- Scrollspy marks, it never scrolls the page. The known loop: an IntersectionObserver callback calling `link.scrollIntoView({block:'nearest', inline:'nearest', behavior:'smooth'})` on the active link inside the sticky bar. `scrollIntoView` scrolls every scrollable ancestor, document included, so marking the active section drags the page back, re-triggers the observer, and anchor clicks and manual scrolling bounce back and forth on the same section forever. Derive the active section from the real scroll position instead (scroll listener throttled by rAF, deduped so state changes once per section, `null` above the first section), set only `aria-current`/the marker, and reveal the active link by scrolling the horizontal rail alone with a calculated `rail.scrollTo({left})`, never the page. Anchor jumps stay smooth with `scroll-padding-top` on the scroller; manual momentum writes `scrollBy`/`scrollTo` with `behavior:'instant'` so a CSS smooth rule cannot turn each frame into a competing animation, manual momentum is cancelled on `touchstart`/`wheel` (the user's hand always wins), and `touchmove` is `preventDefault`-ed only when `event.cancelable`.
- Detail pass before shipping: spacing rhythm, shadow depth, border contrast, icon stroke weight, alignment of every control, hover/press/focus states actually seen in screenshots. Nothing left at browser default, nothing "close enough". Screenshot the controls themselves at 360px and 390px in both themes, not only the page top.

## Choosing, not collecting

- Name the action each animation answers before adding it. If there is no action, it is decoration and probably goes.
- One memorable motion moment per page beats ten small ones competing.
- When the user asks for an animation by name from this list, use the name they used and build that one properly instead of adding generic fades everywhere.
