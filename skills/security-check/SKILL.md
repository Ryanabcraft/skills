---
name: security-check
description: "Run an authorized security check or penetration test on a web app, API, or codebase and produce a sellable report. Scope and permission first, fake data only, no leaking real data, OWASP Top 10 checks, verified proof for every finding, CVSS-style severity, concrete fixes and retest steps. Use when asked to pentest, security-audit, or check a site or app for vulnerabilities. Auto-trigger PT/EN: segurança, pentest, vulnerabilidade, auditoria, security."
---

# Security Check

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

One strong skill, adapted in own words from the OWASP Top 10:2025, the OWASP Web Security Testing Guide (WSTG) and ASVS, PTES-style pentest skills (HoangNguyen0403/agent-skills-standard `pentest`, alirezarezvani/claude-skills `security-pen-testing`, gonimar/claude-web-studio `pentest`, all MIT), and hard lessons from real client work. Credit stays here. The guidance below is rewritten and merged, not copied.

## Iron law: authorization or nothing

**Reference research, mandatory:** Before testing, research the best real references for this subject: official vendor/OWASP guidance for the exact stack and 2-3 strong worked examples when available; read them, list what checks are taken and what is out of scope, and stay inside authorization. If offline, say so and use this skill's archived checklist as fallback. Never copy protected exploit code or reports wholesale, and never use references to expand scope. Final QA compares coverage against those references; skipping reachable references means the check is not done. Proof, not promises: show the person the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count.

- No test without explicit permission from the owner of the target. "A friend said I can" is not permission unless that friend owns the system and the scope is named: which hosts, which accounts, which actions, which hours.
- Write the scope down before the first request: target, environment (production, staging, local), test accounts, exclusions (payments, email sending, deleting, other tenants), rate limits, and who receives the report.
- If scope or permission is unclear, stop and ask. Testing first and explaining later is how a paid job becomes a legal problem.
- A finding outside the agreed scope is reported as an observation, never chased. Curiosity does not expand scope.

## Fake data only, never leak

- Create your own test accounts, tenants, records, and files. Mark them clearly as test data so the owner can delete them.
- Never download, dump, screenshot, copy, or forward real customer data, databases, credentials, tokens, or private files. Proving access is enough; taking the data is the crime, not the proof.
- To prove cross-tenant or cross-user access, use two accounts you created: account A creates a fake record, account B tries to read or change it. Success is the finding. Real users' records are never the test fixture.
- Prefer existence checks over content: a count, a status code, `limit=0`, one fake record. If a response unexpectedly contains real personal data, stop that line of testing, do not save the payload, and note only that it happened.
- Redact every secret in notes, screenshots, and the report. A publishable key in a public bundle is an observation; a service-role or private key is a critical finding, and its value still never goes in the report or chat.
- No brute force on real accounts, no credential stuffing, no password spraying. Rate-limit and lockout checks use your own test account and a handful of attempts, agreed in scope.
- No denial of service, no load that degrades the service for real users, no destructive actions. If a check could break something, ask first or skip it and say so in the report.
- Clean up: delete test records and accounts when done, or list exactly what you left for the owner to delete.

## Phase 1: Recon, read before poking

- Map the surface first: pages, forms, API routes, auth flows, roles, file upload, payments, admin areas, public bundles, source maps, robots and sitemap, DNS and TLS basics.
- Read what the app ships to everyone: JS bundles reveal table names, RPC names, and API shape. That is a map, not a vulnerability by itself. Report it as information exposure only when it exposes something that should be private.
- Note the stack and versions you can confirm. Guessed versions produce guessed findings.
- Build a threat model in five lines: what is worth stealing or breaking, who would try, and which door they would use. Test those doors first.

## Phase 2: OWASP Top 10:2025, turned into checks

The Top 10 is an awareness list, not a test plan. Use it to prioritise, WSTG for method, ASVS for verifiable requirements. Heaviest effort on access control, authentication, and business logic, where scanners are weakest.

