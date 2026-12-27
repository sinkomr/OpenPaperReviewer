# Phase 5: methods deep-dive

## Topic 1: force and displacement calibration

**What the paper does.** Inductive sensor calibrated against a rigid surface and a load cell; 5 µm backlash shift; noise and drift widths of 0.008 N each (p.24).

**What standard practice requires.** A conversion that others can apply, and its uncertainty.

**Assessment.** Displacement and tracking are sound: u and D recomputed from the deposit match Fig. 3 [C-001]. Gap: applying the deposited load-cell table directly to the sensor voltage gives O-valley forces 0.11–0.12 N below Fig. 3A (O7 trial 1: 0.52–0.66 N against 0.64–0.78 N) with the same span, while S-ridge forces agree within about 0.015 N. The fitted voltage–deflection relation is stored as a MATLAB object that was not readable here, so the authors' exact conversion was not reconstructed. A constant offset does not change the line-subtracted forces.

**Claims affected.** None of the verdicts.

**What would close it.** Deposit the conversion script or the force column.

## Topic 2: background subtraction

**What the paper does.** Subtracts a chosen straight line; shows one alternative line and no subtraction (pp.27–33).

**What standard practice requires.** A measured null, or results shown across choices that could change them.

**Assessment.** Gap. All processing steps are disclosed, which is a strength. But the sign of the interaction is the sign of F minus the line, and no measurement fixes the line.

**Claims affected.** C-01, C-04, C-05.

**What would close it.** A loop on the same mounted sheet without the pair, or a direct probe force on a crumple.

## Topic 3: energy integration and jumps

**What the paper does.** Cumulative integration, cut at maximum |dF/dt|, equal energy drops (p.28).

**What standard practice requires.** Work integrals that match plotted energies; unknown offsets marked.

**Assessment.** Gap. O-valley energies are about ten times low (C-02); S-ridge energies reproduce. The equal split of the dissipated energy is a stated assumption; barrier heights and relative branch offsets depend on it.

**Claims affected.** C-02, C-04.

**What would close it.** Corrected axes and the script; energies shown per branch without forced offsets.

## Topic 4: stability criterion and tracking

**What the paper does.** |dD/dt| > 5 px/s marks unstable motion; Canny-edge tip tracking with 10 px noise, smoothed (pp.24–28).

**Assessment.** Sound for sheet O7, where jumps are tens of times above the threshold. Weaker for O18 and O28, whose peak rates (8–11 px/s) are near it. No threshold variation is shown. D is offset from an absolute separation of about 300–500 px that the paper does not state.

**Claims affected.** B-01, B-03, C-04.

**What would close it.** Report absolute separation and vary the threshold.

## Topic 5: replication

**What the paper does.** Shows four O-valley sheets and three S-ridge sheets, with repeated loops; all are in the deposit.

**Assessment.** Showing every plotted trial, including the S14 sheet that behaves differently, is good practice. The number of sheets prepared and the selection rule are not stated, and no quantity is summarised across sheets.

**Claims affected.** C-04, B-05.

**What would close it.** A table per sheet of jump positions, force drops, loop area and branch signs, with the selection rule.

## Topic 6: availability

**What the paper does.** Gives Zenodo DOIs for videos and data (p.9).

**Assessment.** Data and videos are deposited, which made this review's checks possible. The printed data DOI, 10.5281/zenodo.18673738, resolves to an unrelated conference paper [C-011]; the data are at 10.5281/zenodo.18673839 [C-001]. No analysis code is deposited.

**Claims affected.** None.

**What would close it.** Correct the DOI and add the code.

## Topic 7: model

**What the paper does.** A quartic internal energy with a quadratic coupling, c = 1/2 (p.5, App. B).

**Assessment.** The algebra and stability limits check. It is qualitative; it plots total energy against q1, which explains the minimum in the unstable region (D-02).

**Claims affected.** D-02.

**What would close it.** A quantitative fit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data where paper says | departs (wrong DOI) | Topic 6 |
| P-2 | code or analysis recipe | departs | Topics 1, 6 |
| P-3 | uncertainties on energies | departs | C-02, C-03 |
| P-4 | calibration usable | not enough detail to tell | Topic 1 |
| P-5 | null loop for background | departs | Topic 2 |
| P-6 | analysis choices disclosed | complies | Topic 2 |
| P-7 | ordinary alternatives tested | departs | C-04, A-03 |
| P-8 | processing robust | departs | C-07 (note), Topic 2 |
| P-9 | raw data available | complies (deposit; pause data absent) | Topic 6, B-04 |
| P-10 | evidence proportionate | departs for repulsion | C-04, C-05 |
| P-11 | conclusions match results | departs | C-05 |
| P-12 | numbers recompute | departs | B-02, C-02 |
| P-13 | separate panels separate data | complies (no duplication seen; raw files differ) | Topic 5 |
| P-14 | sheet count and selection | departs | Topic 5 |
| P-15 | scatter against noise | complies | B-01, B-05 |
| P-16 | force conjugate to coordinate | departs | C-01, D-02 |
| P-17 | work integral against energies | departs for O-valley | C-02 |
| P-18 | model stability consistent | complies | D-01 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed C-07 and D-01 to Supported (see `07_verification.md`).
