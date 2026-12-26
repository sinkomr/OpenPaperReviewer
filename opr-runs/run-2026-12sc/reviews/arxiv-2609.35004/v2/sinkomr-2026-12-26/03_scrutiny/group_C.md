# Phase 3: Group C, Critical fields

### C-01: Upper critical fields

**Claim (verbatim).** "in the zero temperature limit, upper critical fields are Hc2 = 2.2 T and 6.9 T for the ab-plane and c-axis fields respectively." (p. 3; Fig. 4(c))

**Internal evidence.** Fig. 4(c) reaches 2.2 T and ≈ 6.9–7.0 T. In Fig. S3(a) resistivity (sample#4) reaches ≈ 7.7 T, and calorimetry gives 7.5 T at 0.18 K, where χ gives ≈ 5.7 T. In normalized units (Fig. S3b) the probes nearly agree, so the differences follow Tc. Some Fig. 4(c) points (6.35–6.8 T) have no matching curve in Fig. 4(a).

**Literature.** Not needed.

**Alternatives.** Onset criteria and sample Tc set the absolute values.

**Standard practice.** Give criterion, sample and uncertainty with each value (P-15).

**Strongest reading.** Hc2(0) of sample#2 by χ onset is 2.2 T (ab) and about 7 T (c).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; Fig. S3a
- **Would settle it:** Calorimetric Hc2 to the lowest temperature on one crystal.
- **Summary:** The values hold for χ onset of sample#2; ρ and C give larger c-axis fields, and no uncertainty is stated.

### C-02: Pauli limit exceeded

**Check.** 1.85 × 0.38 = 0.70 T. With the Γ6 g-factors of Table S1 (g_c = 0.86, g_ab = 2.57) the estimate HP ≈ 1.85 Tc × (2/g) becomes ≈ 1.6 T (c) and ≈ 0.55 T (ab); both are still exceeded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3; Table S1; Fig. 4c
- **Summary:** Both fields exceed the bulk value, and still do with g-factors of the Table S1 ground doublet.

### C-03: Orbital limiting fields

**Check.** 0.693 × 0.38 K × 26 T/K = 6.8 T; with 61 T/K, 16.1 T. The fit range and uncertainty of the slopes are not stated; near-Tc points in Fig. 4(c) are consistent with them within roughly 20%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 4c
- **Summary:** 0.69 Tc |slope| with Tc ≈ 0.38 K gives 6.8 and 16 T.

### C-04: Spin-triplet superconductivity ruled out

**Claim (verbatim).** "Since both these fields are greater than the measured Hc2, we rule out spin-triplet superconductivity which is typically orbital limited for some field orientation." (p. 3)

**Internal evidence.** The argument is that a triplet state is orbitally limited for some orientation. The paper itself says "typically".

**Literature.** A triplet d-vector can be Pauli limited in part for every field direction, for example d = x kx + y ky + z kz (the BW state), and a d-vector that rotates or a non-unitary state changes the limits again; near-isotropic Hc2 in CePt3Si shows the difficulty of reading parity from Hc2 alone [C-002].

**Alternatives.** Multicomponent d-vectors; field-reoriented d-vectors; strong-coupling or multiband effects that lower Hc2 below the WHH estimate.

**Standard practice.** Parity is normally tested with a Knight-shift or other spin-susceptibility measurement below Tc.

**Strongest reading.** Pure orbital limiting is excluded for both directions; triplet states that are Pauli unlimited for c or ab are disfavoured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; C-002
- **Would settle it:** NMR/NQR Knight shift through Tc for both field directions.
- **Summary:** Hc2 below the orbital estimate disfavours some triplet states but not all; "typically" cannot carry a ruling-out.

### C-05: Pauli limited with an enhanced limiting field

**Check.** Hc2 is 0.31 (ab) and 0.43 (c) of the orbital estimate and above the bulk Pauli value, so something other than orbital depairing limits it. The reading assumes a singlet-like state, which is not established (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** Hc2 below the orbital estimate but well above the weak-coupling Pauli value supports this reading for a singlet state.

### C-06: Anisotropy attributed to Rashba spin-orbit coupling

**Claim (verbatim).** "the in-plane Hc2 is much more strongly Pauli suppressed than the c-axis Hc2, implying that the modification of the Pauli-limiting field is primarily given by a Rashba-like SOC" (p. 4)

**Internal evidence.** Table S1 gives a Γ6 = |±1/2⟩ ground doublet, for which g_c = gJ = 0.86 and g_ab = 3gJ = 2.57. A Pauli field scales as 1/g, giving HP,c/HP,ab = 3.0 with no spin-orbit term; the measured Hc2 ratio is 6.9/2.2 = 3.1. The enhancement over HP then is nearly equal in both directions (≈ 4.2 and 4.0). The share is uncertain: the 11 K doublet (g_c ≈ 1.4, g_ab ≈ 1.9) mixes in, and the measured χab/χc ≈ 1.8 at low T gives √1.8 ≈ 1.36, although it includes the fit's isotropic exchange term (λ = 58 mol/emu), which flattens the single-ion ratio (≈ 10 at 2 K).

**Literature.** The CeRh2As2 study cited as [12] used anisotropic g-factors estimated from χ and CEF, and attributed the factor of three between its c and ab Pauli fields to correlations, g-factors and susceptibility together [C-001].

**Alternatives.** The authors' reply is that the bilayer model itself gives anisotropy: at α/t = 3.5 the c-axis Pauli field rises by √(1+3.5²) = 3.6 [C-001] and the in-plane one by about 1.36, a ratio of 2.7. With g_ab/g_c = 3 as well the ratio would be about 8, not 3.1; with 1.36 about 3.7. So the Rashba share depends on g.

**Standard practice.** Fix g from CEF or susceptibility before attributing anisotropy to SOC (P-13).

**Strongest reading.** Rashba SOC can contribute to the anisotropy, as symmetry allows; it is not shown to be the primary source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 4c; C-001
- **Would settle it:** Measure or calculate the quasiparticle g-factors (Knight shift, ESR or CEF plus χ) and refit both directions with them.
- **Summary:** How much of the Hc2 anisotropy is Rashba depends on the g-factor ratio; the paper's own Ce ground doublet gives 3, about the whole effect, and the paper does not fix it.

### C-07: Similar anisotropy in other compounds

**Claim (verbatim).** "A similar anisotropy in Hc2 has been observed in the non-centrosymmetric systems CeRhSi3 and CePtSi3" (p. 4)

**Internal evidence.** The formula "CePtSi3" appears once; no reference specific to it is given.

**Literature.** A review of f-electron superconductors describes the Hc2 of CePt3Si as nearly isotropic [C-002]. No heavy-fermion superconductor "CePtSi3" was identified in the sources read.

**Alternatives.** The name may be a slip for CeIrSi3, a sister compound of CeRhSi3, rather than for CePt3Si; no source read here decides, so the claim is not called contradicted.

**Standard practice.** Cite the measurement for each compound named.

**Strongest reading.** CeRhSi3 and CeRh2As2 show anisotropic Hc2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002
- **Would settle it:** Correct the compound name and cite its Hc2 measurement.
- **Summary:** No measurement is cited for "CePtSi3"; if CePt3Si is meant, its Hc2 is nearly isotropic.

### C-08: Value of αR/tc

**Claim (verbatim).** "the SC parameters for β-CeNi2As2 yields αR/tc ∼ 3.5, compared to 3.4 estimated for CeRh2As2" (p. 4)

**Internal evidence.** The text gives one number. Fig. 4(c) says the lines are fits of a CeRh2As2 model, without the fitted parameters. The result depends on the g-factors, which for the Table S1 doublet differ from 2 by factors of 0.43 and 1.29.

**Literature.** The model of [12] takes g-factors and orbital fields as inputs [C-001]. The 3.4 quoted for CeRh2As2 agrees with [36] [C-003].

**Alternatives.** Any other enhancement of the Pauli field would be absorbed into α/t.

**Standard practice.** Report inputs, fitted parameters and their correlation (P-3, P-13).

**Strongest reading.** Within the model and unstated inputs, the data can be described with α/t of a few.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: p. 4; Fig. 4c; Table S1; C-001
- **Would settle it:** Publish the fit inputs and repeat the fit with the CEF g-factors.
- **Summary:** No fit parameters, g-factor, orbital field or uncertainty are given, and the value rests on attributing the enhancement to Rashba coupling.

### C-09: Low-field phase diagrams almost identical

**Check.** Fig. 4(d) and S3(b,d): χ-derived Hc2/Tc agree within about 10% for H∥ab at all T/Tc and for H∥c above T/Tc ≈ 0.67, where the CeRh2As2 boundary is SC1–normal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d; Fig. S3b; Fig. S3d
- **Summary:** The normalized curves overlap for ab, and for c over the range where CeRh2As2 has an SC1 upper critical field.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-08
- Registry changes made in this phase: none
