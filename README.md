# NEXORA v10.2 — Portable project

## Open
1. Extract the entire ZIP into a single folder. Do not open HTML inside the ZIP preview.
2. Open `START-HERE.html` in a normal browser to access all 18 product pages. Or open `signin.html` / `new.html`. CSS and JS are embedded in each distributed HTML document.
3. Recommended for consistent shared storage across pages: open a terminal in this folder and run `python3 -m http.server 8000`, then visit `http://localhost:8000/START-HERE.html`.

## Demo flows
Sign up → verify with `123456` → Welcome → Workspace setup → New conversation. Sign in accepts sample credentials. Forgot password → Reset → Sign in. Settings → Sign out. No passwords are stored and no real authentication/email/AI occurs.
Chat composer supports local model/tool selection, file preview, simulated voice/image, simulated streaming/stop/regenerate/edit/feedback/error/retry. Use only sample data.

## Edit source
`source/pages/` contains authoring templates, `source/shared/` contains shared auth/composer/interaction CSS and JS. Edit them then run `python3 build.py` from the project directory. Root HTML is generated and is what you open. The launcher is independent.

## Packaging rules
Ship the entire project folder; do not distribute individual dependency-bound pages. Relative links require the complete folder. Browser storage on file:// varies; use the local server for cross-page state. Historical screenshots are not included; this package is the corrected runnable HTML project.

## QA
38 actual distributed HTML renders (19 pages including launcher × desktop/mobile), no runtime errors or horizontal overflow at initial render. 171 relative link references checked, no missing targets; script navigation target filenames checked. Invalid OTP, resend demo code, and composer send/stop tested. Chromium policy blocks local and test-domain navigation here; full cross-document execution is not verified. Use the local HTTP server for reliable shared storage. See qa/QA-portable.json.
