---
name: website-compliance
description: "LGPD, cookies, terms, payments done right (Pix, gateway, webhook, refunds), accessibility and commercial honesty checklist for reviewing a website or app before publishing, mainly client sites. Use before publishing, when adding payment or subscriptions, or when reviewing a live site. Auto-trigger PT/EN: LGPD, cookies, termos, Pix, pagamento, compliance."
---

# Website Compliance

> **Style is not law.** Every style, material, color, layout, motion, format and workflow preference in this skill is a default with tradeoffs, not a universal ban or mandate. The user's explicit request, the subject and the brand decide, and they override any style preference, anti-pattern list or default below: build what was asked, well. If a requested choice costs accessibility, performance, usability or clarity, name the tradeoff once, mitigate it, and follow the user. Hard stops stay hard only for deception and dark patterns, inaccessible or broken results, invented facts, unsafe or unlawful instructions, and passing off others' work or rights. Quality gates measure how well the chosen direction was executed; they never veto the direction itself. Process, research depth, report format, tooling and sequencing in this skill are likewise proportional defaults: the user or project may choose a lighter or heavier route, and the agent discloses what was skipped instead of pretending it happened.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

A checklist for reviewing a website or app before publishing, mainly client sites. The idea is simple: do not get sued, fined or robbed over a site built with AI.

This is not legal advice. It is a practical review so a site does not go live with an obvious hole. For serious cases, with sales, sensitive data or real doubt, the client needs a lawyer or accountant who knows the business. Rules marked Brazil are Brazilian law; check the local equivalent elsewhere.

## When to use

**Reference research, mandatory:** Before applying rules, research the best real references for this subject: current official law/regulator guidance for the exact country, sector and surface, plus 2-3 strong compliant examples when available; read/view them, list what is taken and what does not apply, and follow this skill. Generic checklists and AI summaries never set the bar. If offline or a source cannot be opened, say so plainly and mark items pending instead of claiming compliance. Never copy another site's legal text wholesale. Final QA compares the site side by side with those references; skipping reachable official references means the check is not done. Proof, not promises: show the person the references consulted, with links, before the main work; no visible proof means it did not happen, and opening only what the user sent does not count.

- Before publishing a client site, store, SaaS, landing page with a form, or any page that collects data or charges money.
- When adding payment, Pix, subscriptions or access control to an existing site.
- When reviewing a live site that never went through this check.
- Alongside the frontend design skill. One handles the visuals, this one handles what can cause trouble.

## How to apply

- Go through the groups below in order and mark each item as done, not applicable, or pending with the owner.
- Never invent data to close an item. Reviews, numbers, CNPJ, address and promises only go in when real and verified.
- If an item depends on the client, ask for the data and leave that part out of the site until they reply. A missing block beats false information.
- At the end, deliver the list of what was checked and what is still pending. Never say everything is fine if it was not checked.

## LGPD, privacy and cookies

- Privacy policy published and linked in the footer, saying what data the site collects, why, who it is shared with, and how a person requests deletion.
- Terms of use published when the site sells, registers users, or offers a service, with a checkbox to accept them that is never pre-ticked, and a stored record of acceptance: who, when, and which version of the terms.
- Cookie policy separate or inside the privacy policy, listing the cookies the site actually uses.
- Cookie notice with a real reject button, as easy to click as accept. Rejecting must block non-essential cookies, and no tracker fires before consent is given.
- Marketing consent is separate from terms and from the purchase. Never bundle "accept the terms" with "receive offers" in one checkbox.
- Every marketing email carries an unsubscribe link that works without login.
- Only ask for the data each form needs. If CPF, date of birth or address is not needed, do not ask.
- Consent on every form, with a checkbox the person ticks by choice, never pre-ticked.
- Retention defined per data type: how long each kind of data is kept, and deletion actually happens when the period ends.
- The user can request access to and deletion of their data, ideally self-service in the account ("download my data", "delete my account"), not only by begging support.
- A data protection officer (encarregado) named, or at minimum a contact channel for data requests that someone actually reads (Brazil: LGPD art. 41).
- Children's data only with specific, highlighted consent from a parent or legal guardian, and never more data than the activity strictly needs (Brazil: LGPD art. 14).
- A contract or data processing terms with every company that processes data for the site: hosting, email, analytics, payment gateway, support tools.
- Incident plan written before launch: who acts, how the leak is contained, and who is notified. In Brazil, an incident that may cause relevant risk or harm is reported to the ANPD and to affected users within 3 business days of learning personal data was affected (small agents generally get double), and every incident is recorded and kept at least 5 years (LGPD art. 48; ANPD Resolution 15/2024).
- Check LGPD as a whole: legal basis for each collection, how long data is kept, and who has access.

## Terms and sales

- Clear exchange and refund policy when there are sales, with deadline, conditions, and how to request.
- In Brazil, online sales carry a 7-day right of regret from signing or receiving the product or service, no justification needed, exercised through the same channel used to buy (CDC art. 49; Decree 7,962/2013). The site must say how, clearly, before checkout.
- Cancelling a subscription is as easy as subscribing, in the same place, without a phone call, chat queue or dark pattern.
- Automatic renewal is announced before signup and warned again before each charge. No surprise renewal.
- No hidden fees. The checkout total shows price, delivery, service fees and installments with interest, if any, before the pay button.
- Price, delivery time and payment terms written the way the store actually delivers. If it does not, change the text or change the operation.
- Real business data visible in the footer and contact: business name, CNPJ or the owner's CPF when applicable, physical and electronic address, and a phone or channel that answers (Brazil: Decree 7,962/2013, art. 2).

