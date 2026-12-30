# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptbounce.cc`: a side of 0 makes `at_edge()` repeat one exact lookup three times; a lookup of its own would say so.
- `ptformat.cc`: `region_start()` repeats the branch of `stored_position()`, and the `less` of `ticks_to_samples()` (samples at the target rate, never below 0) is not documented.
- `ptformat/ptformat.h`: `region_t::syncstored` is only for the parser but public; it could be kept next to `_regions`.
- `tests/t.w/bounce`: the tracks "Synced" and "Crossed" use bare ticks instead of `ticks()`.
