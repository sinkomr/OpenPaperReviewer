# Phase 5: Methods deep-dive

## Topic 1: Making and verifying the cuts

**What the paper does.** AFM tip under raised load (p. 18); AFM and SEM on cut s3-B (Figs. S6, S7), a test flake (Fig. S8), an optical and AFM image of s3-A (Fig. S3).

**What standard practice requires.** Topography across each cut that carries a result, or an electrical isolation test (logic).

**Assessment.** Sound for s3-B: the profile into bare substrate and the SEM image are direct. Gap: no depth data for s2, s4 or s3-A. Loading force, tip, environment and air-exposure time are not given. Table S2 lists 10 nm for s3-A against about 0.1 µm in Fig. S3d.

**Claims affected.** C-01, F-03, G-01, E-05.

**What would close it.** Line profiles across all six cuts; process parameters.

## Topic 2: Geometry of the perturbation

**What the paper does.** Slits starting at one edge and stopping short of the other (Figs. 2d, 3b, S2a); lengths and widths in Table S2.

**What standard practice requires.** Channel width and remaining passage stated, so the reader can judge how far opposite edges are brought together [C-001].

**Assessment.** Gap. A slit that leaves a passage of micrometres deforms the boundary; chiral-edge theory predicts no change in any of the measured ratios, and no competing model that predicts a change for the transport in the Chern state is put forward apart from edge-edge coupling, which is not approached. The test is real but mild.

**Claims affected.** C-03, G-01, G-02.

**What would close it.** Stated passage widths; a series of slit depths approaching the opposite edge until quantization fails.

## Topic 3: Transport calibration and uncertainty

**What the paper does.** 100 nA, 13.333 Hz, SR830 lock-in (p. 18). No uncertainties, no statement of how current is sourced or measured, no lead or series resistance.

**What standard practice requires.** An uncertainty and a calibration for values quoted to three digits; precision QAH work uses a current comparator [C-010].

**Assessment.** Gap. Every two-terminal plateau (0.996, 0.987, 0.986, 0.980 h/e²) lies below h/e², although contact and wire resistance add in series. The shortfall (0.4-2%, about 100-520 Ω) shows a systematic offset, or parallel conduction, of at least that size. It does not affect the qualitative quantization but limits every comparison at the percent level, including Table S1's "accuracy".

**Claims affected.** D-03, E-01, E-03, F-02.

**What would close it.** Measured current; a reference resistor near 25.8 kΩ in the same circuit; uncertainties.

## Topic 4: Before/after control and gate condition

**What the paper does.** One device (s3), one two-terminal pair, before at 33 V and after at 12 V (Fig. 3). s2 and s4 have no before data.

**What standard practice requires.** The same measurements before and after at a matched carrier density, set by gate sweeps.

**Assessment.** Gap. The before/after comparison exists, which is a strength, but it is two-terminal only and no gate sweeps are shown. Both traces dip to about 0.4 h/e² near ±4.5 T, unexplained; a value that far below h/e² shows that, outside the quantized range, the two-terminal reading can be lowered by something other than one chiral channel; the dip is unchanged by cutting.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Rxx, Ryx, three-terminal and Vg sweeps before and after on one device; explanation or raw in-phase/out-of-phase data for the dip.

## Topic 5: Multi-terminal consistency with Landauer-Büttiker theory

**What the paper does.** Table I and Appendix A; four-, two-, three-terminal and nonlocal data on several devices.

**What standard practice requires.** Agreement across configurations and both field directions.

**Assessment.** Sound. All 45 entries of Table I recompute correctly, and the measured configurations follow the predicted signs and zeros, with both sweep directions shown. Table S1 leaves out s4 and nonlocal data.

**Claims affected.** F-01, F-02, D-01 to D-07.

**What would close it.** Complete Table S1.

## Topic 6: Samples, consistency and availability

**What the paper does.** s1 (5 SL, uncut), s2 (layer number not stated; 8.6 nm), s3 (6 SL), s4 (5 SL), test flake f1. Data on request only.

**What standard practice requires.** Same conditions wherever a sample appears; number of devices attempted; data deposited.

**Assessment.** Gap, minor. Fig. S1 (s1) is labelled Vbg = 1.5 V while Fig. 1 uses 1 V. The number of devices cut and the yield are not stated. Fig. 3e,f reference lines are below h/e². Data are available only on request.

**Claims affected.** B-04, E-04.

**What would close it.** Deposit of raw R(B) data; statement of yield; corrected labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability in usable form | departs | Topic 6 |
| P-2 | Uncertainty and calibration stated | departs | Topic 3 |
| P-3 | Control where effect differs | departs | Topic 4; E-03 |
| P-4 | Alternatives tested by measurement | departs | Topics 1, 2; F-03 |
| P-5 | Processing steps stated | not enough detail to tell | no symmetrisation or series correction mentioned; Topic 3 |
| P-6 | Evidence for first and extreme | departs | G-02 |
| P-7 | Conclusions matched to results | departs | G-01, G-02, F-02 |
| P-8 | Values beyond physical limits | departs | Topics 3, 4 |
| P-9 | Same values everywhere | departs | E-05; Topic 6; F-02 |
| P-10 | Figures show what captions say | departs | E-04 |
| P-11 | Device count and selection | departs | Topic 6 |
| P-12 | Cut geometry against channel width | departs | Topic 2 |
| P-13 | Two-terminal floor and current check | departs | Topic 3 |
| P-14 | Matched gate condition | departs | Topic 4 |
| P-15 | Severing shown on measured cuts | departs | Topic 1 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later re-judged A-02; see 07_verification.md.)
