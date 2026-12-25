# Frontend Design appendix detail: Buttons, toggles and feedback

Full specs for the button, toggle and feedback patterns indexed in `micro-interactions.md`. Open when building one of these controls. These are defaults with tradeoffs, not style law: user, subject and brand override them, and the general rules and hard stops in `micro-interactions.md` still apply.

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

### 6. Button morphs into progress, publish morph

- Use for publish, upload and save actions that take a second or more.
- The button shrinks into a progress bar, fills with real progress when available, then morphs back with a done state. Never fake progress past the real state. If progress is unknown, use an indeterminate sweep and say so in text.
- The fill is fluid/smooth, never teleporting 0 to 10 to 20 in visible steps. Real checkpoints may arrive coarse; render interpolates continuously between confirmed values at display refresh (`requestAnimationFrame`/spring, or a `scaleX` transition matched to the update interval, never restarted stale), percentage counting from the same interpolated value with tabular figures. Smoothing between checkpoints is honest, passing the newest confirmed checkpoint is faking: on a stall the fill eases to the checkpoint and waits, never creeps to 100 or parks at 99. A `setInterval` that adds a fixed chunk (p += 10) straight into the fill or label is a failed build.
- Implement by crossfading button and bar in the same box to avoid layout shift, fill as `transform: scaleX` origin left, transform/opacity only, never animating `width`/`top`/`left`. Interruptible and reversible from the current rendered value. Keep the label accessible with aria-live polite for done and error.
- The short form is loading to check (pattern 18 in this file): when the wait is brief and progress is unknowable, use that instead of a progress bar.
- Reduced motion: swap states with fades, fill and progress text still update to the real value without sweep or shine, check appears without drawing.

### 10. Liquid fill like, heart fill

- Use for like and favorite buttons where a small celebration fits the product. Not in dense professional tools.
- The heart fills from the bottom like liquid, surface wobbles once, then stops, with one pop, scale 1 to about 1.25 to 1, landing as the fill completes. Fill level, wobble and pop sell the effect, so keep it under 600ms total. The count beside it increments in the same moment, tabular figures so digits do not shift the row, and unliking reverses fill, pop and count. A tiny vibration may land on the pop where supported, never as the only feedback.
- Implement with an SVG heart, a clipped rect or path for the fill rising, plus the scale bounce. Toggle aria-pressed, label names the action and count, and keep the filled state visible without animation.
- Reduced motion: heart fills instantly, no wobble, no pop, count still updates.

### 18. Loading to check, in the button

- Use for a primary action with a real wait: reserve, send, confirm, save. The button is the status, no separate spinner floating elsewhere while the button looks idle.
- Sequence, same box, no layout shift: idle label, on press it answers on pointer-down, then spinner plus in-progress verb (Reserving), button disabled against double submit while keeping its label readable, then on real success a check that draws itself in about 300ms plus the done word (Reserved), held about a second, then the next step or back to idle. The check is earned by the response, never shown by a hopeful timer; if the request fails, the box shows the error in words and offers retry, it never flashes success first.
- A wait under roughly 300ms shows no spinner at all, the result lands directly; a spinner that blinks is worse than none. Known progress uses pattern 6 in this file instead. Announce done and error with aria-live; the spinner is decorative to assistive tech, the words carry it.
- On success the button pulses once to confirm: a small scale settle (about 1.04 back to 1 over roughly 250ms) landing with the drawn check and the done word, in the success color. One pulse, earned by the real result, never looping, never before the response, never on failure. The pulse is punctuation on the words, not the message; the done word and announcement carry it alone.
- Reduced motion: states crossfade, check appears whole, words unchanged, no pulse.

### 19. Slide to confirm

