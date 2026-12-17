"""Synthetic PDFs with known problems planted in them, for testing integrity_screen.py.

Each builder returns the path of a PDF and the flags the screen should raise. The PDFs
are written directly (no plotting library), with vector polylines for plotted data and
grayscale image objects for figures.
"""
import zlib
from pathlib import Path

import numpy as np


def _pdf(path: Path, pages):
    """pages: list of (content_stream_bytes, {image_name: uint8 array})."""
    objects = []

    def add(body: bytes) -> int:
        objects.append(body)
        return len(objects)

    page_ids = []
    pages_id = None
    kids_placeholder = add(b"")  # replaced with the Pages object
    pages_id = kids_placeholder
    for content, images in pages:
        xobjects = {}
        for name, array in images.items():
            height, width = array.shape
            data = zlib.compress(array.astype(np.uint8).tobytes())
            header = (f"<< /Type /XObject /Subtype /Image /Width {width} /Height {height} "
                      f"/ColorSpace /DeviceGray /BitsPerComponent 8 /Filter /FlateDecode /Length {len(data)} >>").encode()
            xobjects[name] = add(header + b"\nstream\n" + data + b"\nendstream")
        stream = zlib.compress(content)
        content_id = add(f"<< /Length {len(stream)} /Filter /FlateDecode >>".encode() + b"\nstream\n" + stream + b"\nendstream")
        resources = " ".join(f"/{name} {oid} 0 R" for name, oid in xobjects.items())
        page_ids.append(add(f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 612 792] "
                            f"/Resources << /XObject << {resources} >> >> /Contents {content_id} 0 R >>".encode()))
    objects[pages_id - 1] = f"<< /Type /Pages /Kids [{' '.join(f'{p} 0 R' for p in page_ids)}] /Count {len(page_ids)} >>".encode()
    catalog = add(f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode())
    out = bytearray(b"%PDF-1.5\n")
    offsets = []
    for n, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out += f"{n} 0 obj\n".encode() + body + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    out += b"".join(f"{offset:010d} 00000 n \n".encode() for offset in offsets)
    out += f"trailer\n<< /Size {len(objects) + 1} /Root {catalog} 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    path.write_bytes(bytes(out))
    return path


def _polyline(points, rgb=(0, 0, 0)):
    first, *rest = points
    ops = [f"{rgb[0]} {rgb[1]} {rgb[2]} RG 0.5 w", f"{first[0]:.3f} {first[1]:.3f} m"]
    ops += [f"{x:.3f} {y:.3f} l" for x, y in rest]
    ops.append("S")
    return "\n".join(ops)


def _image(name, x, y, w, h):
    return f"q {w} 0 0 {h} {x} {y} cm /{name} Do Q"


def texture(rng, size=200):
    """A grainy, micrograph-like image: smoothed noise with sharp grains."""
    noise = rng.normal(0, 1, (size, size))
    kernel = np.outer(np.hanning(7), np.hanning(7))
    kernel /= kernel.sum()
    padded = np.pad(noise, 3, mode="wrap")
    smooth = sum(kernel[i, j] * padded[i:i + size, j:j + size] for i in range(7) for j in range(7))
    image = 128 + 40 * smooth / smooth.std() + 12 * rng.normal(0, 1, (size, size))
    return np.clip(image, 0, 255)


def plotted_case(path: Path, seed=1):
    """One page of curves: a rescaled copy, shared noise, a repeated stretch, and controls."""
    rng = np.random.default_rng(seed)
    n = 120
    x = np.linspace(80, 280, n)
    trend = 0.4 * (x - 80)
    noise_a = rng.normal(0, 3, n)
    a = list(zip(x, 400 + trend + noise_a))
    copy = list(zip(x * 0.8 + 330, 300 + 0.6 * (trend + noise_a)))
    shared = list(zip(x, 200 + 30 * np.sin((x - 80) / 40) + noise_a))
    noise_r = rng.normal(0, 3, n)
    noise_r[70:90] = noise_r[20:40]
    repeated = list(zip(x + 300, 600 + 0.2 * (x - 80) + noise_r))
    control_1 = list(zip(x, 100 + 0.1 * (x - 80) + rng.normal(0, 3, n)))
    control_2 = list(zip(x + 300, 100 + 0.1 * (x - 80) + rng.normal(0, 3, n)))
    content = "\n".join(_polyline(p) for p in (a, copy, shared, repeated, control_1, control_2)).encode()
    _pdf(path, [(content, {})])
    expected = {"plotted data appear twice": 1, "curves share their noise": 1,
                "a stretch of noise repeats inside one curve": 1}
    return path, expected


def image_case(path: Path, seed=2):
    """Two pages of figures: a flipped duplicate, a copy-moved region, and a control."""
    rng = np.random.default_rng(seed)
    first = texture(rng)
    flipped = first[:, ::-1].copy()
    moved = texture(rng)
    moved[120:180, 120:180] = moved[20:80, 30:90]
    control = texture(rng)
    page_1 = ("\n".join([_image("Im1", 50, 450, 200, 200), _image("Im2", 330, 450, 200, 200)]).encode(),
              {"Im1": first, "Im2": control})
    page_2 = ("\n".join([_image("Im3", 50, 450, 200, 200), _image("Im4", 330, 450, 200, 200)]).encode(),
              {"Im3": flipped, "Im4": moved})
    _pdf(path, [page_1, page_2])
    expected = {"image appears twice": 1, "image region appears twice": 1}
    return path, expected


def clean_case(path: Path, seed=3):
    """Independent curves and images only: the screen should raise nothing."""
    rng = np.random.default_rng(seed)
    n = 120
    x = np.linspace(80, 280, n)
    curves = [list(zip(x + dx, y0 + 0.3 * (x - 80) + rng.normal(0, 3, n))) for dx, y0 in ((0, 100), (300, 100), (0, 400), (300, 400))]
    content = "\n".join(_polyline(c) for c in curves).encode()
    images = {"Im1": texture(rng), "Im2": texture(rng)}
    page_2 = ("\n".join([_image("Im1", 50, 450, 200, 200), _image("Im2", 330, 450, 200, 200)]).encode(), images)
    _pdf(path, [(content, {}), page_2])
    return path, {}
