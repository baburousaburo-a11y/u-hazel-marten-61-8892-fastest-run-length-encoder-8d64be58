# Swift Run-Length Encoder

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/baburousaburo-a11y/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/baburousaburo-a11y/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)

Fastest Python run-length encoder: one line of lowercase letters in, letter+count pairs out (aaabbc -> a3b2c1), least CPU time wins. Only runs of 2+ go through a C regex; stretches of single letters interleave with 1s via bytearray slice assignment, and formatted runs are cached.

Run: `python3 main.py` reads the single `/input/<id>.in` and writes
`/output/<id>.out` (`MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` override).
