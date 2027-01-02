# Phase 5: Methods

## Topic 1: Collision model and projections
**What the paper does.** Eq. (1), Fig. 1, and a projection to 4000 pixels per octave (p.2, p.7).
**What standard practice requires.** The σ in a collision formula must be the quantity the formula was derived for [C-001].
**Assessment.** Gap: σ is defined as single-resonator scatter while the arguments assume a spacing width (factor √2).
**Claims affected.** A-01, A-02, C-09.
**What would close it.** Use 2σ in the error-function arguments and recompute Fig. 1 and the projection.

## Topic 2: Resonator identification, trimming and scatter analysis
**What the paper does.** Optical line-scan mapping, order-preserving target comb, fitted length–frequency relation, electron-beam re-patterning; scatter before after quadratic detrending, none after (p.4–7).
**What standard practice requires.** The same collision criterion before and after and a stated estimator for each width [C-002].
**Assessment.** Sound for mapping, trimming, yield and overall scatter: reproduced from the deposited mapping file. Gap: σlim uses a peak FWHM, not the stated standard deviation; the after-trimming mean offset of −8.4e-4 is not stated.
**Claims affected.** C-02, C-04, C-08, C-09.
**What would close it.** Report std(λ) beside the peak width, and the offset.

## Topic 3: Quality factor and noise after trimming
**What the paper does.** Population Ql before and after; noise spectra of small detector sets, described in one sentence, no figure (p.7).
**What standard practice requires.** Show the spectra, state chip, detectors, readout power and temperature [C-002].
**Assessment.** Q: values reproduced, fitted subset (601 and 823) unstated. Noise: not shown, and the deposited script reads files recorded on a different chip from device A.
**Claims affected.** C-10, C-11.
**What would close it.** Noise spectra of device A detectors before and after, or an explicit statement that a separately trimmed chip was used.

## Topic 4: Pixel-pitch control experiment
**What the paper does.** Compares one dense chip (B) with one sparse chip (C) from the same wafer (p.4, p.7).
**What standard practice requires.** Vary one thing at a time, or list what else varies, and replicate.
**Assessment.** A useful and direct control whose main result survives subsampling B; gaps: one pair, resonator count, spacing and metal layout also differ, and the frequency-trend slopes differ.
**Claims affected.** D-01 to D-04, D-10, E-01.
**What would close it.** Further chip pairs; fixed resonator count at two pitches.

## Topic 5: Presentation of axes and traces
**What the paper does.** Fig. 1 top axis "σ × Ql (MHz)", Fig. 4c–e "λ × Ql (MHz)"; Fig. 4a,b after-trimming trace drawn about 35 dB low.
**What standard practice requires.** Correct units and a stated display offset.
**Assessment.** Gap: the products are numbers of linewidths, not MHz; λmin = 4dF should be 4/Ql. The deposited yield.py subtracts 35 dB from the after-trimming trace and the caption does not say so.
**Claims affected.** None.
**What would close it.** Relabel the axes and state the offset.

## Topic 6: Data and code
**What the paper does.** Zenodo record with code and raw data (p.9) [C-007].
**What standard practice requires.** Data and code that map onto the figures.
**Assessment.** Largely sound and valuable; the noise folder is labelled "device D", which the paper does not define.
**Claims affected.** C-11, E-04.
**What would close it.** Describe device D in the paper or repository.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | complies | E-04, Topic 6 |
| P-2 | Uncertainties and derivations | departs | C-04, C-08 |
| P-3 | Control for pitch effect | complies | D-02, Topic 4 |
| P-4 | Alternatives for spatial patterns | departs | D-07 to D-09 |
| P-5 | Analysis steps stated | departs | C-08 |
| P-6 | Robustness to processing choices | complies | C-02, C-04 |
| P-7 | Conclusions matched to results | departs | C-11, E-03 |
| P-8 | Internal consistency of values | departs | C-03, B-03, D-10 |
| P-9 | Numbers recomputable | departs | C-08, D-10 |
| P-10 | Sample numbers and exclusions | departs | C-10, C-11 |
| P-11 | Meaning of σ in the model | departs | A-01 |
| P-12 | Same criterion before and after | complies | C-02 |
| P-13 | Q and noise on trimmed array | departs | C-11 |

## Effect on verdicts
No verdict changed.
