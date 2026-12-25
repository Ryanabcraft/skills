---
name: debugging
description: "Find the real cause of a bug before fixing it. Build a tight reproduction loop, minimise it, rank falsifiable hypotheses, test one variable at a time, fix the root cause, and prove the fix with a regression check. Use for any bug, test failure, crash, wrong output, flaky behaviour, or performance regression, before proposing fixes. Auto-trigger PT/EN: bug, erro, quebrou, crash, teste falhando, lento, debug."
---

# Debugging

> Process depth in this skill is proportional to the bug (see Tiers). The user's explicit request overrides defaults; disclose what was skipped instead of pretending it happened.

One strong skill, adapted in own words from obra/superpowers systematic-debugging (MIT), mattpocock/skills diagnosing-bugs (MIT), and ronsilver/agent-covenant debugging-expert (MIT). Credit stays here. The guidance below is rewritten and merged, not copied.

## Iron law and priority rule

**Priority rule — this resolves every conflict below: reproduce-first is the iron law; research is proportional.** No fix before a reproduced failure and a testable hypothesis. Reference lookup serves that loop, never replaces it: a known error class or a local bug needs no web research; unknown library/API behaviour means check the official docs or source for the exact version; an unfamiliar error string means look that string up. Never research instead of reproducing, and never let research delay a repro you can already run.

Random fixes waste time, mask the cause, and create new bugs. A symptom patch is a failed fix, even when the symptom disappears. Urgency is not an exception: systematic debugging is faster than guess-and-check thrashing, especially under pressure.

No excuses. Do it right the first time.

## Tiers: pick the smallest that fits, escalate on evidence

- **Tiny** — local bug, known error class, obvious seam. Requires: one repro command seen red, one falsifiable hypothesis, one change, the same command green, plus the nearest existing test. No web research, no hypothesis list, one-line report (cause + proof).
- **Standard** — unclear cause, multi-file, or a regression. Requires: a tight feedback loop (Phase 1), minimised repro, 3-5 ranked hypotheses, one-variable probes, a regression test, surrounding tests, and the four-part report. Research only for the unknown parts: unfamiliar error, library, or API behaviour.
- **Hard** — flaky/race, performance, production, environment-only, or two fixes already failed. Requires everything in Standard plus what the bug class demands: reproduction rate, bisection, boundary logging, docs/issues for the exact version and stack, and defense-in-depth after the cause is proven.

Escalate a tier when the repro will not go red, the top hypothesis dies, the bug crosses a component boundary, or a fix fails. De-escalate never skips the iron law: even Tiny reproduces before it fixes.

## Believe the report first

- A user's screenshot, video, or exact error text is evidence. A terse message with a screenshot is a full bug report. Read what it shows before asking the user to explain it again.
- When the user's device shows a failure and a clean local check passes, believe the device. The gap between the two environments is itself a clue: version, cache, published file, screen width, OS, data, timing, or account state.
- Never blame the user, their device, storage, typing, network, or cache without evidence. Investigate the package, the published artifact, the server, and your own last change first. Those are the usual suspects, and accusing the user burns trust while teaching nothing.
- Ask early for the one missing fact that blocks reproduction: exact error text, version, steps, or a screenshot. One precise question beats five guesses.
- Say what you actually verified and what only the user's test can confirm. Never claim a fix works on their device because it works on yours.

## Phase 1: Build a feedback loop

This is the skill. Everything else consumes the signal this loop produces.

Build one tight, red-capable check: a single command, script, test, request, or recorded interaction that you have already run at least once and that fails on this exact bug, not a nearby one. Fast, deterministic, and runnable by the agent without the user.

Ways to build one, roughly in order:

1. Failing automated test at the seam that reaches the bug: unit, integration, or end to end.
2. CLI invocation with fixture input, diffing output against a known-good result.
3. HTTP request script against a running server, asserting status and body.
4. Headless browser script that drives the UI and asserts on DOM, console, and network. Screenshot the failure state, not just the happy path.
5. Replay of a captured artifact: log file, payload, HAR, trace, or database snapshot, fed through the code path in isolation.
6. Throwaway harness that imports the smallest module involved and calls it with the failing inputs.
7. Bisection harness: the same check scripted so `git bisect run` can drive it.

If you catch yourself reading code to build a theory before this loop exists, stop. Jumping to a hypothesis is the exact failure this skill prevents. No red-capable loop, no next phase. If no loop can be built, say so plainly and ask for the missing access, a redacted artifact, or permission to add temporary instrumentation. Do not guess in the meantime.

### Flaky and non-deterministic bugs

The goal is a higher reproduction rate, not a clean repro. Loop the check many times, parallelise, add stress, narrow timing windows, and record the rate: fails 8 of 50 runs is data. A fix is proven when the rate drops to zero across enough runs, not when it passes once.

### Read the evidence in full

- Read the whole error: message, stack trace, exit code, warnings, and the lines before the failure. Record the exact text and the failing file and line. Errors often name the cause outright.
- Check recent changes first: commits, config, dependencies, environment, data migrations, deploys. `git log` and `git diff` against the last known-good state.
- In multi-component systems, log what enters and leaves each boundary once, run, and find the first boundary where good input becomes bad output. That boundary owns the bug.
- Trace bad values backward through callers to where they originate. Fix at the source, not where the value finally explodes.
- Redact secrets from every command, log, and artifact you show. Replace them with `<REDACTED>` and keep only the lines that show the failure.

