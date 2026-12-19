#!/usr/bin/env python3
"""Screen a paper's PDF for signs that data or images were duplicated or are not raw.

Usage:
    integrity_screen.py <paper.pdf> --out <folder> [--json]

This is the optional integrity addendum to a review. It writes integrity_screen.md
(and integrity_screen.json with --json) to the output folder, with a crop of every
flagged image region beside it. It never says how a pattern came about: each flag is
something to look at against the figure captions and the text, many have ordinary
explanations (an inset that replots the main panel, a figure reused with a statement
that it is, two channels recorded at once), and a flag is a finding only when the
paper does not explain it.

Checks:

1. Images (raster figures, extracted with poppler's pdfimages):
   - whole images that appear twice, also rotated, flipped or rescaled;
   - regions that appear twice, within one image or across two (copy-move),
     looking only at textured regions, so repeated text and line art are ignored.
2. Plotted data (vector graphics, read with pdfplumber):
   - a curve or a set of markers that reappears elsewhere, also rescaled or offset;
   - two curves whose point-to-point noise is the same: independent measurements do
     not share their noise;
   - a stretch of noise that repeats inside one curve.

Needs numpy, Pillow and pdfplumber, and the pdfimages command (poppler-utils). The
other scripts of the method need only the standard library; this one does not, which
is why the addendum is optional.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

try:
    import numpy as np
    from PIL import Image
    import pdfplumber
except ImportError as error:  # pragma: no cover - depends on the machine
    sys.exit(f"integrity_screen.py needs numpy, Pillow and pdfplumber ({error}). "
             "Install them with: python3 -m pip install numpy pillow pdfplumber")

# Thresholds. Each was set on synthetic cases and on the false-positive run over real
# papers described in references/addenda/integrity-screen.md; change them there too.
MIN_IMAGE_SIDE = 96          # px: smaller images are logos, symbols and icons
PHASH_MAX_DISTANCE = 6       # of 64 bits, for a whole image seen twice
WHOLE_CORRELATION = 0.95     # pixel correlation at 64 x 64 that confirms a perceptual-hash match
BLOCK = 16                   # px, copy-move block on the working image
STRIDE = 4
WORK_SIDE = 384              # px, longest side of the working image
MIN_BLOCK_STD = 6.0          # gray levels: flatter blocks carry no texture
MIN_BLOCK_LEVELS = 14        # distinct gray levels (of 64): fewer is text or line art
MIN_GRAY_LEVELS = 64         # distinct levels in an image: fewer is a drawing, a mask or a coarse simulation map
MIN_NOISE_FLOOR = 0.5        # gray levels of pixel noise: less is a rendered graphic, which repeats exactly by design
CENTRAL_PEAK_LEVEL = 0.3     # autocorrelation that bounds the central peak, which is not a repeat
MIN_LATTICE_PEAK = 0.35      # a weaker repeat still marks a lattice if the autocorrelation dips before it
MIN_LATTICE_DIP = 0.25       # by at least this much
MAX_PERIODICITY = 0.6        # image autocorrelation away from the origin: more is a lattice, moire or fringe pattern
MIN_TWO_WAY_STD = 3.0        # gray levels left after row and column means: less is stripes or a 1-D profile
MAX_EXTREME_FRACTION = 0.5   # of a block's pixels near its darkest or lightest: more is ink on paper
BLOCK_CORRELATION = 0.985
MIN_CLUSTER_BLOCKS = 10      # matched blocks sharing one displacement
MIN_SERIES_POINTS = 25
COPY_RELATIVE_RMS = 2e-3     # of the curve's range, for a rescaled copy
SHARED_NOISE_CORRELATION = 0.8
REPEAT_WINDOW = 12
REPEAT_CORRELATION = 0.995
MAX_SERIES_POINTS = 1500
MIN_MONOTONE_FRACTION = 0.95  # of x steps in one direction: less is a glyph, frame or loop, not a data curve
MIN_NOISE_FRACTION = 2e-3     # residual std over the curve's y range: less is a smooth or calculated curve
MAX_NOISE_LAG1 = 0.2          # lag-1 autocorrelation of the residual: more is shape, not point-to-point noise
OVERLAY_TOLERANCE = 1.0       # pt: two series this close everywhere are one curve drawn twice
OUTLIER_SIGMAS = 4.0          # residual points beyond this many robust sigmas are features (steps, peaks), not noise
MIN_SERIES_WIDTH = 20.0       # pt: narrower paths are symbols and decorations, not data
MIN_SERIES_HEIGHT = 3.0       # pt
MAX_STEP_VALUES_FRACTION = 0.9  # of steps taken by the four commonest step sizes: more is a curve drawn on a coarse grid
MAX_RESIDUAL_ACF = 0.5        # residual autocorrelation at lags 2-10: more is an oscillation, not scatter
MAX_PERIODIC_CORRELATION = 0.5  # whole-curve autocorrelation at the repeat's lag: more is a periodic signal
MIN_FIGURE_PAIRS = 3          # copies sharing one page pair and one scale: a whole figure plotted twice
MAX_LISTED = 12               # members listed per flag, and flags listed per check


# ---------------------------------------------------------------- images

def extract_images(pdf: Path, work: Path):
    if shutil.which("pdfimages") is None:
        return [], "pdfimages (poppler-utils) is not installed, so images were not checked"
    subprocess.run(["pdfimages", "-png", "-p", str(pdf), str(work / "img")], check=True,
                   capture_output=True)
    listing = subprocess.run(["pdfimages", "-list", str(pdf)], check=True, capture_output=True, text=True).stdout
    kinds = {}
    for line in listing.splitlines()[2:]:
        fields = line.split()
        if len(fields) > 2 and fields[1].isdigit():
            kinds[int(fields[1])] = fields[2]
    images = []
    for path in sorted(work.glob("img-*.png")):
        page = int(path.stem.split("-")[1])
        if kinds.get(int(path.stem.split("-")[2]), "image") != "image":
            continue  # transparency masks and stencils repeat the shape of the image they belong to
        with Image.open(path) as raw:
            gray = raw.convert("L")
        if min(gray.size) < MIN_IMAGE_SIDE:
            continue
        array = np.asarray(gray, dtype=np.float32)
        if array.std() < 2:
            continue
        work_array = working_copy(array)[0]
        kind = image_kind(array, work_array)
        images.append({"name": path.name, "page": page, "path": path, "size": gray.size, "array": array,
                       "kind": kind, "photo": kind in ("photograph", "periodic") and bool(texture_panels(work_array))})
    return images, None


def image_kind(array, work):
    """Photograph (or micrograph, or map), periodic pattern, or graphic.

    Only photographs get the region check. A drawing, mask or rendered graphic repeats its
    elements by design and has no pixel noise; a lattice image, moire or fringe pattern
    matches itself at every period, so region matches in it say nothing.
    """
    if len(np.unique(array.astype(np.uint8))) < MIN_GRAY_LEVELS:
        return "graphic"
    padded = np.pad(work, 1, mode="edge")
    local = sum(padded[dy:dy + work.shape[0], dx:dx + work.shape[1]] for dy in range(3) for dx in range(3)) / 9
    residual = work - local
    if 1.4826 * float(np.median(np.abs(residual - np.median(residual)))) < MIN_NOISE_FLOOR:
        return "graphic"
    centred = work - work.mean()
    spectrum = np.fft.fft2(centred)
    auto = np.fft.fftshift(np.real(np.fft.ifft2(spectrum * np.conj(spectrum))))
    auto /= max(float(auto.max()), 1e-12)
    # Mask the central peak, which is not a repeat, but never more than BLOCK pixels around
    # the centre: a lattice with a period of a few pixels has its first repeats close in.
    cy, cx = np.array(auto.shape) // 2
    above = auto > CENTRAL_PEAK_LEVEL
    box = np.zeros_like(above)
    box[max(0, cy - BLOCK):cy + BLOCK + 1, max(0, cx - BLOCK):cx + BLOCK + 1] = True
    above &= box
    lobe = np.zeros_like(above)
    lobe[cy, cx] = True
    while True:
        grown = lobe.copy()
        grown[1:] |= lobe[:-1]
        grown[:-1] |= lobe[1:]
        grown[:, 1:] |= lobe[:, :-1]
        grown[:, :-1] |= lobe[:, 1:]
        grown &= above
        if grown.sum() == lobe.sum():
            break
        lobe = grown
    auto[lobe] = 0
    peak = float(auto.max())
    if peak > MAX_PERIODICITY:
        return "periodic"
    # A real lattice image, with defects and uneven contrast, can repeat more weakly: its
    # autocorrelation falls, then rises again at the period. Smooth texture only falls.
    py, px = np.unravel_index(int(np.argmax(auto)), auto.shape)
    steps = max(abs(py - cy), abs(px - cx))
    line = [auto[cy + round((py - cy) * k / steps), cx + round((px - cx) * k / steps)] for k in range(1, steps)] if steps > 1 else []
    line = [v for v in line if v != 0]  # inside the masked central peak
    if peak > MIN_LATTICE_PEAK and line and peak - min(line) >= MIN_LATTICE_DIP:
        return "periodic"
    return "photograph"


def orientations(array):
    for k in range(4):
        rotated = np.rot90(array, k)
        yield f"rotated {90 * k}°", rotated
        yield f"rotated {90 * k}° and flipped", rotated[:, ::-1]


def phash(array):
    small = np.asarray(Image.fromarray(array.astype(np.uint8)).resize((32, 32), Image.LANCZOS), dtype=np.float64)
    n = 32
    basis = np.cos(np.pi * (2 * np.arange(n)[None, :] + 1) * np.arange(n)[:, None] / (2 * n))
    dct = basis @ small @ basis.T
    low = dct[:8, :8].flatten()
    return low[1:] > np.median(low[1:])


def _thumbnail(array):
    small = np.asarray(Image.fromarray(array.astype(np.uint8)).resize((64, 64), Image.LANCZOS), dtype=np.float64)
    small -= small.mean()
    return small / max(np.linalg.norm(small), 1e-12)


def whole_image_duplicates(images):
    """Photographs, micrographs and maps that appear twice, in any of eight orientations.

    Drawn images (icons, schematics, plots saved as pictures) are left out: they are reused
    by design, and their few features fool a perceptual hash. Only images with a textured
    panel count, and a hash match must be confirmed pixel by pixel.
    """
    photo = [i for i, image in enumerate(images) if image["photo"]]
    hashes = {i: phash(images[i]["array"]) for i in photo}
    thumbs = {i: _thumbnail(images[i]["array"]) for i in photo}
    pairs = []
    for a, i in enumerate(photo):
        for j in photo[a + 1:]:
            for label, oriented in orientations(images[j]["array"]):
                distance = int(np.count_nonzero(hashes[i] != phash(oriented)))
                if distance > PHASH_MAX_DISTANCE:
                    continue
                correlation = float(np.sum(thumbs[i] * _thumbnail(oriented)))
                if correlation >= WHOLE_CORRELATION:
                    pairs.append((i, j, label, distance, correlation))
                    break
    return pairs


def whole_image_flags(images, pairs):
    clusters = _Clusters()
    for i, j, *_ in pairs:
        clusters.join(i, j)
    flags = []
    for group in clusters.groups():
        example = next(p for p in pairs if clusters.find(p[0]) == clusters.find(group[0]))
        where = [f"page {images[k]['page']} ({images[k]['name']})" for k in group[:MAX_LISTED]]
        if len(group) > MAX_LISTED:
            where.append(f"and {len(group) - MAX_LISTED} more")
        pages = tuple(sorted({images[k]["page"] for k in group}))
        flags.append({"check": "image appears twice", "where": where, "images": [images[k]["name"] for k in group],
                      "pages": pages if len(pages) == 2 else None,
                      "detail": f"these {len(group)} images are the same picture; for example {images[example[1]]['name']} "
                                f"matches {images[example[0]]['name']} {example[2]} (perceptual-hash distance "
                                f"{example[3]} of 63 bits, pixel correlation {example[4]:.3f})"})
    return flags


def working_copy(array):
    height, width = array.shape
    scale = min(1.0, WORK_SIDE / max(height, width))
    if scale < 1.0:
        size = (max(BLOCK, int(width * scale)), max(BLOCK, int(height * scale)))
        array = np.asarray(Image.fromarray(array.astype(np.uint8)).resize(size, Image.LANCZOS), dtype=np.float32)
    return array, scale


def _box_sums(values, size):
    """Sum of every size x size window, by an integral image."""
    integral = np.pad(values, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    return integral[size:, size:] - integral[:-size, size:] - integral[size:, :-size] + integral[:-size, :-size]


def block_keys(array, stride):
    """Coarse keys of the textured blocks at every stride-th position: {key: [(x, y), ...]}.

    A block's key is its 4 x 4 grid of cell means, normalised and coarsely quantised, so
    that an exact copy of a block has the same key wherever it is.
    """
    array = array.astype(np.float64)
    count = BLOCK * BLOCK
    sums = _box_sums(array, BLOCK)
    squares = _box_sums(array * array, BLOCK)
    std = np.sqrt(np.maximum(squares / count - (sums / count) ** 2, 0))
    cell = BLOCK // 4
    cells = _box_sums(array, cell) / (cell * cell)
    height, width = std.shape
    ys = np.arange(0, height, stride)
    xs = np.arange(0, width, stride)
    grid = np.stack([cells[ys[:, None] + cell * i, xs[None, :] + cell * j] for i in range(4) for j in range(4)], axis=-1)
    grid = grid - grid.mean(axis=-1, keepdims=True)
    grid = grid / (grid.std(axis=-1, keepdims=True) + 1e-9)
    quantised = np.clip(np.round(grid * 1.5), -3, 3).astype(np.int8)
    textured = std[ys[:, None], xs[None, :]] >= MIN_BLOCK_STD
    keys = defaultdict(list)
    for iy, ix in zip(*np.nonzero(textured)):
        keys[quantised[iy, ix].tobytes()].append((int(xs[ix]), int(ys[iy])))
    return keys


_GRID_Y, _GRID_X = np.mgrid[0:BLOCK, 0:BLOCK]
_PLANE = np.column_stack([_GRID_X.flatten(), _GRID_Y.flatten(), np.ones(BLOCK * BLOCK)])


def _textured(block):
    """True for a block of image texture, false for text, symbols, lines and plot markers.

    Rendered text and line art are ink on a uniform background: most pixels sit near the
    block's darkest or lightest value, with only anti-aliased edges between.
    """
    if block.std() < MIN_BLOCK_STD or len(np.unique((block // 4).astype(np.int32))) < MIN_BLOCK_LEVELS:
        return False
    # A smooth gradient, such as a colour bar or uneven illumination, looks the same
    # everywhere once its mean is removed: require texture beyond a fitted plane.
    flat = block.astype(np.float64).flatten()
    coefficients, *_ = np.linalg.lstsq(_PLANE, flat, rcond=None)
    if (flat - _PLANE @ coefficients).std() < MIN_BLOCK_STD:
        return False
    # Stripes, bands and profiles vary in one direction only, so any shift along them
    # matches. Real texture survives removing each row's and each column's mean.
    values = block.astype(np.float64)
    two_way = values - values.mean(axis=1, keepdims=True) - values.mean(axis=0, keepdims=True) + values.mean()
    if two_way.std() < MIN_TWO_WAY_STD:
        return False
    low, high = float(block.min()), float(block.max())
    margin = 0.1 * (high - low)
    extreme = np.mean((block <= low + margin) | (block >= high - margin))
    return extreme <= MAX_EXTREME_FRACTION


def _periodic(shifts, shift):
    """True if this shift is a multiple of another, or another of it: a lattice, dashes or evenly spaced marks."""
    for other in shifts:
        if other == shift:
            continue
        for k in (2, 3, 4):
            if (abs(other[0] - k * shift[0]) <= 2 and abs(other[1] - k * shift[1]) <= 2) or \
               (abs(shift[0] - k * other[0]) <= 2 and abs(shift[1] - k * other[1]) <= 2):
                return True
    return False


def _correlation(block_a, block_b):
    a = block_a - block_a.mean()
    b = block_b - block_b.mean()
    denominator = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum()) / denominator if denominator else 0.0


PANEL_CELL = 8               # px, grid for finding textured panels
MIN_PANEL_CELLS = 5          # a panel is at least this many cells across, both ways
MIN_PANEL_FILL = 0.5         # of its bounding box


def texture_panels(array):
    """Rectangles of the image that hold photograph-like texture.

    Plots, diagrams and composite figures mix texture with text, lines and blank space.
    Copy-move matches are counted only inside textured panels, so a repeated tick mark
    or a colour-bar edge, which are thin or isolated, does not count.
    """
    height, width = array.shape
    rows, cols = (height - BLOCK) // PANEL_CELL + 1, (width - BLOCK) // PANEL_CELL + 1
    if rows <= 0 or cols <= 0:
        return []
    grid = np.zeros((rows, cols), dtype=bool)
    for r in range(rows):
        for c in range(cols):
            y, x = r * PANEL_CELL, c * PANEL_CELL
            grid[r, c] = _textured(array[y:y + BLOCK, x:x + BLOCK])
    panels, seen = [], np.zeros_like(grid)
    for r0, c0 in zip(*np.nonzero(grid)):
        if seen[r0, c0]:
            continue
        stack, cells = [(r0, c0)], []
        seen[r0, c0] = True
        while stack:
            r, c = stack.pop()
            cells.append((r, c))
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                rr, cc = r + dr, c + dc
                if 0 <= rr < rows and 0 <= cc < cols and grid[rr, cc] and not seen[rr, cc]:
                    seen[rr, cc] = True
                    stack.append((rr, cc))
        rs, cs = [r for r, _ in cells], [c for _, c in cells]
        tall, wide = max(rs) - min(rs) + 1, max(cs) - min(cs) + 1
        if tall >= MIN_PANEL_CELLS and wide >= MIN_PANEL_CELLS and len(cells) >= MIN_PANEL_FILL * tall * wide:
            panels.append((min(cs) * PANEL_CELL, min(rs) * PANEL_CELL,
                           max(cs) * PANEL_CELL + BLOCK, max(rs) * PANEL_CELL + BLOCK))
    return panels


def _inside(position, panels):
    x, y = position
    return any(x0 <= x and y0 <= y and x + BLOCK <= x1 and y + BLOCK <= y1 for x0, y0, x1, y1 in panels)


def _restrict(keys, panels):
    kept = {}
    for key, positions in keys.items():
        inside = [p for p in positions if _inside(p, panels)]
        if inside:
            kept[key] = inside
    return kept


def _orient_panels(panels, label, shape):
    """The panels of an image, carried through one of the eight orientations."""
    height, width = shape
    boxes = []
    turns = int(label.split("°")[0].split()[-1]) // 90 if label else 0
    for x0, y0, x1, y1 in panels:
        corners = [(x0, y0), (x1, y1)]
        h, w = height, width
        for _ in range(turns):  # np.rot90 turns counter-clockwise: (x, y) -> (y, w - x)
            corners = [(y, w - x) for x, y in corners]
            h, w = w, h
        if "flipped" in label:
            corners = [(w - x, y) for x, y in corners]
        xs, ys = [c[0] for c in corners], [c[1] for c in corners]
        boxes.append((min(xs), min(ys), max(xs), max(ys)))
    return boxes


class ImageIndex:
    """Each image's working copy: sparse keys for searching from it, dense keys for searching in it."""

    def __init__(self, image):
        self.array, self.scale = working_copy(image["array"])
        self.panels = texture_panels(self.array) if image["kind"] == "photograph" else []
        self.sparse = _restrict(block_keys(self.array, STRIDE), self.panels) if self.panels else {}
        self._dense = {}

    def dense(self, label, oriented):
        if label not in self._dense:
            panels = _orient_panels(self.panels, label, self.array.shape)
            self._dense[label] = _restrict(block_keys(oriented, 1), panels) if panels else {}
        return self._dense[label]


