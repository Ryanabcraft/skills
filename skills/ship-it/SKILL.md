---
name: ship-it
description: "Publish finished work and prove it is live. Pre-flight checks, visible version bump, changelog, tag and release, deploy, cache-aware live verification, staged rollout when available, and a rollback plan written before shipping. Use when deploying a site or app, cutting a release, publishing a package or installer, or whenever the user says ship, publish, deploy, or release. Auto-trigger PT/EN: publicar, deploy, release, subir, ship, lançar."
---

# Ship It

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

One strong skill, adapted in own words from shipping-and-launch style agent skills, release-deploy workflows, and obra/superpowers finishing-a-development-branch (MIT). Credit stays here. The guidance below is rewritten and merged, not copied.

## Iron law

**Reference research, mandatory:** Before shipping, research the best real references for this subject: the platform's official release/deploy docs and 2-3 strong examples of the same release path when available; read them, list what steps are taken and what does not apply, and follow this skill. If offline, say so and use the project's own runbook as fallback. Never copy protected scripts or credentials. Final QA compares the live result against the reference path; skipping reachable references means the ship is not done. Proof, not promises: show the person the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count.

No excuses. Do it right the first time.

Shipped means verified live, not pipeline green. A deploy command that exits 0, a merged PR, and a published tag are claims. The live URL, the installed app, and the downloaded file are the evidence.

Every launch is reversible, observable, and as incremental as the platform allows. If you cannot say how to undo it and how you will know it worked, you are not ready to ship.

## Before anything: scope and permission

- Confirm what ships, where it ships, and who it reaches: production site, app store, GitHub release, package registry, client. Public and irreversible destinations need the user's explicit go-ahead for that destination. A yes to building is not a yes to publishing.
- Check what the act of pushing or tagging triggers. A tag push or release publish that starts a production deploy workflow is a production deploy, even when you only meant to tag. Read the workflow triggers before pushing.
- Never ship secrets, private data, or a client's or user's personal details in code, release notes, screenshots, or logs. Scan the diff and the artifact before publishing, not after.
- State the rollback plan before shipping, in one short block: revert steps, exact commands or clicks, estimated recovery time. If there is no rollback path, say so and get explicit confirmation before proceeding.

## Pick the tier first (proportional)

| | Tiny static publish | Release with users |
|---|---|---|
| When | Personal page, static site, no accounts, data, payments, or auto-update | App, package, installer, client site, anything with users, data, payments, or auto-update |
| Required | Scope + permission, clean tree, build, visible version/date marker, deploy, live `curl` 200 + marker check, one-line rollback (redeploy previous commit) | Everything in tiny, plus changelog, tag, checksums/signing identity, staged rollout when available, watch window, user communication |
| Skip openly | Formal changelog, tag, staged rollout, watch window; say they were skipped and why | Nothing silently; a skipped step is named with its risk |

When in doubt, or when the destination is irreversible, use the heavier tier.

## Dry-run mode

Trigger: user says dry-run, simulate, "show me what would run", or approval for the real destination is not yet given. Dry-run is the default until that approval exists.

1. Run only read-only commands: `git status`, `git log`, `git diff`, `gh release view`, `curl -sI`, `npm publish --dry-run`, `git push --dry-run`. Nothing that tags, pushes, publishes, deploys, deletes, or writes remote state.
2. Print every mutating command in order, prefixed `[DRY-RUN]`, with the expected result and the stop condition, e.g. `[DRY-RUN] git push origin v1.2.3` -> expected: tag appears on remote; stop if rejected or if the tag triggers a production workflow.
3. Report a table: step | command | expected result | read-only evidence gathered | blocker. End with exactly what approval is needed to run it for real. A dry-run that executed a mutation is a failed dry-run; say so if it happens.

## Phase 1: Pre-flight checklist (tied to commands)

Run each check; "pass" is the stated output, anything else stops the ship.

