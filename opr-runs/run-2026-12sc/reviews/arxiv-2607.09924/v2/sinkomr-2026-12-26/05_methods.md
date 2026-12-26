# Phase 5: Methods deep-dive

## Topic 1: Samples

**What the paper does.** Self-flux growth giving multidomain clusters; bulk probes use picked crystals or clusters, NMR uses powder (p.13–15).

**What standard practice requires.** Stating which piece gave which data and how many were measured.

**Assessment.** Gap. Purity is reasonably supported by XRD; batch and sample counts are absent.

**Claims affected.** A-03, D-01, D-09.

**What would close it.** A sample table per figure.

## Topic 2: Resistivity

**What the paper does.** Four-probe with Pt wire and Ag epoxy on multidomain clusters; A and ρ0 quoted to fit precision.

**What standard practice requires.** A geometry factor with its uncertainty, or a check against independent scales such as the Hc2 slope or resistivity saturation [C-006].

**Assessment.** Gap. The Hc2 slope suggests that the absolute scale is too high; ρ(300 K) ≈ 4.1 mΩ cm is high but not decisive for a low carrier density (C-06).

**Claims affected.** C-06, C-07.

**What would close it.** A shaped single-domain sample.

## Topic 3: Heat capacity

**What the paper does.** PPMS relaxation to 1.9 K and dilution-refrigerator data to 0.1 K; polynomial fit; exponential gap fits.

**What standard practice requires.** Comparison of power-law and gapped forms well below the smallest gap.

**Assessment.** Sound for γ and the bulk transition; gap for the gap structure (near-T² data).

**Claims affected.** C-01, C-02, D-05, D-06, D-10.

**What would close it.** Data to lower T and a nodal/multigap comparison.

## Topic 4: NMR and NQR

**What the paper does.** Spectrum assignment with DFT field gradients; K–χ analysis; Korringa ratio; NQR T1 below Tc.

**What standard practice requires.** The Korringa constant of the measured isotope, with the crossover value justified [C-007].

**Assessment.** Spectrum and K–χ sound, apart from the K0 typo. The α values match the 71Ga constant, not the stated 69Ga; recovery curves below Tc are not shown.

**Claims affected.** E-02, E-04, E-07, D-07.

**What would close it.** State the isotope, recompute α, show recovery curves.

## Topic 5: Susceptibility and derived ratios

**What the paper does.** Subtracts a holder background and a fitted χ0; derives μeff, θCW, RW, Z.

**What standard practice requires.** Showing how results move with χ0 and the fit window.

**Assessment.** Gap. RW moves from 3.7 to 3.2 with the subtraction; the per-Mo moment is miscalculated.

**Claims affected.** B-01, B-02, B-05, E-05, E-06.

**What would close it.** Report fit ranges and the sensitivity.

## Topic 6: Electronic-structure calculations

**What the paper does.** PBE+SOC, DFT+U, a four-band Mo model. Rhombohedral a = 8.1747 Å is quoted as experimental; Table S1 and the powder fit give 8.189–8.190 Å.

**What standard practice requires.** Convergence for small energy differences; a downfolded model for claims about the origin of a band.

**Assessment.** Sound for the band picture; gap for the origin and instability claims.

**Claims affected.** F-03, F-05, G-02.

**What would close it.** Wannier model, convergence tests, the lattice constant actually used.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data and structure (CIF).

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Data deposit and CCDC/ICSD entry.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties beyond fit errors | departs | C-06, E-05 |
| P-3 | Alternatives tested by measurement | departs | D-06, F-05, G-03 |
| P-4 | Subtractions and fit ranges | not enough detail to tell | Topic 5 |
| P-5 | Evidence proportional to claims | departs | G-01 to G-03 |
| P-6 | Values beyond established limits | departs | C-06 |
| P-7 | Derived numbers recompute | departs | B-01, C-02, E-02, E-04 |
| P-8 | Sample numbers stated | departs | Topic 1 |
| P-9 | γ against band value | departs | C-04 |
| P-10 | Low-T heat capacity law | departs | D-06 |
| P-11 | Absolute resistivity plausible | departs | C-06 |
| P-12 | Kadowaki–Woods inputs meaningful | departs | C-07 |
| P-13 | Korringa constant of measured isotope | departs | E-04 |
| P-14 | Flat band tied to interference | departs | F-05 |
| P-15 | Nodal lines shown, not only allowed | not enough detail to tell | F-02 |

## Effect on verdicts

No verdict changed.
