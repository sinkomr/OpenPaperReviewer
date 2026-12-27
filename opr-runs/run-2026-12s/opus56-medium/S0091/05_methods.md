# Phase 5: Methods deep-dive

## Topic 1: Biased scanning probe measurements

**What the paper does.** Scans bare film near a leaky or a ferroelectric electrode with a biased Pt-coated tip, recording topography and current (Figs. 2–4, pp. 5–8).

**What standard practice requires.** Stated bias, scan rate, force and ambient; matched sequences; replicate areas; separation of ion-driven from ferroelectric signals in PFM [C-006].

**Assessment.** Sound in design: the unscanned-band test (Fig. 2I–K) is a good internal control, and the height step is confirmed by STEM (Fig. S6). Gaps: scan rate, ambient and the bias of the current maps are not given; one area per class; the two bias sequences differ; the ferroelectric curve of Fig. 3I matches Fig. 3H only if two early scans are left out and the rest renumbered.

**Claims affected.** B-01, B-03, C-02, C-05, C-06, C-07, E-06.

**What would close it.** A table of scan conditions, and replicate areas on several films with the same sequence.

## Topic 2: EELS white-line ratio

**What the paper does.** Fits Mn L3 and L2 after power-law background and Hartree–Slater subtraction, citing ref. 37 (p. 14), and compares nine or six regions per condition (Fig. 5D, 5G).

**What standard practice requires.** Reference spectra of known valence processed the same way, and uncertainties [C-010, unverified]. The cited procedure could not be read [C-008].

**Assessment.** Gap. Several regions per condition with error bars is good practice. The text's values (3.45, 2.91) are not those plotted (means 2.78, 2.39). No valence scale is given, and the R2 outlier is not mentioned.

**Claims affected.** D-06, D-07, D-08, D-10, E-02.

**What would close it.** Spectra, fits and reference compounds, and one consistent set of numbers.

## Topic 3: Lattice parameter from STEM

**What the paper does.** Maps the c-axis over about 20 nm of LSMO in one ferroelectric and one leaky sample (Fig. 5E–I).

**What standard practice requires.** Calibration on the substrate in the same image, and agreement with XRD.

**Assessment.** Gap. The centre (3.94 Å in Fig. 5F) is about 2 % above the paper's own XRD value (3.857 Å). That 2 % equals the full change reported between as-prepared and reduced LSMO [C-002]. The maps are not labelled pristine or scanned.

**Claims affected.** D-09, D-11, E-02.

**What would close it.** Substrate-calibrated maps of pristine and scanned areas of both samples.

## Topic 4: Size, sign and scale of the mechanism

**What the paper does.** Assigns the 2 nm rise to LSMO oxidation, the blisters to oxygen gas, and the current to the reaction's electrons (pp. 11–12), without estimates.

**What standard practice requires.** An order-of-magnitude check of each. The LSMO lattice data are in [C-001] and [C-002].

**Assessment.** Gap.
- Rise: 24.7 nm × (3.853 − 3.934)/3.934 = −0.5 nm for oxidation, against +2.8 nm observed.
- Current: all the oxygen in 25 nm LSMO and 10 nm YHO gives 6 × 10⁻¹⁶ C/nm². At 40 nA over 20 nm × 20 nm this lasts 6 µs. The duration scales with contact area and inversely with current: 1.5 µs at 10 nm, 24 µs at 40 nm. Dwell scales with contact width, so the gap (about 300 at 20 nm, one line per second) shrinks only in proportion to width. The estimate does not apply to the capacitors, whose charge per loop is small against the oxygen available.
- Scale: patches of a few nanometres under electrodes of 30 to 150 µm.

**Claims affected.** E-01, E-04, E-05, E-06.

**What would close it.** Composition of the dark layer, integrated charge against oxygen lost, and yield against electrode area.

## Topic 5: Replication and the optimization test

**What the paper does.** Reports devices per film class (9, 9, 8, 10) and one optimized film (p. 12).

**What standard practice requires.** The independent unit is the film, because the claim is about film-to-film variation [C-011, unverified].

**Assessment.** Device counts are given openly, which is sound. Gap: films per class are not stated, "reproducibly" rests on one film, and that film has no XRD, EELS or biased scan. The exact 95 % interval for 10 of 10 is 69–100 %.

**Claims affected.** D-12, F-02, F-03, F-04, F-05, G-02, G-03.

**What would close it.** Several films per recipe, with the diagnostic measurements repeated on the optimized ones.

## Topic 6: Structure and ferroelectric characterization

**What the paper does.** θ–2θ and pole-figure XRD, P–E loops, PUND (Figs. 1, S1–S3, S5).

**What standard practice requires.** Evidence that separates the rhombohedral phase from a distorted orthorhombic one [C-003].

**Assessment.** The pole figure with all twelve inclined peaks is sound and more than many papers show. Gaps: the split does not decide the phase, the axis of Fig. S3 is misprinted, and loops go to 13 MV/cm without comment on breakdown.

**Claims affected.** A-02, A-03, A-06.

**What would close it.** Orthorhombic-only reflections and a corrected Fig. S3.

## Topic 7: Availability

**What the paper does.** No data or code statement. All seven supporting figures are in the PDF.

**What standard practice requires.** A stated place for the data.

**Assessment.** Gap. It matters most for the EELS spectra.

**Claims affected.** D-06.

**What would close it.** A deposit of spectra, scan files and loop data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Independent films, regions and devices | departs | Topics 1, 5; F-02 |
| P-2 | Uncertainty and calibration | departs | Topics 2, 3; D-06, D-09 |
| P-3 | Text and figures agree | departs | D-06, C-05, B-01 |
| P-4 | Conditions and processing stated | departs | Topic 1; F-06 |
| P-5 | Matched comparisons, replotted data labelled | departs | C-02 |
| P-6 | Alternatives tested by measurement | departs | D-04, E-01, E-05, E-06 |
| P-7 | Phase assignment | not enough detail to tell | A-02, A-03 |
| P-8 | PFM tested for ionic signals | departs | C-06, C-07 |
| P-9 | Exclusions and class definitions | departs | A-05, D-08 |
| P-10 | Sign, size and scale of mechanism | departs | Topic 4 |
| P-11 | Transferred premises marked | departs | E-03 |
| P-12 | Data and code available | departs | Topic 7 |
| P-13 | Values beyond usual limits noted | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
