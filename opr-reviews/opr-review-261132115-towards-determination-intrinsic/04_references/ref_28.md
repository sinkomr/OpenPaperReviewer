# Reference [28]: Zibinskiy et al., Phys. Rev. B 113, 205418 (2026)

**Why it is on the reading list.** High priority: theoretical basis of the temperature model (Eq. (5)), the activation picture (D-02) and the HF estimate (Eq. (7), D-05).

## 1. Record

Record check: matches (doi:10.1103/zc3h-1drm).
Notices on the source: none found.

## 2. Access

Level reached: full text of arXiv preprint v1 (arXiv:2512.20527). Read at: https://arxiv.org/abs/2512.20527

## 3. What the source reports

- System: donor-bound electrons in a CdTe/CdMgTe quantum well.
- Method: homodyne SN (same setup family: 21 µm spot, Babinet-Soleil, VPR).
- Conditions: low T, zero and small fields.
- Main results: frozen-nuclear-field model with δe = (1/ħ)[(2/3) I(I+1) (vc/Ve) Σ(Aj xj)²]^{1/2}, Ve = 8π aB³; temperature broadening described by an effective relaxation rate including thermal activation of donor electrons to the band, wa = (C/√T) exp(−EB/kBT), with the electron no longer contributing at the probe wavelength after recapture; measured δe exceeds the theoretical estimate by a factor 1.5.
- Limitations its authors state: CdTe hyperfine parameters and Bohr radius "need to be revisited".

Supporting quotation: "After thermal activation, the electron is quickly captured back to the impurity band with the same spin, but it no longer contributes to the spin noise signal at the given probe wavelength." (Sec. IV B)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. VI, p. 7 | model of hopping out of the probed ensemble; Eq. (5) | D-02 |
| Sec. VI, Eq. (6) | Ea as binding energy → aloc | D-04 |
| Sec. VI, Eq. (7) | HF Gaussian width from aloc | D-05, D-08 |

## 5. Alignment

- Same system? No: donor electrons in CdTe vs holes and electrons in MAPbI3 (whose nature of localization is not established).
- Same regime? Similar temperatures and fields.
- Same quantity? The source uses an activation prefactor ∝ T^-1/2; the paper uses a constant γa. With Ve = 8πa³ and δ/√2 = 2πσ, the source's Eq. (4) reduces to the paper's Eq. (7) with abundance x entering linearly (the source writes (Aj xj)² in the preprint).
- Experiment or theory? Model plus experiment; used appropriately as a model template.
- Opposite or null result? No.

## 6. Citation verdict

Supports in part: the model and formulas are those the paper uses, but they were developed for donor-bound electrons in CdTe, and the source itself found a factor 1.5 between measured and estimated HF widths, which bears on how close an agreement Eq. (7) can be expected to give.

## 7. Consequence

D-05 Partially Supported (Phase 3); the factor 1.5 in the source is cited there as a scale for model uncertainty.

Citation id in the citations table: C-003
