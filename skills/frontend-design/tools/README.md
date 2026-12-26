# Browser checks

Use Node 22+ and Playwright installed in the current project. If needed, initialize a separate empty QA folder with npm init -y, then run npm install --prefix . --save-dev playwright and npx playwright install chromium there. Pass an absolute path to the skill tool. Run only against trusted apps or local HTML. Use test accounts and keep screenshots and reports private.

~~~powershell
$tools = "$HOME\.agents\skills\frontend-design\tools"
node "$tools/audit.mjs" http://localhost:3000 qa-before --ready "main"
node "$tools/audit.mjs" http://localhost:3000 qa-after --baseline qa-before --ready "main"
node "$tools/audit.mjs" http://localhost:3000 qa-dark --dark --reduced --widths 360,1440
node "$tools/test.mjs"
~~~

Each run creates a new folder. The default widths are 320, 360, 390, 768 and 1440 CSS pixels. Heights are 844 below 600 wide and 960 otherwise. Chromium takes full-page PNGs at 1x with animations disabled. Use --ready with a visible selector that appears after actual data loads. Each viewport starts fresh. Dark and reduced flags set browser preferences only. Check the site actually respects them. These checks do not emulate touch hardware.

For a supplied reference, put matching full-page PNGs named 320.png, 360.png etc. in a separate folder. Specify only available widths. Keep data, fonts, theme, browser and page state consistent. The comparison highlights pixels whose RGBA channels differ by more than 16 in any channel, plus missing regions. A pink map and percentage indicate where to inspect. Different page lengths affect the percentage. Limit each comparison to 32 million pixels.

Use data-qa-align="content" on elements intended to share a left edge. Give another group a different name. Set data-qa-edge to right, top or bottom on all members for other edges. Differences over one CSS pixel flag review. Add data-qa-text to custom text wrappers and data-qa-hit to custom controls. Covered-center checks use hit testing inside the initial viewport. Text clipping checks limited elements with hidden or clipped overflow. Inspect intentional truncation, rails and overlays manually. No automatic review of iframe internals, shadow roots, offscreen hit targets or all accessibility criteria.

Exit 0 means no detected signals. Exit 2 means review audit.json and screenshots. Exit 1 means the run failed, including missing baselines or an existing output directory. Partial output is not a completed run. Never replace a baseline automatically. The test command creates a temporary fixture, validates detection and exercises the controls in ../examples/components.html.
