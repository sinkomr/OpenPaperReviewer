# Phase 5: Methods deep-dive

## Topic 1: Extraction of the critical thickness

**What the paper does.** Fits µ0Hc linearly against 1/D and takes the intercept (pp. 8–9, Fig. 4, Table I).

**What standard practice requires.** A functional form justified for the system, stated uncertainties on the intercept, several thicknesses on both sides of the transition. The cited basis is a coercivity that rises as the layer thins in exchange-biased bilayers [C-001] [C-002].

**Assessment.** Gap. The cited law has the opposite trend; two film lines have two points; no uncertainties or weighting are given; three Table I values differ from the plotted lines (refit of the plotted markers reproduces the lines, not the table). Sound: the raw points do show the direction of the effect by a wide margin.

**Claims affected.** A-03, A-04, A-05, A-10, C-05.

**What would close it.** Thickness series at 1 nm steps across the transition; Dc from loop remanence or effective anisotropy; fit coefficients and uncertainties.

## Topic 2: MOKE as the test of anisotropy

**What the paper does.** PMOKE to 1425 mT on all samples; LMOKE on a single-film 2 nm sample and a bare SmCo film (pp. 5–7).

**What standard practice requires.** To assign in-plane uniaxial anisotropy, in-plane loops against azimuth on the samples in question (unverified judgement).

**Assessment.** Gap for the bilayers below Dc: only perpendicular loops are shown. Sound for perpendicular remanence above Dc.

**Claims affected.** A-01, B-01.

**What would close it.** Azimuthal LMOKE or in-plane VSM on bilayers with D = 5 and 7 nm.

## Topic 3: XMCD by substrate luminescence

**What the paper does.** Element-specific loops to 1.9 T on MgO samples, normalised to the extremes (pp. 5, 11, 12). MgO luminescence itself is documented [C-011].

**What standard practice requires.** A check of field-dependent background on the luminescence signal and of saturation (unverified judgement).

**Assessment.** Element selectivity and depth access are well used: the Sm-edge switching step is the decisive evidence for the sign of the coupling. Gap: most perpendicular traces are still sloping at 1.9 T, normalisation to the end points then carries no absolute scale, no background treatment is described, and coercivities are far below the PMOKE values on Si (about 0.27 against 0.65 T for x = 0.19, D = 20 nm). The paper does not mention this difference. Substrate, sweep rate or beam heating are possible causes (speculation).

**Claims affected.** C-04, C-05, C-10.

**What would close it.** PMOKE on the MgO samples; luminescence loop of a bare substrate and a bare SmCo film.

## Topic 4: Micromagnetic model

**What the paper does.** MuMax3, one-sublattice TbCo, 4 nm × 4 nm × 1 nm cells, imposed 4 nm interface region, hand-adjusted parameters, imposed negative coupling for x = 0.25 (pp. 11–13, Table II).

**What standard practice requires.** Cells small compared with the exchange length [C-012]; parameters from measurement or a sensitivity study.

**Assessment.** Exchange lengths √(2A/µ0Ms²) are 10.8 nm (SmCo), 8.1 nm (TbCo x = 0.19) and 4.2 nm (x = 0.25), so the 4 nm lateral cell is marginal for x = 0.25; with near-uniform lateral states this matters little (judgement). The 1 nm depth cell is adequate. Gap: no sensitivity study, no domains (stated), one-sublattice approximation, parameters not measured except Ms (whose data are not shown). Sound: the criteria for agreement are written down and discrepancies are partly reported.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Parameter sweep over Ku1, interface thickness and interlayer exchange; larger or two-sublattice simulation.

## Topic 5: Samples, characterization and availability

**What the paper does.** Compositions by RBS with uncertainties, amorphousness by GIXRD, thickness by XRR (pp. 4–5).

**What standard practice requires.** Data for thickness and structure, and a data-availability statement.

**Assessment.** Composition reporting is sound. Gap: supplement not supplied, no data or code statement, thickness uncertainties not given, number of samples per point not stated. Dc samples are on Si and XMCD samples on MgO.

**Claims affected.** B-03, B-04, B-05, C-11.

**What would close it.** Deposit the supplement, loops, fit inputs and MuMax3 scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | Topics 1, 4 |
| P-3 | Uncertainties on headline values | departs | A-03 |
| P-4 | Propagation into ratios | departs | A-03, A-10 |
| P-5 | Instrument calibration | not enough detail to tell | Topic 5 |
| P-6 | Control without the effect | complies | single films; bare SmCo (data not shown) |
| P-7 | Alternatives tested by measurement | departs | A-01, A-08; complies for C-02 |
| P-8 | Normalisation and background described | departs | Topic 3 |
| P-9 | Fit robust to choices | departs | A-04, A-07 |
| P-10 | Independent methods | not enough detail to tell | Topics 2, 3 |
| P-11 | Conclusions match results | departs | A-01, A-09, C-04 |
| P-12 | Samples and values agree | departs | abstract 5–20 nm vs methods 2–20 nm; Dc ranges, A-03 |
| P-13 | Derived numbers recomputable | departs | A-05 |
| P-14 | Figures show what text says | departs | A-07, B-01 |
| P-15 | Sample numbers | not enough detail to tell | Topic 5 |
| P-16 | Scatter against error bars | departs | A-03 (x = 0.24 at 10 nm) |
| P-17 | In-plane test below Dc | departs | A-01 |
| P-18 | Luminescence background | departs | Topic 3 |
| P-19 | Cell size against exchange length | complies | Topic 4 (marginal for x = 0.25) |
| P-20 | Parameters checked independently | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
