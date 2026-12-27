# Reference [23]: Uykur et al., "Revisiting the symmetry and optical phonons of altermagnetic α-MnTe", arXiv:2603.06460 (2026)

**Why it is on the reading list.** High priority in Phase 1; main outside support for A-01, D-03, G-08; a Major verdict on G-01 rests partly on it.

## 1. Record

Record check: matches (checked with `verify_citations.py`, 2026-12-18).
Notices on the source: none found (arXiv record).

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2603.06460 (v1, 6 Mar 2026).

## 3. What the source reports

- System, material or population: α-MnTe single crystals from two batches (S1, S2), grown by chemical transport.
- Method: micro-Raman (532 nm, 50×, spot ≈5 µm, 0.3–1.0 mW), temperature 10–350 K, polarization-resolved; IR reflectivity; THz-TDS; synchrotron XRD; transient reflectivity (800 nm); DFT.
- Conditions or regime: room temperature and 10–350 K; as-grown crystals, spatially resolved Raman.
- Main results: the 175–180 cm⁻¹ lines appear only at some positions (MnTe₂ inclusions) and a high laser power damages the surface and produces a broad ≈175 cm⁻¹ mode. The lines near 120 (R3) and 140 cm⁻¹ (R4) are observed in every sample, show anomalies in frequency and linewidth around T_N, the 140 cm⁻¹ mode weakens in cross polarization "at odds with the symmetry analysis for elemental tellurium", and coherent oscillations at 3.6 and 4.2 THz appear in transient reflectivity; the authors conclude these are intrinsic non-Γ (probably zone-boundary two-phonon) modes. The ≈90–100 cm⁻¹ lines R1/R2 match the DFT E2g mode (≈100 cm⁻¹).
- Limitations its authors state: the origin of R3/R4 as zone-boundary phonons is a "plausible explanation" that needs a dispersion measurement; MnTe₂ inclusions are hard to identify.

Supporting quotation: "Two intense Raman modes around 120 and 140 cm−1 are shown to be intrinsic, even though they can not be assigned to Γ-point optical phonons." (Abstract)

Second quotation: "both the R3 and R4 modes feature anomalies around TN, which would not be the case if elemental tellurium were their origin." (Sec. III C)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "widely accepted as intrinsic phonon modes of α-MnTe [21], [23], [24], [25]" (p. 2) | [23] treats the 120/140 modes as intrinsic | A-01 |
| "agree with previously reported but unassigned Raman modes of MnTe.[23]" (p. 3) | [23] reports the lines but leaves them unassigned | B-01 |
| "consistent with the expected Raman spectrum for pristine MnTe [23],[21], [24], [25]" (p. 11) | the pristine-MnTe spectrum has no 120/140 lines | D-03 |
| "does originate from MnTe2 phase impurities [23], [26]" (p. 11) | the 175 cm⁻¹ line comes from MnTe₂ | G-08 |

## 5. Alignment

- Same system, material or population? Bulk single crystals, as-grown; the paper's main data are on air-exposed films.
- Same regime? Room temperature overlaps; [23] also covers 10–350 K, which the paper does not.
- Same quantity? Yes (Raman lines at 120, 140, 90–100 and 175 cm⁻¹).
- Experiment or theory, and does the paper treat it as the right one? Experiment and DFT; the paper uses it in opposite ways in two places.
- Does the source report the opposite, or a null result? For G-01 (extrinsic), and for D-03 read as a measured spectrum, it reports the opposite: it reports 120/140 as intrinsic in as-grown crystals and gives T_N anomalies as evidence the paper does not address. For the MnTe₂ origin of 175 cm⁻¹ it agrees.

## 6. Citation verdict

A-01: Supports in part ([23] treats the lines as intrinsic, but it states that they were previously "generally attributed to an impurity phase of elemental tellurium", so "widely accepted as intrinsic" overstates). D-03: Supports in part (the source's Γ-point calculation puts only E2g near 100 cm⁻¹, so a spectrum without 120/140 matches the calculation; but it measures 120/140 in every as-grown sample and calls them intrinsic). G-08: Supports in part (the source supports the MnTe₂ origin of 175–180 cm⁻¹ in crystals; it does not make absence in other samples a confirmation).

## 7. Consequence

G-01 is Partially Supported, Major, because a source the paper cites reports T_N anomalies in the 120/140 lines that, it argues, elemental Te would not give, and the paper does not discuss them (G-03 is unaffected and stays Supported). D-03 is Partially Supported, Minor (rated Contradicted before Phase 7; see `07_verification.md`). Changes are in `03_scrutiny/group_D.md` and `group_G.md`.

Citation id in the citations table: C-001
