# Brazilian voice direction

Pick an intention before picking a voice. Someone hiding a mistake can start too quickly, stop when caught and finish with a quiet excuse. A skeptical listener can wait and answer with one stressed word. Test a question, an interruption and a soft line. Compare takes at normal speed for regional diction, believable stress, breath, continuity and emotional range. Use authorized expressive speech or recorded performances directly when they sound better.

## Direction tags in every generated line

Write every generated line with English direction tags in square brackets before the words they govern, one tag per real change of emotion or delivery, including mid-line when the feeling turns. Never tag every word and never repeat a tag that changes nothing. The tagged line is the script source of truth; captions and SRT are always the same words with tags removed.

```text
[warm] Pode, meu filho.
[suddenly alarmed] Menos o que tá do lado do café!
[tense] Porque esse é o bilhete dos cinquenta milhões.
[shouts] CAIO!
[terrified] NÃO!
```

Useful tags: warm, affectionate, playful, teasing, deadpan, sarcastic, whispering, murmuring, nervous, suddenly alarmed, tense, panicking, shouts, terrified, crying, sobbing, laughing, giggling, excited, relieved, exhausted, furious, pleading, suspicious, conspiratorial, lying, proud, sheepish. Prefer a specific turn (`suddenly alarmed`) over a generic mood (`sad`) and let punctuation, contractions and word choice carry the rest. A tag the actor cannot play in the next breath is decoration; cut it.

Before synthesis, check whether the chosen voice model actually supports inline tags (ElevenLabs v3 audio tags or an equivalent). When it does, send the tags with the text exactly as written. When it does not (edge-tts and similar), never send the brackets: strip the tags from the spoken text and convert the intention into prosody parameters where the engine allows (rate, pitch, volume), splitting the cue at the emotional turn so each take carries one delivery. A tag must never be spoken aloud and never appear in a caption, SRT or thumbnail text.

Audition before spending: one short test per character, including one line with an emotional turn like the example above, proves the tags work on that model and voice. Only then generate the full script, and count the audition in the budget.

## Neural synthesis

[voices.py](../scripts/voices.py) uses [edge-tts](https://github.com/rany2/edge-tts), an online client, and [FFmpeg silence trimming](https://ffmpeg.org/ffmpeg-filters.html#silenceremove). Microsoft receives the spoken text. Local process monitors may see the command line. Use only with appropriate permission. Check terms for the intended distribution and keep private material offline.

Install edge-tts in the active virtual environment. Check stock voices with `edge-tts --list-voices`. The [example cast](../example/cast.json) uses pt-BR-FranciscaNeural and pt-BR-AntonioNeural. Availability may change. Use additional actors for a larger cast instead of heavily shifting pitch.

- Place cast.json beside lines.json. Map each exact who label to a voice. Use NARRADOR for untagged narration. Optional integer rate (%) and pitch (Hz) default to zero. Start near native settings. Override per cue only for deliberate performance changes.
- Supply text and omit audio for synthesis. Keep the tagged performance line in `directed`, the clean caption in `text`, and use spoken only for pronunciation, expanded numbers or different punctuation. edge-tts does not support direction tags: voices.py strips them from the spoken text and turns the first tag of each cue into rate/pitch deltas, so split a cue at every emotional turn and let each take carry one tag. Explicit audio files remain untouched. Silent action needs pause alone.
- Run `python "SKILL/scripts/voices.py" "CHAPTER" --online` to create missing takes. Cache keys include spoken text, voice, pitch and rate. Omit --online to reuse existing takes offline. Move damaged takes into project history before regenerating them.
- Run `python "SKILL/scripts/episode.py" build "CHAPTER" --dubbed`. After editing lines.json or cast.json run voices.py again. Keep edits in the sources, since dubbed.json is derived. Regenerate effects and review mouth shapes after recasting.
- For recorded or offline voices supply local audio on each speaking cue and build without --dubbed. Never silently switch actors on network failure.

Listen across cuts. Check for trailing silence, doubled breaths, clipped consonants and repeated synthetic cadence. Correct diction by regenerating the complete phrase. The example has manual lip shapes and original music tied to specific takes. For each new story time jaw, gestures and closures against its recording and design a new score.
