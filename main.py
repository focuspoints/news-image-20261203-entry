"""World news summary image generator for Thursday 3 December 2026.

Pure Python 3.13 standard library (os, struct, zlib). Renders a deterministic
1024x768 editorial infographic PNG to $MAKEFUN_OUTPUT_DIR/entry.png.
"""

import os
import struct
import zlib

WIDTH = 1024
HEIGHT = 768

# 5x7 bitmap font: every glyph is 7 rows of 5 characters ('#' = ink, '.' = empty).
# Covers A-Z, a-z, 0-9, space, and punctuation . , ' : ; - + & !
FONT_5X7: dict[str, tuple[str, ...]] = {
    " ": (
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
    ),
    "A": (
        ".###.",
        "#...#",
        "#...#",
        "#####",
        "#...#",
        "#...#",
        "#...#",
    ),
    "B": (
        "####.",
        "#...#",
        "#...#",
        "####.",
        "#...#",
        "#...#",
        "####.",
    ),
    "C": (
        ".####",
        "#....",
        "#....",
        "#....",
        "#....",
        "#....",
        ".####",
    ),
    "D": (
        "####.",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "####.",
    ),
    "E": (
        "#####",
        "#....",
        "#....",
        "####.",
        "#....",
        "#....",
        "#####",
    ),
    "F": (
        "#####",
        "#....",
        "#....",
        "####.",
        "#....",
        "#....",
        "#....",
    ),
    "G": (
        ".####",
        "#....",
        "#....",
        "#..##",
        "#...#",
        "#...#",
        ".###.",
    ),
    "H": (
        "#...#",
        "#...#",
        "#...#",
        "#####",
        "#...#",
        "#...#",
        "#...#",
    ),
    "I": (
        ".###.",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        ".###.",
    ),
    "J": (
        "..###",
        "...#.",
        "...#.",
        "...#.",
        "#..#.",
        "#..#.",
        ".##..",
    ),
    "K": (
        "#...#",
        "#..#.",
        "#.#..",
        "##...",
        "#.#..",
        "#..#.",
        "#...#",
    ),
    "L": (
        "#....",
        "#....",
        "#....",
        "#....",
        "#....",
        "#....",
        "#####",
    ),
    "M": (
        "#...#",
        "##.##",
        "#.#.#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
    ),
    "N": (
        "#...#",
        "##..#",
        "#.#.#",
        "#..##",
        "#...#",
        "#...#",
        "#...#",
    ),
    "O": (
        ".###.",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ),
    "P": (
        "####.",
        "#...#",
        "#...#",
        "####.",
        "#....",
        "#....",
        "#....",
    ),
    "Q": (
        ".###.",
        "#...#",
        "#...#",
        "#...#",
        "#.#.#",
        "#..#.",
        ".##.#",
    ),
    "R": (
        "####.",
        "#...#",
        "#...#",
        "####.",
        "#.#..",
        "#..#.",
        "#...#",
    ),
    "S": (
        ".####",
        "#....",
        "#....",
        ".###.",
        "....#",
        "....#",
        "####.",
    ),
    "T": (
        "#####",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
    ),
    "U": (
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ),
    "V": (
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
    ),
    "W": (
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        "#.#.#",
        "##.##",
        "#...#",
    ),
    "X": (
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
        ".#.#.",
        "#...#",
        "#...#",
    ),
    "Y": (
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
    ),
    "Z": (
        "#####",
        "....#",
        "...#.",
        "..#..",
        ".#...",
        "#....",
        "#####",
    ),
    "a": (
        ".....",
        ".....",
        ".###.",
        "....#",
        ".####",
        "#...#",
        ".####",
    ),
    "b": (
        "#....",
        "#....",
        "####.",
        "#...#",
        "#...#",
        "#...#",
        "####.",
    ),
    "c": (
        ".....",
        ".....",
        ".####",
        "#....",
        "#....",
        "#....",
        ".####",
    ),
    "d": (
        "....#",
        "....#",
        ".####",
        "#...#",
        "#...#",
        "#...#",
        ".####",
    ),
    "e": (
        ".....",
        ".....",
        ".###.",
        "#...#",
        "#####",
        "#....",
        ".####",
    ),
    "f": (
        "..###",
        ".#...",
        "####.",
        ".#...",
        ".#...",
        ".#...",
        ".#...",
    ),
    "g": (
        ".....",
        ".####",
        "#...#",
        "#...#",
        ".####",
        "....#",
        ".###.",
    ),
    "h": (
        "#....",
        "#....",
        "####.",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
    ),
    "i": (
        "..#..",
        ".....",
        ".##..",
        "..#..",
        "..#..",
        "..#..",
        ".###.",
    ),
    "j": (
        "...#.",
        ".....",
        "..##.",
        "...#.",
        "...#.",
        "#..#.",
        ".##..",
    ),
    "k": (
        "#....",
        "#....",
        "#..#.",
        "#.#..",
        "##...",
        "#.#..",
        "#..#.",
    ),
    "l": (
        ".##..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        ".###.",
    ),
    "m": (
        ".....",
        ".....",
        "##.#.",
        "#.#.#",
        "#.#.#",
        "#...#",
        "#...#",
    ),
    "n": (
        ".....",
        ".....",
        "####.",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
    ),
    "o": (
        ".....",
        ".....",
        ".###.",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ),
    "p": (
        ".....",
        "####.",
        "#...#",
        "#...#",
        "####.",
        "#....",
        "#....",
    ),
    "q": (
        ".....",
        ".####",
        "#...#",
        "#...#",
        ".####",
        "....#",
        "....#",
    ),
    "r": (
        ".....",
        ".....",
        "#.##.",
        "##..#",
        "#....",
        "#....",
        "#....",
    ),
    "s": (
        ".....",
        ".....",
        ".####",
        "#....",
        ".###.",
        "....#",
        "####.",
    ),
    "t": (
        ".#...",
        ".#...",
        "####.",
        ".#...",
        ".#...",
        ".#..#",
        "..##.",
    ),
    "u": (
        ".....",
        ".....",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
        ".####",
    ),
    "v": (
        ".....",
        ".....",
        "#...#",
        "#...#",
        "#...#",
        ".#.#.",
        "..#..",
    ),
    "w": (
        ".....",
        ".....",
        "#...#",
        "#...#",
        "#.#.#",
        "#.#.#",
        ".#.#.",
    ),
    "x": (
        ".....",
        ".....",
        "#...#",
        ".#.#.",
        "..#..",
        ".#.#.",
        "#...#",
    ),
    "y": (
        ".....",
        "#...#",
        "#...#",
        "#...#",
        ".####",
        "....#",
        ".###.",
    ),
    "z": (
        ".....",
        ".....",
        "#####",
        "...#.",
        "..#..",
        ".#...",
        "#####",
    ),
    "0": (
        ".###.",
        "#..##",
        "#.#.#",
        "#.#.#",
        "##..#",
        "#...#",
        ".###.",
    ),
    "1": (
        "..#..",
        ".##..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        ".###.",
    ),
    "2": (
        ".###.",
        "#...#",
        "....#",
        "..##.",
        ".#...",
        "#....",
        "#####",
    ),
    "3": (
        "####.",
        "....#",
        "....#",
        ".###.",
        "....#",
        "....#",
        "####.",
    ),
    "4": (
        "#...#",
        "#...#",
        "#...#",
        "#####",
        "....#",
        "....#",
        "....#",
    ),
    "5": (
        "#####",
        "#....",
        "####.",
        "....#",
        "....#",
        "#...#",
        ".###.",
    ),
    "6": (
        ".###.",
        "#....",
        "####.",
        "#...#",
        "#...#",
        "#...#",
        ".###.",
    ),
    "7": (
        "#####",
        "....#",
        "...#.",
        "..#..",
        ".#...",
        ".#...",
        ".#...",
    ),
    "8": (
        ".###.",
        "#...#",
        "#...#",
        ".###.",
        "#...#",
        "#...#",
        ".###.",
    ),
    "9": (
        ".###.",
        "#...#",
        "#...#",
        ".####",
        "....#",
        "...#.",
        ".##..",
    ),
    ".": (
        ".....",
        ".....",
        ".....",
        ".....",
        ".....",
        ".##..",
        ".##..",
    ),
    ",": (
        ".....",
        ".....",
        ".....",
        ".....",
        "..##.",
        "..#..",
        ".#...",
    ),
    "'": (
        "..#..",
        "..#..",
        ".#...",
        ".....",
        ".....",
        ".....",
        ".....",
    ),
    ":": (
        ".....",
        "..#..",
        "..#..",
        ".....",
        "..#..",
        "..#..",
        ".....",
    ),
    ";": (
        ".....",
        "..#..",
        "..#..",
        ".....",
        "..#..",
        "..#..",
        ".#...",
    ),
    "-": (
        ".....",
        ".....",
        ".....",
        ".###.",
        ".....",
        ".....",
        ".....",
    ),
    "+": (
        ".....",
        "..#..",
        "..#..",
        "#####",
        "..#..",
        "..#..",
        ".....",
    ),
    "&": (
        ".##..",
        "#..#.",
        ".##..",
        "#.#.#",
        "#..#.",
        "#..#.",
        ".##.#",
    ),
    "!": (
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        "..#..",
        ".....",
        "..#..",
    ),
}


