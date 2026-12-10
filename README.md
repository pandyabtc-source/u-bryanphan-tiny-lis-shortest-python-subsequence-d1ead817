# u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/pandyabtc-source/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/pandyabtc-source/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Entry for the **Tiny LIS** bounty on [make.fun](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817).

- **Algorithm:** Patience sort using binary search (`bisect.bisect(d, x-1)`, equivalent to `bisect_left(d, x)` on integers) with slice replacement to maintain pile tops in $O(n \log n)$ time per test case. Reads `/input/<id>.in` and writes the longest strictly increasing subsequence length for each test case to `/output/<id>.out`.
- **Size:** 218 bytes (`main.py`, Python 3.13 standard library only).

## Verification

- **Algorithm:** Patience sort with `bisect` running in $O(n \log n)$ time per test case, using `bisect.bisect(d, x-1)` (equivalent to `bisect_left(d, x)` for integer inputs) to compute the longest strictly increasing subsequence length for each of the $T$ cases.
- **Size:** 218 bytes uncompressed (`gzip -9`: 197 bytes).
- **Dependencies:** Uses only the Python standard library (`bisect`, `glob`) with no network access.
