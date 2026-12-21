"""Draw the course's original river artwork as a deterministic PNG."""
import struct
import zlib
from pathlib import Path

WIDTH, HEIGHT = 320, 180
pixels = [[(225, 235, 221)] * WIDTH for _ in range(HEIGHT)]


def polygon(points, color):
    """Fill the inside of a polygon using a horizontal scan line."""
    for y in range(max(0, min(y for _, y in points)), min(HEIGHT, max(y for _, y in points))):
        intersections = []
        for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
            if min(y0, y1) <= y + 0.5 < max(y0, y1):
                intersections.append(x0 + (x1 - x0) * (y + 0.5 - y0) / (y1 - y0))
        intersections.sort()
        for a, b in zip(intersections[::2], intersections[1::2]):
            for x in range(max(0, int(a)), min(WIDTH, int(b))):
                pixels[y][x] = color


def chunk(kind, payload):
    return (struct.pack(">I", len(payload)) + kind + payload
            + struct.pack(">I", zlib.crc32(kind + payload)))


def main():
    polygon([(0, 82), (104, 38), (164, 69), (232, 44), (320, 78), (320, 180), (0, 180)], (138, 172, 129))
    polygon([(0, 118), (93, 71), (161, 96), (236, 76), (320, 105), (320, 180), (0, 180)], (90, 140, 104))
    polygon([(195, 72), (218, 78), (158, 105), (218, 123), (263, 180), (85, 180),
             (118, 145), (136, 124), (115, 111), (149, 91)], (112, 170, 181))
    polygon([(209, 78), (213, 79), (154, 109), (205, 127), (243, 171), (225, 171),
             (189, 129), (145, 112)], (173, 215, 215))
    for x, y, s in [(24, 150, 1.4), (55, 116, .8), (76, 146, 1), (269, 137, 1), (296, 160, 1.5), (247, 111, .7)]:
        polygon([(x - 2, y), (x + 3, y), (x + 3, y + 8), (x - 2, y + 8)], (87, 70, 55))
        for tier in [0, 8, 16]:
            polygon([(x, y - int((31 - tier) * s)), (x - int((12 + tier / 4) * s), y - int((12 - tier) * s)),
                     (x + int((12 + tier / 4) * s), y - int((12 - tier) * s))], (40, 88, 67))
    rows = b"".join(b"\x00" + bytes(c for pixel in row for c in pixel) for row in pixels)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">2I5B", WIDTH, HEIGHT, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(rows, 9))
           + chunk(b"IEND", b""))
    destination = Path(__file__).resolve().parents[1] / "examples/assets/river-bend.png"
    destination.write_bytes(png)


if __name__ == "__main__":
    main()
