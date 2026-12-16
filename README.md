# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Saripudin7/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Saripudin7/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Python 3 entry for the make.fun bounty "128 Big Numbers Divisor Sum:
Fastest Python". It reads the single test file from `/input/<id>.in`
(line 1 is N, then N integers X with 2 <= X <= 2^62 - 1) and writes
sigma(X), the sum of all positive divisors of X, one per line to
`/output/<id>.out`, in input order. `MAKEFUN_INPUT_DIR` and
`MAKEFUN_OUTPUT_DIR` override those directories when set.

The program is `main.py` at the repository root, standard library
only, run as `python3 -P -s main.py`. It factors each X by trial
division with the primes below 1000, a deterministic Miller-Rabin
test (bases 2, 7, 61 below 2^32; Sinclair's seven bases below 2^64),
a perfect-square shortcut, and Pollard's rho with Brent's cycle
search and batched gcds, retrying with the next polynomial constant
whenever a cycle closes without a factor. Sigma is the product over
prime powers p^e of 1 + p + ... + p^e, in exact integer arithmetic,
and repeated inputs are answered from a cache.

## License

MIT — see [LICENSE](LICENSE).