class Canvas:
    """Flat-colour RGB pixel buffer with software primitives and PNG encoding."""

    def __init__(self, width: int, height: int, bg: tuple[int, int, int]) -> None:
        self.width = width
        self.height = height
        r, g, b = bg
        self.pixels = bytearray([r, g, b]) * (width * height)

    def fill_rect(
        self, x: int, y: int, w: int, h: int, color: tuple[int, int, int]
    ) -> None:
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.width, x + w)
        y1 = min(self.height, y + h)
        if x0 >= x1 or y0 >= y1:
            return
        r, g, b = color
        row_bytes = bytes((r, g, b)) * (x1 - x0)
        stride = self.width * 3
        for row in range(y0, y1):
            start = row * stride + x0 * 3
            self.pixels[start : start + len(row_bytes)] = row_bytes

    def draw_rect_outline(
        self,
        x: int,
        y: int,
        w: int,
        h: int,
        thickness: int,
        color: tuple[int, int, int],
    ) -> None:
        self.fill_rect(x, y, w, thickness, color)
        self.fill_rect(x, y + h - thickness, w, thickness, color)
        self.fill_rect(x, y, thickness, h, color)
        self.fill_rect(x + w - thickness, y, thickness, h, color)

    def fill_circle(
        self, cx: int, cy: int, radius: int, color: tuple[int, int, int]
    ) -> None:
        if radius <= 0:
            return
        r2 = radius * radius
        y0 = max(0, cy - radius)
        y1 = min(self.height - 1, cy + radius)
        r, g, b = color
        stride = self.width * 3
        for y in range(y0, y1 + 1):
            dy = y - cy
            rem = r2 - dy * dy
            if rem < 0:
                continue
            dx = int(rem**0.5)
            x0 = max(0, cx - dx)
            x1 = min(self.width - 1, cx + dx)
            if x0 <= x1:
                span = bytes((r, g, b)) * (x1 - x0 + 1)
                start = y * stride + x0 * 3
                self.pixels[start : start + len(span)] = span

    def fill_triangle(
        self,
        p0: tuple[int, int],
        p1: tuple[int, int],
        p2: tuple[int, int],
        color: tuple[int, int, int],
    ) -> None:
        x0, y0 = p0
        x1, y1 = p1
        x2, y2 = p2
        min_x = max(0, min(x0, x1, x2))
        max_x = min(self.width - 1, max(x0, x1, x2))
        min_y = max(0, min(y0, y1, y2))
        max_y = min(self.height - 1, max(y0, y1, y2))
        area = (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0)
        if area == 0:
            return
        if area < 0:
            x1, y1, x2, y2 = x2, y2, x1, y1
        r, g, b = color
        stride = self.width * 3
        for y in range(min_y, max_y + 1):
            row_off = y * stride
            for x in range(min_x, max_x + 1):
                w0 = (x1 - x0) * (y - y0) - (y1 - y0) * (x - x0)
                w1 = (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)
                w2 = (x0 - x2) * (y - y2) - (y0 - y2) * (x - x2)
                if w0 >= 0 and w1 >= 0 and w2 >= 0:
                    idx = row_off + x * 3
                    self.pixels[idx] = r
                    self.pixels[idx + 1] = g
                    self.pixels[idx + 2] = b

    def draw_line(
        self,
        x0: int,
        y0: int,
        x1: int,
        y1: int,
        thickness: int,
        color: tuple[int, int, int],
    ) -> None:
        dx = x1 - x0
        dy = y1 - y0
        steps = max(abs(dx), abs(dy), 1)
        radius = max(1, thickness // 2)
        for i in range(steps + 1):
            px = x0 + (dx * i) // steps
            py = y0 + (dy * i) // steps
            if thickness <= 2:
                self.fill_rect(px - radius, py - radius, thickness, thickness, color)
            else:
                self.fill_circle(px, py, radius, color)

    def draw_text(
        self,
        x: int,
        y: int,
        text: str,
        scale: int,
        color: tuple[int, int, int],
        letter_gap: int = 1,
        pixel_gap: int = -1,
    ) -> int:
        cursor = x
        gap_px = letter_gap * scale if pixel_gap < 0 else pixel_gap
        step = 5 * scale + gap_px
        descenders = "gjpqy"
        for ch in text:
            glyph = FONT_5X7.get(ch, FONT_5X7[" "])
            y_shift = scale if ch in descenders else 0
            for row_idx, row in enumerate(glyph):
                py = y + y_shift + row_idx * scale
                for col_idx, pixel in enumerate(row):
                    if pixel == "#":
                        self.fill_rect(cursor + col_idx * scale, py, scale, scale, color)
            cursor += step
        return cursor

    def text_width(
        self,
        text: str,
        scale: int,
        letter_gap: int = 1,
        pixel_gap: int = -1,
    ) -> int:
        if not text:
            return 0
        gap_px = letter_gap * scale if pixel_gap < 0 else pixel_gap
        return len(text) * (5 * scale + gap_px) - gap_px

    def encode_png(self) -> bytes:
        """Encode the RGB pixel buffer as a standard filter-0 PNG."""
        raw = bytearray()
        stride = self.width * 3
        for y in range(self.height):
            raw.append(0)  # Filter type 0 (None)
            start = y * stride
            raw.extend(self.pixels[start : start + stride])

        def make_chunk(chunk_type: bytes, data: bytes) -> bytes:
            crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
            return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)

        ihdr = struct.pack(">IIBBBBB", self.width, self.height, 8, 2, 0, 0, 0)
        idat = zlib.compress(bytes(raw), level=9)
        return (
            b"\x89PNG\r\n\x1a\n"
            + make_chunk(b"IHDR", ihdr)
            + make_chunk(b"IDAT", idat)
            + make_chunk(b"IEND", b"")
        )


