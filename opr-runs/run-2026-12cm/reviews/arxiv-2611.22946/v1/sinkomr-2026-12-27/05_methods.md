# Methods deep-dive

## Topic 1: total-scattering measurement and replication

**What the paper does.** Two beamlines, two PbS batches, several salt levels, matched blanks (SI pp. 2-3; Fig. S3).

**What standard practice requires.** Stated Q range and damping, matched backgrounds.

**Assessment.** Sound on backgrounds and replication; gap: Qmin and Qmax are not given.

**Claims affected.** B-01, B-02.

**What would close it.** Report Qmin, Qmax, Qdamp; show ddPDFs at several Qmax.

## Topic 2: double differencing

**What the paper does.** Morphed bulk-PbS model and morphed solvent PDF subtracted; parameters in Table S1.

**What standard practice requires.** Control of residuals; a published ddPDF signal has been retracted for an unrecognised residual [C-006]; measured NP powders serve as a reference elsewhere [C-008, C-009].

**Assessment.** Gap: no core-reference or ligand-free control; core envelope radius about half the SAXS radius with no explanation [C-011]; no sensitivity to parameters. Parameters being tabulated is a strength.

**Claims affected.** A-02, B-02, C-07, D-02.

**What would close it.** Powder or light-ligand reference through the same pipeline; parameter sweep.

## Topic 3: ligand modelling and scoring

**What the paper does.** 6,250-pose single-ion screen, 80-ligand NC models, PCC over 3-8 Å, stretch below 4.5 Å.

**What standard practice requires.** Agreement over the data range, competing models, optima inside the search range (unverified judgement).

**Assessment.** The screen is systematic and the SI says other solutions cannot be ruled out. Gaps: one scoring window, no competing binding modes, optimum region at the distance limit, post-hoc stretch.

**Claims affected.** C-01 to C-07.

**What would close it.** Full-range scoring, extended search, monodentate and SnS4 alternatives.

## Topic 4: tests of the lattice mechanism

**What the paper does.** Pt-atom calculations at three lattice constants; CdSe measurement; grid toy model.

**What standard practice requires.** A measurement that separates lattice from molecular periodicity.

**Assessment.** The Pt calculation is clear and isolates the mechanism. Gap: the measured period (2.75 Å from a two-cycle fit, without uncertainty) is too loosely defined to identify with the PbS (111) period, and CdSe changes several variables.

**Claims affected.** D-02, D-03, D-06.

**What would close it.** Same ligand on heavy cores of different lattice constant.

## Topic 5: uncertainty and availability

**What the paper does.** Size uncertainties from SAXS; no uncertainty on period, distance, tilt or PCC; no data or code statement.

**What standard practice requires.** Uncertainties on derived values; accessible data.

**Assessment.** Gap.

**Claims affected.** B-01, C-03, C-04, D-03.

**What would close it.** Deposit I(Q), G(r), models and scripts; give fit uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on derived values | departs | Topic 5; B-01, D-03 |
| P-3 | Signal-absent control | departs | Topic 2; A-02 |
| P-4 | Alternative origins measured | departs | Topic 4; D-06 |
| P-5 | Processing steps stated | complies | Topic 2 |
| P-6 | Robustness to processing | departs | Topic 2; B-02 |
| P-7 | Conclusions tied to results | departs | D-02, D-04 |
| P-8 | Sample lists consistent | complies | 00_extraction section 4 |
| P-9 | Separate measurements differ | complies | A-03 |
| P-10 | Replication stated | complies | A-03 |
| P-11 | Q range and damping | departs | Topic 1 |
| P-12 | Trace species and residuals | not enough detail to tell | Topic 2 |
| P-13 | NP powder reference | departs | Topic 2 |
| P-14 | Null models, full range | departs | Topic 3; C-01 |
| P-15 | Optimum inside search range | departs | Topic 3; C-03 |

## Effect on verdicts

No verdict changed.
