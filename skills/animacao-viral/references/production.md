# Speech-locked production

The agent writes and directs the story, obtains the audio and authors the animation. The helper handles timing, captions and encoding locally. It does not contact a service. Requirements: Python 3.10+, Pillow 10+, FFmpeg with libx264 and AAC on PATH, a readable bold TTF supporting the language. Use a project virtual environment if needed. On Windows select a working interpreter with `py -0p`. Use an absolute font path or a licensed project font. Never distribute a system font by default.

## One chapter

Use one working folder per chapter. For a reproducible acting example see [the singing fridge](../example/art.py), its [cues](../example/lines.json), [cast](../example/cast.json) and [score](../example/score.py). It uses two online neural voices, a timed reaction, insert, reveal and a synthesized musical joke. Copy the entire example into a new working directory. Use Python 3.13 with Pillow, numpy, skia-python and edge-tts. The online step sends the three example lines to Microsoft. Follow [voice guidance](voices.md) for other stories. Replace the capitalized paths including the font with absolute paths. Run from an environment containing FFmpeg and the Python packages.

```sh
python "SKILL/scripts/voices.py" "CHAPTER" --online
python "SKILL/scripts/episode.py" build "CHAPTER" --dubbed
python "CHAPTER/score.py"
python "SKILL/scripts/episode.py" render "CHAPTER" --font "FONT.ttf" --audio mix.wav --output fridge.mp4
```

Author new shot code, casting, art and audio for each new story. The example's sound cues and camera moves are specifically composed for these lines. Its vector library illustrates reusable drawing and posing, not a universal story generator.

## Build your own chapter with recorded takes

1. Write UTF-8 `lines.json` with a nonempty list in playback order. Each object needs a `shot` string. For speech include `audio` (local file relative to the chapter) and `text` (one clean caption, optional newline, never direction tags). Keep the tagged performance line in `directed` as the script source; the build strips any bracket tags that leak into `text` before captions and SRT. Use `who` for the visible speaker, `color` for the tag, `hit` for an exact highlighted word including punctuation, `pause` for trailing seconds. For silent action supply only shot and positive pause. Add custom fields for gestures, camera, pose and props. Keep each caption on screen long enough to read. Record naturally, then segment long takes at measured word boundaries, preserving every syllable.
2. Run these commands with SKILL replaced by the absolute installed skill directory and CHAPTER by your own folder. The build replaces derived voice.wav, timeline.json and dialogue.srt. Keep source takes separately. Rebuild after any cue or voice change.

```sh
python "SKILL/scripts/episode.py" build "CHAPTER"
python "SKILL/scripts/episode.py" render "CHAPTER" --font "FONT.ttf" --width 960 --output preview.mp4
```

3. Implement `art.py` in the chapter **before rendering**. The renderer executes it as Python. Run only reviewed project code. Define `paint(size, cue, local, frame, level)` returning a fresh Pillow RGB image at size (width, height). Resolve assets via `Path(__file__).parent`. Cache backgrounds, copy before drawing. Draw at final size or above and downsample for clean edges. Use absolute frame for continuous action and local for cue-specific action. The renderer uses constant 60 fps. Use frame / cue["fps"] for seconds and local / cue["fps"] for elapsed shot time. Evaluate motion for each frame instead of duplicating lower-rate video. Intentional pose holds are fine. Rebuild older timelines and mixes before rendering and convert any custom frame-based key times from their original rate. Cue start is inclusive, end is the first frame after the take and stop is the first frame after the pause. The next cue starts at stop. The level is a normalized speech peak, zero during holds. Use it to gate the active mouth only. Draw distinct consonant closures and vowel shapes from phoneme timings when available. Override synthetic peaks on breaths. The narrator can be off screen. Caption backing and labels are added after drawing.
4. Prepare a stereo PCM16 mix.wav in the chapter. Align effects to contact frames from timeline.json, lower the bed under speech, check peaks and trim/pad the bed to voice.wav length. Preserve dialogue timing. Never reuse an older mix after recutting. Use voice.wav alone for dialogue-only work. For final output run:

```sh
python "SKILL/scripts/episode.py" render "CHAPTER" --font "FONT.ttf" --audio mix.wav --output episode-v01.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,r_frame_rate,nb_frames,duration "CHAPTER/episode-v01.mp4"
ffmpeg -hide_banner -i "CHAPTER/episode-v01.mp4" -af ebur128=peak=true -f null -
```

The default is 1920×1080 at 60 fps. Verify both frame rates read 60/1 and frame count matches the timeline (54,000 frames for exactly 15 minutes). Use a new output name each time. For a different aspect ratio use a purpose-built layout and encoder, keeping the cue data. If a caption overflows, redivide the take or move an intentional break. Do not shrink text to fit a paragraph.

## Check pacing before render

The bundled build prints a summary. Inspect the timecodes with:

```sh
python "SKILL/scripts/rhythm.py" "CHAPTER/timeline.json"
python "SKILL/scripts/rhythm.py" "CHAPTER/windows.json" --seconds --duration 30 --threshold 1.5
```

The second command accepts a JSON list of spoken windows, each with numeric start and end in seconds, optionally overlapping. Supply the actual duration to include a trailing hold. Use aligned speech or measured takes, trimmed of synthetic padding. The report measures time outside speech windows. It cannot detect an internal pause, music, comic intent or physical acting. Overlapping speech counts once. The default two seconds is a review marker, never a silence limit. Inspect repeated shorter gaps too.

For each flagged time, name what the viewer learns or sees change. Keep the silence for a hand folding paper, an emotional realization or a reveal. If all that moves is an idle blink, try cutting to the next reply or giving the listener an action. Rebuild, then compare at speed. Keep the report local.

## Full film

Reuse a shared character library and ledger across chapters. Name shots uniquely. Render each chapter independently, then assemble matching video streams in order and concatenate PCM stems before one final AAC encode. Avoid accumulating encoder padding at joins. Offset SRT cues by the cumulative **frame count** divided by 60, renumber, and compare total frames against the sum of chapter stops. Inspect the last and first beats on either side of every join. Save project-relative paths and the exact commands so a changed line requires rebuilding its chapter and final assembly only.
