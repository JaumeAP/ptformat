# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptformat.cc`: `parserest()` scales a position and its sync point on their own, so in a 44.1 kHz session read at 48000 `ptdiff` tells of a move of one sample when a sync point is added.
