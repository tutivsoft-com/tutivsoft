# Local page checks, 17 December 2026

The preview used Chromium through Playwright with MarkdownIt, a simple stylesheet and in-memory routing by front matter. These screenshots show the 990 × 740 preview. Embedded screenshots were blurred for privacy. Remote badge images were blocked, so the browser displays their alternative text.

| Page | Preview |
| --- | --- |
| [Home](../index.md) | [WordHaze introduction](home.webp) |
| [Alberes](../apps/macos/alberes/index.md) | [Landing page](alberes.webp) |
| [Alberes documentation](../apps/macos/alberes/documentation.md) | [Guide](alberes-guide.webp) |
| [Sangay](../apps/macos/sangay/index.md) | [Landing page](sangay.webp) |
| [Sangay documentation](../apps/macos/sangay/documentation.md) | [Guide](sangay-guide.webp) |

Both guide links on each product page originally requested a Markdown filename absent from the preview routes. All four opened the correct guide after the permalink fix. Browser Back returned to each product page. The WordHaze fragment resolved. The three external links and four disk image clicks were intercepted locally. Neither installation nor external service behavior was tested. All five pages fit a 375-pixel viewport without horizontal overflow.

Run `python qa/check_routes.py` at the repository root for the static guide, download and gallery checks. The browser preview was a separate local test. The checkout contains no native client source.
