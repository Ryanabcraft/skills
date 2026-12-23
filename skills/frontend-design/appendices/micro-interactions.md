# Frontend Design appendix: Micro Interactions

Part of the frontend-design skill. The core SKILL.md decides when this appendix is mandatory; its rules carry the same weight as the core. Moved verbatim from the core to keep it near 300 lines; nothing was dropped.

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
- Own the gesture, never rent it from the browser: `touch-action: none` on the track AND every child (segments, links, thumb), `-webkit-touch-callout: none`, contextmenu prevented on the surface. `touch-action: pan-y` is the known failure: it passes a perfectly horizontal emulator drag, then a real finger's first diagonal drift lets the browser/webview steal the gesture and fire `pointercancel`, so the pill will not drag on mobile. Instead run your own direction lock with horizontal bias (lock horizontal when |dx| passes the threshold and beats |dy| scaled by a bias under 1, so diagonal still selects); after lock, `preventDefault` on a non-passive `touchmove` listener so the page cannot take over. If vertical wins, scroll the page manually 1:1 from the grab point and hand release velocity to momentum, selection unchanged. Pointer Events with `setPointerCapture` only after the drag threshold, for mouse, pen and touch alike; never ignore touch pointerType in a custom drag. Cap release-velocity projection (a fraction of one segment) so snap settles into the segment under the finger instead of throwing to the next tab. No text selection, no native drag ghost, no blue tap flash. Cursor grab/grabbing where a cursor exists.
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
- Pointer Events with setPointerCapture, thumb edge-clamped inside the track inset at every frame, the same owned-gesture rule as item 4 (`touch-action: none` on track and thumb, own direction lock with horizontal bias, manual vertical page scroll when vertical wins, non-passive touchmove preventDefault after lock), no text selection, no blue tap flash. Keyboard and switch path required: the control is focusable, arrow keys or Enter/Space complete it through an equivalent confirm, and the label says so for assistive tech. A slide with no keyboard path is a failed build.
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
