# Group E: Hall transport

### E-01: Hole carriers

**Check.** rho_yx has positive slope at high field at all temperatures (Fig. 6a); the sign convention of the leads is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Positive Hall slope indicates holes.

### E-02: Carrier concentration

**Claim (verbatim).** "Carrier concentration, based on the Hall resistivity slope, is approximately 3.67×1020 cm-3 at 2 K." (p. 11, Fig. 6a)

**Internal evidence.** (Reviewer calculation.) The 2 K high-field slope in Fig. 6a is (0.195 - 0.055)/9 = 0.0156 axis units per tesla. With the axis as labelled, mOhm-m, R_H = 1.56e-5 m3/C and p = 1/(e R_H) = 4.0e17 cm-3. The stated 3.67e20 cm-3 requires the unit to be about muOhm-m (1000 times smaller); with mOhm-cm one would get 4e19.

**Literature.** The Ref. [39] preprint gives rho_xx = 14.3 mOhm-cm at 2 K for its own crystals [C-001]. A Hall resistivity of 0.2 mOhm-m (20 mOhm-cm) at 9 T would exceed that, which makes a mislabelled axis the likelier error.

**Alternatives.** The axis label is wrong, or the concentration is. The paper gives no longitudinal resistivity to decide.

**Standard practice.** P-6, P-2: no uncertainty; single-band assumption unstated.

**Strongest reading.** The axis should read about muOhm-m: the plotted digits then give 4.0e20 cm-3, within 10% of the stated value, and the density stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig. 6a; C-001
- **Would settle it:** Publish rho_xx and rho_yx in SI units with sample thickness.
- **Summary:** As labelled, Fig. 6a gives 1000 times fewer carriers; likely an axis-unit error.

### E-03: Anomalous Hall effect

**Check.** Fig. 6a shows a step in rho_yx near zero field and Fig. 6b a loop with remanence at 2 K (about 0.007 axis units). Antisymmetrisation and rho_xx are not reported, which matters for size but hardly for the presence of a hysteretic step.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hysteretic anomalous Hall signal is shown.

### E-04: AHE is magnetic

**Check.** Step, loop width and temperature trend of rho_yx follow M(H) qualitatively. The M loop is Fig. 2d, not Fig. 3b as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hall anomaly tracks the magnetisation.

### E-05: Steps align

**Check.** The Fig. 6a inset shows features near +/-0.45 T in both derivatives (a maximum in dM/dH, a shoulder in the Hall derivative). Only 2 K is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both curves have features at the same field.

### E-06: Magnetization strongly affects transport

**Claim (verbatim).** "Interestingly, despite the absence of long-range magnetic order, Mn2Sb2Te5 exhibits a strong anomalous Hall effect, which confirms the presence of robust FM correlations" (p. 11; abstract)

**Internal evidence.** An anomalous step is visible (about 0.04-0.05 axis units at 2 K). No rho_xx, Hall angle or anomalous Hall conductivity is given, so 'strong' has no scale, and transport beyond the Hall resistivity is not shown.

**Literature.** The usual decomposition is rho_xy = R0 Hz + Rs Mz, and comparison uses conductivities [C-011]. Ref. [39] reports rho_xx and magnetoresistance for this compound [C-001].

**Alternatives.** Skew scattering from disorder, side jump or intrinsic Berry curvature cannot be separated without rho_xx; a minority ferromagnetic phase could also contribute.

**Standard practice.** P-11.

**Strongest reading.** There is an anomalous Hall signal that follows the magnetisation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig. 6; C-011
- **Would settle it:** rho_xx(T,H) on the same crystal, then sigma_AH, Hall angle and scaling with M.
- **Summary:** AHE is present; its strength is not quantified.

### E-07: No topological Hall signature

**Claim (verbatim).** "However, the signature of topological Hall effect is not observed in Mn2Sb2Te5." (p. 11)

**Internal evidence.** No decomposition rho_yx - R0 B - Rs M is shown, though M(H) was measured. Visually Fig. 6a has no hump, but a term small compared with the ordinary slope would not be seen.

**Literature.** The decomposition form is standard [C-011].

**Alternatives.** A small topological term hidden by the ordinary and anomalous parts; demagnetisation mismatch between the two samples.

**Standard practice.** P-11.

**Strongest reading.** No obvious hump is visible in rho_yx.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig. 6a; C-011
- **Would settle it:** Show the residual after fitting R0 B + Rs M, with its noise floor.
- **Summary:** Absence is asserted by eye.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-06, E-07
- Registry changes made in this phase: none
