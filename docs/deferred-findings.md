# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptbounce.cc`: a side of 0 makes `at_edge()` repeat one exact lookup three times; a lookup of its own would say so.
- `ptformat.cc`: `region_start()` repeats the branch of `stored_position()`, and the `less` of `ticks_to_samples()` (samples at the target rate, never below 0) is not documented.
- `ptformat/ptformat.h`: `region_t::syncstored` is only for the parser but public; it could be kept next to `_regions`.
- `tests/t.w/bounce`: the tracks "Synced" and "Crossed" use bare ticks instead of `ticks()`.
- `ptbounce.cc`: in `make_spans()`, a crossfade in ticks with the end of one region a sample after its cut and the start of the next a sample before it gets no fade-in, as the start is before the end; drop from `after` only the regions also in `before`, or correct the comment there.
- `ptbounce.cc`: the same comment reads as if any gap were bridged; only one of two samples in ticks is, as `join_regions()` closes those of one.
- `ptformat.cc`: read at a lower rate, a fade of one sample that ends at sample 1, or a crossfade with one sample before a cut there, starts at -1 in `fades()`; do not let `fd.start` go below 0.
