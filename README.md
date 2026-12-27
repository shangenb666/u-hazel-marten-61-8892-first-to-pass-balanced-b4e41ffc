# u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/shangenb666/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/shangenb666/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Balanced brackets checker: for each line of the input file, write
`true` when the line's brackets `()[]{}` are balanced and properly
nested, and `false` otherwise. Every other character is ignored —
inside quotation marks, after a backslash, in comments and tags
alike — so an empty line and a line with no brackets are both
`true`, while a closer with nothing open, an opener left open, and
crossing kinds such as `([)]` are all `false`.

## Run it

```sh
python3 main.py
```

Reads the single `/input/<id>.in` file and writes one verdict per line
to `/output/<id>.out`. Lines end at LF only — the input is handled as
bytes and split on `\n` alone, so vertical tab, form feed, U+0085,
U+2028, U+2029, a byte-order mark and NUL bytes are ordinary ignored
characters, and a genuinely empty last line (two trailing LFs) keeps
its own verdict. Non-bracket bytes are deleted with a C-speed
`bytes.translate` before the stack loop, so long lines and deep
nests (a plain list stack, no recursion) stay fast. With no `/input`
file it reads standard input and writes to standard output instead,
for a local check. No network, no dependencies, Python 3 standard
library only. Set `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` to
redirect the directories for a local test run.
