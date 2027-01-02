# Phase 3: Group C: Magnetic properties

### C-01: Layer doping

**Check.** [C-002] shows WSe2 neutral below the critical field and doped above it, with MoTe2 doped throughout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the layer-resolved spectra of the earlier optical study.

### C-02: What the integrated WSe2 MCD measures

**Claim (verbatim).** "it represents the magnetic field-dependent spin-valley polarization in the WSe2 layer at 1.65 K." (Sec. III, Fig. 2(b))

**Internal evidence.** Fig. 2(b) is labelled WSe2 and shows the Mott curve saturating like the others, within about 3-4 T. The text says WSe2 is charge neutral in the Mott state. A neutral-exciton Zeeman signal is expected to grow roughly linearly to 8 T rather than saturate (reviewer's reasoning). The spectral window and whether Fig. 2(c) χ uses the same layer are not stated.

**Literature.** [C-002] shows degenerate helicities for the neutral WSe2 layer at zero field.

**Defence pass.** Sec. III states that MoTe2 is always heavily hole-doped, and Fig. 2(a) shows field-dependent MoTe2 spectra in the Mott state, so the paramagnetic and negative-θ conclusions can rest on MoTe2 once the layer is stated. The finding is a clarification (Minor). Fig. 2(a) also shows a two-resonance WSe2 signal in the Mott panel much like the doped ones, which the caption calls polarons.

**Alternatives.** The curve (and the Mott χ) may come from MoTe2, which would leave the conclusions intact if stated; or E = 0.682 V/nm, close to the boundary, may already have holes in WSe2.

**Standard practice.** State window and layer for each curve (P-6).

**Strongest reading.** For the three hole-doped states the WSe2 signal tracks WSe2 polarization; for the Mott state the measured quantity is unclear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2(b); C-002
- **Would settle it:** State which resonance gives the Mott curves, and show the MoTe2 integrated MCD and χ(T).
- **Summary:** In the Mott state WSe2 is stated to be hole-free, so its MCD cannot be a hole polarization there.

### C-03: Mott Curie-Weiss temperature

**Claim (verbatim).** "𝜃 ≈ −5 K is obtained at a representative 𝐸-field of 0.682 V/nm" (Sec. III, Fig. 2(c))

**Internal evidence.** The red curve of Fig. 2(c), Mott panel, digitized (567 points) and fitted to C/(T−θ), gives θ = −3.4 K (rms 4×10^-5 a.u.), with or without a constant. The same procedure gives −5.4 to −5.7 K for the AF panel, matching its quoted −5 K. Fig. 4 gives |θ| ≈ 5.5 ± 1.9 K at this field, which includes 3.4 K only marginally. Data start at 3 K.

**Literature.** Nothing further needed for this claim.

**Alternatives.** The fit range or a different data set may have been used for the quoted value.

**Standard practice.** Fit range and uncertainty (P-2, P-6).

**Strongest reading.** θ is negative, of magnitude a few kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 4
- **Would settle it:** The χ^-1 plot with fit range and θ ± error (the paper's Fig. S4).
- **Summary:** The plotted fit curve corresponds to about -3.4 K; the negative sign holds.

### C-04: Linear paramagnetic response

**Claim (verbatim).** "At 1.65 K, the integrated MCD scales linearly with the magnetic field, without the suppression of slope at small field" (Sec. III, Fig. 2(b))

**Internal evidence.** Fig. 2(b), Mott: S-shaped, linear for roughly |B| < 0.5 T, saturating by 3-4 T. No low-field slope suppression is visible.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** State the field range over which the response is linear.

**Strongest reading.** Linear at low field with no slope suppression, as for a paramagnet.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Wording: linear at small field.
- **Summary:** The curve is linear only at small field and saturates by 3-4 T.

### C-05: Frustration explains the paramagnetism

**Claim (verbatim).** "The paramagnetic behavior at temperatures substantially smaller than |𝜃| reflects the effects of geometric frustration in a triangular lattice, and the ground state is expected to be a 120-degree Néel AFM order" (Sec. III)

**Internal evidence.** |θ| is 3.4-5.5 K and the lowest temperature 1.65 K, so T is not far below |θ|. Two-dimensionality, which the paper also names, and disorder would equally suppress order.

**Literature.** Nothing further needed for this claim.

**Alternatives.** Ordinary 2D fluctuations; a weak-exchange paramagnet.

**Standard practice.** Lower-temperature χ would show whether order is absent well below |θ|.

**Strongest reading.** No order is seen down to 1.65 K, consistent with the frustrated triangular-lattice expectation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2
- **Would settle it:** M(B) and χ(T) down to 0.3 K in the Mott state.
- **Summary:** 1.65 K is only a factor 2-3 below |theta|; frustration is plausible but not isolated.

### C-06: Spontaneous polarization in QAH

**Claim (verbatim).** "the MCD resonances and the integrated MCD for the QAH insulator exhibit a jump at zero magnetic field at 1.65 K" (Sec. III, Fig. 2(a,b))

**Internal evidence.** Fig. 2(b) jumps between about ±0.55 at B = 0; [C-002] reports the same behaviour in WSe2 and MoTe2.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** Adequate for the claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 2(a,b)
- **Summary:** Clear jump in Fig. 2(b), consistent with the earlier optical study.

### C-07: Ferromagnetic Curie-Weiss temperature

**Claim (verbatim).** "the susceptibility diverges at 𝜃 ≈ 4 K, below which spontaneous spin-valley polarization develops" (Sec. III, Fig. 2(c))

**Internal evidence.** The red curve of the QAH panel is vertical at T ≈ 4.7 K; Fig. 4 gives ≈4.6 K at 0.695 V/nm; [C-002] reports θ ≈ 5 K.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** Quote θ with its fit range and uncertainty.

**Strongest reading.** θ is positive, about 4.5-5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), Fig. 4; C-002
- **Would settle it:** Quote the fitted value with its error.
- **Summary:** The plotted fit diverges near 4.7 K, and Fig. 4 gives about 4.6 K.

### C-08: Ferromagnetism vanishes at the critical state

**Claim (verbatim).** "Ferromagnetism vanishes at the critical metallic state, which shows a smooth magnetic field dependence for the MCD at 1.65 K" (Sec. III, Fig. 2(b); Fig. 4)

**Internal evidence.** Fig. 2(b) QPT has no jump; Fig. 4 shows a residual spontaneous MCD near 0.704 V/nm of about a tenth of the peak, which may be disorder. A digitized fit of the QPT χ curve gives θ ≈ −1.3 K, within the scatter of |θ| near zero in Fig. 4.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** Adequate for the claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2(b); Fig. 4
- **Summary:** No zero-field jump at 0.704 V/nm; only a small residual in Fig. 4.

### C-09: Saturation field of the critical state

**Claim (verbatim).** "with magnetic saturation at ~ 1 T." (Sec. III, Fig. 2(b))

**Internal evidence.** Read from Fig. 2(b) QPT: ≈0.7 at 1 T, ≈0.95 near 3 T.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** State the criterion used for saturation.

**Strongest reading.** Most of the magnetization is reached within 1-2 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** A stated criterion for the saturation field.
- **Summary:** Fig. 2(b) shows about 70 % of saturation at 1 T and saturation near 3-4 T.

### C-10: Spectral shift at B*

**Claim (verbatim).** "the MCD resonances exhibit a sudden spectral shift at a characteristic magnetic field 𝐵∗" (Sec. III, Fig. 2(a))

**Internal evidence.** Fig. 2(a), MoTe2, 0.714 V/nm: kink near ±1.5-2 T (arrows), absent in the other three states, which serve as controls (P-4).

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** Adequate for the claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 2(a)
- **Summary:** Visible in the MoTe2 map of the AF state.

### C-11: B* rises with E

**Claim (verbatim).** "which increases with the electric field (Fig. S2)." (Sec. III; Fig. 2 caption)

**Internal evidence.** Main figures give one E in this state.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** Not assessable without Fig. S2.

**Strongest reading.** Not assessable without Fig. S2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); supplement not supplied
- **Would settle it:** Fig. S2.
- **Summary:** Only one field in the AF state is shown; Fig. S2 was not available.

