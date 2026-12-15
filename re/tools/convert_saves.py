#!/usr/bin/env python3
"""Converts Comet saves of versions 3 and 4 to version 5, the only one the engine loads.

Usage: convert_saves.py OUTPUT_DIR SAVE_FILE...
The input files are only read. OUTPUT_DIR must not be the folder an input is in, and nothing there is overwritten.
Saves that are already version 5 are copied unchanged.

Oldest: u32 version, u8 length, description, thumbnail, u8 gameID, u32 language, game data
Since:  u32 version, u32 language, game data | "SVMCR\\0", u8 4, u32 date, u16 time, u32 playtime, u8 length,
        description, u8 autosave, thumbnail, u32 offset of "SVMCR"
Version 4 added the selected item (s16) and the voice mode (u8) at the end of the game data; 5 has the same data as 4.
A version 3 save gets no selected item and the CD's starting voice mode, as loading it from the launcher gave.
"""
import gzip, os, struct, sys, time

def extended_offset(data):
    """Where ScummVM's header starts, or None for the oldest layout."""
    if len(data) > 4:
        off = struct.unpack_from('<I', data, len(data) - 4)[0]
        if 0 < off < len(data) - 10 and data[off:off + 6] == b'SVMCR\0':
            return off
    return None

def upgrade(body):
    """Brings the version number and game data to version 5."""
    version = struct.unpack_from('<I', body, 0)[0]
    if version not in (3, 4):
        raise ValueError('not an old save (version %d)' % version)
    if version == 3:
        body += struct.pack('<hB', -1, 1)
    return struct.pack('<I', 5) + body[4:]

def convert(data, mtime, autosave):
    off = extended_offset(data)
    if off is not None:
        if struct.unpack_from('<I', data, 0)[0] == 5:
            return data
        body = upgrade(data[:off])
        return body + data[off:-4] + struct.pack('<I', len(body))
    version, length = struct.unpack_from('<IB', data, 0)
    desc = data[5:5 + length]
    pos = 5 + length
    if data[pos:pos + 4] != b'THMB':
        raise ValueError('no thumbnail where one is expected')
    size = struct.unpack_from('>I', data, pos + 4)[0]
    thumb = data[pos:pos + size]
    pos += size
    language = struct.unpack_from('<I', data, pos + 1)[0]
    body = upgrade(struct.pack('<II', version, language) + data[pos + 5:])
    t = time.localtime(mtime)
    date = t.tm_mday << 24 | t.tm_mon << 16 | t.tm_year
    head = (b'SVMCR\0' + struct.pack('<BIHIB', 4, date, t.tm_hour << 8 | t.tm_min, 0, len(desc)) + desc
            + struct.pack('<B', autosave) + thumb)
    return body + head + struct.pack('<I', len(body))

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out = os.path.realpath(sys.argv[1])
    os.makedirs(out, exist_ok=True)
    done = failed = 0
    for path in sys.argv[2:]:
        name = os.path.basename(path)
        try:
            if os.path.dirname(os.path.realpath(path)) == out:
                raise ValueError('the output folder is the input folder')
            raw = open(path, 'rb').read()
            if raw[:2] == b'\x1f\x8b':          # ScummVM compresses its saves
                raw = gzip.decompress(raw)
            new = convert(raw, os.path.getmtime(path), name.endswith('.999'))
            with open(os.path.join(out, name), 'xb') as f:
                f.write(new)
            done += 1
        except (OSError, ValueError, struct.error) as e:
            print('%s: %s' % (path, e))
            failed += 1
    print('%d converted, %d skipped, into %s' % (done, failed, out))

if __name__ == '__main__':
    main()
