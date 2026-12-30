# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptbounce.cc`: on a track in ticks, two joined regions can end up one sample apart, a zero sample in the output, or overlap by one, a false overlap message: snap the end of the first to the start of the next.
- `ptbounce.cc`: a region one sample long next to a fade takes that fade too: use the tolerance of `same_edge()` only when no edge matches exactly.
- `tests/t.w/ticks`: fades in ticks are not covered, and no test runs `ptbounce`.
- `ptformat.cc`: a region whose three-point data is cut off by the end of a damaged file is still edited, with length 0: flag values that were not read whole and refuse them in `playlist_of()`; no test covers the cut data.
- `ptformat/ptformat.h`: the comment above `LANE_PAN_ELEVATION` mixes what holds for the last four lanes with that one's own meaning: split it.
- `tests/t.w/lanes`: the lane without points can only fail in a build with the address sanitizer, and its comment does not say so.
- `ptdiff.cc`: a changed sync point is not reported.
