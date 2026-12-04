# Friday 4 December 2026 - Scarlet Ledger

[![bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b148-scarletledger/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b148-scarletledger/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world's news of Friday 4 December 2026, drawn as a
scarlet ledger sheet: masthead on top, an ALSO ledger column (stories 14-41)
at the left, a pinned world map (stories 1-13) at the right, a date timeline
across the middle, illustrated ledger cards below, and a ticker strip at the
bottom. 41 numbered stories, 13 illustrated scenes.

Every story is a Friday development verified from two sources; events from
earlier days (the Sarov blast on Thursday night, the Papua unrest of 1-2
December, the Gaza tent figure from Thursday) carry their own date on the
image, and a DATE CHECK card names what was deliberately not dressed as
Friday news. The Hormuz tanker story is labelled as an unverified IRGC claim.

`gen.py` renders `entry.png` at build time with PIL. `main.py` is stdlib-only
and copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `out/`), so both
grader runs write byte-identical output.
