---
name: ship-it
description: "Publish finished work and prove it is live. Pre-flight checks, visible version bump, changelog, tag and release, deploy, cache-aware live verification, staged rollout when available, and a rollback plan written before shipping. Use when deploying a site or app, cutting a release, publishing a package or installer, or whenever the user says ship, publish, deploy, or release. Auto-trigger PT/EN: publicar, deploy, release, subir, ship, lançar."
---

# Ship It

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

One strong skill, adapted in own words from shipping-and-launch style agent skills, release-deploy workflows, and obra/superpowers finishing-a-development-branch (MIT). Credit stays here. The guidance below is rewritten and merged, not copied.

## Iron law

**Reference research, mandatory:** Before shipping, research the best real references for this subject: the platform's official release/deploy docs and 2-3 strong examples of the same release path when available; read them, list what steps are taken and what does not apply, and follow this skill. If offline, say so and use the project's own runbook as fallback. Never copy protected scripts or credentials. Final QA compares the live result against the reference path; skipping reachable references means the ship is not done. Proof, not promises: show the person the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count.

Shipped means verified live, not pipeline green. A deploy command that exits 0, a merged PR, and a published tag are claims. The live URL, the installed app, and the downloaded file are the evidence.

Every launch is reversible, observable, and as incremental as the platform allows. If you cannot say how to undo it and how you will know it worked, you are not ready to ship.

## Before anything: scope and permission

- Confirm what ships, where it ships, and who it reaches: production site, app store, GitHub release, package registry, client. Public and irreversible destinations need the user's explicit go-ahead for that destination. A yes to building is not a yes to publishing.
- Check what the act of pushing or tagging triggers. A tag push or release publish that starts a production deploy workflow is a production deploy, even when you only meant to tag. Read the workflow triggers before pushing.
- Never ship secrets, private data, or a client's or user's personal details in code, release notes, screenshots, or logs. Scan the diff and the artifact before publishing, not after.
- State the rollback plan before shipping, in one short block: revert steps, exact commands or clicks, estimated recovery time. If there is no rollback path, say so and get explicit confirmation before proceeding.

## Phase 1: Pre-flight

- Working tree clean or every dirty file accounted for. Know the branch, the base branch, and the exact commit being shipped. Never ship from a detached or mystery state.
- Run the project's real gates: tests, typecheck, lint, build. Failing gate means stop and show the failure. Do not ship around a red gate and do not weaken the gate to pass.
- Verify the merged or final result, not only the feature branch. Integration breaks what isolation passed.
- Review the diff once as a stranger: debug code, console noise, TODOs that matter, oversized assets, accidental files, changed config and environment variables.
- Config and data: new environment variables set in production before deploy, migrations backward compatible with the previous version still running, feature flags defaulting safe. A deploy that needs a manual step after it is a deploy that will forget the step. Automate it or write it in the release notes as a blocking step.
- For a site or app people open: check the critical path on a real small screen and a desktop width before shipping, including header, navigation, primary action, and both color themes when offered.

- No-regression proof: when expanding a system, re-run the old paths beside the new ones and report counts (old examples, tests, screens) before and after. New working while old silently broke is not shipped. Include worst-case data (empty, huge, long names) in the pre-flight, and check stale counts/references in docs and READMEs against reality.

## Phase 2: Version and changelog

- Bump the version visibly whenever users update through a version number. A silent fix with the same version leaves users asking where the update is, and app stores and auto-updaters may never deliver it. Patch for fixes, minor for features, major for breaking changes, unless the project uses another scheme. Follow the project's scheme, not your preference.
- One version source of truth. If the version lives in three files, update all three or generate them from one. A release where the tag, the package, and the in-app version disagree is a support ticket factory.
- Changelog and release notes in human words: what changed for the user, what broke or moved, what they must do. No inflated adjectives, no copied commit log. Date it. Keep unreleased work under an Unreleased heading until it ships.
- Commands handed to users are part of the release. Copy-paste safe, tested in the exact form given, download-then-run instead of piping a remote script into a shell. Test the install command from a clean state, not from the directory where everything already works.

