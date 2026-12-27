# Phase 5: Methods deep-dive

## Topic 1: Circular polarimetry with two diagonal analyzers

**What the paper does.** Records the pellet with the analyzer at ±45° in separate runs at 10 K, references each to its own zero field, reconstructs Ex, Ey and E± (S6.2), and bounds the analyzer-angle factor by the zero-field sum (S6.3).

**What standard practice requires.** A calibrated polarimeter with stated accuracy [C-009]; for magneto-optics, commonly a field reversal (unverified judgement).

**Assessment.** Sound for establishing a large resonant dichroism; gap for quantifying a dark channel at the few-percent level: run-to-run structure of about 0.2 cm⁻¹ remains, no field reversal or repeat runs are reported, and analyzer extinction and detector cross-polarization are not stated.

**Claims affected.** C-04, C-01.

**What would close it.** Interleaved ±45° scans at each field, both field polarities, and a paramagnetic reference at the same settings.

## Topic 2: Referencing, apodization and fit bias

**What the paper does.** References to zero field of the pellet, applies a σt = 10 ps Gaussian window, and passes calculated spectra through the same chain (S6.1).

**What standard practice requires.** Every step stated and tested for robustness.

**Assessment.** Sound. The processing is fully described, the fit bias (about −4 GHz) is quantified by injection, and line shape and width choices are varied. The 2.67 K spectrum is referenced to 1.5 K, with its effect given (up to 4.4 GHz in the gap). The window limits resolution to 37.5 GHz, close to the 40 GHz linewidth, so widths are not measured.

**Claims affected.** A-03, D-08.

**What would close it.** Longer time traces with echo removal.

## Topic 3: Uncertainties and replication

**What the paper does.** Error bars from noise and fit-window spread; one pellet, one pair of circular runs; line strength differs between runs by 19-26% (S6.3).

**What standard practice requires.** Systematic uncertainty carried into headline numbers.

**Assessment.** Gap: the dark-channel systematic is stated in the text but not carried into the abstract's factor of 20; Fig. 2d error bars (about ±0.01) are much smaller than the point scatter (about ±0.07). Line-position systematics are handled well.

**Claims affected.** C-04, C-03, D-05.

**What would close it.** Repeated runs and quoting the dark fraction with its systematic.

## Topic 4: Spin-wave model and its validation

**What the paper does.** Three-sublattice rigid-chain model; uniform in-plane field for tilted grains; ground-state degeneracy handled by three choices; m(T) = (1 − T/TN)^1/4 (S4, S5).

**What standard practice requires.** A model checked for every orientation it is applied to, and compared with all the data.

**Assessment.** For circular locking: sound, confirmed here by a full-helix classical calculation (D-01, D-02). For line positions and the gap: gap; needs g = 2.26, misses field sweeps by 7-15 GHz at 4-4.5 T (the paper says so), and uses β = 1/4 where the cited neutron work reports 0.358 [C-007] (about 3 GHz effect by Table S2).

**Claims affected.** D-05, D-08, D-09.

**What would close it.** A full-helix model fitted jointly to all sweeps, including a field-dependent TN.

## Topic 5: Sample characterization

**What the paper does.** Single-crystal XRD of the growth, powder XRD with Rietveld fit before pressing; 10-50 µm particles.

**What standard practice requires.** Phase identity and, where orientation averaging matters, texture.

**Assessment.** Sound for phase purity. Pellet texture and handedness ratio are not measured; the conclusions do not depend on the latter, and pressed-needle texture makes the grain-axis test more stringent.

**Claims affected.** A-01, C-05.

**What would close it.** A pole figure of the pellet.

## Topic 6: Availability

**What the paper does.** "Data will be made available on request." No code deposit; analysis code written with an AI tool is mentioned (p. 6).

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap: the headline dark-channel numbers cannot be re-derived by a reader.

**Claims affected.** C-04.

**What would close it.** A repository with raw time traces and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties include systematics | departs | C-04; Topic 3 |
| P-3 | calibration described | not enough detail to tell | E-02; Topic 1 |
| P-4 | null control region | complies | B-01, B-03 |
| P-5 | alternatives tested by measurement | complies | C-05, D-09 (partly) |
| P-6 | processing described and robust | complies | Topic 2 |
| P-7 | conclusions matched to results | departs | C-04, F-02 |
| P-8 | values consistent across paper | departs | C-04; g tensor: p. 4 has gab > gc, S1 uses gc = 2.14 > gab = 2.12 |
| P-9 | numbers recompute | complies | A-03, B-02, D-03, D-04 |
| P-10 | samples and repeats stated | departs | Topic 3 |
| P-11 | exclusions and scatter | departs | C-03; admission rule stated in S6.1 |
| P-12 | polarimeter calibration | not enough detail to tell | A-05; Topic 1 |
| P-13 | sense verified by field reversal | departs | C-01; Topic 1 |
| P-14 | compared with paramagnet | departs | F-02 |
| P-15 | model valid for all orientations | complies (review's own check) | D-01 |

## Effect on verdicts

No verdict changed.
