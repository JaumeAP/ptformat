# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptformat.cc`: `split_region()` and `add_fade()` do not check that the cut or the fade edge they write is below `ZERO_TICKS`, as `set_position()` does; found by reading, not reproduced.
- `ptformat.cc`: three reads can pass the end of a damaged file: the channel count of a 0x1014 after its name, a 0x1004 shorter than 6 bytes and a short 0x1028; guard each with `in_file()`.
- `ptformat.cc`: a short 0x100e, or a short 0x104f in `parsemidi()`, in the middle of the file is read into its neighbour: test its `block_size` (8 and 17) instead of `in_file()`.
- `ptformat.cc`: `parsemidi()` reads three values of a 0x2523 that nothing uses, and adds a compound region as a plain one when their check fails: keep only the count.
- `ptformat.cc`: the comment on the tempo map layout sits above `tempo_before()` instead of `parsetempo()`.
- `ptformat.cc`: two checks of `tail + 39` are written by hand instead of with `in_file()`.
- `ptbounce.cc`: on a track in ticks, two joined regions can end up one sample apart, a zero sample in the output, or overlap by one, a false overlap message: snap the end of the first to the start of the next.
- `ptbounce.cc`: a region one sample long next to a fade takes that fade too: use the tolerance of `same_edge()` only when no edge matches exactly.
- `ptmove.cc`: the refusal message names only an overlap, also for a track in ticks.
- `tests/t.w/ticks`: the refusal check passes on any failure of `ptmove`, even when it is missing: check the exit status and the message.
- `tests/t.w/ticks`: a session rate other than 48 kHz, fades in ticks and two tempo events out of order are not covered, and no test runs `ptbounce`.
- `tests/t.w/lanes`: the session has no right panner, no slot above 0 and no rate other than 48 kHz.
- `README.md`: the tests need `python3`, and the line on `./ptreg` does not say so.
