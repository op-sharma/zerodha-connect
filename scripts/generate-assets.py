#!/usr/bin/env python3
"""Generate app icon assets without storing binary PNGs in git."""
from __future__ import annotations

import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
NAVY = (0, 19, 61, 255)
CYAN = (16, 242, 223, 255)
WHITE = (250, 250, 250, 255)


def chunk(kind: bytes, payload: bytes) -> bytes:
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)


def write_png(path: Path, size: int) -> None:
    pixels = [[WHITE for _ in range(size)] for __ in range(size)]

    def set_pixel(x: int, y: int, color: tuple[int, int, int, int]) -> None:
        if 0 <= x < size and 0 <= y < size:
            pixels[y][x] = color

    def rounded_rect(x0: int, y0: int, x1: int, y1: int, radius: int, color: tuple[int, int, int, int]) -> None:
        for y in range(y0, y1):
            for x in range(x0, x1):
                dx = max(x0 + radius - x, 0, x - (x1 - radius - 1))
                dy = max(y0 + radius - y, 0, y - (y1 - radius - 1))
                if dx * dx + dy * dy <= radius * radius:
                    set_pixel(x, y, color)

    def line(points: list[tuple[int, int]], width: int, color: tuple[int, int, int, int]) -> None:
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            steps = max(abs(x2 - x1), abs(y2 - y1)) * 2 + 1
            for step in range(steps):
                t = step / max(steps - 1, 1)
                x = x1 + (x2 - x1) * t
                y = y1 + (y2 - y1) * t
                radius = width // 2
                for yy in range(int(y) - radius, int(y) + radius + 1):
                    for xx in range(int(x) - radius, int(x) + radius + 1):
                        if (xx - x) ** 2 + (yy - y) ** 2 <= radius * radius:
                            set_pixel(xx, yy, color)

    def circle(cx: int, cy: int, radius: int, color: tuple[int, int, int, int]) -> None:
        for y in range(cy - radius, cy + radius + 1):
            for x in range(cx - radius, cx + radius + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius * radius:
                    set_pixel(x, y, color)

    scale = size / 1024
    rounded_rect(int(156 * scale), int(156 * scale), int(868 * scale), int(868 * scale), int(170 * scale), NAVY)
    points = [(247, 544), (350, 544), (382, 494), (424, 567), (478, 313), (546, 706), (609, 468), (650, 544), (758, 544)]
    scaled_points = [(int(x * scale), int(y * scale)) for x, y in points]

    line(scaled_points, max(1, int(58 * scale)), (16, 242, 223, 35))
    line(scaled_points, max(1, int(38 * scale)), (16, 242, 223, 55))
    line(scaled_points, max(1, int(18 * scale)), CYAN)
    circle(*scaled_points[-1], max(2, int(13 * scale)), CYAN)

    raw = b"".join(b"\x00" + b"".join(bytes(pixel) for pixel in row) for row in pixels)
    data = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    path.write_bytes(data)


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for filename, size in {
        "icon.png": 1024,
        "adaptive-icon.png": 1024,
        "splash-icon.png": 1024,
        "favicon.png": 256,
    }.items():
        write_png(ASSETS / filename, size)


if __name__ == "__main__":
    main()
