[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/s8fr2hf/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/s8fr2hf/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

# The World — Saturday, 28 November 2026

A one-image newspaper front page summing up 28 November 2026's world
news. Entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261128)
"Sum up 28 November's world news in one image" ($100).

![The World, 28 November 2026](entry.png)

## The six stories

1. **Kunar, Afghanistan (lead)** — An explosion beside a middle school
   kills students and injures nearly 100.
2. **Ukraine** — Russia claims a record 1,246 Ukrainian drones downed
   overnight; Kyiv proposes a ceasefire in the Black Sea.
3. **Riyadh** — Saudi air defences intercept a Houthi cruise missile
   aimed at the capital, the third weapon fired at the kingdom in
   72 hours.
4. **Gaza City** — An Israeli strike kills two Médecins Sans Frontières
   staff outside a clinic.
5. **Victoria, Australia** — The conservatives win a landslide in
   Victoria, ending 12 years of Labor; Jess Wilson is set to become
   premier.
6. **Taiwan** — Taiwan votes in local elections and a nuclear-power
   referendum as China sends 33 warplanes.

All six stories are from the 28 November 2026 news cycle (AP, Reuters,
BBC, AFP).

## How it was made

- `render.py` draws the 1024×1024 poster with Pillow (masthead, lead
  story, two-column story grid, footer). Run it to regenerate
  `entry.png`:

  ```sh
  python3 render.py
  ```

- `main.py` is the grading entry point. It uses only the Python
  standard library: it copies the already-rendered `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (or `/output` when unset), clearing that
  directory's contents first without deleting the directory itself.

## License

MIT — see [LICENSE](LICENSE).
