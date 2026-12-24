---
name: planning
description: "Turn a vague idea into a confirmed plan by interviewing the user over a design tree, asking only the frontier questions whose prerequisites are settled, each with a recommended answer. Use before a big build, redesign, purchase, migration, or any work with open decisions, and whenever the user asks to be grilled or to stress-test a plan. Do not use for a direct order with no open decision. Auto-trigger PT/EN: planejar, plano, migração, decisão, planning."
---

# Planning

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words from mattpocock/skills grill-me and grilling (MIT, Copyright Matt Pocock). Credit stays here. The guidance below is rewritten, not copied.

## The point

**Reference research, mandatory:** Before planning, research the best real references for this subject: official docs and 2-3 strong examples of the same kind of project/plan when available; read them, list what structure or risks are taken and what does not apply, and plan against that bar. If offline, say so and state assumptions as the fallback. Never copy protected plans or text wholesale. Final QA compares the plan against those references; skipping reachable references means the plan is not done. Proof, not promises: show the person the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count.

Most bad builds are decided badly, not coded badly. Planning means exposing every decision the work depends on, settling each one with the user, and only then acting. A plan the user never confirmed is a guess with headings.

## When to grill, when to just do it

- Grill when decisions are genuinely open: scope, audience, approach, trade-offs, what success looks like, what is out of scope.
- Grill when the user asks for it, says grill-me, or wants their thinking stress-tested.
- Do not grill a direct order with no open decision. Execute it. Interrogating the user about settled work wastes their time and teaches them to ignore your questions.
- Read the complaint or request first. If the user already named the problem, plan around that problem, not around the topic you expected.

## Map the design tree

- Write the plan as a tree. The trunk is the goal in one sentence. Each branch is a decision, and hanging off it are the decisions that only make sense once that one is settled.
- Name the branches before asking anything: goal and success criteria, scope and non-goals, audience or user, approach and alternatives, constraints (time, money, platform, existing system), risks and unknowns, and how the result will be verified.
- A decision you cannot place on the tree is either decoration or a missing branch. Find its parent or cut it.

## Ask the frontier, in rounds

The frontier is every decision whose prerequisites are already settled: the questions you can ask now without guessing at answers you have not heard yet.

- Ask the whole frontier in one round, not one question at a time across ten messages.
- Number each question. Give it a short title, one or two sentences of body, then your recommended answer on its own line.
- Word each question so a plain yes accepts the recommendation. The user should be able to answer a whole round with "yes, yes, no, use the other one".
- Recommend, do not just list options. A recommendation carries your judgement and gives the user something concrete to push against. State the trade-off in one line when it matters.
- Keep a question whose answer depends on another question still open in this round for a later round. Asking it now forces the user to decide twice.
- Keep rounds short. Five sharp questions beat fifteen soft ones. If the frontier is huge, the trunk is probably two goals; split it.

When the decision is what to include, present three lists in plain, easy words: add, optional (only if it compensates, with the limit), and reject (with the blunt reason). Explain each item by what the user will see and feel, not by jargon. For interface work, settle the surface mode early: persuade, operate, read or experience; it decides how much layout and motion freedom the rest of the plan gets.

Format:

```text
❓ Q1 - Short title
One or two sentences framing the decision and why it matters.
➡️ Recommended answer, with the trade-off in one line.
```

## Facts are yours, decisions are the user's

- Finding facts is the agent's job, never the user's. If a frontier question needs a fact from the codebase, the docs, the market, or the environment, look it up before asking. Never ask the user for anything you could check yourself.
- Bring facts into the round as settled ground: "The current system already does X, so the open decision is Y."
- Decisions belong to the user. Put each one to them and wait. Do not silently decide scope, price, audience, or taste on their behalf and present the result as agreed.
- When the user answers with a correction instead of a choice, take the correction. It usually means the tree was wrong, not that they are being difficult.

## Reshape the tree each round

- Every answer settles a branch and pushes the frontier outward, unblocking questions that depended on it. Recompute the frontier and ask the next round.
- Track settled decisions explicitly as you go, in a short running list the user can see. Memory of "we agreed something" is not a record.
- When an answer kills a branch, say so and prune everything under it. Do not keep asking questions about work that no longer exists.
- Surface contradictions the moment they appear: two settled decisions that cannot both hold are a frontier question, not a problem for build time.

## Risks, unknowns, and the smallest first step

- Name the biggest risk and the biggest unknown before confirming. If an unknown can be retired cheaply with a spike, a prototype, or a lookup, propose that as step one instead of planning around it.
- Prefer the smallest first step that proves the riskiest assumption. A plan whose first deliverable is the whole thing has no checkpoint where being wrong is cheap.
- State what will not be done. Non-goals prevent scope creep better than goals prevent drift.

## Confirm shared understanding, then act

- The session is done when the frontier is empty: every branch visited, every fact looked up, nothing left silently assumed.
- Close by restating the plan in the user's own terms: goal, settled decisions, non-goals, first step, and how success will be verified. Ask them to confirm.
- Do not act on the plan before the user confirms shared understanding. Building early converts open decisions into sunk cost.
- Confirmation covers the plan as stated. New scope, publishing, buying, account actions, or background work still need their own explicit permission.

## After confirmation

- Turn the confirmed plan into ordered steps, each with a verifiable done condition. A step without a check is a hope.
- Keep the settled-decisions list with the work. When reality contradicts a decision mid-build, stop and re-grill that branch instead of quietly improvising.
- If the user reverses a decision mid-stream, stop immediately, confirm what has and has not happened yet, show the exact change, and let them decide again.

## Interview output contract and persistence (2026-12-23 batch)
When enough is known to remove guesswork, stop asking and produce: concise spec summary, every assumption listed, open risks listed, then ask whether to turn it into an implementation plan. Long or multi-session work persists plan, findings and progress in files that survive a cleared conversation; short tasks do not create file litter. Credits adapted: Codesistency, Andre Lug.
