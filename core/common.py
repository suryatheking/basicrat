# -*- coding: utf-8 -*-

#
# basicRAT common module
# https://github.com/vesche/basicRAT
#


# Convert an interger into a series of bytes
# A lightweight replacement for struct.pack()/unpack()
def bytestring_to_int(b):
    if isinstance(b, str):
        b = b.encode('latin-1')
    i = 0
    while b:
        i = i << 8
        i += b[-1]
        b = b[:-1]
    return i


# Convert a series of bytes into an integer
# A lightweight replacement for struck.unpack()
def int_to_bytestring(i):
    bs = b''
    while i:
        bs += bytes([i & 0xff])
        i = i >> 8
    return bs
