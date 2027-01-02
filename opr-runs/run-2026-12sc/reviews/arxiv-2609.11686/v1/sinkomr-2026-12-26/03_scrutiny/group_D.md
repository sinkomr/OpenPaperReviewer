# Group D: Scattering times and interpretation

### D-01: Elastic scattering time

**Claim (verbatim).** "We obtain τel = m∗ /ne2 ρ0 ≈ 0.6 ps." (p. 5)

**Internal evidence.** ρ0, m* and n are not stated. A single-band Drude time for a multiband metal with very different pockets is uncertain by a factor of several.

**Literature.** C-001 reports ρ0 = 3.4 µΩ cm on a different CsV3Sb5 sample; the paper’s own ρ0 is not given.

**Alternatives.** Not applicable.

**Standard practice.** State the inputs.

**Strongest reading.** An order-of-magnitude Drude estimate of below a few ps is plausible; the number cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Give ρ0, m* and n used.
- **Summary:** Inputs are not given in the main text.

### D-02: τN longer than elastic time

**Claim (verbatim).** "longer than the elastic scattering time as determined by resistivity measurements" (Abstract; p. 5; the size is judged in D-03)

**Internal evidence.** 25/0.6 = 42. The separation between τN and a transport time of order 1 ps or less is large; its exact size is D-03 and τel itself is D-01.

**Literature.** With m*/ne² unchanged, any residual resistivity of a few µΩ cm gives a similarly short time (C-001 sample: 3.4 µΩ cm).

**Alternatives.** A much longer elastic time on the light pockets alone would weaken the contrast; the multiband average is not examined.

**Standard practice.** State inputs.

**Strongest reading.** τN is much longer than the Drude transport time.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Summary:** A large separation is robust to order-one errors; the size is judged in D-03.

### D-03: Size of the separation

**Check.** 25 ps / 0.6 ps = 42, or 1.6 orders of magnitude; "two orders" in the abstract and introduction overstates it by a factor of about 2.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Write "about 40 times".
- **Summary:** The ratio is 42, not 100.

### D-04: Inelastic time from thermal transport

**Claim (verbatim).** "This yields an estimate of τin ≈ 26 ps near Tc [51]." (p. 5)

**Internal evidence.** The estimate is said to be detailed in the SI.

**Literature.** Neither version of [51] (v1, v2) states a scattering time [C-001]. It gives B2 = 6.6 ± 0.9 nΩ cm K⁻², ρ0 = 3.4 µΩ cm, and reports that the Wiedemann-Franz law holds within resolution below 7 K. The number is therefore the authors’ derivation from those data, not a result of [51].

**Alternatives.** Extrapolating: at 2.6 K, B2T² ≈ 0.045 µΩ cm, about 1.3% of ρ0. With m*/ne² from τel = 0.6 ps at ρ0 = 3.4 µΩ cm (assuming the paper’s sample has a similar ρ0), τin ≈ 0.6 × 3.4/0.045 ≈ 45 ps; the paper’s own ρ0 would rescale this.

**Standard practice.** Give the formula, inputs and uncertainty.

**Strongest reading.** A thermal inelastic time of tens of ps follows from extrapolating [51]; 26 ps itself cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Show the derivation of 26 ps with inputs and uncertainty.
- **Summary:** The cited source gives no τ; the derivation is in the unavailable SI.

### D-05: Comparable to inelastic time

**Claim (verbatim).** "but is comparable to the inelastic scattering time determined by thermal transport." (Abstract; p. 5)

**Internal evidence.** The paper compares 25 ps with its own estimate of 26 ps, described on p. 5 as an estimate from thermal transport with details in the SI, which was not available (D-04).

**Literature.** [51] states no scattering time [C-001] but gives the data for one: ρ0 = 3.4 µΩ cm and a thermal T² coefficient B2 = 6.6 ± 0.9 nΩ cm K⁻². At 2.6 K, B2T² ≈ 0.045 µΩ cm, so τin ≈ τel ρ0/(B2T²) = 0.6 × 3.4/0.045 ≈ 45 ps. This takes the paper’s τel, assumes its sample has a similar ρ0, and extrapolates the T² fit to 2.6 K, where the departure from the Wiedemann-Franz law (about 1%) is below what the source resolves directly.

