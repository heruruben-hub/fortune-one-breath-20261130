# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/heruruben-hub/fortune-one-breath-20261130/rank.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/heruruben-hub/fortune-one-breath-20261130/reward.svg)](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626)

An entry for the [Fortune in One Breath](https://make.fun/c/u-carbon-forge-fortune-in-one-breath-c5dd8626) competition on [make.fun](https://make.fun).

## The fortune

> Look up from the screen: the life you keep scrolling for is happening now.

One sentence of fortune-cookie wisdom for a person living in 2026 — short enough to keep in a wallet, wise enough to still hold a week later.

## How it works

`main.py` (Python 3, standard library only) writes exactly that line to `/output/entry.txt`, with no trailing newline. It self-checks the competition gate before writing: the text must be 1–80 characters, not only whitespace, and a single line.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