- Use for a consequential step that deserves deliberate travel: check-in, paying, confirming a booking. Not for routine actions, and not as decoration on a form submit.
- A thumb with an arrow sits in a track labeled with the action (Slide to confirm). Dragging moves the thumb 1:1 glued to the pointer, the filled portion of the track grows behind it and the label fades as commitment grows. Past about 85% of the track, or released with forward momentum past roughly 70%, it completes: thumb springs to the end, track becomes the done state with a check and the result word. Released short, it springs back to the start and nothing has happened; there is no half-confirmed state.
- Pointer Events with setPointerCapture, thumb edge-clamped inside the track inset at every frame, the same owned-gesture rule as pattern 4 in `micro-interactions-navigation-gestures.md` (`touch-action: none` on track and thumb, own direction lock with horizontal bias, manual vertical page scroll when vertical wins, non-passive touchmove preventDefault after lock), no text selection, no blue tap flash. Keyboard and switch path required: the control is focusable, arrow keys or Enter/Space complete it through an equivalent confirm, and the label says so for assistive tech. A slide with no keyboard path is a failed build.
- Reduced motion: the thumb still follows the hand, because that movement is the user's own; spring-back and completion settle without overshoot.

### 20. Shake on error, with words

- Use when a submitted value is rejected as a unit: a wrong code, a wrong PIN. The field group shakes once, short and small, about 8px side to side over 300ms to 400ms, then rests. Once per rejection, never a loop, never shaking the whole page.
- The shake is punctuation, not the message. The error is written next to the field in words (Wrong code, check and try again), the field gets aria-invalid and aria-describedby pointing at that text, focus stays or returns where the correction happens, and the entered value is handled deliberately: a code clears for re-entry, a form keeps what was typed. Red alone, shake alone, or a toast as the only error are failed builds.
- Reduced motion: no shake; the written error, border change and announcement carry it completely.

### 21. Copied for one second

- Use for copy actions: a code, a link, an install command. The button flips to a check plus Copied, in the success color, for about one second, then returns to its idle label. Same box, no width jump, label swap crossfades or the check draws quickly.
- The icon swaps through a short blur, not a hard cut: copy glyph blurs and fades as the check sharpens in (blur about 4px to 6px at the midpoint, roughly 200ms total), same box, no layout shift. Blur is the bridge between two glyphs that share no strokes; icons that morph geometrically (play to pause, menu to close) morph instead.
- Only on real success: if the clipboard write is rejected, the button says Copy failed and the text stays selectable by hand. Rapid re-taps restart the second cleanly, stale timers cancelled. Announce Copied politely; the visible flip alone leaves screen reader users guessing.
- Reduced motion: label swaps instantly, the one second hold stays, it is reading time, not decoration.

### 22. Disabled button that explains itself

- A gray submit with no explanation is a dead end and a failed build. The button looks disabled, muted surface, muted label, no press scale, but it stays reachable: not removed from the tab order, and tapping, clicking, focusing or hovering it answers with the first missing thing in words, next to the button (Fill in your email to continue), while the missing field is highlighted and, on activation, focus moves to it.
- Implement with aria-disabled="true" instead of the disabled attribute when the explanation must be reachable, guard the submit handler so nothing sends, and link the reason with aria-describedby. As fields are completed the reason updates to the next missing thing, and the moment the form is valid the button becomes fully enabled with its normal press feedback. Validation rules are stated before the attempt where they are knowable, format hints under fields, not only discovered through the gray button.
- The reason names the fix, not the failure: "Add your email" beats "Invalid form". One reason at a time, the first blocking one, in the order the fields appear.

### 25. Solid play button over media

- A control floating over video or a rich photo, play, mute, expand, is a solid or glass surface from tokens per subject/user request, neither mandated nor banned: hairline border, soft shadow, and the glyph in a color that holds contrast over the busiest frame, with performance and opaque-fallback checks when glass/backdrop-blur is chosen. Press answers with a small morph, scale near 0.94, release springs back.
- Label the control in words for assistive tech; a beautiful unlabeled circle is a failed build.
- Reduced motion: press morph drops to a color change, state still obvious.

### 30. Animated state icons

- Icons that carry state morph with it: play/pause, menu/close, check draw, bell once, chevron flip, heart fill. Same family, stroke weight matched to adjacent text, optical size aligned, still final state readable without motion.
- The accessible label changes with the state, animation stays under roughly 300ms and never loops for attention. Where two glyphs share no geometry (copy to check, link to copied, eye to eye-off), swap through a short blur crossfade, about 4px to 6px at the midpoint, instead of a hard cut; where they share strokes, morph the strokes. Blur on a whole card or page is decoration; blur as a 200ms bridge between two states of one small icon is the technique.
- Reduced motion: instant swap, label and state unchanged. Animated icons everywhere is noise; two or three stateful places per screen is plenty.
