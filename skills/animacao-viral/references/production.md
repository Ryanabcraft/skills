# Speech-locked production

The agent writes and directs the story, obtains the audio and authors the animation. The helper handles timing, captions and encoding locally. It does not contact a service. Requirements: Python 3.10+, Pillow 10+, FFmpeg with libx264 and AAC on PATH, a readable bold TTF supporting the language. Use a project virtual environment if needed. On Windows select a working interpreter with `py -0p`. Use an absolute font path or a licensed project font. Never distribute a system font by default.

## One chapter

Use one working folder per chapter. Copy [the small example](../example/art.py) and [its cues](../example/lines.json) only to learn the interface. For that test supply two original voice files named bia.wav and pai.wav reading the exact example lines. The example tests timing and is not a finished art direction. Replace the scene code, assets and lines for the actual story.

1. Write UTF-8 `lines.json` with a nonempty list in playback order. Each object needs a `shot` string. For speech include `audio` (local file relative to the chapter) and `text` (one caption, optional newline). Use `who` for the visible speaker, `color` for the tag, `hit` for an exact highlighted word including punctuation, `pause` for trailing seconds. For silent action supply only shot and positive pause. Add custom fields for gestures, camera, pose and props. Keep each caption on screen long enough to read. Record naturally, then segment long takes at measured word boundaries, preserving every syllable.
2. Run these commands with SKILL replaced by the absolute installed skill directory and CHAPTER by your own folder. The build replaces derived voice.wav, timeline.json and dialogue.srt. Keep source takes separately. Rebuild after any cue or voice change.

```sh
python "SKILL/scripts/episode.py" build "CHAPTER"
python "SKILL/scripts/episode.py" render "CHAPTER" --font "FONT.ttf" --width 960 --output preview.mp4
```

3. Implement `art.py` in the chapter **before rendering**. The renderer executes it as Python. Run only reviewed project code. Define `paint(size, cue, local, frame, level)` returning a fresh Pillow RGB image at size (width, height). Resolve assets via `Path(__file__).parent`. Cache backgrounds, copy before drawing. Draw at final size or above and downsample for clean edges. Use absolute frame for continuous action and local for cue-specific action. The frame rate is 24. Cue start is inclusive, end is the first frame after the take and stop is the first frame after the pause. The next cue starts at stop. The level is a normalized speech peak, zero during holds. Use it to gate the active mouth only. Draw distinct consonant closures and vowel shapes from phoneme timings when available. Override synthetic peaks on breaths. The narrator can be off screen. Caption backing and labels are added after drawing.
4. Prepare a stereo PCM16 mix.wav in the chapter. Align effects to contact frames from timeline.json, lower the bed under speech, check peaks and trim/pad the bed to voice.wav length. Preserve dialogue timing. Never reuse an older mix after recutting. Use voice.wav alone for dialogue-only work. For final output run:

```sh
python "SKILL/scripts/episode.py" render "CHAPTER" --font "FONT.ttf" --audio mix.wav --output episode-v01.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration "CHAPTER/episode-v01.mp4"
ffmpeg -hide_banner -i "CHAPTER/episode-v01.mp4" -af ebur128=peak=true -f null -
```

The default is 1920×1080. Use a new output name each time. For a different aspect ratio use a purpose-built layout and encoder, keeping the cue data. If a caption overflows, redivide the take or move an intentional break. Do not shrink text to fit a paragraph.

## Full film

Reuse a shared character library and ledger across chapters. Name shots uniquely. Render each chapter independently, then assemble matching video streams in order and concatenate PCM stems before one final AAC encode. Avoid accumulating encoder padding at joins. Offset SRT cues by the cumulative **frame count** divided by 24, renumber, and compare total frames against the sum of chapter stops. Inspect the last and first beats on either side of every join. Save project-relative paths and the exact commands so a changed line requires rebuilding its chapter and final assembly only.