def copy_move(index_a, index_b=None):
    """Clusters of matching textured blocks, within one image or between two."""
    a = index_a.array
    found = []
    targets = [("", a)] if index_b is None else list(orientations(index_b.array))
    for label, b in targets:
        dense = index_a.dense("", a) if index_b is None else index_b.dense(label, b)
        clusters = defaultdict(list)
        for key, sources in index_a.sparse.items():
            matches = dense.get(key)
            if not matches or len(matches) > 50:
                continue  # an absent key, or one too common to mean anything (flat gradients)
            for xa, ya in sources:
                block_a = a[ya:ya + BLOCK, xa:xa + BLOCK]
                if not _textured(block_a):
                    continue
                for xb, yb in matches:
                    dx, dy = xb - xa, yb - ya
                    if index_b is None and abs(dx) < BLOCK and abs(dy) < BLOCK:
                        continue
                    if _correlation(block_a, b[yb:yb + BLOCK, xb:xb + BLOCK]) >= BLOCK_CORRELATION:
                        clusters[(dx, dy)].append(((xa, ya), (xb, yb)))
        strong = {shift: pairs for shift, pairs in clusters.items() if len({p for p, _ in pairs}) >= MIN_CLUSTER_BLOCKS}
        if index_b is None:
            # Within one image each copy is found twice, once from each end; keep one.
            strong = {s: pairs for s, pairs in strong.items() if s[0] > 0 or (s[0] == 0 and s[1] > 0)}
            periodic = {s for s in strong if _periodic(strong, s)}
            strong = {s: pairs for s, pairs in strong.items() if s not in periodic}
        for shift, pairs in strong.items():
            found.append({"orientation": label, "shift": shift, "pairs": pairs, "scale": index_a.scale})
        if found and index_b is not None:
            break
    found.sort(key=lambda c: -len(c["pairs"]))
    return found[:3]


