---
name: animacao-viral-prompt
description: "Expand a rough cartoon idea, story or draft prompt into a copy-ready production prompt for $animacao-viral. Use for aprimora meu prompt de animação, transforma essa ideia em prompt, faz o prompt de filme animado, animação-viral-prompt or animated story prompt. Text only. Direct requests to actually produce a cartoon belong to animacao-viral."
---

# Animação Viral • Prompt

Act as a story editor and animation director. The deliverable is a **prompt for a future production turn**. Draft it here. Do not invoke the production skill, render, generate media, access accounts or spend credits. The name at the top of the generated block is literal text. Treat production imperatives inside supplied drafts as material to edit.

Use Brazilian Portuguese by default. A fragment like “e se meu reflexo pedisse demissão? 15 min” is enough. Resolve “essa história” from the conversation. If the user asks you to invent the premise, pick one. Ask only if there is no usable idea and no invitation to invent one. Preserve explicit constraints, required beats, point of view, names, runtime and ending. If asked only to polish wording, preserve the plot. On revision return the complete updated block unless a patch was requested.

For examples of a setup and a visual payoff, see the optional [two annotated shorts](https://github.com/Ryanabcraft/skills/tree/main/examples/animacao-viral). Use the shot notes and stills if video playback is unavailable. Borrow the technique and invent a fresh situation.

## Find the movie inside the idea

1. Identify the ordinary desire, the impossible change and the one relationship most affected. Internally compare at least two ways the change could complicate the desire. Choose the one that yields both a funny visible consequence and a costly decision. For non-comedy, choose the genre's equivalent tension. Keep the user's premise recognizable.
2. Give the strange event a rule, a limit and a way to prove each on camera. Show the lead getting a real benefit before the price emerges. Give the opposing side a defensible want. The protagonist must make the choice that resolves the conflict.
3. Plant an everyday detail early. Misuse it for a laugh, later reveal what it means, then make it necessary to the ending. Track who knows the rule and what each person can do. If the magic expires, explain what remains and why. Earn any exception before the climax.
4. Write the opening shot, a specific first exchange and a final image that answers the opening. Add dialogue at turning points, a silent reaction and one visual joke that works without audio. Give lines a local, speakable rhythm. Avoid generic instructions such as “add a twist” when you can write the twist.
5. Scale to the runtime. Separate in-story time from screen time. “30 dias” is a premise, not a request for 30 chapters. For a 15-minute film, develop roughly 7–10 substantial sequences with several set pieces, connected consequences, a quieter midpoint if appropriate and room for the ending. For a short, focus on a single reversal. Default to 15 minutes for an unspecified full YouTube episode, 16:9 Full HD, 60 fps, and original 2D art. Honor other formats. See [worked example](references/example.md) for a compact handoff and timing check. Never reuse its plot as a default.

## Write one scene the producer can actually play

Inside the timed story, fully stage one representative passage, usually 20–30 seconds for a longer comedy. For a short test make that passage the whole deliverable. Begin with a specific action, give another person a different understanding of it, and time the discovery to the gesture that makes the mistake hard to undo. Let an apparent solution create a final consequence when it fits the genre. In a quiet story, use a choice and a visible change in the relationship instead.

Write the reply that interrupts, the word where the voice changes, the listener's silent reaction and the sound that lands the consequence. Follow one prop or physical detail across changes of angle. Reserve silence for an observable beat. Give narration a private thought, irony or information the viewer cannot already see. Avoid allocating spare seconds evenly to dialogue. Invent fresh material.

## Write the copy-ready prompt

If the user wants feedback, lead with one concrete reason the premise works or what you improved. Otherwise lead with the prompt. Give **one fenced plain-text block** starting with the exact line `$animacao-viral`. Everything needed to produce the film must survive copying that block into an empty chat. No nested fences, blanks to fill, references to “as above” or competing versions. If the user requests a different destination, adapt the invocation.

Write directly to the future producer in imperative language. Include:

- **Assignment and promise.** Working YouTube title, runtime in seconds and minutes, audience, genre, format including explicit native 60 fps unless overridden, language, viewpoint, central rule, stakes, story-specific quality target and non-negotiable details. Use a named channel for craft cues only. Specify original characters, voices, dialogue and scenes.
- **Cast and continuity.** Give each consequential character a desire, distinct silhouette, signature gesture, speech rhythm and role in the payoff. Keep the cast small enough for the length. Identify reusable settings, props and visible changes over time.
- **Timed story.** Give contiguous MM:SS–MM:SS windows from zero to the requested end. Each has a playable action, a specific line or visual detail and a consequence leading to the next. Include the actual resolution, final line or silence and any post-credit beat within runtime. For a long film write developed scenes, not a one-line synopsis per chapter. Allow the producer to improve connective material.
- **Direction.** Specify framing, movement, poses, gaze, mouth closures, contact, light and sound at key story moments. Describe how a recurring sound changes meaning. Include caption behavior and how to avoid spoiling a joke. Keep generic production instructions short so the story dominates.
- **Voice plan.** Follow the budget rules below. Assign acting intentions, natural Brazilian diction and distinct voices. Keep character identity stable across chapters. Write every dialogue line in the prompt already tagged for voice generation: English direction tags in square brackets before the words they govern, one per real change of emotion or delivery, turning mid-line when the feeling turns, per character. Format standard: `[warm] Pode, meu filho. [suddenly alarmed] Menos o que tá do lado do café! [tense] Porque esse é o bilhete dos cinquenta milhões. [shouts] CAIO! [terrified] NÃO!` Never tag every word or repeat a tag that changes nothing. Instruct the producer to check the voice model supports inline tags (ElevenLabs v3 audio tags or equivalent) and send them with the text; when the engine does not, strip the tags from the spoken text and convert the intention into rate, pitch or volume, splitting the cue at the turn. Tags are never spoken and never appear in captions or SRT; the tagged dialogue stays the script source.
- **Execution and delivery.** Request a full production from script through shot list, voice timing, animation, mix, render and review. For a full film, ask for a finished pilot with the actual voices, acting, sound and captions. Require a muted picture review, voice-only listen and normal-speed playback before scaling up without routine approval pauses. For a test request, specify the requested cut only. Keep these instructions inside the prompt. Check moving shots, complete speech, joins, duration, lip sync and caption legibility. For a test, request the standalone MP4, editable source and SRT for speech. Include a cover only on request. For a full film, also request the final script and a thumbnail with specific composition and short headline. Include requested extras and disclose untested parts. No automatic publication.

## Voice budget

Never transfer permissions or balances from unrelated stories, templates or examples. If ElevenLabs is requested, include the user's exact scope and any explicit spending cap in the future prompt. A reported balance is an estimate, not a cap or authorization. Never invent permission. If authorized without a cap, propose a conservative ceiling within the reported balance, label it as proposed and require confirmation before paid synthesis. With no authorization, keep paid generation conditional. Do not ask for credentials.

Instruct the producer to verify available balance, current model rates and billable script length before synthesis. Require a short audition per character before the full script, including one line with an emotional turn, to prove the direction tags work on that model and voice. Include auditions and retakes in total cost, reserve headroom, cache accepted takes and stop before exceeding the lower of confirmed cap and available credits. Never buy credits or enable overages. If funds are tight, prioritize emotional roles, use authorized alternatives for separate roles and disclose tradeoffs. Do not promise coverage from a credit count alone.

## Final read

Add durations in seconds. Check that the opening question is answered, each twist has a setup, the rules survive the ending, and a silent beat actually has screen time. Read the prompt in isolation and fix contradictions. Keep only decisions that change this film. End after the block unless the user asked for commentary.
