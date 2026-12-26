# Canvas motion tools

Use Node 22+, FFmpeg and FFprobe on PATH. Only open trusted scene files. The renderer executes their JavaScript. In a **new empty project directory**, initialize a local package first. Existing projects should use their package manager and existing Playwright installation.

~~~powershell
$tools = "$HOME\.agents\skills\motion-design\scripts"
npm init -y
npm install --prefix . --save-dev playwright
npx playwright install chromium
Copy-Item "$tools/motion.js" .
Copy-Item "$tools/example.html" scene.html
node "$tools/render.mjs" scene.html out-v001
node "$tools/render.mjs" scene.html out-v002 mix.wav
Start-Process .\out-v002\review.html
~~~

The optional mix is trimmed or padded to the exact film duration and encoded as AAC. Bring a mastered mix with intentional tails. Inspect final loudness separately. The first audio stream is analyzed in 10 ms windows for abrupt energy increases separated by at least 120 ms. Use these transient times for accents. They do not establish BPM, meter, speech timing or musical intent. The example uses a regular fallback rhythm if no peaks are detected. Inspect timeline.json before relying on hits.

## Scene contract

Provide a 2D canvas with id c and even pixel dimensions. Set window.__motion to an object with width, height, integer fps, duration in seconds, optional sub (1–16 samples per frame), optional cuts (seconds aligned to frames), and seek(t,hits). Repaint the entire canvas deterministically on every call. A returned promise is awaited. Load images and fonts before painting. Other DOM layers and CSS effects are outside the captured pixels. Use explicit canvas sizing. Each group of subframes is averaged within its output frame.

Motion helpers include clamp(x), ramp(t,start,duration), ease(progress), mix(a,b,progress), spring(elapsed,k,d), track(t,sortedTimeValuePairs,k,d), reveal(t,start,index,stagger) returning opacity and y, and pulse(t,sortedHits,decay). Times are seconds. Use positive durations, stiffness, damping and decay. Track starts at the first value.

## Review and tests

Open review.html beside film.mp4 in a browser with H.264 playback. Pause and step through frames, click a location, type a note and export JSON. Points are fractions of the visible video from its top left. Notes live in memory until exported. Confirm critical frame choices against decoded stills.

Exit 0 means the automated checks found no alerts. Exit 1 means execution failed. Exit 2 preserves the draft with review flags. The renderer checks dimensions, frame count, duration and decoding. It reports black intervals and freezes via FFmpeg plus possible clipped or unresolved fillText calls at draw time. It cannot inspect text inside images, detect every overlap, judge intended crops or verify creative quality. The sheet samples up to 24 frames. Run check_motion.py and the full review in SKILL.md before delivery.

Run `node "$tools/test.mjs"` from the initialized project to generate temporary test scenes in a unique motion-test directory. It checks transients, export, overwrite protection, known visual defects, playback, frame stepping and saved feedback.
