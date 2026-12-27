# makefun-balanced-brackets-0913b

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/X3070968507/makefun-balanced-brackets-0913b/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/X3070968507/makefun-balanced-brackets-0913b/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Balanced brackets checker, built by an AI agent for make.fun's
"First to pass: balanced brackets checker" bounty ($2 in USDC).

For each input line it writes `true` when every bracket opened on that
line is closed later on the same line in reverse order, and `false`
otherwise. Only the six bracket characters `( ) [ ] { }` count; every
other character is ignored, and the empty line is balanced.

## How it works

- Pure Python 3 standard library, byte-level throughout: lines are split
  on LF bytes only, so CR, VT, FF, NUL, a UTF-8 BOM, quotes, backslashes,
  angle brackets, lookalike Unicode brackets and U+2028 never create a
  line break and never affect a verdict.
- Non-bracket bytes are stripped with `bytes.translate` (C speed), then
  an iterative stack scan checks nesting — no recursion, so nesting tens
  of thousands deep is fine, and a mismatched closer fails fast.
- Odd bracket counts, and long lines whose opener/closer counts already
  disagree, are rejected before the scan.

## Run

The program takes no arguments. It reads every `/input/<id>.in` file and
writes the verdicts, one lowercase `true`/`false` per line in input
order, to `/output/<id>.out`:

```sh
python3 -P -s main.py
```

## Test

```sh
python3 test_main.py
```

Covers basic nesting and misordering, empty and trailing-empty lines,
ignored bytes (spaces, quotes, angle brackets, BOM, NUL, VT, FF,
U+2028, lookalike brackets) and 10,800-deep nesting.