### C-12: Suppressed slope below B*

**Claim (verbatim).** "the integrated MCD increases with magnetic field with a suppressed slope for 𝐵 < 𝐵∗ ; the slope increases near 𝐵∗ before magnetic saturation." (Sec. III, Fig. 2(b))

**Internal evidence.** Fig. 2(b) AF: low slope for |B| ≲ 1.2 T, steeper to ≈3.5 T, then flat.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** Adequate for the claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 2(b)
- **Summary:** Visible in the AF panel of Fig. 2(b).

### C-13: AF Curie-Weiss temperature

**Claim (verbatim).** "High-temperature Curie–Weiss fitting at a representative 𝐸-field of 0.714 V/nm yields 𝜃 ≈ −5 K" (Sec. III, Fig. 2(c))

**Internal evidence.** Digitized curve gives θ = −5.4 to −5.7 K.

**Literature.** Nothing further needed for this claim.

**Alternatives.** None material.

**Standard practice.** Adequate for the claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 2(c)
- **Summary:** The plotted curve reproduces it.

### C-14: Susceptibility peak as Néel temperature

**Claim (verbatim).** "there is a broad susceptibility peak at 𝑇 ≈ 6 K, indicating the AFM ordering temperature, i.e., Néel temperature 𝑇" (Sec. III, Fig. 2(c))

**Internal evidence.** Fig. 2(c) AF: a rounded maximum between about 4 and 8 K with no cusp. Fig. 4's TN points start near 2 K; how TN and its errors were obtained is not stated.

**Literature.** [C-011] and [C-015]: in 2D XY or isotropic Heisenberg systems there is no conventional long-range order at finite temperature, so a susceptibility maximum there is not by itself a Néel point.

**Defence pass.** The authors can reply that the χ maximum coincides with a rise of Rxx by orders of magnitude, that Fig. 4 tracks TN against |θ|, and that Sec. V raises BKT physics and disorder. None of these is a signature of static order, and the abstract calls the state antiferromagnetic. Ising-type anisotropy would permit order, but none is shown.

**Alternatives.** Short-range AF correlations, singlet formation, or disorder-broadened freezing give the same rounded peak.

**Standard practice.** A sharp thermodynamic or local-probe signature (P-12).

**Strongest reading.** AF correlations set in below about 6 K, together with the steep rise of Rxx.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); C-011
- **Would settle it:** A probe of static order (for example nonreciprocal or noise measurements of domains, or NV magnetometry of in-plane order), or calling the temperature a correlation scale.
- **Summary:** A broad maximum shows antiferromagnetic correlations, not an ordering temperature.

### C-15: Resistance rise below TN

**Check.** Fig. 2(c) AF: ≈3×10^4 Ω near 5 K to ≈10^6 Ω near 2 K; weak above about 7 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in the AF panel.

## Group C summary

- Verdicts: 7 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-10, C-14
- Registry changes made in this phase: none
