---
name: code-review
description: "Review a diff, branch, PR, or work in progress for real bugs first. Pin the fixed point, check spec and standards as separate axes, verify every finding against the code, and report by severity with file and line. Use when asked to review code, before merging, after a feature or tricky fix, or when fresh eyes are needed. No style nitpick flood. Auto-trigger PT/EN: revisar código, PR, diff, review."
---

# Code Review

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

One strong skill, adapted in own words from mattpocock/skills code-review (MIT), obra/superpowers requesting-code-review and receiving-code-review (MIT), and Google's engineering practices for code review. Credit stays here. The guidance below is rewritten and merged, not copied.

## Iron law

**Reference research, mandatory:** Before reviewing, research the best real references for this subject: the project's own standards/docs and 2-3 strong examples of the same kind of change or review when available; read them, list what standard is taken and what is not copied, and judge against that bar. If offline, say so and use the repo's own conventions as the archived fallback. Never copy protected code or review text wholesale. Final QA compares findings against those references; skipping this when references are reachable means the review is not done. Proof, not promises: show the person the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count.

A finding is a claim about behaviour. Every finding needs evidence: the exact file and line, the input or state that triggers it, and the wrong result. If you cannot state the trigger, it is a hunch, not a finding. Label it as a question or drop it.

Review is read-only by default. Do not edit code while reviewing unless the user asked for fixes too. Judge the code in front of you, not the conversation that produced it and not the author.

## What review is for

Find, in this order:

1. **Real bugs**: wrong output, crash, data loss, race, leak, broken edge case.
2. **Security and safety**: injection, auth bypass, leaked secret, unsafe deserialisation, missing permission check, destructive action without confirmation.
3. **Spec misses**: requirement missing, partial, or implemented as the wrong thing; behaviour added that nobody asked for.
4. **Regressions**: existing behaviour, API, format, or test broken by the change.
5. **Maintainability that will bite**: duplication that will drift, a boundary violated, an abstraction that hides the bug class.
6. **Tests**: missing coverage for the risky path, tests that assert nothing, tests that pass for the wrong reason.

Style is last and rationed. See the nitpick budget below.

## Pin the scope first

- Name the fixed point: base commit, merge-base, branch, tag, or PR. Record base and head SHAs. Review `git diff <base>...<head>` plus untracked files that belong to the change.
- Read the originating spec, issue, plan, or user request before the diff. If there is no spec, say so and review against reasonable user expectation, naming that assumption.
- Read the repo's own standards sources if they exist: CONTRIBUTING, style guide, lint config, architecture docs, agent instructions. The repo's documented rules beat your taste.
- Note what is out of scope and do not review it. Pre-existing problems outside the diff get one line at most, marked pre-existing, never mixed into the verdict on this change.
- If the diff is huge, say so, review by risk order (auth, data, money, deletion, concurrency first), and list what you did not read. Never pretend full coverage.

## Two axes, reported separately

A change can pass one axis and fail the other. Do not merge or rerank across axes, because one masks the other.

- **Spec axis**: does it do what was asked? Missing or partial requirements, wrong interpretation, scope creep, silent behaviour change.
- **Standards axis**: does it follow this repo's documented standards and stay maintainable? Only rules the repo actually documents, plus the smell baseline below when it creates real risk.

When sub-agents are available and the diff is large, run the axes in parallel with fresh context: each reviewer gets the spec or standards, the commit range, and nothing from the authoring session. Fresh eyes judge the code, not the effort.

## Read like an attacker, then like a user

For each changed hunk, ask:

- What input breaks this? Empty, null, huge, negative, duplicate, unicode, concurrent, out of order, already deleted, permission denied, network down, clock changed.
- What state is assumed? Logged in, loaded, initialised, single-threaded, same timezone, same version. What if the assumption is false on a real device?
- Where does data cross a boundary? User input, file, network, database, other tenant, other user. Is it validated, escaped, authorised, and scoped at that boundary?
- What happens on failure halfway? Partial write, retry double-applying, error swallowed, success reported before the work finished.
- What did the change remove? Deleted validation, narrowed type, dropped await, changed default, renamed public field. Removals break things quietly.
- Do the tests prove it? Run them. A green suite that never exercises the new path proves nothing. Check that new tests fail without the fix when the change is a bug fix.

Verify findings by running code when you can: the failing test, a small reproduction, the type checker, the linter. Evidence beats reading twice.

## UI changes get a second look

