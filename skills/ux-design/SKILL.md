---
name: ux-design
description: Audit and improve whether people can actually use a product: heuristic evaluation with severity ratings, information architecture and navigation, flows, forms and error recovery, cognitive load and UX laws, WCAG 2.2 AA accessibility beyond the basics, trust and dark-pattern bans, proportionate user research (interviews, usability tests, card sorting, tree testing) and honest UX metrics (task success, SEQ, SUS, HEART). Use when reviewing an existing interface or flow, planning research, structuring navigation, fixing checkout, onboarding or forms, or asking why users get stuck, drop off or make errors. For visual identity and building the page use frontend-design; this skill judges if the task works. Auto-trigger PT/EN: UX, usabilidade, checkout, formulário, onboarding, acessibilidade.
---

# UX Design

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words, principles only, no text copied: Jakob Nielsen's 10 usability heuristics and severity scale (Nielsen Norman Group, 1994, reviewed 2024); Jon Yablonski, Laws of UX (lawsofux.com); Jakob Nielsen's standardization thresholds (NN/g, The Need for Web Design Standards, 2004) and Baymard Institute's cart-placement guidance (guideline #607), summarized; the cart-placement lesson sequence adapted in own words from @falandocomdaniel (Daniel Machado), TikTok 2026-12-01, no frames or copy reused; W3C WCAG 2.2 (Recommendation, 2023); Apple Human Interface Guidelines and Google Material Design 3 foundations (summarized, no assets); Steve Krug, Don't Make Me Think, and Don Norman's affordance, signifier, mapping and feedback ideas, summarized; Harry Brignull's deceptive-pattern taxonomy (deceptive.design) and the US FTC 2022 report on dark patterns, summarized; Google's HEART framework (Rodden, Hutchinson and Fu, 2010), John Brooke's System Usability Scale (1986) and Jeff Sauro's SEQ and sample-size guidance, summarized. Audit procedure also adapted in own words from MIT-licensed agent skills read for comparison: wondelai/skills ux-heuristics, mastepanoski/claude-skills (nielsen-heuristics-audit, wcag-accessibility-audit), cuellarfr/design-skills (ux-research, design critique), szilu/ux-designer-skill and sickn33/agentic-awesome-skills design-ux (separate judge, task trace). Nothing from any of them is vendored; install originals from source if wanted. Where this skill and frontend-design overlap, frontend-design owns how it looks and moves, this skill owns whether a first-time person can finish the task, and website-compliance owns the law. AI gate and five-state/empty-cause rules below are adapted in own words from a 29-video design batch the user supplied on 2026-12-23, principles only, no frames or copy reused.

## Start from the task, not the screen

- Name the primary task in the user's words and what done looks like: "pay the right bill, right amount, first try", not "checkout screen". Every audit, flow and metric hangs off that sentence. A screen with no task is decoration; a task with no clear end state is unfinished.
- Judge as a first-timer with no briefing. If the person must be told how, the interface failed to say it. Expert shortcuts are added on top, never instead of a legible first path.
- Before auditing or restructuring, research the subject's best real products the same way frontend-design requires: view them, list principles taken and not copied, show the proof. For UX the reference is a working flow, not a screenshot: walk the competitor's signup, search, checkout or cancel path step by step and note where it asks, confirms and recovers. Never copy a reference's brand, copy or screens.

## Heuristic audit: the method, not a vibe

Run this when asked to review, audit or improve an existing interface. A heuristic audit predicts problems; it does not replace watching real users, and the report says so.

- Separate reviewer: whoever built the interface does not grade it. Review the rendered product in its default first-load state, wide and narrow, and capture a task trace: screenshot each step of the primary task actually performed, including one deliberate mistake and one dead end. Grading from code or from the builder's narration is a failed audit.
- Independent passes first, discussion after. One evaluator finds roughly a third of the problems; three to five independent passes find most of them. For an agent, that means separate passes with different lenses (first-timer task walk, error and recovery walk, keyboard and screen-reader walk, narrow-phone walk), findings written before merging, duplicates merged after.
- Rate every finding 0 to 4 by frequency, impact and persistence together: 0 not a problem, 1 cosmetic, fix if time, 2 minor, 3 major, fix before the next release, 4 catastrophe, fix before anyone else uses it. Severity is what it costs the person, not how much it annoyed the reviewer. A blocked payment is 4 however pretty; a misaligned label is 1 however visible.
- Report findings located and fixable: screen and element, heuristic broken, what the person experiences, severity, concrete fix. No score without the findings under it; a single number out of ten with no located problems is theatre. Fix order is severity first, clustered by surface, then re-walk the same task trace to prove the fix.

