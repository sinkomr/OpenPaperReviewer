# Integrity screen: trial on the 133-paper batch

> The screen is now hibernated, in `hibernated/integrity-screen/`: a proper version has to run across many papers at once. See the README there.

Status: tool test, AI-run. No flag below has been judged by a person, and no flag says anything about how a figure came to look as it does. Labels: [data] counted from the screen's output, [calc] derived, [spec] judgement.

The screen was an optional addendum to the skill, implemented in `integrity_screen.py` (commit ac7fb52 and later; now in `hibernated/integrity-screen/`). It looks for images, image regions and plotted data that appear twice, and for curves that share their point-to-point noise.

## Summary

- [data] **Detection, synthetic PDFs:** all five planted problems were found, and the clean controls raised nothing (`tests/test_integrity_screen.py`):
  - a duplicated image, flipped;
  - an image region copied within an image;
  - a plotted curve copied and rescaled;
  - two curves sharing one noise trace;
  - a stretch of noise repeated inside one curve.
- [data] **Flags on the 133 real papers, final version:** 72 flags in 33 papers (25%):

  | Check | Flags |
  |---|---|
  | curves share their noise | 18 |
  | plotted data appear twice | 16 |
  | image appears twice | 11 |
  | image region appears twice | 10 |
  | a stretch of noise repeats inside one curve | 8 |
  | a plotted figure appears twice | 8 |
  | a figure's images appear twice | 1 |

  Image flags are in 12 papers and curve flags in 23 papers; 2 papers have both.
- [data] **Tuning history:** the first full run raised 256 flags in 58 papers. The fixes below removed whole classes of false alarm.
- [data] **Run time:** 3–190 s per paper on this container, most under a minute.
- [spec] **What the remaining flags are:** I read the descriptions of 17 flags in 4 papers (2612.02567, 2612.00399, 2612.04931, 2611.11781). Each is consistent with an ordinary explanation of the kind the addendum lists, though for some (two 2612.04931 curves in different panels at r = 0.98) the description alone does not settle it:
  - a main-text figure replotted in the supplement (page 4 to page 32 at one scale);
  - an inset that replots its main panel (same page, rescaled 2.4–2.7×);
  - two quantities derived from one measurement, plotted in two panels with the same x grid;
  - marker sets drawn twice in one plot box.

  I did not check these against the figures.
  The other flags are unread. A 25% flag rate is acceptable only because the reviewer is told to look for these explanations first; the screen finds candidates, it does not decide.

## False alarms found and fixed

| Cause | Fix | Effect |
|---|---|---|
| Text outlines, fills, frames and symbols read as curves | Keep only paths whose x moves one way (95% of steps), at least 20 × 3 pt | Removed most of the 2.6 million candidate pairs in the worst paper |
| Smooth or calculated curves | Require scatter above 2×10⁻³ of the curve's range and above the coordinate step, with lag-1 autocorrelation ≤ 0.2 | Calculated curves no longer share "noise" |
| Steps, peaks and kinks | Leave out residual points beyond 4 robust σ | Shared physics features no longer count as shared noise |
| Smooth curves stored on a coarse grid (rounding steps repeat exactly) | A curve whose four commonest step sizes cover 90% of its steps is not noise | Repeated-stretch flags 39 → 8 |
| Simulated curve families with a short shared oscillation | Residual autocorrelation above 0.5 at lags 2–10 marks an oscillation, not scatter | Shared-noise flags 23 → 18 |
| Whole figures replotted in the supplement | Three or more copies between one page pair become one flag, "a plotted figure appears twice" | One flag per figure instead of dozens |
| Icons, logos and colour bars | Whole-image matches only between photographs, confirmed by pixel correlation ≥ 0.95 | — |
| Stripes and 1-D profiles | Textured blocks must keep std ≥ 3 gray levels after row and column means are removed | — |
| Rendered graphics and masks | Fewer than 64 gray levels or pixel noise below 0.5 marks a graphic, not checked for regions | — |
| Lattice images (TEM, STM), fringes, moiré | Autocorrelation peak above 0.6 away from the central peak, or a dip and rise again at the period, marks a periodic image, not checked for regions | Image-region flags 147 → 10 over the tuning |

One attempted fix made things worse, and was reverted: masking the whole central autocorrelation peak let smooth images count as photographs, and raised image-region flags from 19 to 42. The mask is now never larger than ±16 px.

## Limits

- **Sensitivity on real papers is not measured.** Detection is shown only on synthetic PDFs. The next test is to plant known duplications in copies of real papers from the batch and count what the screen finds.
- [data] **Some real photographs lose the region check.** The lattice test moved 50 of 320 photographs (16%) to "periodic". Most were lattices, a rendered lattice diagram or plots embedded as raster images with repeated panels. One was a row of sample photographs, whose regular layout reads as periodic. Such images still get the whole-image check, and the addendum tells the reviewer to look at them by eye.
- **Vector plots only.** A plot embedded as an image is checked only as an image, so curve checks see none of its data.
- **No cross-paper checks, no table tests,** and nothing on data invented point by point or images retouched rather than copied.
- **The thresholds were tuned on this batch,** so the 25% flag rate is optimistic for new papers.

## Files

The per-paper reports and crops stay in the session scratchpad, because the crops reproduce parts of the papers. The script and its tests are in the repository; anyone can rerun it on the same arXiv PDFs:

```
python3 hibernated/integrity-screen/integrity_screen.py paper.pdf --out <working folder>
```
