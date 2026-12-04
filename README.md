# The World Today — Friday, December 4, 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/zws0a929/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/zws0a929/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up the world's news of
**Friday, December 4, 2026** — drawn with Pillow, no downloaded assets.

[Enter the bounty on make.fun](https://make.fun/bounty/news-image-20261204)

## What's on the page

- **Lead story — Kyiv under fire:** Russian strikes hit the Ukrainian
  capital for a third straight day. A missile tore through the roof of
  the Oasis shopping centre in Obolon on Thursday morning, killing four
  and wounding 31 across Kyiv. A day earlier, strikes near the National
  Opera killed ten and damaged the German Embassy; Berlin summoned
  Moscow's ambassador, promised more air defences, and EU ministers
  moved toward tougher visa curbs on Russian nationals.
- **The Gulf:** a third oil tanker caught fire after hitting a sea mine
  while leaving the Strait of Hormuz; the US cut a Pakistani bank's UAE
  branches off from dollar access over alleged Iran sanctions evasion.
  A Houthi cruise missile aimed at Riyadh was intercepted; falling
  debris hit an office tower in the Olaya district and injured four.
- **Gaza:** winter storms flooded shelters, damaging or swamping more
  than 20,000 tents; an international stabilisation force could start
  deploying within 60 days.
- **Dhaka:** ousted premier Sheikh Hasina dropped her plan to fly home
  on December 16, saying no flights were available, and now says she
  will return any day by December 31. Dhaka says her execution would
  be broadcast live.
- **India:** Parliament passed the delimitation package — the
  Constitution (132nd Amendment) Bill, the Delimitation Bill and the
  UT laws Bill — with the Rajya Sabha voting 177–65 for 33% of seats
  reserved for women.
- **Markets:** Bitcoin plunged as much as 14% to below $50,800, its
  lowest since September 2024, after US tech firms backed a call for
  quantum-resistant encryption.
- **Climate:** the WMO says the strongest El Niño since modern records
  began in 1950 will peak in December–January; November ran about
  2.05°C above pre-industrial levels, a monthly record.
- **In brief:** Nepal formally declared dead the 3,915 people missing
  in the August Trishuli–Bhotekoshi floods, including 213 Indians; the
  US Senate unanimously passed the Epstein Files Transparency Act II
  (December 2), sending it to President Trump; Nvidia chief Jensen
  Huang faced public questioning from the Senate Banking Committee over
  China; UNESCO recognised the Jerusalem bagel as Palestinian cultural
  heritage; Denmark and France will sign a nuclear-deterrence pact; the
  UAE quit the Sudan Quad and the UN seeks $2.8bn to fight hunger in
  the Horn of Africa; quakes of M5.5 in Çorum, Turkey, and M4.0 off
  Manhattan Beach; Gukesh drew Game 8 in Geneva and Sindarov leads the
  world title match 5–3; 39 Ukrainian drones entered Estonian airspace;
  Moscow demanded the release of a Channel One reporter held in the US.

## How it works

- `draw_frontpage.py` — draws `entry.png` (1024×1024 PNG) with Pillow
  and the bundled DejaVu fonts. Nothing is fetched from the network.
- `main.py` — the entry program. It validates `entry.png` (PNG signature,
  per-chunk CRC-32, IHDR 1024×1024, a single trailing IEND chunk) and
  copies it to `/output/entry.png` with mode 0644. Standard library only.

## Run it

```sh
python3 draw_frontpage.py   # build entry.png
python3 main.py             # validate and write /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=81228bnq&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
