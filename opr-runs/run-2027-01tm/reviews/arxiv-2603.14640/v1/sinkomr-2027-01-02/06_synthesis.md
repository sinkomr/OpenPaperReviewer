# Review of "Quantifying quasiparticle chirality in a chiral topological semimetal"

| | |
|---|---|
| Paper | arXiv:2603.14640, v1 |
| Notices on the paper | none found (arXiv abstract page checked) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the spin of bulk Kramers-Weyl and Weyl states in RhSi by spin-resolved photoemission, turns the angle between spin and momentum into a "normalized electron chirality density" (NECD), and argues that it predicts transport. The spin-orbit splitting and the sign pattern of the spin are reasonably shown. Two headline conclusions are not: no energy dependence of NECD was measured, and predictive power for transport or optics is not shown. The angles themselves are weaker than presented, because components that crystal symmetry forbids appear in the paper's own 40 eV data with a size comparable to the signal.

**In plain language.** The authors try to put a number on how "handed" electrons are inside a crystal by measuring which way their spin points. The general direction of the spin is credible. Their instrument also registers spin in some directions where the crystal's symmetry says there should be none, so the precise angles may partly reflect the measurement process. The data do not follow the number as the electron's energy changes, and the link to electrical transport rests on a simple model.

## 2. What the paper establishes

- Soft x-ray data identify bulk bands near Γ (B-01), and a kz scan separates bulk from surface features (C-01).
- A spin-dependent splitting of 81 ± 8 meV between the two inner cones, and 20 ± 4 meV for the middle bands, consistent with DFT; the errors are fit errors (B-03).
- The x-spin sign sequence along Γ-X matches DFT (B-04); the y polarization reverses between ±ky (part of B-05).
- The radial spin signs agree at 20 and 40 eV (part of C-03), and at 20 eV the polarization is mainly radial, with a rotation of one sense at 67°, 45° and 22° (C-04, narrowed).
- The larger rotation at 22° appears at both photon energies (part of C-05).
- Near Γ, symmetry locks spin to momentum along the rotation axes, radially as k→0 (A-01).
- The stated k·p model reproduces Fig. 1c on independent reconstruction (D-04).
- Done well: all three spin components are reported, a worked fit example is given, and the model Hamiltonian is written out.

## 3. Main problems

### 3.1 Critical

#### I-1: No energy dependence of NECD, and no surface average (D-02; also D-01, D-03, A-04, A-02)

Table 1 has four azimuths; KW is read near −0.3 eV and W near −0.2 eV. No band is followed in energy and nothing is measured at the node, so "decreases from 1 at the Kramers-Weyl point to ~0.8" is not a measured dependence. The 0.8 is the single 22° point, and 0.79 ± 0.18 and 0.77 ± 0.15 are only 1.2 and 1.5 σ below 1. |NECD| = cos θ assumes |⟨σ⟩| = 1. In the paper's own k·p model the Kramers-Weyl band has |⟨σ⟩| = 1/3 at the node and 0.92 at −0.2 eV, so there the quantity of Eq. (1) would rise, not fall, moving down from the node (calculation; assumes the SI Hamiltonian, ħv = 1 eV·Å fitted to Fig. S2; the real orbital content may differ). Four in-plane momenta per cone are not an iso-energy surface.

Strongest reply: NECD means a direction cosine, as Fig. 1c's integrated values do; it is 1 at the node by symmetry. That rescues the starting value, not the measured fall.

Resolution: angles at several binding energies and momenta including kz ≠ 0, with DFT |⟨σ⟩|; or call the quantity a direction cosine at the measured points.

#### I-2: Predictive power for transport and optics not shown (D-05)

There is no magneto-optical result. In the k·p model the Edelstein response falls to 0.754 at α = 30. Forcing the spin radial on the same distorted contours still gives 0.829; putting the tilted spins on the undistorted spheres gives 0.911. The two cones contribute with opposite sign, which magnifies contour changes. Measured values never enter the model, and the measured 0.77 is outside its 0.96–1.00 range.

Strongest reply: the paper offers the model as a general trend (p. 7). The trend holds in that model (D-04), but the abstract claims prediction.

Resolution: a test in which NECD and band shape vary independently.

### 3.2 Major

