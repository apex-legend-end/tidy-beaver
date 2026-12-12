# Tidy Beaver Fencing website

A fast, simple, many-page website for Tidy Beaver Fencing (Seattle area).

- Live preview: https://apex-legend-end.github.io/tidy-beaver/
- The site files are at the top of this repo. The `generator` folder holds the code that builds them.
- To rebuild: `cd generator && TB_SITE=.. python3 build.py`
- Offer strip, phone number and other facts are at the top of `generator/build.py`.
- The preview is set to `noindex` so search engines skip it until it moves to the real domain.
