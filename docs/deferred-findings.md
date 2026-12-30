# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptformat.cc`: `split_region()` and `add_fade()` do not check that the cut or the fade edge they write is below `ZERO_TICKS`, as `set_position()` does; found by reading, not reproduced.
