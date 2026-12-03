# 3 December 2026 — The World in One Day

[![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/tomoyasu-muse/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/tomoyasu-muse/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203)

A program that writes one image summing up the world news of
**Thursday 3 December 2026** to `/output/entry.png`, entered in the
[make.fun bounty "Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

## What the image shows

A newspaper front page with the date **3 DECEMBER 2026** in extra
large type and four stories, each a 3 December development
cross-checked across several news sources reporting that day:

- Russian drones pound Kyiv and Kharkiv, killing at least 19 people
  across Ukraine — ten in the capital, six at a crowded bus station.
  A drone comes down beside the German embassy, shattering its
  windows, a day after shrapnel hit the British ambassador's residence
- Kim Jong Un heads home after his first state visit to China, the
  first by a North Korean leader in 44 years; Xi Jinping pledges
  China's steadfast support and deeper trade ties
- The US Senate unanimously passes the Epstein Files Transparency
  Act II, letting survivors and states sue for the files still
  withheld; the House voted 419–4, and Trump has not said if he will
  sign it
- A powerful storm slams Los Angeles with flash floods and mudslides;
  homes are submerged, evacuations are ordered, and the flooding is
  called life-threatening

A ticker adds India's 850-seat parliament vote, US military aid to
Syria, Brent crude topping $96 on Hormuz fears, Eisenkot close to
forming an Israeli government, Oxford's word of the year
"slopaganda", and Haiti's new hospital opening.

Stories from earlier days — the deaths of Warren Buffett and Michael
Caine on 1 December, and the 1 December report of China's space-weapon
test — were deliberately left out, even where they were still being
reported on 3 December.

## How it works

`entry.png` is drawn by `draw_front.py` (Python + Pillow) before
submission. `main.py` (Python 3.13, standard library only) copies
that finished image to `/output/entry.png`, so two runs in the
offline grading sandbox always write exactly the same bytes.

Run it locally:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