## Phase 2: Reproduce and minimise

Run the loop and watch it go red. Confirm it produces the failure the user described, in their conditions as closely as possible: same version, same data shape, same screen width, same account state.

Then shrink it. Cut inputs, callers, config, data, and steps one at a time, re-running after each cut. Keep only what is load-bearing for the failure. A minimal repro shrinks the hypothesis space and becomes the regression test later.

Compare against a working example: similar code, a sibling feature, the previous version, another environment where it works. List every difference, however small. The bug lives in one of those differences.

For a regression with a known-good past, bisect instead of reading history: `git bisect` with the loop as the test, or binary-search config, data, and feature flags the same way. Let the machine find the breaking change.

## Phase 3: Rank hypotheses, then test

Standard and Hard: generate 3 to 5 ranked hypotheses before testing any of them. Tiny: one falsifiable hypothesis is enough. One hypothesis anchors you on the first plausible idea. Each must be falsifiable and state its prediction:

> I think X is the cause because Y. If so, changing Z will make the loop pass, and removing Z will make it fail again.

In that list include at least one hypothesis that indicts your own recent work and one that indicts the environment difference between your check and the user's report: stale cache, old published file, different version, untested width, real data shape.

Test the top hypothesis with the smallest possible probe. One variable at a time. If the probe fails, revert it completely before testing the next hypothesis. Stacked probes produce evidence nobody can read.

Instrumentation rules:

- Every probe maps to a specific prediction. Logging everything is not a probe.
- Prefer a debugger, REPL, or existing trace over new log lines. One breakpoint beats ten logs.
- Tag temporary logs with a unique prefix like `[DEBUG-a4f2]` so cleanup is one search.
- Replace arbitrary sleeps and timeouts with condition polling when timing is the suspect. Waiting longer hides races; waiting for the condition exposes them.

When you do not know, say so and gather the missing evidence. "I don't know yet, here is what I checked" is a valid status. Invented certainty is not.

## Phase 4: Fix the root cause

1. Write the regression check first when a correct seam exists: the minimised loop as an automated test that fails now. If no seam exists, that absence is itself a finding. Note it.
2. Make one change that addresses the proven cause. Not three improvements and a refactor. One change, so the result means something.
3. Run the loop. It must go green for the reason you predicted.
4. Run the surrounding tests. A fix that breaks a neighbour is a new bug with good intentions.
5. Verify in the user's conditions, not only yours: their width, their version, the published artifact, the live URL. When only their device can confirm, hand over the exact test and say what result proves it.
6. Clean up: remove every `[DEBUG-...]` line, probe, and harness that is not now a real test. Search for the prefix and show zero hits.

### When fixes keep failing

- First failed fix: return to Phase 3. Your hypothesis was wrong, which is information. Re-rank with the new evidence.
- Second failed fix: return to Phase 1. Your loop may be testing the wrong failure, or the repro differs from the user's conditions.
- Third failed fix: stop. Question the architecture, the assumptions, or the environment, and discuss with the user before a fourth attempt. Three symptom patches in a row means the model of the system is wrong.

### Defense in depth, after the cause is proven

Once the root cause is fixed, ask where the same class of bug enters again. Add validation at the boundary where bad data originates, a guard where it would do damage, and a test at the seam. Do not scatter guards everywhere instead of fixing the source. Layers complement the fix; they never replace it.

### UI and animation bugs

- Layout shift: reproduce with worst-case data first (giant name, empty list, huge number, long translation), then find what resized after paint: late font/image without reserved size, skeleton wrong shape, scrollbar appearing. Fix by reserving the exact space, not by hiding the jump.
- Animation bugs: test interrupting mid-flight and reversing; a jump means the tween restarted from its target instead of the current on-screen value. Rapid repeated taps, theme toggles and tab drags are the loop: settled state must agree with label, aria state and panel after the last input.
- Theme bugs: screenshot mid-transition and after settling, both themes, after reload. Half light/half dark settled is a failure even when the transition looked synchronized.

### Performance regressions

Same loop, numeric signal: one command that prints the metric, run before and after. Profile before optimising; the hot spot is rarely where intuition points. Compare against the last known-good build with the same input. A fix is proven by the number moving, on hardware as weak as the user's, not only on a fast machine.

## Report like an adult

Standard and Hard close with four things, in plain words (Tiny: cause and proof in one line):

1. Cause: what actually broke, in one or two sentences.
2. Evidence: the loop that failed, and what it does now.
3. Fix: the one change that addressed the cause.
4. Proof and limits: what you verified yourself, and what still needs the user's test.

If your earlier diagnosis was wrong, own it in one line and move on. Do not defend the last build. Blameless post-mortem for bigger incidents: timeline, cause, why existing checks missed it, and the one change that prevents recurrence. The point is the next bug being cheaper, not finding someone to blame.

## Red flags: stop and restart the process

- "Quick fix for now, investigate later."
- "It works on my machine, so the problem is on your side."
- Changing several things at once to see if it helps.
- Adding a timeout, retry, or cache clear without knowing why it would help.
- Declaring victory after one green run of a flaky check.
- Shipping a fix you cannot explain, because the symptom went away.
- Asking the user to repeat data, steps, or screenshots they already gave.

Each of these means the loop, the hypothesis, or the evidence is missing. Go back to the phase that produces it.