#### I-3: Forbidden spin components; angles not tied to the initial state (C-03, B-05, B-06, C-04, C-06, C-07, C-11)

Symmetry requires zero for Py on Γ-X and Px on Γ-Y at any kz, and for Pz on the kz = 0 plane. Read from the figures (about ±0.015):

| Where | Forbidden component | Allowed component | Figures |
|---|---|---|---|
| Γ-X, 40 eV, KW window | Py ≈ 0.035 | Px ≈ 0.04 | S5, 2c |
| Γ-Y, 40 eV, EDC ii, −0.1 eV | Px ≈ 0.09 | Py ≈ 0.09 | S6 |
| 45°, 20 eV, KW / W windows | Pz ≈ 0.03 / 0.06 | P∥ ≈ 0.05 / 0.10, P⊥ ≈ 0.01 / 0.045 | S8, 3d |

The first two rows cannot come from off-plane momentum, and the reversal of Px in the second rules out a simple lateral offset. The third is at the photon energy of the reported angles, but is forbidden only if kz = 0, as the paper takes it; a radial spin at kz ≠ 0 would also produce it, and then the comparison with kz = 0 DFT fails. A single light polarization was used, and light polarization alone can rotate photoelectron spin [C-005]. No angles are extracted at 40 eV; by eye they differ from the 20 eV ones at 67°, 45° and 22°. The 90° value (6–7°), used as the whole systematic error, therefore does not bound the error.

Strongest reply: the 20 eV control at 90° is small, signs agree at both energies and with DFT, and Sz is null on Γ-X and Γ-Y. That supports the sign and sense of the texture, not the sizes of the angles.

Resolution: polarization- and geometry-dependent spin-EDCs, controls at 0°, 45° and 90°, with forbidden components null or modelled (one-step photoemission).

#### I-4: Azimuthal trend only partly shown (C-05)

Constant-angle fits to Table 1 give χ² = 3.7 (KW) and 5.2 (W) for 3 degrees of freedom; with random errors only and without 90°, 1.9 and 4.2 for 2. The larger value at 22° does recur at 40 eV (Fig. S10), but no steady fall from 45° to 90° is resolved, 0° was not measured, and DFT gives the opposite order. Resolution: errors near 5° and more azimuths.

## 4. Minor and cosmetic points

- k·σ stands in for the cited electron chirality, which uses the momentum operator (A-03).
- Equal kz for 40 eV, 20 eV and soft x-ray is not shown; no inner potential given (B-02).
- The W-window parallel polarization is not monotonic in azimuth (C-02).
- SI 12.3 prints arctan(parallel/perpendicular), inverted; Fig. S13d prints 0.009 for 0.0009; Monte Carlo omits counting noise (C-08).
- Systematic errors are "7° and 6°" on p. 19 and 6° and 7° in SI 12.3 and Table 1.
- DFT agrees in sense, not in size or trend (C-09); no reason is shown for equal KW and W angles (C-10).
- The EF/SOC tuning route is proposed without calculation (D-06).
- Fig. 3 caption says P⊥/P∥ "decreases" from 90° to 22°; text and data say it increases.
- Abstract: "energy dependent the deviations". References 3 and 40 are the same paper.
- Crystal handedness and data availability are not stated.

## 6. References

[9], [11], [34] and [35] support their use. [20] supports it in part: its chirality density uses the momentum operator. [38] and [39] were not read and no finding rests on them. Jozwiak et al. [C-005], not cited by the paper, bears on I-1.

## 7. Methods

Spin-ARPES records all components but lacks a light-polarization series, and several null tests fail. kz is assigned without an inner potential. Fit errors are partial and the systematic rests on one geometry. The angle-to-chirality step assumes unit spin length. The model is reproducible but confounds spin tilt with band shape. Samples are described; handedness and data availability are not.

## 8. What would settle the open questions

Smallest set: (3) for I-1 and (4) for I-2 (Critical); (1) for I-3 and (2) for I-4.