**Alternatives.** A thermal-current relaxation time is a proxy for the energy relaxation that governs the order parameter, and order-one factors separate both from τN (p. 4, below Eq. 4). The match of 25 with 26 ps is therefore no closer than "comparable", which is all the claim says.

**Standard practice.** Give the estimate with its inputs and uncertainty (P-12); that is judged under D-04.

**Strongest reading.** As written: τN and a thermal-transport estimate of τin are both tens of picoseconds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: abstract, p. 5; C-001
- **Summary:** Order-of-magnitude comparison holds: the cited data give about 45 ps; 26 ps itself is unchecked.

### D-06: Strength of inelastic scattering

**Claim (verbatim).** "it appears that CsV3 Sb5 does indeed have exceptionally strong inelastic scattering." (p. 5)

**Internal evidence.** The inference is that 25 ps is short compared with nanoseconds in aluminium.

**Literature.** [51] finds a large electron-phonon cross section, but that term goes as T⁵ and is negligible at 2.6 K; it calls the electron-electron collision rate, which sets the T² term, moderate [C-001].

**Alternatives.** A short time could reflect ordinary electron-electron scattering in a moderately correlated metal.

**Standard practice.** Name the channel.

**Strongest reading.** Inelastic scattering at Tc may be much faster than in elemental superconductors such as Al; "exceptional" and the channel are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Identify the channel and compare its rate with other metals at the same temperature.
- **Summary:** The cited source’s strong channel (electron-phonon) is negligible at Tc.

### D-07: Elastic scattering ineffective

**Claim (verbatim).** "Within the conventional framework of order-parameter relaxation, this implies that elastic scattering is ineffective at relaxing the superconducting condensate" (Abstract; p. 4–5)

**Internal evidence.** The argument: elastic-dominated relaxation would give τΔ ∝ (ħ/kBTc)/(1 − T/Tc). The data prefer the 1/2 power (C-06), and τN ≫ τel (D-02). ħ/kBTc = 2.9 ps at 2.6 K; a forced exponent-1 fit returns 4–12 ps, within an order-one factor of that, so the exponent, not the size of the time, is what excludes this case.

**Literature.** C-002 reads similar peaks in UTe2 as evidence for sign-changing gaps with 1/(Tc − T), consistent with the exponent being the discriminator.

**Alternatives.** Another background or broadening model (not excluded); a relaxation mechanism other than order-parameter amplitude relaxation.

**Standard practice.** The single discriminating analysis should be shown with residuals; it is in the SI.

**Strongest reading.** Within the LK framework with the single-gap background, elastic scattering does not set τΔ. The paper says "within the conventional framework".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 4–5; C-002
- **Summary:** Holds within the stated framework; the exponent preference was reproduced.

### D-08: Compatibility with s-wave

**Claim (verbatim).** "consistent with a sign-preserving s-wave state obeying Anderson’s theorem." (Abstract; p. 5)

**Internal evidence.** The wording is "consistent with", and p. 5 keeps an unconventional alternative open.

**Literature.** Roppongi et al. conclude anisotropic s-wave with no sign change from irradiation and penetration depth [C-014]; Anderson’s theorem is the established basis.

**Alternatives.** An unconventional state protected from disorder on the kagome lattice (p. 5; D-09). The data do not separate the two. The fitted gap, about 1.2 kBTc, below the weak-coupling 1.76 kBTc, suggests anisotropy or more than one gap, for which Anderson protection is not exact.

**Standard practice.** Consistency is one line of evidence, not identification (P-5).

**Strongest reading.** The result does not conflict with sign-preserving s-wave.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-014
- **Summary:** A compatibility statement, supported as worded.

### D-09: Unconventional alternative

**Check.** Holbæk et al. (read as arXiv v2) find that spin-singlet states on the kagome lattice can be unusually robust to atomic-scale nonmagnetic disorder; a 2024 publisher correction is registered for the published version and was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-015
- **Summary:** The cited theory says this.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
