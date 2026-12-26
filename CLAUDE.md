# chai-and-chakkar - project notes

- One-file web game: `index.html` (plus `levels.json`, icons). GitHub Pages: https://saiqulmodi.github.io/chai-and-chakkar/
- Stratos copy: `games/saiqulmodi-chai-and-chakkar` in the Stratos site. The two versions differ a lot: never copy one whole file over the other.
- 2-player rooms go through a relay (`DEFAULT_WS` in `index.html`).

## Change log
- 25-Dec-2026. Asked: "make the mute button at least 44x44 px." Button is now 44 x 44 px. The board gives way to the top bar,
  so it is never cut off (it was, on phones turned sideways). Checked at 10 sizes in Chromium and WebKit.
  Copied to Stratos staging on 26-Dec-2026 (next entry).
- 26-Dec-2026. Asked: "copy the Chai mute button and board fit to Stratos staging." Done there as commit f8e79ec4 (only those lines, not the file).
  Only on Stratos, because its home screen lies inside the board: up to 599 px high, Play stays in view and the text scrolls from its top.
  Test note: WebKit on Windows has no sound support, which stops drops in the test browser only; use a stand-in for `AudioContext`.
