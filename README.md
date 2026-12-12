# Restart Required to Update: The Honest One-Line Popup

Entry for the Make Fun bounty
`u-bryanphan-restart-required-to-update-the-honest-one-38780de7`
(https://make.fun/competitions/u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

## What it does

`main.py` writes one honest update popup line to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (falling back to `/output`). The joke: the
popup admits the restart will hit mid screen-share, every tab will
reopen except the meeting notes, and the unsaved 312-row payroll
sheet is already in the past tense.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/restart-a2-out python3 main.py
```

Standard library only. The output file is written directly and
chmodded to `0644` so the grader can read it.

## License

MIT — see `LICENSE`.
