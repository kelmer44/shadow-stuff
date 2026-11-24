# File and memory wrappers used by the loaders (all read from assembly; each is a thin DOS call)
- 2315:0031 `inferred_file_open(char far *path, u16 mode)` -> DX:AX handle (DX=0), 0:0 on failure. mode 0x3EE = create (AH=3C), 0x4D2 = open read/write (AL=2), anything else = read-only (AL=0). On failure stores the DOS error in DS:59FE and, if the far pointer at DS:59F8/59FA is non-zero, calls an optional handler (code at 2315:00B7 selects drive A: and retries).
- 2315:0006 `inferred_file_seek(handle, u32 offset, u32 whence_minus_1)` -> 0 on success, 0xFFFF:FFFF on error (the new position is NOT returned). DOS lseek with AL = word+1 (so -1 = from start, 0 = from current).
- 2315:0191 `inferred_file_read(handle, void far *buf, u32 count)` -> bytes read (DX:AX), 0:0 on DOS error. Reads in chunks of 0xBB80 (48,000) bytes, normalises the buffer pointer, stops on a short read.
- 2315:022d `inferred_file_close(handle)` -> 0.
- 238f:000a `inferred_dos_alloc(u32 bytes)` -> DX = segment, AX = 0; size 0xFFFFFFFF returns the largest free block in bytes (DX:AX); 0:0 on failure. 238f:0067 `inferred_dos_free(far ptr)`. 238f:007f `inferred_dos_resize(far ptr, u32 bytes)` -> 0xFFFF:FFFF on success.
- 23c7:0001 `inferred_add_default_extension(char far *dst, char far *name, char far *ext)`: copies `name`, appends `ext` if `name` contains no '.'.
- 1000:0395 / 1000:03c2: Borland runtime, far pointer plus / minus a long (result normalised); 1000:0531: 32-bit shift right by CL.
**Evidence:** assembly reading; exercised by the loader emulation (tools/emu_loader.py) through an emulated int 21h; not individually unit-tested.
