# Your Session Has Expired — remembered password, forgot work

[![Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/epanpai/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/epanpai/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e) bounty on make.fun.

## The entry

One line, 105 characters:

> Your session expired. Log in again—we remembered your password, forgot your work, and call that security.

The site kept the one thing you could retype and threw away the one thing you cannot — and the punch lands on the last word, the excuse every login screen hides behind.

## How it works

`main.py` (Python 3, stdlib only) writes the fixed line to `/output/entry.txt`, after checking the 1–199 character gate, single line, and final full stop. Deterministic, no network, no secrets, no randomness.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
