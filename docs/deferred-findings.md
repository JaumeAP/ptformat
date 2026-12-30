# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.

- `ptformat.cc`: `parse_region_info()` both fills the region and returns its stored sync point; `parserest()` could call `parse_three_point()` itself and pass the result in.