# Palette: clean editorial broadsheet with strong contrast at 300px thumbnail scale.
BG_PAPER = (244, 241, 234)
NAVY_DARK = (17, 30, 50)
NAVY_TICKER = (24, 41, 66)
GOLD_ACCENT = (226, 168, 42)
GOLD_LIGHT = (247, 206, 98)
CARD_BG = (255, 255, 255)
CARD_BORDER = (208, 202, 190)
RULE_COLOR = (224, 220, 212)
INK_DARK = (22, 27, 36)
INK_BODY = (56, 65, 80)
WHITE = (255, 255, 255)
ICE_TEXT = (206, 220, 238)
FOOTER_BG = (232, 228, 218)

ACCENT_ASIA = (196, 38, 48)
TINT_ASIA = (252, 238, 238)
ACCENT_EUROPE = (32, 86, 168)
TINT_EUROPE = (236, 243, 252)
ACCENT_MIDEAST = (188, 102, 24)
TINT_MIDEAST = (253, 243, 232)
ACCENT_BUSINESS = (26, 126, 86)
TINT_BUSINESS = (234, 247, 241)
ACCENT_TECH = (104, 58, 174)
TINT_TECH = (243, 238, 252)
ACCENT_SPORT = (14, 128, 138)
TINT_SPORT = (233, 247, 248)


