# Group B: Magnetic anomalies at ambient pressure

### B-01: Two local minima of dM/dT near 160 K and 250 K

**Claim (verbatim).** "local minima in the derivative signal dM/dT are identified at approximately 160 K and 250 K" (p. 3-4, Fig. 2c)

**Internal evidence.** Fig. 2(c) (0.05 T, FC, H // c) shows the M(T) curve nearly flat below TC with two shallow kinks; dM/dT (arbitrary units) has a broad dip near 160 K and a second near 255 K (reading ± 10 K); the variation of dM/dT at the dips is of order 10% of its range and the trace is noisy. The same two features reappear in the 0.00 GPa curve of Fig. 4(a) inset, taken in the pressure cell (a different measurement, not a replot: the noise differs). Fig. 2(b) insets show them for 0.05 to 0.15 T. Tinf2 is the sharper feature; Tinf1 is broad. At 0.01 T and at 1 T the features are absent or "difficult to distinguish" (p. 4, stated). No uncertainty on either temperature is given, and the differentiation procedure is not described (P-2, P-21).

**Literature.** The paper cites [28, 36-38, 48] for similar anomalies; of those, I opened [28] and [48] and found no description of them (C-002, C-003). So the observation rests on this paper.

**Alternatives.** The observation is a reading of a curve, so instrumental alternatives are few; smoothing choices could shift the minima by tens of kelvin for a feature this broad.

**Standard practice.** A derivative feature should come with the smoothing window and an uncertainty, and ideally a second sample (P-2, P-3, P-17, P-21).

**Strongest reading.** The low-field FC magnetisation of this crystal has two weak, broad inflections near 160 K and 250 K that disappear at high field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 4(a) inset
- **Summary:** two broad dM/dT minima are visible in Fig. 2c and Fig. 4a; uncertainty and processing not stated.

### B-02: Inflection points tied to domain configuration

**Claim (verbatim).** "the observed inflection points are closely associated with changes in the magnetic domain configuration" (p. 4)

**Internal evidence.** The only evidence is the absence of the anomalies at 1 T, where M is nearly saturated, and the field dependence in Fig. 3. This shows that the features exist only where the magnetisation process is below saturation. For a plate magnetised along c, μ0Ms is 0.62 T by calculation (Ms = 67 emu/g from Fig. 7a; density 7.4 g/cm3 from a = 3.97 Å [C-001] and c = 16.19 Å [C-002], Z = 2; with c = 15.56 Å, twice the 7.78 Å spacing quoted in [C-001], the density is 7.7 g/cm3 and μ0Ms 0.65 T; so 0.62 to 0.65 T), matching the stated 0.6 T "saturation field". So the saturation field is set by the shape (demagnetisation), and at 0.05 T the sample is in the domain-limited regime where M(T) is governed by domain-wall motion and the temperature dependence of Ms, anisotropy and wall energy.

**Literature.** Not needed beyond B-01; the demagnetising factor of a thin plate approaches 1 (Aharoni, C-007, metadata only).

**Alternatives.** Changes in the domain pattern (stripe or bubble period) with temperature; a temperature dependence of the anisotropy; ordering of Fe vacancies. All are "domain-related" in some sense, and none is excluded or tested, but none contradicts the claim.

**Standard practice.** Domain imaging (MFM, Kerr) or M(H) minor loops across Tinf would link the features to domains (P-7, P-22).

**Strongest reading.** The features appear only below saturation, which is consistent with a change in the magnetisation process (domain state); domain imaging was not done.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 4; calculation of μ0Ms above
- **Would settle it:** temperature-resolved domain imaging across 100 to 300 K.
- **Summary:** features vanish at 1 T, consistent with a domain-state origin; no direct domain evidence.

### B-03: Tinf1 moves down strongly with field

**Check.** Fig. 3 gives Tinf1 about 162, 132, 109 K at 0.05, 0.10, 0.15 T (read ± 3 K), a drop of about 53 K over 0.1 T; T'inf1 (two points, about 208 and 170 K) also falls. The symbol T'inf1 is introduced without definition or discussion (Minor, P-15), and there are only three fields. The statement follows from the plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3 shows Tinf1 falling about 53 K between 0.05 and 0.15 T; T'inf1 is left undefined.

### B-04: Tinf2 behaviour implies a non-domain origin

**Claim (verbatim).** "Tinf2 increases with increasing magnetic field and exhibits negligible hysteresis, suggesting a different microscopic origin that is not directly associated with domain-wall dynamics" (p. 4)

**Internal evidence.** Fig. 3: Tinf2 about 255, 258, 262 K, a rise of 7 K over 0.1 T (± 3 K each, so about 1.7 sigma); the claim of "increases" is at the edge of the reading error. "Nearly absent" hysteresis near 250 K is stated; Fig. 2(a) shows loops at 200 and 300 K only. The same sample's Tinf2 feature is, by the paper's own text, in the regime where M(T) at low field is below saturation (B-02).

**Alternatives.** A feature of the magnetisation process that depends weakly on field and has little hysteresis is also what a change in domain pattern in a low-pinning regime would give (hysteresis vanishes when walls are free). Absence of hysteresis shows low pinning, not absence of domain physics.

**Strongest reading.** Tinf2 differs from Tinf1 in its field dependence and in its low hysteresis; that it is "not directly associated with domain-wall dynamics" is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 2(a)
- **Would settle it:** an M(H) loop and domain image at 250 K.
- **Summary:** Tinf1 and Tinf2 differ in field behaviour; "not domain-related" is not shown.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
