# Frontend Design appendix detail: Loading, lists, forms and optional moments

Full specs for the loading, list, form and optional-moment patterns indexed in `micro-interactions.md`. Open when building one of these. These are defaults with tradeoffs, not style law: user, subject and brand override them, and the general rules and hard stops in `micro-interactions.md` still apply.

### 5. Skeleton to content reveal

- Use only when content loads async, the wait is real, and the layout is known ahead, like cards and lists. Not for instant local content, not for a button action (the button carries it, pattern 18 in `micro-interactions-buttons-feedback.md`), not on refetch where previous data stays, and not as the default loading state for every region. Skeleton everywhere is a poor default; when the user wants that system, execute it without blink or layout shift.
- Gray blocks in the real layout shape, a soft shine passes, then content fades and rises a few pixels in place. Same size before and after, so nothing jumps.
- Implement skeleton blocks with a moving gradient, aria-busy true on the region plus a spoken loading status, then swap to content with opacity and translateY 6px to 0 over 300ms, staggered 40ms per item at most. Error and empty states replace the skeleton in the same space with a retry, and a timed fallback guarantees the skeleton never stays forever.
- Reduced motion: no shine sweep, content appears with a short fade. Screen readers get a loading status, not the skeleton.
- The swap itself has six named styles, adapted from @chodho_dev (Choma Dhova Dev), who ran all six on the identical card (avatar, photo, three text lines) so the choice is about the transition, not six different cards. Pick one per surface by content type and keep it consistent across the product; mixing swap styles card by card reads as six different apps:
  1. **Shimmer then fade**: a light sweep travels the blocks while waiting, then content fades in place. The safe default for mixed cards.
  2. **Pulse then crossfade**: blocks breathe (opacity oscillation, no traveling light), then crossfade to data. Quieter for dense dashboards and dark surfaces where a sweep glares.
  3. **Blur-up**: a real low-resolution preview (tiny image, blurhash, or dominant-color placeholder) sits blurred in the photo's exact box and sharpens as the full image decodes. Best for photos and the creator's own pick of the six. The preview must be real data, never a blurred gray box pretending to be a preview; without a preview asset, fall back to shimmer-fade.
  4. **Stagger cascade**: pieces arrive one by one in reading order, avatar then title then lines, 30-50ms apart, total cascade capped around 400ms so the last line is never held hostage. Best for lists and feeds.
  5. **Wipe reveal**: data sweeps in from the left behind a `clip-path: inset()` edge. Directional and brand-led; on RTL surfaces the wipe follows reading direction.
  6. **Morph**: each gray block reshapes into the real element it stood for, circle into avatar, bar into title, rectangle into photo, via FLIP or `view-transition-name`. The strongest continuity, and only honest when block geometry truly maps to the content; a block that morphs into a differently-shaped element jumps and exposes the trick.
- Perceived-speed rules for every style: the swap starts the moment data is ready, never delayed to complete a shimmer cycle, a pulse breath, or a cascade; total swap roughly 200-400ms; transform, opacity and clip-path only, no animating width/height except a true morph measured with FLIP; content is readable mid-swap, never blurred text held for effect; reduced motion collapses all six to a short crossfade. Comparing swap options for a user: hold the loaded card identical across variants and change only the swap, with a visible index naming the current variant.

### 26. Toast stack with undo

- Use for saved, deleted, copied, sent and network-error outcomes. Prefer undo over confirmation: act, announce, offer Desfazer/Undo for a few seconds; confirm dialogs stay for irreversible or money actions.
- Stack at most three, newest nearest the thumb or corner, transform/opacity only, pause the timer on hover and focus, never steal focus, `aria-live` polite (assertive only for blocking errors), dismiss button reachable, and the same outcome also reflected inline where the thing changed. Toast as the only record of an error is a failed build. Toast surface and text keep contrast in both themes (an inverted surface that works in light can vanish in dark; check the settled dark frame).

### 28. FLIP list and optimistic rollback

