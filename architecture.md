# tutivsoft architecture

Repository: [tutivsoft-com/tutivsoft](https://github.com/tutivsoft-com/tutivsoft).

tutivsoft

This is a source inventory observed on 2026-10-16; it does not establish deployment or runtime readiness.

Project descriptors:

- No application build descriptor is tracked; this repository stores supporting material.

Entry points:

- [start.sh](start.sh) prints a documentation pointer. There is no native build or server in this checkout.
- [Home](index.md) describes WordHaze. The macOS folders contain landing pages, guides, screenshots and existing disk images for [Alberes](apps/macos/alberes/index.md) and [Sangay](apps/macos/sangay/index.md).
- The public pages use directory permalinks. Run `python qa/check_routes.py` from the repository root to check the product links against the published paths declared in the Markdown. See the [local preview results](qa/README.md).