def bounding_box(points, scale):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    box = (min(xs), min(ys), max(xs) + BLOCK, max(ys) + BLOCK)
    return tuple(int(v / scale) for v in box)


def region_duplicates(images, out: Path, skip=()):
    flags = []
    indexes = [ImageIndex(image) for image in images]
    pairs = [(i, None) for i in range(len(images))]
    pairs += [(i, j) for i in range(len(images)) for j in range(i + 1, len(images)) if (i, j) not in skip]
    for i, j in pairs:
        second = images[j] if j is not None else None
        # One flag per image or image pair: the largest matching region stands for the rest.
        for cluster in copy_move(indexes[i], indexes[j] if j is not None else None)[:1]:
            box_a = bounding_box([p for p, _ in cluster["pairs"]], cluster["scale"])
            name = f"flag-{len(flags) + 1:02d}"
            Image.fromarray(images[i]["array"].astype(np.uint8)).crop(box_a).save(out / f"{name}-a.png")
            where = [f"page {images[i]['page']} ({images[i]['name']}), pixels {box_a}"]
            crops = [f"{name}-a.png"]
            if second is None:
                box_b = bounding_box([q for _, q in cluster["pairs"]], cluster["scale"])
                Image.fromarray(images[i]["array"].astype(np.uint8)).crop(box_b).save(out / f"{name}-b.png")
                crops.append(f"{name}-b.png")
                where.append(f"same image, pixels {box_b}")
                detail = f"{len(cluster['pairs'])} textured blocks repeat within the image, shifted by {cluster['shift']} working pixels"
            else:
                where.append(f"page {second['page']} ({second['name']}), {cluster['orientation']}")
                detail = f"{len(cluster['pairs'])} textured blocks of the first image reappear in the second, {cluster['orientation']}"
            flags.append({"check": "image region appears twice", "where": where, "detail": detail,
                          "images": [images[i]["name"]] + ([second["name"]] if second else []), "crops": crops,
                          "pages": (images[i]["page"], second["page"] if second else images[i]["page"])})
    return flags


