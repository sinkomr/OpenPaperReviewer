# Group D: Internal field

### D-01: Eint from εzz

**Claim (verbatim).** "using the zz measured in this work and d33 = 6 pm/V [42] results in Eint = 3.3 kV/mm" (p. 12)

**Internal evidence.** 2×10⁻⁵ / (6×10⁻¹² m/V) = 3.3×10⁶ V/m: the arithmetic is right. The model is not stated. Derivation in the paper's own picture (defect field frozen along the old Ps): matrix piezo strain = +d33·E, reversed domain = −d33·E (d33 changes sign with Ps), so |Δε| = 2·d33·E and E = 2×10⁻⁵/(2 × 6×10⁻¹²) = 1.7 kV/mm, for unclamped strain. The measured Δε is domain minus matrix, so the paper's E is this value doubled. Clamping by the matrix and depth averaging are expected to reduce the measured Δε, so the true E is higher than 1.7, possibly as high as 3.3; the size needs the elastic model the paper only mentions. Beam-induced strain (Fig. 4) also enters. No uncertainty is given.

**Literature.** d33 value not checkable from the abstract [C-013]; internal field about 2.5 kV/mm [C-005].

**Alternatives.** Sign of contrast: assumed model; the magnitude logic holds for either sign.

**Standard practice.** State the elastic-piezoelectric model and uncertainty (P-2).

**Strongest reading.** Eint of order 1–4 kV/mm, consistent in order with known values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** Coupled piezoelastic model of the stripe fitted to εzz(x), with uncertainties.
- **Summary:** Order of a few kV/mm stands; 3.3 is not established, as the formula omits a factor of 2 and elastic clamping.

### D-02: Agreement with literature

**Check.** 3.3 kV/mm is 32 % above the top of the range given one paragraph earlier and above ~2.5 kV/mm [C-005]. Same order, not close agreement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12; C-005
- **Would settle it:** Give an uncertainty on 3.3.
- **Summary:** 3.3 is above the paper's own quoted 1.2–2.5 kV/mm.

### D-03: Literature field range

**Check.** Abstracts [C-003], [C-010], [C-011], [C-012] give no 1.2–2.5 range; [40] studies LiTaO3, not LiNbO3 [C-010], so it does not belong in a statement about LiNbO3 domains.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003, C-011, C-012, C-010
- **Would settle it:** Read the four full texts.
- **Summary:** The values are not in the abstracts and full texts were not reached.

### D-04: Non-uniaxial field

**Claim (verbatim).** "The complex strain state reported in Fig. 2 supports this revised scenario of a generally non-uniaxial Eint." (p. 12)

**Internal evidence.** No calculation shows which components a uniaxial field cannot produce. Domain walls in an elastic body give in-plane and shear terms (εxx, εxz) even for a uniaxial eigenstrain; the εyy step is inadmissible whatever the field (B-03).

**Literature.** Transverse internal-field components are indicated by Raman [C-006]; independent of this data.

**Alternatives.** Clamping, surface relaxation, reconstruction error.

**Standard practice.** Forward model with uniaxial vs tilted field (P-4).

**Strongest reading.** The data do not discriminate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 12
- **Would settle it:** Finite-element piezoelastic comparison of uniaxial and tilted fields.
- **Summary:** Shear and in-plane terms arise from geometry and artefacts without any transverse field; no model links them.

### D-05: εzz underestimated

**Check.** Depth decay of the surface bulge over about a domain width is physically expected, but the signal-weighted depth is about 6–10 µm, not 35 µm (exit absorption), and the gradient evidence is in missing supplementary material.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** The FEM results.
- **Summary:** The finite-element result is not supplied.

### D-06: Bump consistent with topography

**Check.** [C-003] reports substantial surface displacement and [C-004] basal-plane curvature across walls (abstracts). This supports the literature comparison; whether this paper's ω shows a bump is B-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003, C-004
- **Summary:** Abstracts report surface displacement and basal-plane curvature at walls.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-02, D-01
- Registry changes made in this phase: none
