# The World Today — 6 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/bintangputra777/world-today-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/bintangputra777/world-today-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**, built for
make.fun's bounty ["Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206?ref=gr3weejb)
($100 in USDC shared by the 50 best-ranked entries).

![The World Today — 6 December 2026](assets/entry.png)

## The day in five stories

1. **Fort Hood shooter executed by firing squad** — Nidal Hasan, who killed 13
   people at the Texas base in 2009, was put to death at Fort Hood: the first
   U.S. military execution since 1961. (BBC)
2. **Pakistan mine siege ends: 8 hostages dead** — security forces killed all
   seven gunmen at Barrick's Reko Diq copper-gold camp in Balochistan; the
   dead include an Australian and two South Africans. (SCMP)
3. **Five tankers ablaze in the Strait of Hormuz** — explosions set five oil
   tankers on fire during transfers near Fujairah; Iran says they broke its
   blockade, UKMTO reports three ships hit. (UKMTO)
4. **Saudi coalition hits Houthi missile sites** — two ballistic-missile
   launchers struck in Sanaa and Dhamar in a "decisive response"; the Houthis
   threatened Riyadh. (Coalition)
5. **MI6: 600,000 Russian troops killed in Ukraine** — Britain's foreign
   intelligence chief put Russia's death toll above 600,000, nearly five
   years after the full-scale invasion. (MI6)

Also on the page: Gaza storms hit 220,000+ displaced people (103,630 tents
damaged), 80+ security personnel injured in Beirut protests, a China tunnel
fire killed 26, Greece's tax portal went down after a cyberattack, and OpenAI
and Anthropic flagged flaws in internet cryptography.

## How it works

- `scripts/render.py` draws the front page with Pillow and writes
  `assets/entry.png` (1024×1024, deterministic).
- `main.ts` (Node 22) verifies the prebuilt PNG and copies it to
  `/output/entry.png`. It never renders at judge time and never writes into
  the repository, so two runs write identical bytes.

Run it:

```sh
python3 scripts/render.py   # rebuild assets/entry.png
node main.ts                # copy it to /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