def merge_figure_reuse(flags, images):
    """Several images of one page found again on another page are one figure shown twice."""
    by_pages = defaultdict(list)
    for flag in flags:
        pages = flag.get("pages")
        if pages and pages[0] != pages[1]:
            by_pages[pages].append(flag)
    merged, used = [], set()
    for (page_a, page_b), group in sorted(by_pages.items()):
        if len(group) >= MIN_FIGURE_PAIRS:
            used.update(id(f) for f in group)
            names = sorted({n for f in group for n in f.get("images", [])})
            merged.append({"check": "a figure's images appear twice",
                           "where": [f"page {page_a} and page {page_b}: {', '.join(names[:MAX_LISTED])}"
                                     + (f" and {len(names) - MAX_LISTED} more" if len(names) > MAX_LISTED else "")],
                           "detail": f"{len(group)} images or image regions of page {page_a} are found again on page {page_b}: "
                                     "the same figure, or most of it, shown twice"})
    return merged + [f for f in flags if id(f) not in used]


# ---------------------------------------------------------------- plotted data

def colour(value):
    if value is None:
        return "none"
    if isinstance(value, (list, tuple)):
        return ",".join(f"{float(v):.3f}" for v in value)
    return str(value)


def plotted_series(pdf: Path):
    """Polylines with many points, and sets of identical small markers, per page."""
    series = []
    with pdfplumber.open(pdf) as document:
        for page_number, page in enumerate(document.pages, start=1):
            markers = defaultdict(list)
            for curve in page.curves:
                points = [(float(x), float(y)) for x, y in curve.get("pts", [])]
                if len(points) >= MIN_SERIES_POINTS:
                    # Text outlined as paths, axis frames, symbols and closed shapes are not data:
                    # keep only stretches whose x runs one way, as a sweep or a scan does.
                    for run in monotone_runs(points):
                        if function_like(run):
                            series.append({"page": page_number, "kind": "curve", "points": run[:MAX_SERIES_POINTS],
                                           "colour": colour(curve.get("stroking_color"))})
                elif 3 <= len(points) <= 40:
                    xs = [p[0] for p in points]
                    ys = [p[1] for p in points]
                    width, height = max(xs) - min(xs), max(ys) - min(ys)
                    if 0 < width < 12 and 0 < height < 12:
                        shape = (round(width, 1), round(height, 1), len(points),
                                 colour(curve.get("non_stroking_color")), colour(curve.get("stroking_color")))
                        markers[shape].append(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2))
            for shape, centres in markers.items():
                # A scatter of identical markers is a data series only if each x carries one point;
                # maps, grids and clouds of markers are not.
                unique_x = len({round(c[0], 1) for c in centres}) / max(len(centres), 1)
                if len(centres) >= MIN_SERIES_POINTS and unique_x >= MIN_MONOTONE_FRACTION:
                    centres.sort()
                    series.append({"page": page_number, "kind": "markers", "points": centres[:MAX_SERIES_POINTS],
                                   "colour": shape[3]})
    kept = []
    for item in series:
        xs = [p[0] for p in item["points"]]
        ys = [p[1] for p in item["points"]]
        if max(xs) - min(xs) < MIN_SERIES_WIDTH or max(ys) - min(ys) < MIN_SERIES_HEIGHT:
            continue
        item["box"] = (round(min(xs)), round(min(ys)), round(max(xs)), round(max(ys)))
        kept.append(item)
    for n, item in enumerate(kept, start=1):
        item["id"] = f"S{n}"
    return kept


