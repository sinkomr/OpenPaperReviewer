# Phase 5: Methods

## Topic 1: SQUID magnetometry and background

**What the paper does.** ZFC/FC from 2 to 400 K and loops to 70 kOe on flakes (p. 20); moments normalized with an area-mass estimate from the supplement (p. 13).

**What standard practice requires.** At small signals, blank substrate and holder measurements and protection against ferromagnetic contamination [C-001].

**Assessment.** Gap. No sample mass, blank, substrate subtraction or handling is described, and it is not said whether flakes stayed on SiO2/Si. From Fig. 4d and 4f at 2000 Oe and 300 K, this review estimates 1 µB/f.u. ≈ 8.5e-5 emu, a specimen of about 1-2 µg (using M = 94.9 g/mol from Fig. 2h ratios). The reading of 4f between its two branches makes this good to a factor of about two. For scale, taking a silicon mass susceptibility of -1.1e-7 emu g⁻¹ Oe⁻¹ (recalled handbook value, not checked here):

| Si carried with sample | Si moment at 5000 Oe | Si moment at 70 kOe |
|---|---|---|
| 1 mg | -5.6e-7 emu | -7.8e-6 emu |
| 5 mg | -2.8e-6 emu | -3.9e-5 emu |
| 10 mg | -5.6e-6 emu | -7.8e-5 emu |
| 20 mg | -1.1e-5 emu | -1.6e-4 emu |
| 50 mg | -2.8e-5 emu | -3.9e-4 emu |

The reported sample moments are about 1.2e-5 emu at 5000 Oe (Fig. 4d) and about 1.4e-4 emu at 70 kOe and 3 K. If the flakes were measured on their substrate (a chip a few mm on a side weighs a few tens of mg), the diamagnetic background is of the order of the signal, and its error enters M(T) and the high-field moments. Being linear in field, it cannot by itself produce remanence or coercivity. Sensitivity: the comparison scales linearly with chip mass and disappears if the flakes were removed; it does not show that a subtraction was wrong.

**Claims affected.** E-01, E-03, E-04, E-07, G-01.

**What would close it.** Raw moments, sample mass with uncertainty, and a blank substrate from the same furnace run.

## Topic 2: Consistency between M(T), M(H) and NV

**What the paper does.** Fig. 4d (M/H), 4e-f (loops), NV maps, and a comparison in µB/f.u. (p. 13).

**What standard practice requires.** The same specimen gives compatible moments at the same field and temperature, or the history is stated.

**Assessment.** Gap. At 2000 Oe, M(395 K)/M(300 K) is 0.82 in Fig. 4d and about 1.4 in Fig. 4f. The NV bias is 56 G in one place and 50-100 Oe in another. Sound: the text's remanence and coercivity agree with Fig. 4f, and the 0.03 µB/f.u. at room temperature agrees with the loop.

**Claims affected.** E-03, E-04, E-05.

**What would close it.** Loops and M(T) from one specimen with stated cooling history.

## Topic 3: Scanning NV magnetometry

**What the paper does.** One-component stray-field maps at about 50 nm stand-off, 294 and 410 K, plus a reconstructed magnetization in the supplement (pp. 11, 20).

**What standard practice requires.** Stated reconstruction constraints, since the field components do not fix the magnetization [C-003].

**Assessment.** Sound for the observation: contrast sits on the larger flakes and the substrate is quiet (D-01), and persists at 410 K. Gap: pixel size and scan size are not given (the scale bar in Fig. 4a has no length), there are no repeat scans, and the reconstruction is not available.

**Claims affected.** D-02, D-03, E-05.

**What would close it.** Scan parameters, repeats, and the reconstruction with its assumptions.

## Topic 4: Phase identification and stoichiometry

**What the paper does.** SEM/STEM-EDS compositions, one HR-TEM field, one SAED pattern, XRD compared by eye with binary cards (pp. 5-10).

**What standard practice requires.** An indexed or refined pattern, the layer stacking, and a composition that matches the structure named.

**Assessment.** Gap. Chalcogen:metal is 1.13-1.37 against 2 for a dichalcogenide. The four XRD peaks fit one hexagonal cell (a = 3.42 Å, c = 5.53 Å; calculation of this review from d = λ/(2 sin θ) and 1/d² = 4(h²+hk+k²)/(3a²) + l²/c², with a from (110) at 53.5° and c from (101) at 34.3°, then (100) predicted at 30.1° and (102) at 44.8°). Peak readings are ±0.3°, giving roughly ±0.02 Å in a and ±0.1 Å in c. A (001) reflection would fall near 16.0°; none is resolved on the rising background. Sound: EDS maps and compositions are shown for several particles and two techniques agree on the metal ratios.

**Claims affected.** B-03, B-04, C-04, C-05, G-05.

**What would close it.** Rietveld refinement and cross-sectional STEM.

## Topic 5: XPS

**What the paper does.** Fits of metal and S 2p lines (p. 9).

**What standard practice requires.** Charge referencing, O 1s and C 1s, comparison with sulfide and oxide values.

**Assessment.** Gap. No reference, no O 1s although an O 1s satellite is fitted, noisy data; the Co 2p3/2 assignment is 6 eV above a reported cobalt-sulfide value [C-004]. Sound: the S 2p doublet is what metal sulfide gives.

**Claims affected.** C-02, C-04.

**What would close it.** Referenced spectra with depth profile.

## Topic 6: Replication, controls and availability

**What the paper does.** Shows one specimen per measurement; asserts reproducibility across batches (p. 12); names a Source Data file (p. 21).

**What standard practice requires.** Stated numbers of batches and flakes; controls; accessible data.

**Assessment.** Gap. No counts, no blank or unsulfurized-precursor control, no Source Data file and no supplement with the arXiv record.

**Claims affected.** B-01, B-06, C-06, D-06, E-02, E-07.

**What would close it.** Posting the supplement and source data; batch statistics.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 3, 5 |
| P-3 | Uncertainty components | departs | E-03, E-04 |
| P-4 | Calibrations | not enough detail to tell | Topics 3, 5 |
| P-5 | Blank controls | departs | Topic 1; E-01 |
| P-6 | Alternatives tested | departs | E-07, D-05, E-02 |
| P-7 | Background and guides | departs | Topic 1; E-02 |
| P-8 | TC ranking evidence | departs | D-04 |
| P-9 | Independent methods | complies (presence of signal only) | E-07 |
| P-10 | Conclusions within results | departs | G-04, G-05 |
| P-11 | Same values everywhere | departs | B-07, F-01, Topic 2 |
| P-12 | Figures and numbers agree | departs | E-04, G-02, G-03 |
| P-13 | Replication counts | departs | Topic 6 |
| P-14 | Contamination and substrate | not enough detail to tell | Topic 1 |
| P-15 | Curie temperature | departs | D-04 |
| P-16 | Vector reconstruction assumptions | not enough detail to tell | D-03 |
| P-17 | NV parameters consistent | departs | Topics 2, 3 |
| P-18 | Phase indexing | departs | Topic 4 |
| P-19 | Stoichiometry against structure | departs | B-03 |
| P-20 | XPS referencing | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