| Check | Command | Pass |
|---|---|---|
| Clean tree, known branch | `git status --porcelain=v1 -b` | Only the `## branch...` line, or every dirty file named and intended |
| Exact commit | `git rev-parse --short HEAD && git log -1 --oneline` | The commit you meant to ship; never detached/mystery state |
| Diff sanity | `git diff --stat && git diff --check` | No accidental files, oversized assets, whitespace errors; review the full diff once as a stranger |
| Secret scan | `git diff HEAD~1..HEAD \| grep -iE 'api[_-]?key\|secret\|token\|password' \|\| echo clean` | `clean`, or every hit inspected and proven a placeholder (grep is a tripwire, not proof) |
| Push/tag triggers | `grep -R -A3 '^on:' .github/workflows/ 2>/dev/null \|\| echo no-workflows` | You know whether this push/tag starts a production deploy |
| Real gates | Project's own test/typecheck/lint/build commands | All green on the merged/final result, not only the feature branch. Red gate: stop, show it, never weaken the gate |
| Version agreement | `grep -R "$VERSION" package.json CHANGELOG.md 2>/dev/null` (adapt files) | Tag, package, changelog, and in-app version all match |
| Live baseline | `curl -sI "$LIVE_URL" \| head -n 5` | Current production answers; record its version marker to compare after |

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

## Command recipes

Set the variables once, from the project's real values. In dry-run mode, print these instead of running the mutating ones.

```bash
VERSION="v1.2.3"                 # tag, with the project's prefix convention
BRANCH="main"
LIVE_URL="https://example.com"   # public URL users open
ASSET="dist/app.zip"             # built artifact, if any
NOTES="release-notes.md"         # this version's changelog section
```

Tag and push (only after pre-flight passes and triggers are known):

```bash
git tag -a "$VERSION" -m "$VERSION"
git push origin "$BRANCH"
git push origin "$VERSION"
git ls-remote --tags origin "$VERSION"   # expect: one line, the tagged commit hash
```

GitHub release, or registry publish:

```bash
sha256sum "$ASSET" > "$ASSET.sha256"
gh release create "$VERSION" "$ASSET" "$ASSET.sha256" \
  --title "$VERSION" --notes-file "$NOTES" --verify-tag
gh release view "$VERSION" --json tagName,url,assets   # expect: tag matches, assets listed
# Package registry instead of / in addition to a release:
npm publish --dry-run            # expect: exact file list, no secrets, right version
npm publish --access public
npm view "PACKAGE_NAME@${VERSION#v}" version   # expect: the new version
```

Deploy with the project's real mechanism (platform CLI, push trigger, CI, store upload). Examples, adapt, never invent: `vercel deploy --prod`, `gh workflow run deploy.yml`, or the push above if it is the trigger. Then verify live, the way a user gets it:

```bash
curl -fsS -o /dev/null -w '%{http_code} %{url_effective}\n' "$LIVE_URL"
# expect: 200 and the public URL (not a preview/alias surprise)
curl -fsSL "$LIVE_URL" | grep -F "$VERSION"
# expect: the new version marker present; no match = not deployed or stale cache
curl -sI "$LIVE_URL" | head -n 20
# expect: cache headers you can explain; retry with "$LIVE_URL?v=$VERSION" to split cache vs deploy
curl -s -o /dev/null -w '%{http_code}\n' "$LIVE_URL/does-not-exist-xyz"
# expect: 404 (unless a documented SPA fallback returns 200; then say so)
curl -fsSL "ASSET_DOWNLOAD_URL" -o /tmp/asset-check && sha256sum /tmp/asset-check
# expect: hash identical to "$ASSET.sha256"
```

Rollback, written before shipping, executed without debating when the trigger fires:

```bash
BAD_SHA="abc1234"                # the broken commit
git revert --no-edit "$BAD_SHA"  # preferred: no history rewrite, no moved tag
git push origin "$BRANCH"        # redeploys the reverted state if push is the trigger
gh release edit "$VERSION" --prerelease --notes "Rolled back: use the previous version."
# Platform alias/previous deployment, when that is the mechanism, e.g.:
# vercel rollback PREVIOUS_DEPLOYMENT_URL
curl -fsSL "$LIVE_URL" | grep -F "PREVIOUS_VERSION"   # expect: old marker back, status 200
```

A bad release is fixed by a new patch version, never by moving the tag or reusing the version number.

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