- **A01 Broken access control** (includes SSRF): as user B, request user A's fake record by ID in UI and API; as a normal user, call admin endpoints; as tenant X, request tenant Y's fake data; try write verbs (`POST`, `PUT`, `DELETE`), not only `GET`; where the app fetches a user-supplied URL, check it cannot reach internal addresses. Pass: 403 or 404 and no data, every time.
- **A02 Security misconfiguration**: security headers, CORS limited to known origins, directory listing off, debug mode off in production, default accounts gone, verbose errors replaced with generic ones, cloud storage not public, `/.env`, `/.git`, backup and admin routes not exposed.
- **A03 Software supply chain failures**: dependency audit with no unexplained high or critical advisories, lockfile committed, packages are the intended ones, CI secrets scoped, build pipeline protected from unreviewed changes.
- **A04 Cryptographic failures**: TLS everywhere with HSTS, passwords hashed with a slow algorithm, no secrets in URLs, logs, or client bundles, sensitive data encrypted at rest, keys managed outside the code.
- **A05 Injection**: textbook probes in search, filter, name, and comment fields (SQL, XSS, command, template). A reflected marker is a lead, not a finding, until it executes or returns data it should not.
- **A06 Insecure design**: business logic abuse with fake data. Repeat a public form, skip a step in a flow, change a price or quantity client-side, replay a one-time action, exceed a limit the UI enforces but the API may not.
- **A07 Authentication failures**: login rate limiting and lockout on your own account, password reset tokens single-use and expiring, session invalidation on logout and password change, no user enumeration in error messages, MFA where the risk warrants it.
- **A08 Software or data integrity failures**: unsigned updates, deserialization of untrusted data, CI/CD steps that run unreviewed code, third-party scripts without integrity checks.
- **A09 Logging and alerting failures**: failed logins, access-control denials, and admin actions are logged somewhere the owner actually looks. Ask the owner; absence of evidence in your test is not evidence of absence.
- **A10 Mishandling of exceptional conditions**: malformed JSON, missing fields, oversized payloads, downstream timeouts, partial failure mid-transaction. Pass: the app fails closed, rolls back, and shows no stack trace.

- **Payments, when in scope**: price and amount come from the server, never the client (change it in devtools and see); webhook signature verified and handler idempotent (replay the same fake event twice, access granted once); card data never collected or stored by the site or chat, gateway-hosted checkout only; test and production keys separated, secrets server-only; refund/chargeback revokes access; success is granted only after the verified webhook, never on the browser's return URL alone.

Also check the unglamorous basics clients actually get bitten by: public signup and lead forms with no anti-automation, placeholder legal text still live, personal email as the privacy contact, missing `security.txt`, open redirects, and forms accepting unlimited repetition or giant text.

## Phase 3: Verify, or it is not a finding

- No proof, no report entry. Every finding needs a reproduced result with fake data: exact request or steps, expected behaviour, actual behaviour, and evidence with secrets redacted.
- Separate three buckets and label them honestly: **confirmed** (you reproduced it), **likely** (strong evidence, one step you were not allowed to take), **unconfirmed** (scanner said so, you did not verify). Never sell bucket three as bucket one.
- Scanner output is a lead list, not a report. Reproduce each item by hand or drop it.
- State what you could not test and why: no second test tenant, production-only target, payments excluded. Blocked checks are listed as blocked, with the exact thing the owner must provide to unblock them, such as two confirmed test companies for tenant-isolation tests.
- Severity follows impact and exploitability, not scanner colour. Use CVSS-style scoring when the client expects it, and say in plain words what an attacker gains: read other customers' data, take over an account, deface a page, nothing but noise.

## Phase 4: The report that sells

A client pays for decisions, not for a dump of tool output. Write for the owner first, the developer second.

- **One-page summary**: what was tested, scope and dates, overall verdict, count by severity, and the three fixes that matter most, in plain language.
- **Findings table**: ID, title, severity, OWASP category, status (confirmed, likely, unconfirmed).
- **Each finding**: what it is, proof with fake data, business impact in one sentence, the concrete fix (code or config, not "improve security"), and how to retest it in under five minutes.
- **What was checked and passed**: a short list. Silence reads as "not tested"; a passed check is value delivered.
- **Blocked and not tested**: named plainly, with what unblocks each item.
- **Cleanup**: test accounts and records created, deleted or left, with IDs the owner can remove.
- No real data, no secret values, no other customers' names anywhere in the report. If evidence would contain them, describe it instead.
- Report packaging and pricing are business choices for the owner/contract, not security rules: full report, summary plus sample, value-first or price-first, and discount routing follow the agreement made with the client.
- Offer the retest: after fixes, re-run the exact proofs and mark each finding fixed, still open, or regressed. A retest is a second deliverable, not a favour buried in the first.

## Rules that keep you trusted

- Believe evidence over tools, and the owner's constraints over your curiosity.
- Say what you verified, what you inferred, and what only the owner's environment can confirm. Never claim tenant isolation, RLS, or role separation works because the UI hides a button.
- If you find something actively dangerous, such as a live private key or open database, tell the owner immediately through the agreed channel, before finishing the rest of the test.
- Keep notes as you go: timestamp, target, account, request, result. Memory invents details; notes do not.
- The job ends with the owner able to fix, verify, and explain every finding without you in the room.
