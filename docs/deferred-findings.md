# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptformat.cc`: `parserest()` scales a position and its sync point on their own, so in a 44.1 kHz session read at 48000 `ptdiff` tells of a move of one sample when a sync point is added.
- `ptformat.cc`: `parserest()` scales the length `parse_placement()` gives without the guard of `parse_region_info()`, so there a region of one sample still reads as 0 at a lower rate; one helper should serve both.
- `ptbounce.cc`: `at_edge()` tries the sample before first, so in ticks the fade-in of a region with a sync point can go to a region of one sample before it; for starts, try the sample after first.
- `ptbounce.cc`: `match_fades()` needs spans that still end at the edges of their regions; it should build them from the placements itself.
- `ptbounce.cc`: the header comment does not say, as `README.md` does, that regions in ticks one sample apart are taken to touch.
