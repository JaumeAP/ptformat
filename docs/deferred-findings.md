# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptbounce.cc`: a side of 0 makes `at_edge()` repeat one exact lookup three times; a lookup of its own would say so.
- `ptformat.cc`: `region_start()` repeats the branch of `stored_position()`, and the `less` of `ticks_to_samples()` (samples at the target rate, never below 0) is not documented.
- `ptformat/ptformat.h`: `region_t::syncstored` is only for the parser but public; it could be kept next to `_regions`.
- `tests/t.w/bounce`: the tracks "Synced" and "Crossed" use bare ticks instead of `ticks()`.
- `ptbounce.cc`: `make_spans()` finds the two sides of a fade and places its ramps; the search could be a function of its own.
- `ptbounce.cc`: in `make_spans()`, when a region of two samples starts a sample before the cut of a crossfade in ticks, and the one before it ends a sample after that cut, both end at the same sample, so the second is taken for the first side and gets no fade-in.
- `ptformat/ptformat.h`: the comment of `fade_t` does not say that `start` can be below 0, for a fade that starts before the session.
- `ptformat.cc`: the comment on the start of a fade in `parserest()` does not say why it tests for exactly one sample before the stored position: `stored_length()` rounds up only to 1.
- `ptbounce.cc`: the comments of `span` and `make_spans()` describe one side of a crossfade; with an overlap of two samples a region can also stop before its own edge.
