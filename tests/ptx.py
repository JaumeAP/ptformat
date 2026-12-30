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