- Reorder, filter and delete animate from measured old positions to new ones (FLIP: first, last, invert, play) with transform only; siblings close the gap while the leaving item exits, focus never lands on a removed node, long lists virtualize instead of animating hundreds of rows.
- Optimistic UI only where failure is cheap and reversible: show the result at once, and if the server refuses, revert visibly in place, restore the prior value and announce the failure with retry. Optimistic success with no rollback path is faking the result.

### 29. View Transitions, progressive

- Use for list-to-detail continuity, shared image/title, and theme change where the browser supports it; name few elements, keep the rest a short crossfade, focus and URL/title move with the view, back reverses the path.
- No support means plain navigation, never a broken wait. Reduced motion disables the transition entirely. A full-screen snapshot that janks on a weak phone loses to the crossfade; measure before keeping it.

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
- Wrong code shakes once with the error written and announced (pattern 20 in `micro-interactions-buttons-feedback.md`), attempts remaining stated honestly, resend has a real cooldown shown in words. Never block paste; blocking paste in a code field is a failed build. Boxes are flexible width (`flex: 1 1 0; min-width: 0` with a max) aligned to the grid from 320px to desktop, never fixed pixels that wrap or overflow a 360px card. State color does not leak: a success-colored message reset to error (and back) clears the previous state's color/class, in OTP and every form status.

### 38. Contained reveal, bento, static noise

- Text reveal: title lines rise and fade once, fast, real text in the DOM from the start, never waiting on animation to be readable, blur only on large type and dropped on weak phones. Image reveal: the photo opens through a mask, a clip-path or mask inset easing from a slit or circle to the full frame over roughly 500ms to 800ms while the image itself settles from a slight scale, aspect-ratio reserved so nothing jumps, alt present from the start, and the reveal never delays seeing the photo: a slow mask over content the person came for is a preloader in costume. Mask reveal is for media entering once, not for every card in a list, and it is contained inside its own frame, never clipping neighbors. Reduced motion: photo simply present, no mask travel.
- Bento is a layout for genuinely unequal content, stacking in reading order on phones; six simultaneous animations inside it is a vitrine, not quality. One cell may carry the motion moment, the rest stay quiet.
- Static subtle noise or dot/grid pattern is the cheap anti-plastic texture: small static asset, low opacity, contrast rechecked over it. Animated grain, animated aurora and shader backgrounds are rejected defaults (see the general rules in `micro-interactions.md`).

### 39. Optional spotlight, border beam, logo marquee

- Optional, one shine moment per screen. Spotlight/card glow follows the pointer on desktop only, declared as such, throttled to animation frames, content fully readable with no hover; on touch it simply does not exist and nothing is hidden behind it.
- Border beam orbits one highlighted element that truly needs the eye (featured plan, running task); five beams is a Christmas tree. Pause offscreen and under reduced motion.
- Logo marquee only with real logos the user may show, pause on hover, focus and a visible control, still under reduced motion, duplicated track hidden from assistive tech. Text meant to be read never marquees.

### 40. Optional rare moments

- Confetti: once per real milestone (first publish, goal reached), short, never blocking the next step, off under reduced motion, never on routine clicks. If it fires weekly for the same person, it is too often. One loop at a time: a guard stops rapid re-taps stacking animation loops/canvases, and the canvas cleans up after itself.
- Pull-to-refresh: feeds and lists that genuinely change only, with a visible refresh button too, never hijacking page scroll elsewhere; the pull gesture itself must not scroll the page while it engages (`overscroll-behavior`/touch-action scoped to the feed), and releasing short does nothing. Dynamic-island status: only real live status (timer, upload, order) in a glanceable pill with one action, never a fake notch costume, never covering content.
- Stacked cards: three to five, sticky stack for storytelling steps, reading and focus order stay linear, skip path exists. Parallax: one layer, a few px, transform only, off under reduced motion; strong parallax is the nauseating classic and is rejected. Tilt and lens stay desktop-only curiosities, excluded on touch and never required to read or buy anything.
