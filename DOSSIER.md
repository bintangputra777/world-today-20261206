# Dossier — The World Today, 6 December 2026

Entry for make.fun bounty `news-image-20261206`
("Sum up 6 December's world news in one image", $100, 50 places,
entries close 8 December 2026 00:00 UTC).

## Edition

- News date: Sunday 6 December 2026 (events that happened or were first
  reported on 6 December 2026 in any time zone, per the bounty rules).
- Built 6 December 2026, after the competition opened at 00:00 UTC.
- Format: newspaper front page, five ranked stories with stat chips,
  source tags, and an "Also today" briefs strip.

## Stories and sources

Researched from at least two independent news sources: SimpleLife.news
("Daily News December 6, 2026", 22 articles from 9 sources) and tafs.uz
World (items timestamped 6 Dec 2026), cross-checked against Jabulani
Radio's 6 December international headlines.

1. Nidal Hasan executed by firing squad at Fort Hood — first U.S.
   military execution since 1961; he killed 13 people there in 2009.
   Carried out Saturday U.S. time, reported 6 December in Asian time
   zones (BBC via SimpleLife; tafs.uz 6 Dec 01:41).
2. Reko Diq mine siege ends — Pakistan says all seven gunmen killed;
   eight hostages dead, including one Australian and two South African
   nationals; one soldier killed. (SCMP via SimpleLife.)
3. Five tankers ablaze in the Strait of Hormuz — explosions during
   transfers near Fujairah on Saturday evening; Iran's IRGC says the
   vessels broke its blockade; UKMTO reports three ships hit and two
   fires. The Iranian claims are attributed, not asserted: they were
   not independently verified. (tafs.uz 6 Dec 00:20.)
4. Saudi-led coalition strikes two Houthi ballistic-missile launchers
   in Sanaa and Dhamar, announced 6 December as a "decisive response";
   Houthis threatened Riyadh targets. (tafs.uz 6 Dec 01:35; SimpleLife.)
5. MI6 chief says more than 600,000 Russian troops have been killed in
   Ukraine since the full-scale invasion nearly five years ago.
   (SimpleLife top stories.)

Briefs: Gaza storms (220,000+ displaced affected, 103,630 tents
damaged, more storms due Sunday–Monday); Beirut protests (80+ soldiers
and security personnel injured); Fujian tunnel fire (26 dead); Greece
tax portal shut after a cyberattack; OpenAI and Anthropic report
weaknesses in internet cryptography; Machado convoy attacked in
Venezuela; Israeli raid kills an 18-year-old in Beit Fajjar.

## Build

- `scripts/render.py` — Pillow drawing, fully deterministic; renders
  `assets/entry.png` at 1024×1024.
- `main.ts` — Node 22; verifies the PNG signature, dimensions and size,
  then copies the prebuilt image to `/output/entry.png`. No rendering
  or repository writes at judge time, so the read-only grader repo is
  safe and both runs produce identical bytes.
- Visual QC: every headline on one line, every summary at most two
  lines, footer clear of the last story row.
