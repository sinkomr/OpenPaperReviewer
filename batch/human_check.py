#!/usr/bin/env python3
"""Build a quick human-check page for the Critical and Major issues of a batch run.

For every review folder under --reviews, it collects the paper's abstract (from the
arXiv API), the review's plain-language summary, and each issue in section 3 of
06_synthesis.md with the claims it names (verbatim text, location, verdict, the
reviewer's summary and full scrutiny entry). Figures and tables the issue mentions
are cropped out of the paper PDF by finding their captions.

Output goes to --out: index.html, data.json and figs/. The figures are cut from the
papers, so keep --out outside the repository, like the PDFs themselves.

    python3 batch/human_check.py --reviews opr-runs/run-2026-12/reviews \
        --pdfs /path/to/pdfs --out /path/to/human-check
"""
import argparse
import html
import json
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ISSUE_RE = re.compile(r"^#{3,5}\s*(I-\d+)\s*[:.]\s*(.*)$")
CLAIM_RE = re.compile(r"\b([A-Z]{1,2}-\d{2,3})\b")
# "Fig. 2c", "Figs. 5c, d", "Figs. 8b and 9c", "Figure 3", "FIG. 4", "Table I", "Table 2"
FIGREF_RE = re.compile(
    r"\b(Figs?\.|Figures?|FIGS?\.)\s*((?:S?\d+[a-z]?(?:\([a-z]\))?(?:\s*(?:,|and|&|-|–|to)\s*)?)+)")
TABREF_RE = re.compile(r"\bTables?\s+((?:S?[IVX]+|S?\d+)(?:\s*(?:,|and|-)\s*(?:S?[IVX]+|S?\d+))*)")
CAPTION_RE = re.compile(r"^(FIG\.?|Fig\.?|Figure|FIGURE|TABLE|Table)\s*(S?\d+|S?[IVX]+)\s*([.:|]|$|\s)")


def section(text, start_pat, stop_pat):
    out, on = [], False
    for line in text.splitlines():
        if re.match(start_pat, line):
            on = True
            continue
        if on and re.match(stop_pat, line):
            break
        if on:
            out.append(line)
    return "\n".join(out).strip()


def parse_synthesis(path):
    text = path.read_text()
    title = re.search(r'^# Review of "(.*)"', text, re.M)
    summ = section(text, r"^## 1\.", r"^## ")
    plain = re.search(r"\*\*In plain language\.\*\*\s*(.*?)(?:\n\n|$)", summ, re.S)
    issues, sev, cur = [], None, None
    for line in section(text, r"^## 3\.", r"^## [^3]").splitlines():
        if re.match(r"^###\s*3\.1", line):
            sev = "Critical"
            continue
        if re.match(r"^###\s*3\.2", line):
            sev = "Major"
            continue
        m = ISSUE_RE.match(line)
        if m:
            cur = {"id": m.group(1), "title": m.group(2).strip(), "severity": sev, "body": ""}
            issues.append(cur)
        elif cur is not None:
            cur["body"] += line + "\n"
    for i in issues:
        i["body"] = i["body"].strip()
        i["claims"] = list(dict.fromkeys(CLAIM_RE.findall(i["title"])))
    return {
        "title": title.group(1) if title else path.parent.name,
        "plain": plain.group(1).strip() if plain else "",
        "summary": re.sub(r"\*\*In plain language\.\*\*.*", "", summ, flags=re.S).strip(),
        "issues": issues,
    }


def scrutiny_entries(folder):
    out = {}
    for f in sorted((folder / "03_scrutiny").glob("*.md")):
        parts = re.split(r"^### ", f.read_text(), flags=re.M)
        for p in parts[1:]:
            m = re.match(r"([A-Z]{1,2}-\d{2,3})\b", p)
            if m:
                out[m.group(1)] = "### " + p.strip()
    return out


