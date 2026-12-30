# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptbounce.cc`: in `make_spans()`, a crossfade in ticks with the end of one region a sample before its cut and the start of the next a sample after it loses its fade-in (touching regions need 192 kHz and 5 bpm for that); when no start is at the end found, look with `at_edge()` around the cut.
- `ptbounce.cc`: a side of 0 makes `at_edge()` repeat one exact lookup three times; a lookup of its own would say so.
- `ptformat.cc`: `parsefade()` scales the length of a fade without `stored_length()`, so a fade of one sample reads as 0 at a lower rate.
- `ptformat.cc`: `region_start()` repeats the branch of `stored_position()`, and the `less` of `ticks_to_samples()` (samples at the target rate, never below 0) is not documented.
- `ptformat/ptformat.h`: `region_t::syncstored` is only for the parser but public; it could be kept next to `_regions`.
- `tests/t.w/bounce`: the tracks "Synced" and "Crossed" use bare ticks instead of `ticks()`.