| # | Heuristic | Check in this interface | Typical violation |
|---|---|---|---|
| 1 | Visibility of system status | Every action answers at once; current place, selection, mode and progress always legible | Pay button stays live and silent, person taps twice |
| 2 | Match the real world | Labels are the user's words, order follows the real task, no internal codes | "ERR_4021 entity mismatch" shown to a shopper |
| 3 | User control and freedom | Clear exit, back, cancel and undo on every path, no trapped flow | Deleting has no undo; modal has no close |
| 4 | Consistency and standards | Same action, same name, place and look everywhere; platform conventions kept | "Remove" here, "Delete" there, different results |
| 5 | Error prevention | The mistake is hard to make before it needs a message | Date field accepts 31 February; destructive button beside the primary |
| 6 | Recognition over recall | Options, state and prior entries visible or one tap away, nothing carried in memory across steps | Code shown on step 1 must be retyped on step 3 |
| 7 | Flexibility and efficiency | Shortcuts, defaults, recents and bulk actions for repeat users, invisible to beginners | Daily task takes the same nine taps forever |
| 8 | Aesthetic and minimalist design | Every element earns its place; extra content competes with the task | Three banners, two popups and a chat bubble over the form |
| 9 | Recognize, diagnose, recover from errors | Plain words: what happened, why, how to fix, input preserved | "Invalid input" with the form wiped |
| 10 | Help and documentation | Help findable at the point of need, task-scoped, never required for basic use | FAQ exists but nothing links to it from the stuck step |

## Cognitive load: laws beyond Fitts, Hick and Doherty

Fitts (big and near), Hick (few choices, one recommended) and Doherty (answer inside roughly 400ms) live in frontend-design and still apply. These decide the rest:

- **Jakob: convention beats cleverness, and it is measurable.** People spend most of their time in other products, so nav, cart, search, back and close behave the way they already know. Before moving a familiar control, count how the comparable products this audience actually uses place and behave it (the reference walk above): 80% or more doing it the same way is a de facto standard, 50-79% a convention, under 50% no settled expectation yet, only confusion to design clearly through (Nielsen's 2004 thresholds, summarized). The burden of proof rises with the share: breaking a standard or convention is a default to avoid, not a ban, and it earns its place only with a measured task gain large enough to repay relearning, never with novelty alone; a small competitor count is an estimate, not precision. Differentiate the content, product, brand, color and photography; the placement and behavior of familiar controls are the shared part. An explicit user request, accessibility or a genuinely better measured result overrides this default, and then the new place is taught in place.
- **Convention is platform-relative, not universal.** The same function legitimately moves between surfaces: on a commerce website the cart sits visible in the header's top-right, clear icon and count badge with room around it, never a text-only link buried in a menu (Baymard's current guidance, summarized); in a native app it belongs in the bottom tab bar, following Material 3 on Android and the HIG on iOS, as Amazon's app does. Copying the web placement into the app, or the app placement onto the web, breaks the expectation even when the product is internally consistent. Judge placement against the platform and category the person just came from, not against your own other surface.
- **A big change gets an opt-in and a way back.** A redesign that moves familiar things is not forced overnight on everyone: offer the new look as a preview people can try, keep a plainly labeled return to the classic version, ask for feedback at the switch, and stage the rollout while watching task success (YouTube's 2017 redesign did exactly this). Proportionate, not theatre: a small site can announce and ship, and maintaining two interfaces costs real work, so time-box the legacy version and remove it once the new one proves itself. The point is that relearning is a cost the product pays down gradually, not a surprise it dumps on the first visit.
- **Working memory is about four chunks.** Miller's 7±2 was about chunks, and later work puts unrehearsed capacity near four. Group into meaningful chunks (card numbers in fours, settings under named groups, a long form in named steps), show state instead of asking memory to carry it, and never use the number as a hard cap on a well-grouped list.
- **Tesler: complexity moves, it does not vanish.** Every product has irreducible complexity; the design choice is who absorbs it. Push it into the system: smart defaults, autofill, inference, format tolerance (accept the phone number however typed, format it yourself). A form that makes the person do the system's bookkeeping is the failure.
- **Aesthetic-usability effect, with its warning.** A polished interface is perceived as easier and earns tolerance for small friction, which is why frontend-design's bar matters. It also masks real problems in testing: a beautiful prototype can pass a review a plain one would fail. Audit the task trace, not the polish, and test ugly flows early.
- **Peak-end: memory is the worst moment plus the ending.** People judge a flow by its most intense point and how it ended, not the average. Kill the single worst friction, and invest in the final step: confirmation that says what happened, what happens next and where the receipt lives. A rough checkout taints a good product; a clear ending rescues a long form.
- **Goal-gradient, honestly.** Effort rises near the finish, so show real progress and remaining steps. A progress bar that lies about distance, or a head start invented to hook, is a dark pattern, not motivation.
- **Serial position and von Restorff.** First and last items are remembered; the one different item is noticed. Put the important action first or last in a list, and make exactly one element per view stand out. If everything is highlighted, nothing is.
- **Zeigarnik, with an ethics line.** Unfinished tasks nag, which helps a saved draft resume; using open loops to manufacture return visits, streak anxiety or guilt is manipulation and banned below.
- **Gestalt grouping before decoration.** Proximity and common region say what belongs together before any border or card does: gap between groups at least twice the gap within, related label and field closer than either is to the next pair. If grouping needs a box around everything, the spacing failed first.
- **Affordance, signifier, mapping, feedback.** A control must look like what it does (signifier), sit where its effect happens (mapping: the switch beside the thing it switches, slider direction matching the value), and answer immediately (feedback in words and state, not color alone). A beautiful control nobody recognizes as tappable is a label.

## Information architecture and navigation

- Structure follows the user's mental model, never the org chart or the database. Group by the task or thing the person came for, name groups in their words, and test the names: if a label needs explaining, it is the wrong label.
- Wayfinding on every screen: where am I, where can I go, how do I get back. Current section marked in words and state, not color alone; breadcrumbs or a clear back path on anything deeper than two levels; deep links land with context, not orphaned.
- Breadth over depth for finding, depth only with progress. A shallow, well-labeled structure beats a deep tree of vague categories; past roughly three levels without search or breadcrumbs, people stop browsing and start guessing.
- Search is part of the architecture on content-heavy products, not an afterthought: prominent where the catalog is large, forgiving of spelling, filters and facets named as users name them, zero-results state that offers the nearest real alternatives and a way to broaden, never a dead end.
- Validate structure before building it when the stakes justify: card sorting to discover groupings (open for discovery, closed to check an existing one), tree testing to check whether labels alone lead people to the right place. Proportionate versions below; a five-person tree test beats a week of arguing about labels.
- One navigation system per level, consistent place and order across screens, help and contact in the same relative spot everywhere (also a WCAG consistent-help requirement). Moving the menu between sections is a heuristic-4 violation however fresh it looks.

## Flows, forms and error recovery

- Constraints before confirmations, undo before warnings. Make the wrong action impossible or harmless first (disable the impossible date, separate and shrink the destructive action, default to the safe choice); confirm only the truly irreversible, naming the exact consequence and object. A confirm dialog on everything trains people to click through the one that mattered.
- Every flow complete end to end: entry, main action, pending, confirmation, failure, expiry, the other person's side, and the return path. Drafts survive interruption: leave mid-form, come back, entries intact. Never ask again for what the person already gave in the same process; prefill or offer it for selection.
- Forms ask only what the task needs, in the order the person thinks of it, one topic per step on long forms with honest progress. Label above the field, persistent, never placeholder-as-label. Correct input type and autocomplete tokens so the phone keyboard and password manager help instead of fighting. Accept formats loosely, normalize silently, show the normalized value.
- Selection lists follow reading direction: checkbox and radio at the leading edge before the label, top-aligned with the first line when the label wraps, whole row tappable including the label text, trailing edge reserved for price and detail. Centered boxes on wrapped labels and dead label text are audit findings; the iOS trailing checkmark in single-choice lists is the platform exception, not the web default. (Adapted from @falandocomdaniel, TikTok 2026-11-28.)
- Validate at the right moment: on leaving a field or on submit, not on every keystroke; revalidate as they fix. Error anatomy, always: which field, what is wrong in plain words, how to fix it, with the person's input preserved, focus moved to an error summary that links to each field, errors announced to assistive tech and never carried by color or shake alone.
- Defaults carry the common case, and say so. Pre-select the recommended plan, the usual address, the last-used option, visibly changeable. A default that commits money, consent or data sharing is not a default, it is a dark pattern.
- Empty, loading, error and success states are designed exits, not dead ends: empty says why and offers the first action; error offers retry that keeps context; success says what happened, what is next and how to undo or find it later. Frontend-design owns how these look; this skill owns that they exist and lead somewhere.

## Accessibility beyond the basics: WCAG 2.2 AA

Contrast, alt text, labels and keyboard access are the floor, already required by frontend-design and website-compliance. AA in full adds what audits actually fail on:

- Focus never hidden: a sticky header, banner or chat bubble must not fully cover the focused element (2.4.11); scroll padding accounts for fixed bars, and the focus ring is visible, thick enough and never removed for looks.
- Dragging has a non-drag path (2.5.7): reorder, slider, map pan and swipe actions also work by single taps, buttons or a typed value. This includes this repo's own drag-selection pills and rails: click, tap and arrow keys reach the same result, or it fails.
- Target size floor is 24×24 CSS px (2.5.8); this repo's bar stays 44px for touch. Small targets need spacing, not hope.
- No redundant entry (3.3.7) and accessible authentication (3.3.8): never re-ask what was given in the same process; sign-in must not depend on memory or puzzle tests alone, paste and password-manager autofill are never blocked, codes can be pasted whole.
- Consistent help (3.2.6), consistent navigation and identification: help, contact and repeated components keep the same place, name and behavior across pages.
- Reflow and zoom: content works at 320px wide and 400% zoom without two-dimensional scrolling or loss; text spacing overrides do not clip; headings and landmarks describe the real structure, one main, labeled repeated regions, heading levels not skipped for looks.
- Non-text contrast 3:1 for control boundaries, icons that carry meaning and focus indicators; state never by color alone; status changes (saved, error, count) announced via live regions without stealing focus; motion respects reduced-motion and nothing flashes more than three times a second.
- Cognitive access is accessibility: plain language, short sentences, one idea per step, predictable behavior, generous time limits with warning and extension, instructions that survive being read once.
- An automated scan is a smoke test, not conformance. It cannot judge alt quality, focus order sense, error wording or whether the task completes. Proof is a keyboard-only walk of the primary task plus a screen-reader pass over names, roles and states, reported with what was and was not tested. Claiming AA from a scanner score alone is a failed audit.

## Trust: dark patterns are banned, persuasion is not

The test: would the person still choose this with full information, equal effort both ways and neutral wording? If not, it is manipulation, however well it converts. Banned, named so they can be flagged on sight:

- Roach motel: joining in one tap, leaving buried, phoned or retention-gauntleted. Cancel, delete account, unsubscribe and reject are as easy, as findable and as few steps as their opposites, in the same place.
- Confirmshaming and trick wording: the decline option is neutral ("No thanks"), never guilt, fear or a double negative the person must parse to refuse.
- Hidden costs and drip pricing: total price, fees, renewal amount and date shown before commitment, not revealed step by step at the end. Sneak-into-basket, pre-checked add-ons and consent boxes are the same violation.
- Forced continuity: trial-to-paid conversion, renewal and price rises disclosed at signup in plain words, reminded before charging, cancellable in the product. Silence is not consent.
- Fake urgency and scarcity: countdowns that reset, stock claims without real stock, "someone just bought" popups that are not real, viewers-count theatre. Real deadlines and real stock, stated once, are information.
- Misdirection and disguised ads: the privacy-protective or cheaper choice is not shrunk, grayed or hidden; ads and sponsored results are labeled as such; close marks close, they do not open the offer.
- Nagging and obstruction: repeated prompts after a clear no, permission walls before any value, forced account creation where guest flow works. Ask once, remember the answer, offer again only when context genuinely changes.
- Privacy zuckering: sharing defaults set wider than the person would choose, consent bundled so refusing one thing refuses everything, reject-all harder than accept-all. Accept and reject get equal prominence, always.

Persuasion that stays: a clear offer, honest proof near the claim, one recommended option with the reason, real scarcity and deadlines, progress that tells the truth. Conversion work in frontend-design operates inside this line; a tactic that needs the person not to notice is out.

## Research, proportionate to the decision

Match the method to the question and the stakes; a landing page tweak does not need a diary study, and a checkout redesign does not get decided by opinion.

| Question | Method | Honest size |
|---|---|---|
| Why do people do this, what do they need | Interviews about past behavior, contextual inquiry | 5-8 per distinct audience, until answers repeat |
| Can people finish this task, where do they break | Moderated or unmoderated usability test, real tasks, think-aloud | 5 per round, fix, test again; rounds beat one big study |
| How should this be grouped and named | Card sorting, then tree testing the labels | 15+ qualitative sort; tree test 20+ for a rate worth quoting |
| How many, how often, how much | Survey, analytics funnels, support-tag counts | Sized for the claim; percentages from 12 people are anecdotes |
| Which version works better in the wild | A/B test | Only with traffic to power it and a guardrail metric; otherwise it is noise with a chart |

- Recruit people like the real audience, not convenient colleagues who know the product. Screen for the behavior, not the demographic alone. Tasks are scenarios with a goal, never instructions that name the button; leading questions and teaching during the test invalidate it.
- Ask about the last time they actually did the thing, not whether they would use a hypothetical. Stated intent is the weakest evidence; observed behavior and past behavior outrank it.
- Synthesize into findings tied to decisions: affinity-group observations, name the pattern, link each recommendation to evidence. Personas and journey maps are built from that evidence or labeled proto and treated as hypotheses; an invented persona with a stock photo and quote is fiction, and presenting it as research is a failed deliverable.
- An agent simulating users is a heuristic audit, useful and cheap, and it is labeled that way. It never becomes "users said", never invents quotes, counts or satisfaction scores, and never substitutes for the five real people when the decision is expensive.
- Consent and care: tell participants what is recorded and why, let them stop, mask personal data in recordings and reports, pay or thank people fairly. Research that tricks its participants fails the same trust test as the product.

## Metrics and validation: prove it helped

- Choose metrics from the goal, not from the dashboard: write the goal, the signal that would show it, then the metric (HEART: happiness, engagement, adoption, retention, task success, pick the rows that fit, not all five). Conversion alone cannot say whether the experience helped or merely pressured.
- Task success first: share completing the primary task correctly, with partial success reported separately, never averaged into a fake number. Pair with time on task (skewed: geometric mean under roughly 25 people, median above), error count defined before testing, and SEQ, one 1-7 ease question right after the task. SUS after a session measures perceived usability, average near 68, and is not a percentage; pair it with task success or it flatters.
- Sample honesty: five people find problems, they do not estimate rates. Quoting "80% success" from five users, or an A/B winner without power, is inventing precision. Report n, task wording and who was tested beside every number.
- Baseline before, same tasks after. A redesign claim needs the before number measured the same way, plus a guardrail that must not worsen (errors, support contacts, refunds, accessibility failures) so a conversion win bought with confusion is caught.
- Live signals close the loop: funnel drop-off by step, validation errors per field, rage clicks and dead clicks, search terms with zero results, support contacts per thousand sessions. Analytics say where and how many; research says why. Either alone misleads.
- Validation gate for a UX change: the primary task re-walked on the built product (task trace, narrow and wide, keyboard path), severity 3-4 findings from the audit closed or explicitly accepted by the owner, no new dark pattern, accessibility checks above passed, and the metric that will prove it named with its baseline. "Feels better" is not validation.

## AI feature gate and the five states

Defaults proportionate to stakes, like the rest of this skill; the user's explicit choice overrides style, never honesty about what the machine did.

- Label AI where the person reads it: generated, suggested or auto-filled content says so in place, in plain words, before the person acts on it. Passing AI output off as human, expert or verified is deception and fails the trust rules above.
- Show grounds when a decision rides on it: source, data used, or confidence in honest form (a range or a plain "unsure, check this"), never a fake precise percentage. If the system cannot say why, it says that and lowers its claim.
- The person stays in charge: edit, reject, undo and redo-by-hand are always reachable, the manual path remains complete without the AI, and accepting is never easier than declining. AI pre-fills are suggestions the person confirms, especially money, identity, health and anything sent to another person.
- Failure is a designed state: timeout, refusal, empty or nonsense output falls back to the manual path with input preserved and a plain explanation; the task never blocks, spins forever, or loses work waiting on a model. Pending state names what is happening and offers cancel.
- Privacy and consent: what leaves the device or account, to whom, and for what is stated before first use; sensitive data is not sent by default; opting out of the AI path does not punish the person with a broken product.
- Five-state check on every data surface in the audit: loading, empty with its cause (nothing yet vs filtered to none vs no permission, each with its own exit), partial failure (loaded parts work, failed parts say so in place), failure with recovery, and overflow (too much/long/many with a path to the whole). An audit that only walked the populated happy path is incomplete; severity rates the missing state by how stuck it leaves a first-timer.
- Spec sheet handoff for flows: task, entry points, states including the five above and the AI gate, error recovery, metrics and open questions on one page, so the next person or agent continues the flow without re-deriving it. Skipped only for throwaway work, named as skipped.

## Report format

Lead with the verdict in plain words: can a first-timer finish the primary task, and what stops them. Then findings by severity, each located, heuristic or criterion named, person-impact stated, fix concrete. Then what already works and must not regress, the research or metric evidence behind claims, and what was not tested (real users, screen reader, live data) named plainly. Counts over adjectives: tasks walked, widths, findings per severity, n for every number.