def fetch_abstracts(ids):
    out = {}
    for k in range(0, len(ids), 20):
        chunk = ids[k:k + 20]
        url = "https://export.arxiv.org/api/query?max_results=50&id_list=" + ",".join(chunk)
        for attempt in range(4):
            try:
                with urllib.request.urlopen(url, timeout=90) as r:
                    root = ET.fromstring(r.read())
                break
            except Exception as e:  # network hiccups: back off and retry
                print("arXiv API:", e, file=sys.stderr)
                time.sleep(5 * 2 ** attempt)
        else:
            continue
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for e in root.findall("a:entry", ns):
            aid = e.find("a:id", ns).text.rsplit("/abs/", 1)[-1]
            base = re.sub(r"v\d+$", "", aid)
            out[base] = {
                "abstract": " ".join(e.find("a:summary", ns).text.split()),
                "authors": [a.find("a:name", ns).text for a in e.findall("a:author", ns)],
                "published": e.find("a:published", ns).text[:10],
            }
        time.sleep(3)
    return out


def figure_refs(text):
    """Return ordered figure/table keys such as ('fig', '2') or ('tab', 'I')."""
    keys = []
    for m in FIGREF_RE.finditer(text):
        for n in re.findall(r"S?\d+", m.group(2)):
            keys.append(("fig", n))
    for m in TABREF_RE.finditer(text):
        for n in re.findall(r"S?[IVX]+|S?\d+", m.group(1)):
            keys.append(("tab", n))
    return list(dict.fromkeys(keys))


