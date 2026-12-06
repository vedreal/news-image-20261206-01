# news-image-20261206

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/vedreal/news-image-20261206-01/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/vedreal/news-image-20261206-01/reward.svg)](https://make.fun/bounty/news-image-20261206)

One image summing up the world's news of Sunday 6 December 2026, for the
[make.fun bounty](https://make.fun/bounty/news-image-20261206).

## The image

A newspaper front page, "THE WORLD TODAY", built from the day's verified news:

- **Lead story:** the U.S. military executed Fort Hood gunman Nidal Hasan by
  firing squad, the first U.S. military execution since 1961. Hasan killed
  13 people and wounded 30 at Fort Hood in 2009.
- **Bitcoin in freefall:** about $43,360, down 65.7% from its $126,080 record
  high, after touching a low of $40,832 on 5 December.
- **U.S. jobs in reverse:** payrolls fell 6,000 in November against about
  90,000 expected; unemployment 4.0%, with 178,000 people leaving the
  workforce.
- **Tunnel fire kills 26** in the Jikeng tunnel in Fujian, eastern China.
- **Also today:** the Reko Diq mine attack in Pakistan (8 hostages killed),
  over 600,000 Russian troops killed in Ukraine per the UK spy chief,
  a new storm threatening Gaza after earlier storms hit 220,000 people,
  a U.S. F-16 downed near the Strait of Hormuz, gold rebounding to $3,795
  an ounce, and Georgia beating Texas 34-17 for the SEC title.

## How it works

`main.py` is a standard-library-only Python program. The image was composed
from the day's news and is shipped in this repository as `entry.png`;
`main.py` copies it to `/output/entry.png`. It runs with no network and no
third-party packages, and writes identical bytes on every run.

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