## Phase 3: Tag and release

- Tag the exact verified commit. Never move or retag a published tag. A bad release gets a new patch release, not a rewritten tag.
- Release assets are the built artifact users will run, built from the tagged commit, with checksums when the platform supports them. Verify each asset exists, has sane size, and downloads.
- If a signing key, certificate, or package identity exists, reuse it. Regenerating it breaks updates for every installed user. Treat identity changes as breaking changes that need explicit approval.
- Publish release notes from the changelog section for that version. Verify the release page renders and links resolve.

## Phase 4: Deploy

- Detect the real deploy mechanism from the project: platform CLI, git push trigger, CI workflow, store upload, manual file copy. Use the project's route, not an invented one.
- Prefer preview or staging first when it exists. Smoke test there, then promote the same artifact. Rebuilding between staging and production ships a different artifact than the one tested.
- Roll out in stages when the platform allows: internal, small percentage, then everyone, watching errors at each stage. Feature flag off, deploy, enable for team, then widen. Every flag gets an owner and a removal date.
- Migrations and deploys order: expand first, deploy code that works with both schemas, contract later. Never deploy code that requires a schema the rollback version cannot read.

## Phase 5: Verify live

This phase is the skill. Do not skip it because the pipeline is green.

- Fetch the live thing the way a user gets it: production URL, store listing, release asset download, installed update. Check status, then content. Assert the new version marker, the changed text, or the fixed behavior is actually present, and the old broken thing is absent.
- Cache is the usual liar. A correct deploy behind a stale cache, CDN, service worker, or raw-file cache looks exactly like a failed deploy. Check cache headers, purge or version assets when needed, and test with a cache-busting request to separate "not deployed" from "deployed but cached". Say which one it is, with evidence.
- Alias and domain check: the deployment succeeded is not the domain serves it. Verify the public domain and any short links point at the new deployment, including subpaths and rewrites that must return 200.
- Smoke test the critical path live: page loads, primary action works, login or checkout reaches its first real step, no console errors, no horizontal overflow on mobile, header not clipped. Screenshot the settled state.
- Watch the first window: error rate, health endpoint, logs, and user reports against baseline. Define the trigger before shipping, for example error rate double the baseline or the critical path broken, and act on it without debating.
- Say what you verified and what only the user's device or account can confirm. Never claim it works on their phone because it works in your check. Give them the exact thing to tap or open and what they should see, including the new version number.

## Phase 6: Rollback

- Restore production first, investigate second. A broken live thing costs more every minute than a delayed diagnosis.
- Execute the plan written in Phase 0: disable the flag, redeploy the previous version, reassign the alias, or revert the commit and ship a patch. Verify the rollback live the same way as the deploy.
- Database and data changes may not roll back with code. That is why Phase 1 demanded backward compatibility. If data was written in a new shape, say exactly what state users are in.
- Communicate plainly: what shipped, what broke, what was rolled back, what happens next. No minimizing, no blaming the platform or the user without evidence.

## Report

End every ship with a short report:

- What shipped and its version
- Where it is live, with the link
- What you verified live, with evidence
- What only the user can confirm, and how
- Rollback path, if it is ever needed

## Red flags

Never:

- Ship with a failing gate, a dirty mystery tree, or an unverified merged result
- Publish to a public or irreversible destination without explicit approval for that destination
- Move a published tag, regenerate a signing identity, or reuse a version number for different content
- Call it shipped because the pipeline, merge, or upload succeeded
- Blame the user's cache, device, or typing before checking the published artifact and the cache layers yourself
- Leave a feature flag, preview deployment, or temporary bypass with no owner and no removal plan

Always:

- Write the rollback plan before shipping
- Bump the version visibly when users update by version
- Verify the live artifact, the public domain, and the critical path
- Separate "not deployed" from "deployed but cached" with evidence
- Report version, link, verification, and the one check only the user can do
