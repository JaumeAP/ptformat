"""Blocks to write a small PT12 session with, for the tests that need one
no session in bins gives. Little-endian and not encrypted (key 0)."""
import struct

TICKS = 10**12  # what a position in ticks is stored over


def block(content, *payload):
    data = struct.pack("<H", content) + b"".join(payload)
    return struct.pack("<BHI", 0x5A, 1, len(data)) + data


def string(s):
    return struct.pack("<I", len(s)) + s.encode()


def track_id(n):
    return struct.pack("<I", 0x2A) + bytes([n] * 8)


def tempo(position, bpm):
    event = bytearray(56)
    event[0:5] = b"Const"
    event[11:14] = b"TMS"
    struct.pack_into("<Q", event, 30, TICKS + position)
    struct.pack_into("<d", event, 40, bpm)
    return bytes(event)


def write(path, rate, tempos, *blocks):
    """The version is given as the sessions of other programs give it: only
    in a 0x0003 block, as the year of the release."""
    # The last header byte is the key: 0 leaves the rest as it is.
    header = b"\x03" + b"0010111100101011" + bytes([0, 5, 0])
    with open(path, "wb") as f:
        f.write(header + block(0x87F2, bytes(2)))
        f.write(block(0x0003, bytes(1), string("Pro Tools"), struct.pack("<II", 3, 26), bytes(80)))
        f.write(block(0x1028, bytes([0, 24]), struct.pack("<I", rate), bytes(8)))
        f.write(block(0x2028, b"Tempo", *tempos, bytes(8)))
        f.write(b"".join(blocks))


def region(number, offset, length, sync=0, first=1):
    """The id is first + number, sixteen times."""
    point = bytes([sync]) if sync else b""
    data = struct.pack("<BBBBBH", 0, 0x20, 0x20 | len(point), 0, 0, offset) + point + struct.pack("<H", length)
    uid = bytes([0xFF]) + bytes([first + number] * 16)
    return block(0x2629, block(0x2628, string("region %d" % number), data),
                 struct.pack("<IH", 0, 0), bytes(16), uid, bytes(8))


def fade(kind, length, split=0):
    """1 is a crossfade, with split samples before the cut; 2 a fade-out and
    3 a fade-in."""
    if kind == 2:
        split = length
    return block(0x262F, bytes(5), bytes([0x22 if split else 0x20, 0, 0]),
                 struct.pack("<HH", split, length) if split else struct.pack("<H", length),
                 bytes([kind, 2]), bytes(13))


def entry(index, position, is_fade=False):
    placed = block(0x104F, bytes(2), struct.pack("<IBQ", index, 0, position), bytes(20))
    return block(0x1050, placed, bytes([1 if is_fade else 0, 1, 1]))


def write_audio(path, rate, regions, fades, tracks, *blocks):
    """A session at 125 bpm with one file, ramp.wav. A track is its name and
    the entries of each of its channels. blocks go at the end."""
    channels = [(name, entries) for name, *lists in tracks for entries in lists]
    ids = iter(range(len(channels)))
    write(
        path, rate, [tempo(0, 125)],
        block(0x1004, struct.pack("<I", 1),
              block(0x103A, bytes(9), string("ramp.wav"), b"EVAW", bytes(5))),
        block(0x262A, struct.pack("<I", len(regions)), *regions),
        block(0x2630, struct.pack("<I", len(fades)), *fades),
        block(0x1015, struct.pack("<I", len(tracks)), *[
            block(0x1014, string(name), bytes(1), struct.pack("<I", len(lists)),
                  *[struct.pack("<H", next(ids)) for _ in lists])
            for name, *lists in tracks]),
        block(0x1054, struct.pack("<I", len(channels)), *[
            block(0x1052, string(name), struct.pack("<I", len(entries)), *entries)
            for name, entries in channels]),
        *blocks,
    )