Separate reviewer rule: narration is not proof. Whoever built the interface does not certify it; review the rendered result, screenshots at real widths and open states, not the builder's description. Layout audit, adapted in own words from jakubkrehel/skills better-layout (MIT): group with space before lines, gap between groups at least twice the gap within, shared alignment edges, controls visually distinct from content, one primary action per view, hidden content hinted by a peek or disclosure, visual order matching DOM order, long translated text and RTL mirroring stress-tested. A finding needs a failure you can show, a clip, overlap, broken mirror or misread group, not a value that merely differs.
When the diff touches interface code, also check, as Important when user-facing: fake success (check/copied/paid before the real result), error shown by shake or color alone with no words, disabled button with no explanation, hold/slide confirm with no keyboard path, blocking paste in password/OTP fields, hover-only content, skeleton flashing on instant/local content or covering data already loaded, animation that cannot be interrupted, and theme settling half light/half dark. These are behaviour bugs, not taste nits. Nested cards, gradient text and same radius everywhere are style choices: flag only when they break hierarchy, contrast or the project system, or when the user asked for that review. For a full usability review of a flow or product, route to the `ux-design` skill in this repo (heuristic audit with severity 0 to 4, information architecture, WCAG 2.2 AA, dark-pattern ban, research and metrics); code review flags the located behaviour bug, ux-design judges whether the task works.

## Severity, honestly graded

- **Critical**: data loss, security hole, crash on a common path, money wrong, irreversible action unguarded. Blocks merge. Fix now.
- **Important**: real bug on a plausible path, spec miss, regression, missing test for risky logic. Fix before proceeding.
- **Minor**: small correctness or clarity issue with low blast radius. Note it, fix if cheap.
- **Nit**: style or naming preference. Subject to the budget below.

Grade by impact and likelihood, not by how clever the catch feels. Inflating severity to sound thorough destroys trust in the review. If everything is Critical, nothing is.

## The nitpick budget

- No style nitpick flood. Cap nits at a handful for the whole review, grouped in one short section, never interleaved with real findings.
- Formatter and linter territory is not review territory. If a tool enforces it, run the tool and report its output once. Do not hand-list formatting.
- A naming or structure preference with no behavioural consequence is a nit even when you feel strongly. Say "nit:" so the author can ignore it safely.
- Never request a refactor that is larger than the change under review unless it prevents a named bug. Suggest it as follow-up instead.
- Praise is specific or absent. Name the one thing done well that should be repeated. No performative praise, no praise sandwich around a Critical.

## Report format

Lead with the verdict, then findings worst first within each axis:

```text
Verdict: ready / ready with fixes / not ready. One line why.

## Spec
- [Critical] path/to/file.ts:123 — what breaks, trigger, wrong result. Fix direction in one line.

## Standards
- [Important] path/to/file.ts:45 — rule broken and the risk it creates.

## Nits (optional, ignore freely)
- ...

Not reviewed: what you skipped and why.
Tests run: command and result, or "not run" with the reason.
```

- Every finding: severity, file, line, trigger, consequence. A finding without a line number is unfinished.
- Quote the smallest code fragment that proves the point. Do not paste whole files.
- Suggest the smallest fix direction, not a rewrite. The author owns the implementation.
- If there are no findings, say so plainly, state what you checked, and give the ready verdict. Inventing findings to look diligent is a review failure.
- Distinguish "verified by running" from "read and reasoned". The author deserves to know which claims are proven.

## Receiving review feedback

When you are the author receiving findings, from a human or another agent:

1. Read all of it before reacting. Restate each item in your own words; if an item is unclear, ask before implementing any of the related items.
2. Verify each claim against the codebase. Reviewers, including AI reviewers, hallucinate line numbers, miss existing guards, and suggest fixes that break other paths.
3. Fix Critical now, Important before proceeding, Minor when cheap, nits only if you agree.
4. Push back with evidence when a finding is wrong: the guard that exists, the test that passes, the spec line that says otherwise. Technical correctness over social comfort. No performative agreement, no blind implementation.
5. One fix at a time, test each, and re-run the check that the finding claimed would fail.
6. Report back per item: fixed, pushed back with reason, or deferred with reason. Silence on an item reads as ignored.

## Red flags in a review

- Findings with no trigger, no line, or severity with no consequence.
- Twenty nits and no bug hunt. The reviewer read the surface.
- "Consider refactoring" with no named risk.
- Reviewing code that is not in the diff as if the author wrote it today.
- Approving because tests pass, without reading the diff. Tests passing is necessary, not sufficient.
- Blocking on taste while a real bug sits unmentioned below.