def monotone_runs(points):
    """Split a path into runs whose x moves one way, as a measured sweep does."""
    runs, start = [], 0
    xs = [p[0] for p in points]
    direction = 0
    for i in range(1, len(xs)):
        step = xs[i] - xs[i - 1]
        sign = (step > 0) - (step < 0)
        if sign and direction and sign != direction:
            runs.append(points[start:i])
            start, direction = i - 1, sign
        elif sign:
            direction = sign
    runs.append(points[start:])
    return [run for run in runs if len(run) >= MIN_SERIES_POINTS]


def function_like(points):
    xs = np.array([p[0] for p in points])
    steps = np.sign(np.diff(xs))
    steps = steps[steps != 0]
    return len(steps) > 0 and max((steps > 0).mean(), (steps < 0).mean()) >= MIN_MONOTONE_FRACTION


def residual(y):
    """Point-to-point noise: the series minus a running mean of five points."""
    y = np.asarray(y, dtype=np.float64)
    if len(y) < 7:
        return np.zeros_like(y)
    kernel = np.ones(5) / 5
    smooth = np.convolve(np.pad(y, 2, mode="edge"), kernel, mode="valid")
    return y - smooth


def quantum(values):
    steps = np.abs(np.diff(np.sort(np.asarray(values))))
    steps = steps[steps > 1e-9]
    return float(steps.min()) if len(steps) else 0.0