1. Spin-EDCs at 0°, 45°, 90° with two linear polarizations (and circular sum), showing forbidden components null.
2. Smaller errors and more azimuths, with repeated acquisitions and a bootstrap error budget.
3. Several binding energies along fixed directions, with kz stated, and DFT |⟨σ⟩| and ⟨p·σ⟩.
4. DFT or multi-parameter Edelstein calculations separating spin tilt from contour shape.
5. One-step photoemission calculations for the experimental geometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: \|NECD\| = cos(angle) | established in part |
| B-03: splittings 81 and 20 meV | established |
| B-04: spin sign sequence | established |
| C-03: initial-state spin measured | established in part (signs, not angles) |
| C-04: clockwise deviation above error | established in part |
| C-05: deviation falls with azimuth | established in part (22° larger) |
| C-06: deviation up to ~40° | established in part (photoelectron value only) |
| D-01: NECD directly accessible, energy-dependent | established in part |
| D-02: NECD 1 → 0.8 | not established |
| D-03: first direct quantification | established in part |
| D-05: predictive power | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | B20 parallel locking as k→0 | 1 | Supported |  | High |
| A-02 | NECD = 1 for Γ-point Weyl fermions | 2 | Partially Supported | Major | Medium |
| A-03 | Electron chirality ∝ k·σ | 1 | Partially Supported | Minor | High |
| A-04 | \|NECD\| = cos(angle) | 2 | Partially Supported | Major | High |
| A-05 | Not quantified before | 2 | Supported |  | Medium |
| B-01 | Bulk bands near Γ | 1 | Supported |  | High |
| B-02 | 40 eV and soft x-ray same kz | 2 | Partially Supported | Minor | Medium |
| B-03 | Splittings 81 and 20 meV | 2 | Supported |  | Medium |
| B-04 | Spin sign sequence | 1 | Supported |  | High |
| B-05 | ±k flip excludes final state | 2 | Partially Supported | Major | High |
| B-06 | Forbidden Px is misalignment | 2 | Unsupported | Major | Medium |
| C-01 | Bulk and surface assignment | 1 | Supported |  | Medium |
| C-02 | Parallel asymmetry falls | 2 | Partially Supported | Minor | High |
| C-03 | No final-state effects | 2 | Partially Supported | Major | Medium |
| C-04 | Clockwise deviation above error | 2 | Partially Supported | Major | High |
| C-05 | Deviation falls with azimuth | 2 | Partially Supported | Major | Medium |
| C-06 | Deviation up to ~40° | 2 | Partially Supported | Major | High |
| C-07 | 90° value as systematic | 2 | Unsupported | Major | Medium |
| C-08 | Random error propagation | 1 | Partially Supported | Minor | High |
| C-09 | DFT sense and magnitude | 2 | Partially Supported | Minor | High |
| C-10 | Why KW and W equal | 2 | Unsupported | Minor | Medium |
| C-11 | Sz small at 45° | 2 | Contradicted | Major | High |
| D-01 | NECD directly accessible, energy-dependent | 2 | Partially Supported | Major | High |
| D-02 | NECD 1 → 0.8 below KW point | 3 | Unsupported | Critical | High |
| D-03 | First direct quantification | 2 | Partially Supported | Major | High |
| D-04 | Model response co-varies with NECD | 2 | Supported |  | High |
| D-05 | Predictive power for responses | 3 | Unsupported | Critical | High |
| D-06 | Tuning route | 2 | Unsupported | Minor | High |
| D-07 | 20 eV for intensity | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Krieger et al. 2024 (read as arXiv v1) | full text | confirmed |
| C-002 | Gosálbez-Martínez et al. 2023 (arXiv v1) | full text | confirmed |
| C-003 | Miki et al. 2025 (arXiv v1) | full text | confirmed |
| C-004 | Ma et al. 2021 (arXiv v1) | full text | confirmed |
| C-005 | Jozwiak et al. 2013 (arXiv v1) | full text | confirmed |
| C-006 | Tang et al. 2017 (arXiv v1) | full text | confirmed |

## Appendix C: Limits of this review

- Published versions of the sources were not opened; arXiv first versions were read.
- [38], [39] and the background references were not read; seven references without identifiers were not record-checked.
- Polarizations were read from figures (about ±0.015); no raw data are available. The forbidden-component comparison should be repeated on the raw spectra.
- The k·p reconstruction fixes the velocity from Fig. S2; the kz estimate assumes free-electron final states and a work function of 4.5 eV.
- The novelty search was limited.
- DFT was not repeated.
- The 40 eV angles quoted as 'by eye' were not fitted; Fig. S10 gives no values.