class Cropper:
    """Find figure and table captions in a PDF and crop the object beside each."""

    def __init__(self, pdf_path):
        import pdfplumber
        self.pdf = pdfplumber.open(pdf_path)
        self.cands = {}
        for pno, page in enumerate(self.pdf.pages):
            for line in self._lines(page):
                m = CAPTION_RE.match(line["text"])
                if not m:
                    continue
                kind = "tab" if m.group(1).lower().startswith("tab") else "fig"
                self.cands.setdefault((kind, m.group(2)), []).append((pno, line))

    @staticmethod
    def _lines(page):
        """Group words into lines. Sub- and superscripts join the line they sit in."""
        words = page.extract_words(keep_blank_chars=False, extra_attrs=["size"])
        words.sort(key=lambda w: (round(w["top"]), w["x0"]))
        lines = []
        for w in words:
            mid = (w["top"] + w["bottom"]) / 2
            for ln in reversed(lines[-6:]):
                h = ln["bottom"] - ln["top"]
                near = w["x0"] <= ln["x1"] + 12 and w["x1"] >= ln["x0"] - 12
                if ln["top"] - 0.2 * h <= mid <= ln["bottom"] + 0.2 * h and near:
                    ln["words"].append(w)
                    ln["x0"], ln["x1"] = min(ln["x0"], w["x0"]), max(ln["x1"], w["x1"])
                    break
            else:
                lines.append({"words": [w], "x0": w["x0"], "x1": w["x1"], "top": w["top"], "bottom": w["bottom"]})
        for ln in lines:
            ws = sorted(ln["words"], key=lambda w: w["x0"])
            ln["text"] = " ".join(w["text"] for w in ws)
            sizes = sorted(w["size"] for w in ws)
            ln["size"] = sizes[len(sizes) // 2]
            ln["bottom"] = max(w["bottom"] for w in ws)
        return sorted(lines, key=lambda l: l["top"])

    @staticmethod
    def _graphics(page):
        W, H = page.width, page.height
        boxes = []
        for o in page.images + page.curves + page.rects + page.lines:
            x0, x1, t, b = o["x0"], o["x1"], o["top"], o["bottom"]
            if (x1 - x0) > 0.95 * W and (b - t) > 0.9 * H:
                continue  # page background
            if b < 0.06 * H or t > 0.95 * H:
                continue  # header and footer rules
            boxes.append((max(0, x0), max(0, t), min(W, x1), min(H, b)))
        return boxes

    def _caption_extent(self, page, cap):
        lines = [l for l in self._lines(page) if l["top"] >= cap["top"] - 1]
        lines.sort(key=lambda l: l["top"])
        bottom, x0, x1 = cap["bottom"], cap["x0"], cap["x1"]
        width = cap["x1"] - cap["x0"]
        h = cap["bottom"] - cap["top"]
        prev_x1 = cap["x1"]
        for l in lines[1:40]:
            overlap = min(l["x1"], cap["x0"] + max(width, 200)) - max(l["x0"], cap["x0"] - 5)
            if overlap <= 0:
                continue
            if l["top"] - bottom > 1.9 * h:
                break
            if l["size"] > cap["size"] + 0.6 and len(l["text"]) > 20:
                break  # larger type: body text resumes
            if prev_x1 < x1 - 30 and len(l["text"]) > 20:
                break  # the previous line ended the caption paragraph
            bottom = max(bottom, l["bottom"])
            x0, x1 = min(x0, l["x0"]), max(x1, l["x1"])
            prev_x1 = l["x1"]
        return x0, cap["top"], x1, bottom

    def _region(self, pno, cap):
        page = self.pdf.pages[pno]
        W = page.width
        cx0, ct, cx1, cb = self._caption_extent(page, cap)
        if cx1 <= W / 2 + 20:
            col = (0, W / 2 + 4)  # left column
        elif cx0 >= W / 2 - 20:
            col = (W / 2 - 4, W)  # right column
        else:
            col = (0, W)  # crosses the centre: full width
        g = [b for b in self._graphics(page) if b[2] > col[0] and b[0] < col[1]]

        def grow(boxes, above):
            boxes = sorted(boxes, key=lambda b: -b[3] if above else b[1])
            reg = None
            for b in boxes:
                if reg is None:
                    if (ct - b[3] if above else b[1] - cb) > 60:
                        break
                    reg = list(b)
                    continue
                gap = (reg[1] - b[3]) if above else (b[1] - reg[3])
                if gap > 30:
                    break
                reg = [min(reg[0], b[0]), min(reg[1], b[1]), max(reg[2], b[2]), max(reg[3], b[3])]
            return reg

        above = grow([b for b in g if b[3] <= ct + 2], True)
        below = grow([b for b in g if b[1] >= cb - 2], False)
        area = lambda r: 0 if r is None else (r[2] - r[0]) * (r[3] - r[1])
        reg, where = (above, "above") if area(above) >= area(below) else (below, "below")
        if reg is None or area(reg) < 3000:
            return None, 0
        pad = 16
        x0 = max(col[0], min(reg[0], cx0) - pad)
        x1 = min(col[1], max(reg[2], cx1) + pad)
        top = max(0, (reg[1] if where == "above" else ct) - pad)
        bot = min(page.height, (cb if where == "above" else reg[3]) + pad)
        return (x0, top, x1, bot), area(reg)

    def crop(self, key, out_path):
        best = None
        for pno, cap in self.cands.get(key, []):
            bbox, score = self._region(pno, cap)
            if bbox and (best is None or score > best[2]):
                best = (pno, bbox, score)
        if best is None:
            # caption found but no graphics beside it (e.g. figures at the end): give the page
            if key in self.cands:
                pno = self.cands[key][0][0]
                img = self.pdf.pages[pno].to_image(resolution=110).original
                img.convert("RGB").save(out_path, "JPEG", quality=82)
                return {"page": pno + 1, "whole_page": True}
            return None
        pno, bbox, _ = best
        img = self.pdf.pages[pno].crop(bbox).to_image(resolution=150).original.convert("RGB")
        img.save(out_path, "JPEG", quality=80)
        return {"page": pno + 1, "whole_page": False}


INLINE = [
    (re.compile(r"\*\*(.+?)\*\*"), r"<strong>\1</strong>"),
    (re.compile(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])"), r"<em>\1</em>"),
    (re.compile(r"`([^`]+)`"), r"<code>\1</code>"),
]


def md(text):
    """Small Markdown subset used by the reviews: paragraphs, bullets, bold, italics, code."""
    out, para, items = [], [], []

    def inline(s):
        s = html.escape(s, quote=False)
        for pat, rep in INLINE:
            s = pat.sub(rep, s)
        return s

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()
        if items:
            out.append("<ul>" + "".join("<li>" + inline(i) + "</li>" for i in items) + "</ul>")
            items.clear()

    for line in text.splitlines():
        s = line.strip()
        if not s:
            flush()
        elif re.match(r"^#{1,6}\s", s):
            flush()
            out.append("<h5>" + inline(re.sub(r"^#+\s*", "", s)) + "</h5>")
        elif re.match(r"^[-*]\s", s):
            if para:
                flush()
            items.append(s[2:])
        elif items and line.startswith("  "):
            items[-1] += " " + s
        else:
            if items:
                flush()
            para.append(s)
    flush()
    return "".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--reviews", required=True, type=Path)
    ap.add_argument("--pdfs", required=True, type=Path, help="folder of <id><version>.pdf files")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--manifest", type=Path, help="manifest.tsv, for run id and stratum")
    args = ap.parse_args()
    (args.out / "figs").mkdir(parents=True, exist_ok=True)

    meta = {}
    if args.manifest and args.manifest.exists():
        rows = [l.split("\t") for l in args.manifest.read_text().splitlines()]
        hdr = rows[0]
        for r in rows[1:]:
            d = dict(zip(hdr, r))
            meta[d["arxiv_id"] + d["version"]] = d

    folders = sorted(p.parent for p in args.reviews.glob("*/*/*/06_synthesis.md"))
    papers = []
    for f in folders:
        aid = f.parts[-3].replace("arxiv-", "")
        ver = f.parts[-2]
        papers.append((aid, ver, f))
    abstracts = fetch_abstracts([a for a, _, _ in papers])

    data = []
    for aid, ver, f in papers:
        syn = parse_synthesis(f / "06_synthesis.md")
        if not syn["issues"]:
            continue
        claims = {c["id"]: c for c in json.loads((f / "claims.json").read_text())["claims"]}
        scr = scrutiny_entries(f)
        pdf = args.pdfs / f"{aid}{ver}.pdf"
        cropper = Cropper(pdf) if pdf.exists() else None
        figcache = {}
        issues = []
        for i in syn["issues"]:
            cl = []
            reftext = i["title"] + "\n" + i["body"]
            for cid in i["claims"]:
                c = claims.get(cid)
                if not c:
                    continue
                reftext += "\n" + c.get("location", "") + "\n" + " ".join(c.get("basis", []))
                cl.append({
                    "id": cid, "text": c.get("text", ""), "location": c.get("location", ""),
                    "verdict": c.get("verdict", ""), "severity": c.get("severity", ""),
                    "summary": c.get("summary", ""), "headline": c.get("headline", False),
                    "scrutiny_html": md(scr.get(cid, "")),
                })
            figs = []
            for key in figure_refs(reftext)[:6]:
                if key not in figcache:
                    name = f"{aid}{ver}-{key[0]}{key[1]}.jpg"
                    res = cropper.crop(key, args.out / "figs" / name) if cropper else None
                    figcache[key] = dict(res, file="figs/" + name) if res else None
                label = ("Fig. " if key[0] == "fig" else "Table ") + key[1]
                figs.append({"label": label, **(figcache[key] or {"missing": True})})
            issues.append({"id": i["id"], "title": i["title"], "severity": i["severity"],
                           "body_html": md(i["body"]), "claims": cl, "figs": figs})
        ab = abstracts.get(aid, {})
        m = meta.get(aid + ver, {})
        data.append({
            "arxiv": aid, "version": ver, "title": syn["title"], "abstract": ab.get("abstract", ""),
            "authors": ab.get("authors", []), "published": ab.get("published", ""),
            "plain_html": md(syn["plain"]), "run_id": m.get("run_id", ""),
            "stratum": m.get("stratum", ""), "review": str(f), "issues": issues,
        })
        print(f"{aid}{ver}: {len(issues)} issues, "
              f"{sum(1 for v in figcache.values() if v)} of {len(figcache)} figures found", file=sys.stderr)

    data.sort(key=lambda p: (-sum(i["severity"] == "Critical" for i in p["issues"]), -len(p["issues"])))
    (args.out / "data.json").write_text(json.dumps(data, indent=1))
    print(f"wrote {args.out / 'data.json'}: {len(data)} papers, "
          f"{sum(len(p['issues']) for p in data)} issues", file=sys.stderr)


if __name__ == "__main__":
    main()
