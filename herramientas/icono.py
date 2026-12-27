"""Genera icono.png (1024x1024) sin dependencias: degradado con un círculo y un «play». Uso: python herramientas/icono.py"""
import struct, zlib, math, pathlib
N = 1024
def pixel(x, y):
    t = (x + y) / (2 * N)
    r, g, b = int(40 + 60 * t), int(60 + 20 * t), int(140 + 90 * t)
    dx, dy = x - N / 2, y - N / 2
    if math.hypot(dx, dy) < 330:
        r, g, b = 250, 250, 252
        # triángulo «play»
        if -120 < dx < 170 and abs(dy) < (170 - dx) * 0.62 and dx > -120:
            r, g, b = 70, 70, 190
    return bytes((r, g, b))
filas = b"".join(b"\x00" + b"".join(pixel(x, y) for x in range(N)) for y in range(N))
def trozo(tipo, datos):
    return struct.pack(">I", len(datos)) + tipo + datos + struct.pack(">I", zlib.crc32(tipo + datos) & 0xFFFFFFFF)
png = b"\x89PNG\r\n\x1a\n" + trozo(b"IHDR", struct.pack(">IIBBBBB", N, N, 8, 2, 0, 0, 0)) + trozo(b"IDAT", zlib.compress(filas, 9)) + trozo(b"IEND", b"")
pathlib.Path(__file__).resolve().parent.parent.joinpath("icono.png").write_bytes(png)
print("icono.png", len(png), "bytes")
