# Phase 5: Methods deep-dive

## Topic 1: Film growth and phase identification

**What the paper does.** DC co-sputtering at 710 °C on GaAs(100), XRD, φ-scan, GIXRD, EDS, XPS (pp. 7-9).

**What standard practice requires.** On a lattice-matched substrate, a check for phases hidden under substrate peaks [C-003].

**Assessment.** Sound: the (112̄1) orientation and in-plane locking are shown. Gap: phase purity (hidden Fe3Si, interface reaction), composition number, domain variants.

**Claims affected.** A-01, A-02, A-03, B-01.

**What would close it.** Cross-section TEM with EDS mapping; quantitative composition; pole figure.

## Topic 2: Magnetometry

**What the paper does.** M(T) at 500 Oe; loops in and out of plane; K_eff (p. 9-11).

**What standard practice requires.** Substrate background treatment, demagnetization, a stated K formula.

**Assessment.** Gap: no background procedure; in-plane loops stop at 0.5 T while out-of-plane ones reach 2 T (Fig. 3(b,c)); residual moment at 400 K; K_eff not reproduced from the loops; axis label µ0H in Oe.

**Claims affected.** B-01 to B-05, D-05, F-01, F-03.

**What would close it.** Background-corrected loops on one sample to 5 T, M(T) to higher temperature, formula for K.

## Topic 3: Hall analysis and scaling

**What the paper does.** Symmetrization and OHE subtraction (SI), ρ_A by high-field extrapolation, TYJ fit on a temperature series.

**What standard practice requires.** A scaling fit that describes the data, ideally tested by varying residual resistivity (as the source of the form did [C-008]); device dimensions and uncertainties.

**Assessment.** Sound: σ_A, AHA and β recompute from the plotted points (D-01, D-03, D-09). Gap: the two-term fit misses the points systematically; one thickness only; no R0 reported; no uncertainties except β.

**Claims affected.** D-02, D-06, D-07, D-10.

**What would close it.** Several thicknesses; R0(T).

## Topic 4: Topological Hall extraction

**What the paper does.** ρ_THE = ρ_H − R0H − Rs·M (p. 15).

**What standard practice requires.** Same-piece M, checks against two-component AHE such as minor loops [C-004][C-005].

**Assessment.** Gap: the residual is reproduced by the difference in shape between Fig. 3(b) and Fig. 4(d); no test of alternatives.

**Claims affected.** F-01 to F-04, G-02.

**What would close it.** Raw loops, same-piece magnetometry, minor loops, imaging.

## Topic 5: Calculations

**What the paper does.** DFT bands, Berry curvature, σ_zx with M ∥ [010], SHC (SI).

**What standard practice requires.** The tensor component that matches the measured geometry; settings and node table.

**Assessment.** Gap: geometry mismatch with the (112̄1) film; settings and node table only in SI.

**Claims affected.** D-04, E-01, E-04, D-15.

**What would close it.** σ for M along the film normal, averaged over variants.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Nominal 50 and 100 nm films; no data statement.

**What standard practice requires.** Number of samples, uncertainties, data access.

**Assessment.** Gap: no replicate, no device dimensions, no data or code statement; SI not with the preprint.

**Claims affected.** D-01, D-03, F-07, C-03.

**What would close it.** Release of raw transport and magnetization data with the SI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and SI available | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | B-03; Topic 3 |
| P-3 | same values everywhere | departs | F-04, F-08, A-05 |
| P-4 | numbers recompute | departs | B-03, B-04, D-09 |
| P-5 | figures match text | departs | D-05, D-13, F-05 |
| P-6 | uncertainties stated | departs | Topic 6 |
| P-7 | control without effect | departs | F-02, C-04 |
| P-8 | alternatives tested | departs | C-04, F-01 |
| P-9 | processing described, raw shown | not enough detail to tell | Topic 4 |
| P-10 | robustness of processing | departs | F-01 |
| P-11 | evidence fits tier-3 | departs | C-04, F-02, G-02 |
| P-12 | conclusions match results | departs | G-01, G-02 |
| P-13 | replication stated | departs | Topic 6 |
| P-14 | two-component AHE tested | departs | F-01 |
| P-15 | substrate-overlap phases | departs | A-02 |
| P-16 | magnon MR tested | departs | C-04 |
| P-17 | independent ρxx0 | departs | D-02 |
| P-18 | matching tensor component | departs | D-04 |

## Effect on verdicts

No verdict changed.
