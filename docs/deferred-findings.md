# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptformat.cc`: `region_start()` repeats the branch of `stored_position()`, and the `less` of `ticks_to_samples()` (samples at the target rate, never below 0) is not documented.
- `ptformat/ptformat.h`: `region_t::syncstored` is only for the parser but public; it could be kept next to `_regions`.
- `ptformat/ptformat.h`: the comment of `fade_t` does not say that `start` can be below 0, for a fade that starts before the session.
- `ptformat.cc`: the comment on the start of a fade in `parserest()` does not say why it tests for exactly one sample before the stored position: `stored_length()` rounds up only to 1.
- `tests/t.w/bounce`: in "Synced", `ticks(1.5)` is exactly 62.5 and gives the 62 it needs only because Python rounds ties to even; `ticks(1.488)` is 62.
- `ptbounce.cc`: in `make_spans()`, the `lead` added to the start of a fade-in is always 0 there.
