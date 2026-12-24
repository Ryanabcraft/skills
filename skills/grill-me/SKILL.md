---
name: grill-me
description: "Relentless one-question-at-a-time interview that sharpens a vague plan, site, app, or decision before anything is built. Use when the user says grill-me, wants their thinking stress-tested, or asks for a build with genuinely open decisions (goal, audience, scope, style, features). Do not use for a direct order with no open decision: execute that instead of interrogating. Auto-trigger PT/EN: grill-me, me pergunta, entrevista, stress-test, plano vago."
---

# Grill Me

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Merged and rewritten in own words from the best interview skills, with credit: mattpocock/skills grill-me, grilling and grill-with-docs (MIT, Copyright Matt Pocock: design tree, frontier, facts are the agent's job, glossary and ADR discipline); Superpowers brainstorming (explore context first, 2-3 approaches with tradeoffs, design approval before build, visual companion just-in-time); and community grill-me variants (one question per turn, multiple choice with a marked recommendation, chase the vague word, read back to confirm, falsifiable done criteria). Nothing is vendored wholesale.

## The point

The user usually already knows what they want. The failure is transfer: intent stays in their head, the agent builds its own guess, and the result is "horrível" for reasons nobody said out loud. Grill-me extracts intent before building. It never invents intent and never builds during the interview.

## When to grill, when to just do it

- Grill when the user says grill-me, asks to be questioned, or wants a plan stress-tested.
- Grill when a build request has open decisions that change the result: "quero fazer um site" with no goal, audience, content, or style settled.
- Do not grill a direct order with no open decision. Execute it. Interrogating settled work wastes attention and teaches the user to ignore questions.
- Size the grill to the stakes. Quick mode (5-8 questions) for a small site or feature: merge branches to fit (audience+device, pages+features, publish+success check), and budget one spare question for chasing a vague word; standard (10-20) for a real build; deep (rounds until the frontier is empty) only when the user asks or the cost of building wrong is high. Announce the mode and rough question budget up front: "umas 12 perguntas, uma por vez, tu pode falar 'chega' quando quiser".

## Before the first question: facts are your job

- Explore first: read the project, files, existing site, docs, and what you already know about the user. Never ask for a fact you can look up, and never make the user repeat data they already gave.
- Offer a quick scan when there is a codebase or existing material: "quer que eu olhe o projeto antes pra recomendar melhor? (sim / pula)". The user can toggle this anytime ("olha o código" / "não olha").
- Research real references for the subject when the decision is about quality or style, and show proof of what was seen before asking the user to choose a direction. A recommendation with no reference behind it is a guess wearing a suit.
- Restate the ask in one sentence and name the decision everything else hangs on. Start there; parent decisions before dependents, because an upstream answer changes what is worth asking downstream.

## Map the design tree

- The plan is a tree: trunk is the goal in one sentence, each branch is a decision, hanging off it are the decisions that only make sense once it is settled.
- The frontier is every decision whose prerequisites are settled: what you can ask now without guessing at unheard answers. A question that depends on another open question waits its round.
- Name the branches before asking: goal and success, audience, scope and non-goals, approach, content/material, style, constraints (time, money, platform, existing system), risks, and how the result will be verified. Adapt to the subject; a decision you cannot place on the tree is decoration or a missing branch.

## One question at a time

- Exactly one question per turn. Ask it, then stop and wait. No question dumps, no 12-question form: forms get skimmed, not answered.
- Exception: if the user asks for a round ("manda tudo de uma vez"), ask the whole frontier numbered, each with its recommended answer, worded so "sim" accepts the recommendation, then wait.
- Every decision question carries your recommended answer with a one-line reason. Inventory questions (what material, data, or access already exists) carry no recommendation: recommending "photos and prices" can induce the user to confirm what does not exist. Ask inventory plainly, with options for what might exist. The user reacts to a position instead of facing a blank. If you truly have no opinion, say so and name the tradeoff instead of faking one.
- Bounded decision: offer 2-4 genuinely distinct options (A, B, C, plus "outro" when the space is open), mark the recommended one, one short why. Use a structured question tool when the harness has one; still one question per message.
- Open decision (novel, unbounded): one pointed free-form question in the user's own words. Pick the shape per question.
- Show progress lightly: "pergunta 3 de ~12 · faltam: conteúdo, estilo, publicação". Progress the user can see is patience they do not have to spend.
- A partial answer ("celular" when you also asked from where) gets parked, not chased: name the open half as a stated assumption in the read-back and move on. Chase only when the missing half changes the next question. Silence about the gap is the failure, not the gap.
- Read-back rides in the same turn as the next question: one or two lines confirming the settled branch, then the next question. A read-back-only turn doubles the interview.
- Chase the vague word. "Bonito", "moderno", "rápido", "simples" are not decisions. Ask what it means here, with options or a reference: "bonito tipo qual desses dois?"
- Surface the implicit: ask the question whose answer the user assumes is obvious. That assumption is where builds go wrong.
- Stress-test with concrete scenarios: "se um visitante abrir no celular e quiser X, o que acontece?" Boundaries get precise under a scenario, not under an adjective.
- For visual decisions, show instead of describing when you can: two reference screenshots, a quick mock, a palette. Offer the visual companion just-in-time, the first time a question is genuinely clearer shown than described, not upfront as ceremony.

## Read back, then decide

- After each branch settles, read back what you now believe in one or two lines and let the user correct it. A wrong read-back caught here is free; caught after the build it costs a rebuild.
- When approaches genuinely differ, present 2-3 with tradeoffs and your recommendation, in their own message, and let the user pick. Do not smuggle the approach decision inside a detail question.
- Challenge terms against the project's own language. If the user uses a word that conflicts with existing docs or code, call it out immediately and settle one canonical term. Fuzzy or overloaded words get a precise replacement proposed, not silently adopted.

## Site flow (the common case)

"I want a site" grills in this order, skipping branches already settled by context or material the user sent:

1. Goal: what should a visitor do or feel? (buy, message on WhatsApp, trust, sign up) Recommended answer from the subject. Ask the main non-goal in the same breath ("e o que fica fora: pagamento no site, login?"): non-goals asked late become agent assumptions when the user tires early.
2. Audience: who opens it, on what device, from where (link in bio, Google, QR code)?
3. Content and material: real photos, logo, prices, texts: what exists, what the agent must fetch or the user must send? Never invent prices, testimonials, or facts to fill a page.
4. Pages and sections: one page or several, what sections, what is explicitly out?
5. Style anchor: show 2-3 real references of the subject, user picks the direction; one anchor, others only check patterns. Colors, dark or light, motion level. Quick mode or a terse user: verbal options with concrete descriptions are an acceptable fallback when fetching references would cost more patience than the decision is worth; say references were skipped and show them before building instead.
6. Features: form, WhatsApp button, catalog, search, login, payment: each is a branch with cost named.
7. Tech and publish: where it lives, domain, who updates it later.
8. Success check: how will the user judge it on their phone, and what would make them say it failed?

## Docs that crystallise (only when useful)

- If the project has or wants shared language, write resolved terms into `CONTEXT.md` the moment they settle, lazily created, glossary only, no implementation detail. Offer it; never scaffold docs the user did not ask for.
- Offer an ADR only when all three hold: hard to reverse, surprising without context, result of a real tradeoff. Most sessions produce zero ADRs; that is correct, not a failure.
- At the end, the brief is the deliverable: goal, audience, scope, non-goals, decisions with reasons, material list, style anchor, verification. Short for small work, full for a real build. Save it where the user wants; the user reviews it before building starts.

## Stop conditions

- Done when the frontier is empty: every branch visited, every fact looked up, nothing silently assumed, and the user confirms the read-back: decisions, tradeoffs, and what is explicitly not being done.
- Done early when the plan can be written cleanly and remaining questions would not change the build. Say which branches were skipped and what assumption stands in their place.
- The user can stop anytime: "chega", "para", "faz logo", "tu decide". Stop immediately and summarise what is settled and what you will assume for the rest. "Chega" alone means stop asking and show the brief for a yes; "chega, faz logo" is explicit build authorization: proceed on the named assumptions without another confirmation round. Fatigue is data, measured against the user's own baseline: answers getting shorter than they started, repeated "tanto faz", or irritation mean shrink the grill. A mic user who answers in two words from question one is not tired; that is just their style. recommend defaults for the remaining branches in one message, and ask only for a yes.
- A generic "continua" at a real choice gate is not a choice. Ask one short confirmation instead of choosing for the user.
- Never act on the plan before the user confirms shared understanding, unless they explicitly told you to just build. Grilling never authorizes background work, publishing, buying, or account actions; those still need explicit permission.

## Quality gates for the interview itself

- Every answer landed is falsifiable: concrete enough that a wrong build could be caught against it. "Bonito e moderno" fails; "fundo escuro, uma cor de destaque, botão WhatsApp fixo, abre em 2s no celular" passes.
- No question asked whose answer was in the files, the site, or the user's own earlier messages.
- No branch silently assumed: skipped branches are named with their assumption.
- The final read-back includes non-goals. What is not being built is half the alignment.
- If the interview produced no decision the user recognises as theirs, it was a form, not a grill. Redo the read-back with them, not around them.

## Anti-patterns

- Interrogating a direct order, or grilling trivial work with deep-mode ceremony.
- Batch-dumping questions by default; leading questions that smuggle your answer; options that are the same option three times.
- Asking about implementation details before goal, audience, and scope are settled.
- Recommending with high confidence on no evidence; hiding uncertainty instead of naming the tradeoff.
- Continuing after "chega", or treating silence as approval at a choice gate.
- Building during the interview, or presenting a design the user never approved as if they had.
