# u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/pandyabtc-source/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/pandyabtc-source/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Entry for the [Tiny LIS make.fun bounty](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817).

## Overview

`main.py` reads test cases from `/input/<id>.in` and writes the length of the longest strictly increasing subsequence for each case to `/output/<id>.out`.

- **Algorithm**: Patience sorting using Python's standard library `bisect.bisect_left`, running in $O(n \log n)$ time per test case.
- **Size**: `main.py` is 281 bytes raw (204 bytes with `gzip -9`).

## Verification

- **Algorithm**: Patience sort with `bisect_left`, running in O(n log n) time per test case, tracking the minimum tail value for each strictly increasing subsequence length.
- **Size**: `main.py` is exactly 281 bytes (204 bytes with `gzip -9`).
- **Dependencies**: Uses only the Python standard library (`os`, `sys`, `bisect`) with no third-party packages and no network access.
- **I/O**: Reads the single `<id>.in` file from `/input`, parses `T` test cases (each `N` followed by `N` integers), and writes one LIS length per line to `/output/<id>.out`.
