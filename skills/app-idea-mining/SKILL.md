---
name: app-idea-mining
description: "Mine and validate app or SaaS ideas from real public pain instead of brainstorming in a vacuum. Scan launch showcases, complaint sites, search trends and communities, cluster repeated pains, score each candidate on evidence, and hand over a short ranked list with sources. Use when the user wants app/SaaS ideas, a product to build, a niche to enter, or asks whether an idea has real demand. Do not use for general research questions (research skill) or for grilling an already chosen plan (planning skill). Auto-trigger PT/EN: ideia de app, SaaS, nicho, demanda, dor do cliente, app idea."
---

# App Idea Mining

> **Style is not law.** Every source list, scoring weight, niche preference and format below is a default with tradeoffs, not a mandate. The user's explicit request, market and constraints decide and override any default here: mine where they point, for whom they name. Hard stops stay hard only for deception, inaccessible or broken results, invented demand numbers, scraping against a site's rules or law, and passing off someone else's product, text or data as your own. Quality gates measure how well the evidence supports an idea; they never veto a direction the user chose knowing the tradeoff.

> **No excuses. Do it right the first time.** Verify the actual result before delivering: look at it, run it, measure it. A defect you could have caught by checking is your defect: own it in one plain sentence, fix it, re-verify, and deliver the fixed result. Never deliver broken, placeholder, or unchecked work as done, and never answer a defect report with an apology loop, agreement theater ("you're right, sorry"), or excuses instead of the fix. The report is the fix and its proof, not the apology.

Adapted in own words from a short video by @ovinifontes on TikTok ("4 sites pra nunca te faltar ideias de app/saas", 2026): the four sources and the pain-first inversion are his; the clustering, scoring and gates below are this skill's own method built on top. Credit stays here. No footage, text or data of his is reused.

## Iron law: pain first, idea second

**Proof before work, mandatory:** Before proposing or building anything, show the person the evidence you actually opened: the source links, the repeated complaints or threads behind each candidate, and what you took from each. A source you could not open is named as not opened, never summarized from a snippet or memory. No visible proof means the mining did not happen, and opening only what the user sent does not count.

Do not start from an idea and go hunting for customers to justify it. Start from people with a repeated, unsolved pain, then shape the smallest product that removes it. An idea with no named sufferer, no quoted pain and no source link is a guess, however clever it sounds.

## The four wells

Mine all four when reachable; each answers a different question. Swap in the local equivalent for the user's country and say so (complaint and trend sources are country-specific).

1. **Launch showcases** (e.g. Product Hunt): what is being launched now and getting traction. Read the comments, not just the pitch: upvotes show novelty, comments show who hurts and what is missing. Take: proven categories, underserved slices, pricing anchors. Do not clone a launched product; a crowded showcase means demand exists and differentiation must be named.
2. **Complaint sites** (e.g. Reclame Aqui in Brazil, app-store 1-star reviews, G2/Capterra negatives elsewhere): repeated complaints are a product spec written by sufferers. Cluster by failure, not by company. The same pain across 3+ companies is a market; one company's bug is their bug. Take: exact words users use, frequency, how much money or time the pain costs.
3. **Search trends** (e.g. Google Trends): the thermometer. Rising, sustained search interest means a growing crowd arriving with the problem; a one-week spike is usually news, not demand. Compare terms, regions and related queries; note seasonality instead of mistaking it for growth.
4. **Communities** (e.g. Reddit and niche forums/Discords the user can access): people describing workarounds in public. Search for "how do I", "is there a tool", "I hate that", spreadsheets people maintain by hand. A hand-maintained spreadsheet or a copy-paste ritual is a product waiting to exist. Respect each community's rules; read, do not spam or astroturf.

## Method

1. **Fix the frame first.** Who could pay, in which country/language, B2B or B2C, and what the builder can actually ship (stack, time, budget). Ask only what is genuinely open; defaults stated out loud beat an interrogation.
2. **Collect raw pains, verbatim.** Per source, save the link, date, exact quote (short), and who suffers. Aim for breadth first: 30-60 raw pains across the wells before judging any of them.
3. **Cluster.** Group by the job failing, not by industry. Name each cluster in the sufferer's words ("clinic loses appointment when patient no-shows"), not in solution words ("AI scheduling platform").
4. **Score each cluster** 0-3 on: frequency (how often it repeats across independent sources), intensity (money/time lost, anger, workaround effort), reachability (can the builder find these people in one place?), willingness to pay (already paying for something adjacent?), and buildability (smallest useful version in days/weeks, not months). Show the table; a total without the per-axis numbers hides the weak axis.
5. **Kill honestly.** Drop clusters that are one loud person, a solved problem with a good incumbent and no wedge, a pain nobody pays to remove, or a build that needs data/access the builder cannot get. Say why each died.
6. **Shape the survivors.** For each of the top 3-5: one-sentence product, who pays and how much (anchored to a real adjacent price you opened), the wedge (the one slice incumbents serve badly), the smallest testable version, and the first 10 users: where exactly they are found.
7. **Validate before building big.** Cheapest test that can fail: landing page with a real price and a waitlist, manual concierge run for 3-5 sufferers, or a prototype shown in the community where the pain was found (within its rules). Define the pass number before running it.

## Measured gates

- **Evidence gate:** every surviving idea cites at least 5 independent pain instances from at least 2 different wells, each with a link and date. Fewer means "lead", not "idea", and it is labeled that way.
- **Recency gate:** at least half the cited pains are from the last 12 months; older pain may already be solved. Check for a launched fix before recommending.
- **Incumbent gate:** name the closest existing products you actually opened and the specific slice they miss. "No competition" almost always means no demand or no search; say which.
- **Trend gate:** any trend claim shows the term, region, period and direction from the trends page itself. Never invent search volumes; relative interest is not volume.
- **Money gate:** a price claim needs an opened pricing page of an adjacent product or a stated assumption labeled as such. No invented willingness to pay.
- **Test gate:** the validation test has a pre-written pass/fail number (signups, replies, paid pilots) and a deadline. "People liked it" is not a pass.
- **Honesty gate:** sources not opened, communities not accessible, and countries not covered are listed as gaps. Scraping that violates a site's terms, fake reviews, and astroturfed demand are hard stops, not tactics.

## Output

Short and ranked, never a 50-idea dump:

- The frame (who, where, constraints) in two lines.
- Table of top 3-5 clusters: pain in sufferers' words, score per axis, evidence links.
- Per idea: one-sentence product, payer + anchored price, wedge, smallest version, first-10-users route, validation test with its pass number.
- Killed list with one-line reasons, and the gaps (sources not opened).
- One recommendation, with the tradeoff named, and the decision left to the user.

## Weaknesses of this method

Complaint and community data skew loud, negative and toward people who write in public; silent majorities and enterprise buyers are underrepresented. Showcases skew toward novelty and English-speaking early adopters. Trends show curiosity, not purchase intent. Scores are judgment with numbers on top: they rank candidates for a cheap test, they do not prove demand. Only the validation test, with real people and a real price, does that.