## Payments done right

A payment button is not a payment system. Each piece below exists because the previous one created a problem; skipping a piece reopens that problem.

- A static Pix key or QR image is a valid low-volume/manual option with tradeoffs: it proves nothing automatically, the owner reconciles the bank statement and releases each customer by hand, with fraud and support cost. A payment gateway that creates a unique charge (unique Pix QR, boleto or card session) per purchase, tied to the order and the account.
- Never collect, store or transmit card numbers in the site, the database or chat. Card entry happens in the gateway's hosted checkout or fields. The site only ever sees a payment status and an id.
- The gateway notifies the server when money lands: that is the webhook. Access is released by the server after the webhook, never by the browser, never by an "I already paid" button.
- The payment screen shows a waiting state and updates by itself when the webhook arrives, so the customer does not pay twice while the screen still says pending.
- Access control is a server-side flag on the account: paid, enters; not paid, does not enter. Every protected route checks it on the server, not only in the interface.
- Price always comes from the server, never from the page. Anything the browser sends (price, plan, discount, user id) can be edited with F12, so the server recomputes the amount from its own catalog before creating the charge.
- Every webhook is verified before it is trusted: check the gateway's signature or secret, confirm the charge id and amount with the gateway, and make handling idempotent so a repeated notification never grants access or refunds twice. A fake "paid" notice must never create a free customer.
- Pix does not repeat by itself. A monthly plan needs recurrence: the app generates a new charge every cycle on the same day, or uses the gateway's subscription product, and the customer knows which.
- Dunning is part of the product: warn before the due date, on the day, and a few days after; if still unpaid, block access as the terms promised. No silent free use, no surprise block without warning.
- Refund goes through the gateway, in one action, and revokes access in the same operation. Money back without access removal, or access removal without money back, both create disputes.
- In Brazil, each payment may need a service invoice (NFS-e), which requires a CNPJ and usually an accountant. Decide before launch whether invoices are issued automatically per payment or manually, and never promise an invoice the business cannot issue.
- Test mode and production are separate worlds: test keys never charge real money, production keys never live in the frontend, the repo or chat. Secrets stay server-side in environment variables; if a key shows in the browser, it is not a secret.
- Reconcile: the owner can list charges, statuses, refunds and who has access, and the numbers match the gateway. If the app and the gateway disagree, the gateway's record of money wins and the app is fixed.

## Accessibility

- Color contrast checked, text readable over the background, including buttons and small text.
- Image text: every informative image has alt text describing what it shows. Purely decorative images get empty alt.
- Clear button names saying what happens on click. No icon-only button without a screen reader name.
- Forms working by keyboard: reach every field with Tab, see where focus is, submit without a mouse.
- Page title and heading order that make sense for someone navigating by listening.
- In Brazil, website accessibility is a legal duty, not a courtesy (LBI, Law 13,146/2015, art. 63).

## Commercial honesty

- Remove fake reviews. Testimonials, stars and customer counts only with a real source that can be shown.
- Remove unproven promises. Guaranteed results, best in town, and invented numbers come out of the text.
- No fake urgency: countdown timers that reset, "last chance" that never ends, stock counters invented in the page.
- Product and service photos from the business itself, or with confirmed usage rights.
- Check licenses for image, font and code: licensed stock, fonts whose license covers web use, code whose license allows the use, client photos with permission, nothing pulled from image search with unknown origin (Brazil: Copyright Law 9,610/1998).
- Never use a client's or partner's logo without their authorization.

## Trackers and third-party code

- Check installed trackers: analytics, pixels, heatmaps, and any script watching the visitor. Each one must be named in the cookie policy and stay off until consent.
- Check third-party code pasted into the site: chat, maps, video, fonts, widgets. Know what each collects and whether it is still needed.
- Never block paste in password, OTP or payment fields; it breaks password managers and pushes people to weaker secrets. Destructive actions offer undo where reversible, and empty states say what happened with a way out, never a dead end.
- Remove code nobody uses anymore. A forgotten script keeps collecting data and weighing the page down.
- Service keys and tokens out of public code. If a key shows in the browser, it is not a secret.

## Closing

- Run the list again after fixes, on phone and computer, including a full test purchase in the gateway's test mode: pay, webhook, access released, refund, access revoked.
- Keep the filled list with the project, with date and pending items.
- Tell the client what depends on them: business data, reviewed legal text, image permission, gateway account, CNPJ and invoicing.

## Sources

Adapted in own words from two videos the site owner sent, plus the laws they cite:

- Manual do Lucas (@manualdolucas), "Pix, webhook e controle de acesso" (TikTok): the payment chain from Pix button to gateway, webhook, status, access control, server validation, webhook signature, recurrence, dunning, refund and NFS-e.
- Pedro Zanatta (@pedrozanattaa), legal checklist for vibe-coded apps (TikTok): privacy, terms acceptance record, cookies, separate marketing consent, retention, data rights, incident notice, consumer rights, licenses and accessibility.
- Brazil: LGPD (Law 13,709/2018) arts. 14, 41, 48; ANPD Resolution 15/2024; CDC (Law 8,078/1990) art. 49; Decree 7,962/2013; LBI (Law 13,146/2015) art. 63; Copyright Law 9,610/1998.

## Payment sandbox both paths (2026-12-23 batch)
Test payments in sandbox on both paths before publish: valid purchase and failed purchase, plus expiry, retry and refund states; a checkout proven only on success is unfinished. Generated people or product imagery is never presented as real use or real product proof. Credits adapted: Codesistency, Gustavo Campelo.
