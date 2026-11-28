# Rental Basket Atlas

Which accessory should a camera rental shop test alongside an audio recorder? Explore directional association rules by selecting a starting item and switching between confidence and lift. [Open the interactive atlas](https://imran-data-studio.warmessay64.chatgpt.site/rental-basket-atlas/)

## Data and assumptions

This original synthetic dataset contains 600 checkouts, generated with Python's random generator seeded at 28. In baskets.csv each unique basket_id identifies one checkout. The items column contains distinct pipe-separated equipment names. Each checkout has exactly one primary device. Four accessories are independently sampled with probabilities conditional on that device. See generate.py for all weights. There are no customer records, repeat-customer identifiers, quantities or prices.

## Method

Enumerate every ordered pair of distinct products. Support is shared baskets divided by 600. Confidence is shared baskets divided by baskets containing the starting item. Lift divides confidence by the companion's overall basket share. A lift of one means the observed pair count equals the count expected under independence. The app requires ten shared baskets for display. The downloadable results preserve all 42 directed pairs, including zero counts.

## Finding and decision

Of 172 recorder rentals, 132 included a memory card (76.7%, lift 1.23) and 111 included a microphone (64.5%, lift 2.45). Across all 600 rentals, 158 included microphones (26.3%). The recorder–microphone pair has 18.5% support. Cards rank first by confidence and microphones first by lift for recorder rentals. Shortlist a microphone prompt for an experiment and measure incremental margin per eligible checkout against a control. The synthetic pairing probabilities are built in. Association alone cannot establish demand or incremental profit at a real shop.

## Reproduce and check

From the repository root, run with Python 3:

```sh
python3 generate.py
python3 analyze.py
python3 -m http.server 8000
```

Open http://localhost:8000. Both scripts use the standard library. The analysis checks basket and marginal item counts plus every directed pair against a separate SQLite self-join before writing results.json. The dashboard reads those verified counts and scores.