def wrap_text(text: str, max_chars: int) -> list[str]:
    """Deterministically wrap words to fit within max_chars per line."""
    words = text.split(" ")
    lines: list[str] = []
    current = ""
    for word in words:
        if not current:
            current = word
        elif len(current) + 1 + len(word) <= max_chars:
            current = f"{current} {word}"
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered_text(
    canvas: Canvas,
    y: int,
    text: str,
    scale: int,
    color: tuple[int, int, int],
    letter_gap: int = 1,
) -> None:
    tw = canvas.text_width(text, scale, letter_gap=letter_gap)
    canvas.draw_text((canvas.width - tw) // 2, y, text, scale, color, letter_gap=letter_gap)


def draw_header(canvas: Canvas) -> None:
    """Render the top editorial masthead with kicker, date title, and subline."""
    canvas.fill_rect(0, 0, WIDTH, 118, NAVY_DARK)
    canvas.fill_rect(0, 114, WIDTH, 4, GOLD_ACCENT)
    # Subtle side decorative bars framing the kicker.
    canvas.fill_rect(22, 20, 322, 2, (58, 82, 114))
    canvas.fill_rect(680, 20, 322, 2, (58, 82, 114))
    draw_centered_text(canvas, 13, "THE WORLD IN ONE PICTURE", 2, GOLD_LIGHT, letter_gap=1)
    draw_centered_text(canvas, 37, "THURSDAY 3 DECEMBER 2026", 5, WHITE, letter_gap=1)
    draw_centered_text(canvas, 86, "Six stories that shaped the day", 2, ICE_TEXT, letter_gap=1)


def draw_panel_frame(
    canvas: Canvas,
    x: int,
    y: int,
    w: int,
    h: int,
    tag: str,
    accent: tuple[int, int, int],
    tint: tuple[int, int, int],
    headline: str,
    subline: str,
) -> tuple[int, int, int, int]:
    """Draw card shell, category pill, headline, divider, and subline.

    Returns the (ix, iy, iw, ih) icon stage rectangle inside the panel.
    """
    canvas.fill_rect(x, y, w, h, CARD_BG)
    canvas.draw_rect_outline(x, y, w, h, 2, CARD_BORDER)
    canvas.fill_rect(x, y, w, 6, accent)

    # Category pill on top-left.
    tag_w = canvas.text_width(tag, 2, letter_gap=1) + 20
    canvas.fill_rect(x + 14, y + 16, tag_w, 26, accent)
    canvas.draw_text(x + 24, y + 22, tag, 2, WHITE, letter_gap=1)

    # Icon stage on top-right.
    iw, ih = 104, 68
    ix = x + w - iw - 14
    iy = y + 14
    canvas.fill_rect(ix, iy, iw, ih, tint)
    canvas.draw_rect_outline(ix, iy, iw, ih, 1, CARD_BORDER)

    # ALL-CAPS headline at scale=3 with crisp 2px letter separation.
    hl_lines = wrap_text(headline, 17)
    hl_y = y + 89
    for line in hl_lines[:2]:
        canvas.draw_text(x + 14, hl_y, line, 3, INK_DARK, pixel_gap=2)
        hl_y += 26

    canvas.fill_rect(x + 14, y + 144, w - 28, 2, RULE_COLOR)

    # Plain subline at scale=2.
    sub_lines = wrap_text(subline, 24)
    sub_y = y + 152
    for line in sub_lines[:5]:
        canvas.draw_text(x + 14, sub_y, line, 2, INK_BODY, letter_gap=1)
        sub_y += 18

    return (ix, iy, iw, ih)


def draw_icon_flags(canvas: Canvas, ix: int, iy: int, iw: int, ih: int) -> None:
    """Panel 1 icon: two flags on poles."""
    pole_color = (62, 68, 80)
    # Left pole & flag (China motif).
    p1x = ix + 14
    canvas.fill_rect(p1x, iy + 10, 4, ih - 16, pole_color)
    canvas.fill_circle(p1x + 2, iy + 9, 3, GOLD_ACCENT)
    canvas.fill_rect(p1x + 4, iy + 12, 34, 24, (206, 30, 38))
    canvas.fill_rect(p1x + 9, iy + 16, 6, 6, GOLD_LIGHT)
    canvas.fill_rect(p1x + 18, iy + 15, 3, 3, GOLD_LIGHT)
    canvas.fill_rect(p1x + 20, iy + 20, 3, 3, GOLD_LIGHT)
    canvas.fill_rect(p1x + 18, iy + 25, 3, 3, GOLD_LIGHT)

    # Right pole & flag (North Korea motif).
    p2x = ix + 56
    canvas.fill_rect(p2x, iy + 16, 4, ih - 22, pole_color)
    canvas.fill_circle(p2x + 2, iy + 15, 3, GOLD_ACCENT)
    fx, fy = p2x + 4, iy + 18
    canvas.fill_rect(fx, fy, 34, 24, (26, 74, 152))
    canvas.fill_rect(fx, fy + 4, 34, 16, WHITE)
    canvas.fill_rect(fx, fy + 6, 34, 12, (206, 32, 42))
    canvas.fill_circle(fx + 12, fy + 12, 4, WHITE)
    canvas.fill_rect(fx + 10, fy + 10, 4, 4, (206, 32, 42))


def draw_icon_missile_shield(canvas: Canvas, ix: int, iy: int, iw: int, ih: int) -> None:
    """Panel 2 icon: a missile and a defensive shield."""
    # Defensive shield on the right.
    sx, sy = ix + 60, iy + 12
    canvas.fill_rect(sx, sy, 32, 26, (26, 74, 154))
    canvas.fill_triangle((sx, sy + 26), (sx + 32, sy + 26), (sx + 16, sy + 46), (26, 74, 154))
    canvas.fill_rect(sx + 4, sy + 4, 24, 20, (52, 114, 204))
    canvas.fill_triangle((sx + 4, sy + 24), (sx + 28, sy + 24), (sx + 16, sy + 40), (52, 114, 204))
    # Gold emblem stripe on shield.
    canvas.fill_rect(sx + 14, sy + 8, 4, 26, GOLD_LIGHT)
    canvas.fill_rect(sx + 8, sy + 16, 16, 4, GOLD_LIGHT)

    # Missile on the left aimed toward the shield.
    canvas.draw_line(ix + 16, iy + 46, ix + 44, iy + 22, 8, (54, 62, 74))
    # Red nose cone.
    canvas.fill_triangle((ix + 40, iy + 18), (ix + 48, iy + 26), (ix + 54, iy + 13), (206, 38, 46))
    # Tail fins.
    canvas.fill_triangle((ix + 14, iy + 36), (ix + 24, iy + 38), (ix + 16, iy + 46), (206, 38, 46))
    canvas.fill_triangle((ix + 22, iy + 48), (ix + 26, iy + 40), (ix + 18, iy + 48), (206, 38, 46))
    # Exhaust flame.
    canvas.fill_triangle((ix + 14, iy + 44), (ix + 19, iy + 49), (ix + 7, iy + 55), (242, 146, 34))


def draw_icon_broken_chain(canvas: Canvas, ix: int, iy: int, iw: int, ih: int) -> None:
    """Panel 3 icon: a broken chain with snap sparks."""
    link_color = (56, 62, 74)
    # Left link.
    lx, ly = ix + 10, iy + 22
    canvas.fill_rect(lx, ly, 34, 24, link_color)
    canvas.fill_rect(lx + 6, ly + 6, 22, 12, TINT_MIDEAST)
    canvas.fill_rect(lx + 28, ly + 6, 8, 12, TINT_MIDEAST)  # Broken opening

    # Right link shifted slightly down-right.
    rx, ry = ix + 60, iy + 26
    canvas.fill_rect(rx, ry, 34, 24, link_color)
    canvas.fill_rect(rx + 6, ry + 6, 22, 12, TINT_MIDEAST)
    canvas.fill_rect(rx - 2, ry + 6, 8, 12, TINT_MIDEAST)  # Broken opening

    # Snap sparks in the center gap.
    cx, cy = ix + 52, iy + 34
    canvas.draw_line(cx - 2, cy - 12, cx - 6, cy - 22, 3, ACCENT_MIDEAST)
    canvas.draw_line(cx + 3, cy - 10, cx + 9, cy - 19, 3, GOLD_ACCENT)
    canvas.draw_line(cx - 2, cy + 12, cx - 7, cy + 21, 3, GOLD_ACCENT)
    canvas.draw_line(cx + 3, cy + 12, cx + 8, cy + 21, 3, ACCENT_MIDEAST)


def draw_top_row_panels(canvas: Canvas) -> None:
    """Render panels 1 to 3 across the top row."""
    top_specs = [
        (
            22,
            130,
            "ASIA",
            ACCENT_ASIA,
            TINT_ASIA,
            "XI TELLS KIM: STEADFAST SUPPORT",
            "China and North Korea agree to deepen cooperation as their leaders meet.",
            draw_icon_flags,
        ),
        (
            354,
            130,
            "EUROPE",
            ACCENT_EUROPE,
            TINT_EUROPE,
            "RUBIO WARNS WAR COULD SPREAD",
            "US warns the Ukraine war may reach NATO; Poland seeks missile shootdowns, 39 drones entered Estonia.",
            draw_icon_missile_shield,
        ),
        (
            686,
            130,
            "MIDDLE EAST",
            ACCENT_MIDEAST,
            TINT_MIDEAST,
            "UAE EXITS SUDAN PEACE GROUP",
            "The Emirates quits the US-led group seeking to end Sudan's war.",
            draw_icon_broken_chain,
        ),
    ]
    for x, y, tag, accent, tint, hl, sub, icon_fn in top_specs:
        ix, iy, iw, ih = draw_panel_frame(canvas, x, y, 316, 250, tag, accent, tint, hl, sub)
        icon_fn(canvas, ix, iy, iw, ih)


def draw_icon_car(canvas: Canvas, ix: int, iy: int, iw: int, ih: int) -> None:
    """Panel 4 icon: a side-profile car."""
    body = (26, 126, 86)
    dark = (22, 68, 52)
    window = (206, 236, 246)
    # Lower chassis.
    canvas.fill_rect(ix + 12, iy + 32, 80, 18, body)
    # Cabin roof + sloped windshield & rear glass.
    canvas.fill_rect(ix + 28, iy + 16, 44, 16, body)
    canvas.fill_triangle((ix + 28, iy + 16), (ix + 28, iy + 32), (ix + 18, iy + 32), body)
    canvas.fill_triangle((ix + 72, iy + 16), (ix + 72, iy + 32), (ix + 82, iy + 32), body)
    # Windows.
    canvas.fill_rect(ix + 32, iy + 20, 17, 11, window)
    canvas.fill_rect(ix + 53, iy + 20, 17, 11, window)
    # Headlight & taillight.
    canvas.fill_rect(ix + 86, iy + 36, 6, 6, GOLD_LIGHT)
    canvas.fill_rect(ix + 12, iy + 36, 5, 6, (212, 46, 54))
    # Road line.
    canvas.fill_rect(ix + 8, iy + 58, 88, 3, (148, 164, 158))
    # Wheels with hubcaps.
    for wx in (ix + 28, ix + 74):
        canvas.fill_circle(wx, iy + 50, 10, (36, 42, 52))
        canvas.fill_circle(wx, iy + 50, 4, (214, 220, 226))
    # Door handle detail.
    canvas.fill_rect(ix + 46, iy + 36, 8, 3, dark)


def draw_icon_microchip(canvas: Canvas, ix: int, iy: int, iw: int, ih: int) -> None:
    """Panel 5 icon: a microchip with pins and die core."""
    cx, cy = ix + iw // 2, iy + ih // 2
    chip_w, chip_h = 42, 42
    x0, y0 = cx - chip_w // 2, cy - chip_h // 2
    pin_color = GOLD_ACCENT
    # Horizontal pins (left & right).
    for offset in (6, 15, 24, 33):
        canvas.fill_rect(x0 - 11, y0 + offset, 11, 4, pin_color)
        canvas.fill_rect(x0 + chip_w, y0 + offset, 11, 4, pin_color)
    # Vertical pins (top & bottom).
    for offset in (6, 15, 24, 33):
        canvas.fill_rect(x0 + offset, y0 - 9, 4, 9, pin_color)
        canvas.fill_rect(x0 + offset, y0 + chip_h, 4, 9, pin_color)
    # Package body.
    canvas.fill_rect(x0, y0, chip_w, chip_h, (38, 32, 62))
    canvas.draw_rect_outline(x0, y0, chip_w, chip_h, 2, ACCENT_TECH)
    # Inner silicon die & trace pads.
    canvas.fill_rect(x0 + 9, y0 + 9, 24, 24, ACCENT_TECH)
    canvas.fill_rect(x0 + 15, y0 + 15, 12, 12, (200, 178, 248))
    canvas.fill_rect(x0 + 19, y0 + 19, 4, 4, (38, 32, 62))


def draw_icon_cricket(canvas: Canvas, ix: int, iy: int, iw: int, ih: int) -> None:
    """Panel 6 icon: a cricket bat and ball."""
    # Cricket bat angled diagonally from bottom-left to top-right.
    # Blade (warm willow wood).
    canvas.draw_line(ix + 22, iy + 54, ix + 52, iy + 26, 14, (208, 158, 92))
    canvas.draw_line(ix + 24, iy + 52, ix + 50, iy + 28, 8, (228, 184, 120))
    # Handle (dark navy grip).
    canvas.draw_line(ix + 54, iy + 24, ix + 72, iy + 10, 6, (34, 44, 62))
    # Red cricket ball on the right with white seam.
    bx, by = ix + 76, iy + 46
    canvas.fill_circle(bx, by, 13, (192, 32, 42))
    canvas.draw_line(bx - 9, by - 5, bx + 9, by + 5, 2, WHITE)
    canvas.fill_circle(bx - 4, by - 5, 2, (238, 124, 128))


def draw_bottom_row_panels(canvas: Canvas) -> None:
    """Render panels 4 to 6 across the bottom row."""
    bottom_specs = [
        (
            22,
            396,
            "BUSINESS",
            ACCENT_BUSINESS,
            TINT_BUSINESS,
            "FORD RECALLS 704,000 VEHICLES",
            "US recall over a possible carbon monoxide leak into the cabin.",
            draw_icon_car,
        ),
        (
            354,
            396,
            "TECH",
            ACCENT_TECH,
            TINT_TECH,
            "NVIDIA CHIEF FACES CONGRESS",
            "Jensen Huang questioned over AI chip sales to China.",
            draw_icon_microchip,
        ),
        (
            686,
            396,
            "SPORT",
            ACCENT_SPORT,
            TINT_SPORT,
            "AUSTRALIA BEAT ENGLAND BY 33",
            "Mitchell Marsh scores 105 in the T20 cricket match.",
            draw_icon_cricket,
        ),
    ]
    for x, y, tag, accent, tint, hl, sub, icon_fn in bottom_specs:
        ix, iy, iw, ih = draw_panel_frame(canvas, x, y, 316, 250, tag, accent, tint, hl, sub)
        icon_fn(canvas, ix, iy, iw, ih)


def draw_ticker_and_footer(canvas: Canvas) -> None:
    """Render the bottom 'ALSO TODAY' ticker band and date attribution footer."""
    canvas.fill_rect(0, 658, WIDTH, 74, NAVY_TICKER)
    canvas.fill_rect(0, 658, WIDTH, 3, GOLD_ACCENT)

    ticker_text = (
        "ALSO TODAY: EXTREME RAIN FLOODS SOUTHERN CALIFORNIA - "
        "PNG PARLIAMENT REJECTS BOUGAINVILLE INDEPENDENCE BID - "
        "FIRST EBOLA VACCINE TRIAL DOSES GIVEN - "
        "STORM DRIVES FREIGHTER ASHORE OFF ISTANBUL"
    )
    ticker_lines = wrap_text(ticker_text, 78)
    ty = 668
    for idx, line in enumerate(ticker_lines[:3]):
        if idx == 0 and line.startswith("ALSO TODAY:"):
            prefix = "ALSO TODAY:"
            rest = line[len(prefix) :]
            end_x = canvas.draw_text(22, ty, prefix, 2, GOLD_LIGHT, letter_gap=1)
            canvas.draw_text(end_x, ty, rest, 2, WHITE, letter_gap=1)
        else:
            canvas.draw_text(22, ty, line, 2, WHITE, letter_gap=1)
        ty += 20

    canvas.fill_rect(0, 732, WIDTH, 36, FOOTER_BG)
    canvas.fill_rect(0, 732, WIDTH, 1, CARD_BORDER)
    draw_centered_text(
        canvas,
        743,
        "All events reported on Thursday 3 December 2026.",
        2,
        INK_BODY,
        letter_gap=1,
    )


def render_news_image() -> bytes:
    """Compose the full 1024x768 world news summary PNG in memory."""
    canvas = Canvas(WIDTH, HEIGHT, BG_PAPER)
    draw_header(canvas)
    draw_top_row_panels(canvas)
    draw_bottom_row_panels(canvas)
    draw_ticker_and_footer(canvas)
    return canvas.encode_png()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    png_bytes = render_news_image()
    with open(out_path, "wb") as fh:
        fh.write(png_bytes)


if __name__ == "__main__":
    main()
