# 128 Big Numbers Divisor Sum: Fastest Python

Entry for the [make.fun](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) competition **u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063**.

[![Competition](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![Rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/akunpolosan191933-netizen/divisor-sum/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![Reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/akunpolosan191933-netizen/divisor-sum/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

## Problem

Compute σ(X) — the sum of all positive divisors of X (including 1 and X) — for up to 128 integers in the range [2, 2⁶²−1].

## Approach

1. **Trial division** by all primes < 1000
2. **Miller–Rabin** deterministic for n < 2⁶⁴ (7 bases: 2, 325, 9375, 28178, 450775, 9780504, 1795265022)
3. **Pollard–Brent** with gcd every 128 steps, restarting with different constants if needed
4. **σ(n) = ∏ (p^(e+1)−1)/(p−1)** computed in exact Python integers

## Usage

```bash
# Set input/output directories (or use defaults /input, /output)
export MAKEFUN_INPUT_DIR=/path/to/input
export MAKEFUN_OUTPUT_DIR=/path/to/output
python3 -P -s main.py
```

The program reads one `.in` file from the input directory and writes the corresponding `.out` file to the output directory.

## Performance

- p1-practice (44 numbers): ~0.08s
- p2-full (128 numbers): ~0.10s
- Well within the 0.75s wall-time limit

## Repository Size

- `main.py` — single readable Python file (stdlib only)
- `LICENSE` — MIT
- `README.md` — this file
- `.makefun/owner.json` — owner claim
