# -*- coding: utf-8 -*-

#
# basicRAT file module
# https://github.com/vesche/basicRAT
#

import socket
import struct

from Crypto.Util.number import long_to_bytes, bytes_to_long



def _recv_exact(sock, n):
    buf = b''
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise EOFError('Socket closed')
        buf += chunk
    return buf


# receive a file from a socket
def recvfile(sock, GCM_obj, fname):
    with open(fname, 'wb') as f:
        while True:
            hdr = _recv_exact(sock, 4)
            datasize = struct.unpack("!I", hdr)[0]
            if datasize == 0:
                break
            data = _recv_exact(sock, datasize)
            IV = bytes_to_long(data[:12])
            ciphertext = data[12:-16]
            tag = bytes_to_long(data[-16:])
            plaintext = GCM_obj.decrypt(IV, ciphertext, tag)
            f.write(plaintext)


# send a file over a socket
def sendfile(sock, GCM_obj, IV, fname):
    with open(fname, 'rb') as f:
        iv = IV
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            ciphertext, tag = GCM_obj.encrypt(iv, chunk)
            msg = long_to_bytes(iv, 12) + ciphertext + long_to_bytes(tag, 16)
            sock.send(struct.pack("!I", len(msg)))
            sock.send(msg)
            iv += 1
        sock.send(struct.pack("!I", 0)) # EOF
    return iv