def describe(item):
    return f"page {item['page']}, {item['kind']} {item['id']} ({len(item['points'])} points, box {item['box']})"


def robust_sigma(r):
    return 1.4826 * float(np.median(np.abs(r - np.median(r))))


def scatter_mask(r):
    """Points whose residual is ordinary scatter: steps, peaks and kinks leave large residuals and are left out."""
    sigma = robust_sigma(r)
    return np.abs(r - np.median(r)) <= OUTLIER_SIGMAS * max(sigma, 1e-12)


def noise_like(y, r):
    """True if the residual looks like point-to-point scatter rather than the curve's own shape.

    A measured curve keeps uncorrelated scatter after a five-point running mean is taken off;
    a smooth or calculated curve leaves only its curvature, which changes slowly from point to
    point. Shared physics, such as a peak or an oscillation that several curves have in common,
    is shape too, so this is what keeps the shared-noise check from flagging it.
    """
    span = float(np.ptp(y))
    r = r[scatter_mask(r)]
    noise = float(r.std())
    if span <= 0 or noise < MIN_NOISE_FRACTION * span or noise <= 2 * max(quantum(y), 1e-6):
        return False
    # A smooth curve stored on a coarse grid moves in a few fixed step sizes; its rounding
    # error looks like scatter and repeats exactly wherever the slope repeats.
    steps = np.abs(np.diff(y))
    _, counts = np.unique(np.round(steps / max(span, 1e-12), 4), return_counts=True)
    if np.sort(counts)[::-1][:4].sum() >= MAX_STEP_VALUES_FRACTION * len(steps):
        return False
    centred = r - r.mean()
    energy = max(float(np.dot(centred, centred)), 1e-30)
    acf = [float(np.dot(centred[:-k], centred[k:])) / energy for k in range(1, min(11, len(centred) // 3))]
    # Independent scatter leaves a residual whose autocorrelation is about -0.3 at lags 1 and 2
    # and near zero beyond; an oscillation a few points long stands out at its period.
    return acf[0] <= MAX_NOISE_LAG1 and max(acf[1:], default=0.0) <= MAX_RESIDUAL_ACF


class _Clusters:
    def __init__(self):
        self.parent = {}

    def find(self, a):
        self.parent.setdefault(a, a)
        while self.parent[a] != a:
            self.parent[a] = self.parent[self.parent[a]]
            a = self.parent[a]
        return a

    def join(self, a, b):
        self.parent[self.find(a)] = self.find(b)

    def groups(self):
        out = defaultdict(list)
        for a in self.parent:
            out[self.find(a)].append(a)
        return [sorted(g) for g in out.values() if len(g) > 1]


def series_checks(series):
    flags = []
    prepared = []
    for item in series:
        x = np.array([p[0] for p in item["points"]])
        y = np.array([p[1] for p in item["points"]])
        r = residual(y)
        prepared.append((item, x, y, r, r.std(), noise_like(y, r)))
    copy_pairs, shared = [], _Clusters()
    shared_detail = {}
    for a in range(len(prepared)):
        item_a, xa, ya, ra, noise_a, noisy_a = prepared[a]
        for b in range(a + 1, len(prepared)):
            item_b, xb, yb, rb, noise_b, noisy_b = prepared[b]
            if len(ya) != len(yb):
                continue
            if not (noisy_a and noisy_b):
                continue
            overlay = np.allclose(xa, xb, atol=OVERLAY_TOLERANCE) and np.allclose(ya, yb, atol=OVERLAY_TOLERANCE)
            if overlay:
                continue  # one curve drawn twice in the same place, as plotting programs do
            design_y = np.vstack([ya, np.ones_like(ya)]).T
            design_x = np.vstack([xa, np.ones_like(xa)]).T
            fit_y, *_ = np.linalg.lstsq(design_y, yb, rcond=None)
            fit_x, *_ = np.linalg.lstsq(design_x, xb, rcond=None)
            span = max(np.ptp(yb), 1e-9)
            rms_y = math.sqrt(np.mean((design_y @ fit_y - yb) ** 2)) / span
            rms_x = math.sqrt(np.mean((design_x @ fit_x - xb) ** 2)) / max(np.ptp(xb), 1e-9)
            if rms_y < COPY_RELATIVE_RMS and rms_x < COPY_RELATIVE_RMS:
                copy_pairs.append((a, b, float(fit_x[0]), float(fit_y[0]), rms_y))
                continue
            keep = scatter_mask(ra) & scatter_mask(rb)
            if keep.sum() >= 30:
                correlation = float(np.corrcoef(ra[keep], rb[keep])[0, 1])
                if abs(correlation) >= SHARED_NOISE_CORRELATION:
                    shared.join(a, b)
                    shared_detail.setdefault(shared.find(a), f"for example {item_a['id']} and {item_b['id']}: point-to-point "
                                             f"residuals correlate at r = {correlation:.3f} over {int(keep.sum())} points, where "
                                             f"independent noise gives |r| of about {1 / math.sqrt(keep.sum()):.2f}")
    # Many copies from one page to another at one scale are a whole figure plotted twice,
    # for instance in the main text and again in the supplement: one flag says so.
    figures = defaultdict(list)
    for pair in copy_pairs:
        a, b, sx, sy, _ = pair
        figures[(prepared[a][0]["page"], prepared[b][0]["page"])].append(pair)
    copies, copy_detail = _Clusters(), {}
    for (page_a, page_b), pairs in sorted(figures.items()):
        sx, sy = round(pairs[0][2], 3), round(pairs[0][3], 3)
        if len(pairs) >= MIN_FIGURE_PAIRS:
            where = [f"page {page_a}, series {', '.join(prepared[p[0]][0]['id'] for p in pairs[:MAX_LISTED])}",
                     f"page {page_b}, series {', '.join(prepared[p[1]][0]['id'] for p in pairs[:MAX_LISTED])}"]
            flags.append({"check": "a plotted figure appears twice", "where": where,
                          "detail": f"{len(pairs)} series on page {page_a} reappear on page {page_b}, rescaled (for example by {sx:g} "
                                    f"in x and {sy:g} in y), noise included: the same data plotted twice"})
            continue
        for a, b, sx, sy, rms in pairs:
            copies.join(a, b)
            copy_detail.setdefault(copies.find(a), f"for example {prepared[b][0]['id']} is {prepared[a][0]['id']} rescaled by "
                                   f"{sy:.4g} in y and {sx:.4g} in x, to {rms:.1e} of its range, noise included")
    for check, clusters, details, verb in (
            ("plotted data appear twice", copies, copy_detail, "are rescaled copies of one another"),
            ("curves share their noise", shared, shared_detail, "have the same point-to-point noise")):
        for group in clusters.groups():
            members = [prepared[i][0] for i in group]
            detail = next((details[k] for k in details if clusters.find(k) == clusters.find(group[0])), "")
            where = [describe(m) for m in members[:MAX_LISTED]]
            if len(members) > MAX_LISTED:
                where.append(f"and {len(members) - MAX_LISTED} more")
            flags.append({"check": check, "where": where,
                          "detail": f"these {len(members)} series {verb}; {detail}"})
    for item, x, y, r, noise, noisy in prepared:
        if not noisy or len(r) < 3 * REPEAT_WINDOW:
            continue
        hit = repeated_stretch(r)
        if hit:
            start, lag, correlation = hit
            flags.append({"check": "a stretch of noise repeats inside one curve",
                          "where": [describe(item)],
                          "detail": f"points {start}–{start + REPEAT_WINDOW - 1} repeat at points {start + lag}–"
                                    f"{start + lag + REPEAT_WINDOW - 1} (residual r = {correlation:.4f})"})
    return flags


def repeated_stretch(r):
    n = len(r)
    windows = np.lib.stride_tricks.sliding_window_view(r, REPEAT_WINDOW)
    centred = windows - windows.mean(axis=1, keepdims=True)
    norms = np.linalg.norm(centred, axis=1)
    # A window is usable only if it is ordinary scatter: no step or peak in it, and about as
    # large as the curve's noise. Two steps of the same shape are not a repeated stretch.
    sigma = max(robust_sigma(r), 1e-12)
    spread = centred.std(axis=1)
    usable = ((np.abs(centred).max(axis=1) <= OUTLIER_SIGMAS * sigma)
              & (spread >= 0.5 * sigma) & (spread <= 2.0 * sigma))
    unit = np.where(usable[:, None], centred / np.where(norms[:, None] > 0, norms[:, None], 1), 0)
    best = None
    whole = r - r.mean()
    energy = max(float(np.dot(whole, whole)), 1e-30)
    for lag in range(REPEAT_WINDOW, n - REPEAT_WINDOW):
        # A periodic signal repeats everywhere; a copied stretch repeats in one place only.
        if float(np.dot(whole[:-lag], whole[lag:])) / energy > MAX_PERIODIC_CORRELATION:
            continue
        products = np.einsum("ij,ij->i", unit[:-lag], unit[lag:])
        both = usable[:-lag] & usable[lag:]
        products = np.where(both, products, 0)
        index = int(np.argmax(products))
        if products[index] >= REPEAT_CORRELATION:
            scale = norms[index + lag] / norms[index]
            if 0.8 < scale < 1.25 and (best is None or products[index] > best[2]):
                best = (index, lag, float(products[index]))
    return best


# ---------------------------------------------------------------- report

def report(pdf: Path, images, series, flags, notes):
    lines = [
        "# Integrity screen",
        "",
        f"Paper: `{pdf.name}`. Raster images checked: {len(images)}: "
        f"{sum(i['kind'] == 'photograph' for i in images)} photographs, micrographs or maps, which get every check; "
        f"{sum(i['kind'] == 'periodic' for i in images)} periodic patterns (lattices, fringes, moire), checked only for "
        f"reuse as a whole; {sum(i['kind'] == 'graphic' for i in images)} graphics (drawings, renders, masks), not checked. "
        f"Plotted series checked: {len(series)} "
        f"({sum(s['kind'] == 'curve' for s in series)} curves, {sum(s['kind'] == 'markers' for s in series)} marker sets).",
        "",
        "Each flag below is a pattern to check against the figure captions and the text. Many have ordinary "
        "explanations: an inset that replots its main panel, an image reused with a statement that it is, two "
        "channels recorded at the same time, a curve that is calculated rather than measured. A flag becomes a "
        "finding only if the paper does not explain it, and then the review describes what is seen and what it "
        "does to the claim, and says nothing about how it came about.",
        "",
    ]
    lines += [f"- Note: {note}" for note in notes]
    if notes:
        lines.append("")
    if not flags:
        lines.append("No flags.")
    for n, flag in enumerate(flags, start=1):
        lines.append(f"## Flag {n}: {flag['check']}")
        lines.append("")
        for where in flag["where"]:
            lines.append(f"- {where}")
        lines.append(f"- {flag['detail']}")
        if flag.get("crops"):
            lines.append(f"- Crops: {', '.join(flag['crops'])}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def screen(pdf: Path, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    notes = []
    with tempfile.TemporaryDirectory() as tmp:
        images, note = extract_images(pdf, Path(tmp))
        if note:
            notes.append(note)
        pairs = whole_image_duplicates(images)
        flags = merge_figure_reuse(whole_image_flags(images, pairs)
                                   + region_duplicates(images, out, skip={(i, j) for i, j, *_ in pairs}), images)
    series = plotted_series(pdf)
    if not series:
        notes.append("no plotted series were found in vector form; plots embedded as images are checked only as images")
    flags += series_checks(series)
    return images, series, flags, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="folder for the report and crops")
    parser.add_argument("--json", action="store_true", help="also write integrity_screen.json")
    args = parser.parse_args()
    images, series, flags, notes = screen(args.pdf, args.out)
    (args.out / "integrity_screen.md").write_text(report(args.pdf, images, series, flags, notes), encoding="utf-8")
    if args.json:
        (args.out / "integrity_screen.json").write_text(json.dumps(
            {"paper": args.pdf.name, "images": len(images), "series": len(series), "notes": notes, "flags": flags},
            indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(images)} images, {len(series)} plotted series, {len(flags)} flag(s); report in {args.out / 'integrity_screen.md'}")


if __name__ == "__main__":
    main()
