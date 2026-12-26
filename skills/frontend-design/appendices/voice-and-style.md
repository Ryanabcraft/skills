## Generic tells: defaults to question, options to choose deliberately

- Question defaulting to a warm cream background with a serif display and a terracotta accent, a near black background with one acid accent, identical rounded cards with the same soft shadow, or a tracked out all caps eyebrow label above every heading.

- Accenting a single word in a headline, numbered markers and motion on every section are options with tradeoffs: they read generic when automatic, deliberate when the subject or user asks. One orchestrated motion moment is a strong default; motion that answers an action should show what changed.

- Keep line lengths under 80 characters, use sentence case, name actions by what they do, and write error and empty states as direction, not mood.

- Style defaults to question, never bans: a card nested inside a card (often weak; spacing, a hairline or a plain region usually reads cleaner, nested cards are fine when the subject or user wants that system), gradient text, the purple/indigo-to-violet gradient, a centered hero followed by three icon cards, the same corner radius on every element, nested corners that are not concentric (inner radius is outer radius minus padding, floor zero), pill radius buttons, a side accent border on a rounded box, hard offset shadows outside a deliberate brutalist direction, mono type as costume, sparkline or progress ring as decoration, and gray secondary text sitting on a colored surface (tint it from that surface instead).
- Theme the browser surfaces too, from the same tokens: text selection, caret, focus ring, underline offset, tabular numbers where numbers align, and the scrollbar (rules below). A page themed everywhere except selection and caret still reads unfinished.
- One emphasized element per screen: the one headline, number or action that carries the weight gets the emphasis; emphasizing everything emphasizes nothing.

## Copy that does not sound AI-written

Design can be perfect and the page still reads generated if the words are. Adapted from Wikipedia's Signs of AI writing field guide. The signs are patterns in frequency, not banned words. One is fine. A cluster is the tell. Write like a person who knows the subject and is talking to one reader.

### Say the specific thing

- Specific facts beat inflated importance. Name the number, the date, the place, the price, what it does. Cut sentences that only claim significance: stands as a testament, plays a crucial role, marks a pivotal moment, reflects a broader trend, underscores its importance, leaves a lasting impact. If the fact is strong, it needs no announcement.
- No puffery and no promotional adjectives doing the selling: vibrant, renowned, groundbreaking, cutting-edge, seamless, robust, game-changer, nestled, boasts. Replace each with the fact that earned it, or delete it.
- No vague attribution. Experts say, studies show, many believe, it is widely regarded. Name who said it and where, or write it as your own claim and own it.
- Plain verbs. Prefer is, are, has, does over serves as, features, offers, represents, showcases, leverages, fosters, delves into, underscores. Avoid trailing participle gloss: highlighting, ensuring, reflecting, contributing to, enhancing. End the sentence at the fact.
- Watch the AI vocabulary cluster: delve, tapestry, testament, pivotal, crucial, intricate, meticulous, landscape, realm, foster, showcase, leverage, vibrant, seamless. One may be the right word. Three in a paragraph is a fingerprint.

### Sentence shapes to break

- Negative parallelism is the loudest tell: not just X but Y, it is not X, it is Y, not only X but also Y. Say the Y part plainly. Use the contrast once in a whole page at most, when the contrast is real.
- Rule of three: three adjectives, three benefits, three short phrases in every section. Real lists keep their real count. If a sentence lists three, cut one or add the fourth real one. Vary list length across the page.
- Em dash overuse. Default to comma, colon, parentheses or a full stop. At most one em dash pair in a section, never in back-to-back sentences, never as a dramatic pause before a sales line. En dash stays for ranges.
- No bold-everything. Bold is for a term being defined or a value the eye must find. Bold lead-in on every bullet, bold words mid-sentence and title case headings all read generated. Headings in sentence case.
- No summary closer that restates the section: in conclusion, overall, ultimately, whether you are X or Y. End on the last useful fact or the action.
- Vary sentence length. Short ones. Then a longer one that carries the detail a short one cannot. Uniform medium sentences are the rhythm of generated text.

### Voice

- Match the user's voice when they gave one. Words the user dictated for a public line go in verbatim, unpolished. Do not upgrade their wording into marketing.
- Register follows the brief. Formal public copy when requested: formal, direct, factual, no slang, and still no puffery, formal is not inflated. Chat and community copy can be short and plain in the user's own register.
- Minimal descriptions. No achievements list in a bio, no and etcetera, no etc. trailing a list. If the list matters, finish it. If it does not, cut it.
- Links live in link fields, buttons and link lists, not sprinkled through running text. A sentence should read clean with the links removed.
- Name actions by what they do. Error and empty states give direction, not mood. Placeholder text is never the label.
- Read the copy aloud once before shipping. Any sentence you would not say to the user in conversation gets rewritten or cut.

## Taste: pick a direction, commit to it

Taste is a chosen direction held consistently, not decoration added at the end. Before building, name one direction and let it decide palette, type, radius, density and motion. Mixing directions is what makes a page read as generated.

- **Taste / editorial:** strong typographic hierarchy, generous space, one dominant idea per screen, restrained color taken from the subject material. Default for portfolios, stores and services that want to look professional.
- **Brutalist:** raw structure shown on purpose, hard borders, mono or grotesque type, flat color, no soft shadows or rounded cards. Works for tools, music, streetwear and anything that should feel direct. Still needs readable contrast and real hierarchy, raw is not broken.
- **Minimalist:** few elements, each earning its place, neutral palette, one accent, lots of air. Risk is emptiness, so spacing and type size must carry the design.
- **Soft:** rounded shapes, pastel or warm tones, gentle shadows, friendly type, springy micro-interactions. Works for food, kids, beauty and community products. Risk is looking like a template, so keep one distinctive element.

- Make the offer and the next step clear in three seconds on the opening screen. One subject or typographic idea dominates, words grouped, at most one short paragraph before the action.
- Study strong peers past the opening screen and on a phone, count by tier (small: 1, standard: 2-3, flagship: 3+). Borrow a relationship, spacing rhythm, type contrast, how they handle a price, then close them and build from the brief. Never rebuild a peer pixel for pixel.
- Critique the biggest issue first when reviewing. One structural fix beats ten cosmetic ones.
- Skip the routine tells: decorative rules, invented marks, repeated giant names, eyebrow labels, numbered markers with no sequence, card trios, badges and glow.

## DESIGN.md as the brief

When a project will live past one page, or the user points at a reference site, write or read a `DESIGN.md` before coding. It is the design system in plain text an agent can follow across sessions.

- Structure: visual theme and atmosphere in two or three sentences, color palette with roles (background, surface, text, accent, danger), typography rules (families, scale, weights, line height), component styling (buttons, cards, inputs, radius, shadows), layout principles (spacing scale, container widths, breakpoints), and motion rules.
- Extracting from a reference: name the atmosphere first, then map colors to roles, then geometry and depth. Record values, not vibes. A hex with a role beats "nice blue".
- Use it as a brief, not a skin. Borrow the discipline, spacing scale, hierarchy, restraint, and use the subject's own real brand material through the rights-aware route above; putting a third party's identity on a commercial page requires their rights or permission. Update the file when the design decision changes so the next session inherits the truth.
- Library starting points are in the Refero Styles entry in `appendices/libraries-and-references.md`. Adapt the system to the subject before building anything.
