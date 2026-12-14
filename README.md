# domog

This repository holds domog, a dependency-free Python helper that makes unicode confuse on text strings predictable.

domog: compact text utility for unicode confuse (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Why

The tool exists because a similarity ratio needs a stated denominator to be comparable. A related trap is that the longest common subsequence is quadratic in time without pruning.

## Install

```sh
pip install git+https://github.com/fehoz/domog
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m domog input.txt
```

Or from code:

```python
from main import run

status = run(["--fix", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--max N` | stop after N strings |
| `--fix` | write a corrected copy next to the input |
| `--strict` | fail on the first problem instead of collecting all of them |

## Edge cases it handles

- Grapheme clusters, not code points, are what users see as characters.
- Unicode normalization (NFC vs NFD) changes byte-level comparisons.
- Whitespace includes more than space and tab in Unicode.
- Case folding is not the same as lowercasing for some scripts.

## FAQ

**Does it change my text strings?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Small pull requests with a test case are welcome.

## Background

A similarity ratio needs a stated denominator to be comparable. The longest common subsequence is quadratic in time without pruning. Grapheme clusters, not code points, are what users see as characters. Unicode normalization (NFC vs NFD) changes byte-level comparisons. Whitespace includes more than space and tab in Unicode. Case folding is not the same as lowercasing for some scripts.

## Example report

```
domog: string 1: ok - a similarity ratio needs a stated denominator to be comparab
domog: string 2: ok - the longest common subsequence is quadratic in time without 
domog: string 3: ok - grapheme clusters, not code points, are what users see as ch
domog: string 4: warn - Unicode normalization (NFC vs NFD) changes byte-level compar
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Findings are sorted so output is stable. Defaults are strict; flags relax them. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
