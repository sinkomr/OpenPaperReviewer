# Phase 5: Methods deep-dive

## Topic 1: Spin-ARPES geometry, controls and nulls

**What the paper does.** Spin-EDCs at four azimuths (20 eV), one Γ-X and two Γ-Y EDCs (40 eV), three azimuths at 40 eV; one p-polarization (pp. 10–13, 17; SI 5, 6, 8, 10).

**What standard practice requires.** Vary light polarization as well as photon energy before assigning photoelectron spin to the initial state [C-001, C-004]; light polarization alone can rotate it [C-005].

**Assessment.** Gap. All three spin components were recorded, which is good practice and lets the controls be checked. Components forbidden at any kz do not vanish at 40 eV: Py on Γ-X (Fig. S5) and Px on Γ-Y (Fig. S6). Pz at 45°, 20 eV (Fig. S8) is forbidden if kz = 0, as the paper takes it. Sz is nearly null on Γ-X and Γ-Y at 40 eV.

**Claims affected.** B-05, B-06, C-03, C-04, C-06, C-07, C-11.

**What would close it.** A polarization and geometry series in which every forbidden component is null.

## Topic 2: Out-of-plane momentum

**What the paper does.** Assigns 20 and 40 eV to the same kz near Γ from similar dispersions (pp. 8, 10); one kz scan (Fig. S9).

**What standard practice requires.** A stated inner potential and photon-energy-to-kz map.

**Assessment.** Gap. No V0. A free-electron estimate separates 20 and 40 eV by 0.77–0.94 Å⁻¹ for V0 = 5–20 eV (claim B-02). The soft x-ray identification of bulk bands is sound.

**Claims affected.** B-02, C-03, C-11.

**What would close it.** The kz scan with V0 and the spin-measurement energies marked.

## Topic 3: Fitting and uncertainty

**What the paper does.** Constrained simultaneous fit, integration of fitted polarization, Monte Carlo errors, quadrature with a 90° systematic (pp. 18–19; SI 12).

**What standard practice requires.** Errors that include counting noise, fit-model choice, window choice and instrumental systematics.

**Assessment.** Gap in completeness. The worked 45° example is a useful disclosure and its arithmetic reproduces. The errors omit counting noise, amplitude covariance, background and line-shape choice; two broad cones overlap; the integration windows overlap (Fig. S13a, b). The 90° systematic is too narrow (Topic 1). Sherman function has no uncertainty (it cancels in the angle; detector asymmetry does not).

**Claims affected.** B-03, C-07, C-08.

**What would close it.** Bootstrap of raw counts; angles under alternative fits; number of repeats.

## Topic 4: From polarization angle to chirality density

**What the paper does.** |NECD| = cos θ (p. 13).

**What standard practice requires.** The definition (Eq. 1) includes |⟨σ⟩|; the cited electron chirality uses the momentum operator [C-003].

**Assessment.** Gap. |⟨σ⟩| is not measured; in the paper's model it is 0.92 on the KW band at −0.2 eV and 1/3 at the node.

**Claims affected.** A-02, A-03, A-04, D-01, D-02.

**What would close it.** DFT |⟨σ⟩| and ⟨p·σ⟩ along the measured momenta.

## Topic 5: Model for the Edelstein response

**What the paper does.** 6×6 k·p model, one anisotropy parameter, constant relaxation time, one energy (SI 2).

**What standard practice requires.** Separate the effect of the metric from other effects of the same parameter.

**Assessment.** The Hamiltonian is stated fully enough to rebuild apart from the velocity, and my rebuild matches Fig. 1c, which is a strength. Gap: α changes spin direction and contours together; contours carry most of the change (claim D-05).

**Claims affected.** D-05, D-06.

**What would close it.** Decomposition, DFT tensors, other energies.

## Topic 6: Samples and availability

**What the paper does.** Bridgman RhSi, sputter-anneal (001) surface, LEED (pp. 16–17).

**What standard practice requires.** Handedness of the crystal, domain check, data availability.

**Assessment.** Gap: enantiomer and number of crystals not stated; the sign of a chiral spin texture depends on handedness. No data or code availability statement. Supplementary material is included and detailed.

**Claims affected.** B-04, C-04, C-09 (sense comparisons); no verdict change.

**What would close it.** State handedness; deposit spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Processing described | complies in part; not enough detail on background and weights | Topic 3 |
| P-3 | Robust to analysis choices | departs | Topic 3 |
| P-4 | Complete uncertainty | departs | C-07, C-08 |
| P-5 | Calibrations described | departs | Topic 3 |
| P-6 | Null controls | departs | Topic 1 |
| P-7 | Alternatives measured | departs | C-03 |
| P-8 | Evidence matches claim size | departs | D-02, D-05 |
| P-9 | Abstract matches results | departs | D-02, D-05 |
| P-10 | Values agree across text | departs (6°/7° swap, caption, formula) | C-08, synthesis section 4 |
| P-11 | Independent measurements stated | not enough detail to tell | Topic 3 |
| P-12 | Trends against uncertainties | departs | C-05 |
| P-13 | Polarization and photon-energy check | departs | Topic 1 |
| P-14 | Symmetry constraints obeyed | departs | Topic 1 |
| P-15 | Overlapping-fit robustness | departs | Topic 3 |
| P-16 | kz from inner potential | departs | Topic 2 |
| P-17 | Metric separated from co-varying quantities | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
