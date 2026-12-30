# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

1. `tests/t.w/`: no test checks the lane kinds of `automation()` nor the lane names of `ptftool -v`; no session in `bins/` has an object lane or a lane with several points, so a small Atmos session is needed first.
