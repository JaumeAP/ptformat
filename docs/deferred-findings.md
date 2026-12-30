# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptbounce.cc`: on a track in ticks, two joined regions can end up one sample apart, a zero sample in the output, or overlap by one, a false overlap message: snap the end of the first to the start of the next.
- `ptbounce.cc`: a region one sample long next to a fade takes that fade too: use the tolerance of `same_edge()` only when no edge matches exactly.
- `tests/t.w/ticks`: fades in ticks are not covered, and no test runs `ptbounce`.
