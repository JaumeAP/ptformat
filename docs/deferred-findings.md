# Deferred review findings

One line per finding, its file first: the next change of that file fixes it.
"Upstream" marks code taken unmodified from zamaudio/ptformat.

1. `tests/t.w/`: no test checks the lane kinds of `automation()` nor the lane names of `ptftool -v`; no session in `bins/` has an object lane or a lane with several points, so a small Atmos session is needed first.
2. `ptformat.cc`, `parserest()`: a region placed in ticks (upstream) gets its tick count as a sample position, with nothing to mark it, and a fade in ticks is read from 8 bytes where a region reads 5, so its top byte can make it overflow. Read the fade like the region, then convert ticks with `tempos()` or flag the value. No session seen has audio entries in ticks.
3. `ptformat.cc`, `parse_version()`: the search for a version block can read 4 bytes past the end of the buffer (upstream). Check that the read lies inside the block.
4. `ptformat.cc`, `parserest()`: a short 0x104f at the end of the file is read past the end (upstream). Skip entries with `block_size < 17`.
5. `ptformat.cc`, `parse_placement()`: values that are too large overflow `int64_t` (upstream). Limit them.
6. `ptformat.cc`, `parseblocks()`: `block_size` is used uninitialised, so one stray byte between blocks can make it miss the next block. Set it to 0 first.
7. `ptformat.cc`, `parse_region_info()` and `parsemidi()`: some reads just after a child block have no bounds check. Check them against `_len`.
8. `ptformat/ptformat.h`: the comments of the playlist edits do not say that they refuse a playlist with positions in ticks or with entries shorter than 47 bytes.
9. `ptformat.cc`, `set_position()`: it has no upper limit, so it can write a position that `playlist_of()` then refuses as ticks. Refuse positions from `ZERO_TICKS` up.
