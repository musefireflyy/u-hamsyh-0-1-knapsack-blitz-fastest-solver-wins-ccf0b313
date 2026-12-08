# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/musefireflyy/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/musefireflyy/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) — one Python 3.13 program, standard library only, no network.

## How it works

`main.py` reads one batch from `/input/<id>.in` and writes one answer per
case to `/output/<id>.out`. Every case is guaranteed to meet one of four
bounds, and the solver picks the cheapest exact method per case:

| Bound | Method |
|---|---|
| every usable item fits | sum of values |
| `n * W <= 2,000,000` | DP over capacities |
| `n * total value <= 2,000,000` | DP over values |
| `n <= 30` | meet in the middle |
| (never happens per the rules) | Pareto-frontier DP fallback |

Items heavier than the capacity, and items of value 0, never change the
answer and are dropped before solving.

## Verification

- All 4 public examples pass byte-for-byte against the kit's references
  (`ex1-brief`, `ex2-brief`, `ex3-edges`, `p1-practice`).
- 313 fuzz cases (small random, value-kind, meet-in-the-middle-kind,
  all-fit, hand edges) verified against independent references
  (brute-force enumeration, textbook DPs, Pareto frontier) — 0 mismatches.
- Hidden-test-like benchmarks, timed as whole runs on this machine
  (caps in parentheses): 1500 small cases 0.05s (1.5s), all-fit 0.06s
  (1.5s), sparse 20,000-item 0.09s (1.5s), meet-in-the-middle 0.15s
  (1.6s), correlated 0.11s (1.6s), tiny-capacity 0.13s (1.6s),
  20-case practice 0.11s (1.6s), small-value 0.17s (1.6s).

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
