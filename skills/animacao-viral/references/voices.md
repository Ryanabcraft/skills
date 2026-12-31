# Brazilian voice direction

Pick an intention before picking a voice. Someone hiding a mistake can start too quickly, stop when caught and finish with a quiet excuse. A skeptical listener can wait and answer with one stressed word. Test a question, an interruption and a soft line. Compare takes at normal speed for regional diction, believable stress, breath, continuity and emotional range. Use authorized expressive speech or recorded performances directly when they sound better.

## Neural synthesis

[voices.py](../scripts/voices.py) uses [edge-tts](https://github.com/rany2/edge-tts), an online client, and [FFmpeg silence trimming](https://ffmpeg.org/ffmpeg-filters.html#silenceremove). Microsoft receives the spoken text. Local process monitors may see the command line. Use only with appropriate permission. Check terms for the intended distribution and keep private material offline.

Install edge-tts in the active virtual environment. Check stock voices with `edge-tts --list-voices`. The [example cast](../example/cast.json) uses pt-BR-FranciscaNeural and pt-BR-AntonioNeural. Availability may change. Use additional actors for a larger cast instead of heavily shifting pitch.

- Place cast.json beside lines.json. Map each exact who label to a voice. Use NARRADOR for untagged narration. Optional integer rate (%) and pitch (Hz) default to zero. Start near native settings. Override per cue only for deliberate performance changes.
- Supply text and omit audio for synthesis. Use spoken for pronunciation, expanded numbers or different punctuation while preserving the caption. Never send acting directions as dialogue. Explicit audio files remain untouched. Silent action needs pause alone.
- Run `python "SKILL/scripts/voices.py" "CHAPTER" --online` to create missing takes. Cache keys include spoken text, voice, pitch and rate. Omit --online to reuse existing takes offline. Move damaged takes into project history before regenerating them.
- Run `python "SKILL/scripts/episode.py" build "CHAPTER" --dubbed`. After editing lines.json or cast.json run voices.py again. Keep edits in the sources, since dubbed.json is derived. Regenerate effects and review mouth shapes after recasting.
- For recorded or offline voices supply local audio on each speaking cue and build without --dubbed. Never silently switch actors on network failure.

Listen across cuts. Check for trailing silence, doubled breaths, clipped consonants and repeated synthetic cadence. Correct diction by regenerating the complete phrase. The example has manual lip shapes and original music tied to specific takes. For each new story time jaw, gestures and closures against its recording and design a new score.
