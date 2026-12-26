# Group B: Magnetism

### B-01: undoped diamagnetism

**Check.** The inset shows chi near -6e-4 (B//ab) and -3.4e-4 cm3/mol (B//c) from low T to 300 K, matching the quoted values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a inset
- **Summary:** Inset shows flat negative susceptibility for both orientations.

### B-02: paramagnetism to 2 K

**Claim (verbatim).** "Magnetization measurements reveal Curie-like paramagnetism down to 2 K" (Abstract; p. 3; summary)

**Internal evidence.** chi(T) at 1 T rises monotonically on cooling for both orientations, and M - chi0 B saturates against B/T. No cusp or step is visible.

**Literature.** No external source is needed.

**Alternatives.** A spin glass or short-range order below a few kelvin could hide in a 1 T measurement. The 2 K M(B/T) points depart from the other temperatures (Fig. 2b), which nothing in the paper explains; no zero-field-cooled/field-cooled or hysteresis data are shown.

**Standard practice.** Low-field ZFC/FC would exclude freezing (optional for the wording 'Curie-like').

**Strongest reading.** Curie-like paramagnetism with no ordering anomaly seen at 1 T down to 2 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** chi rises smoothly on cooling with no anomaly down to about 2 K.

### B-03: c is easy axis

**Claim (verbatim).** "with the c axis as the magnetic easy axis" (Abstract; p. 3; summary)

**Internal evidence.** M for B//c exceeds B//ab at every B/T (saturation about 7.0 vs 4.8e-3 muB/f.u.). The undoped background is also less diamagnetic along c by 2.8e-4 cm3/mol, but the field-saturating part alone is anisotropic, so the conclusion does not depend on the background.

**Literature.** No external source is needed.

**Alternatives.** A misaligned or multi-crystal mount would reduce, not create, the anisotropy. The same crystal was rotated (p. 3).

**Standard practice.** Sufficient.

**Strongest reading.** As written. Only one crystal is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b
- **Summary:** Moment is larger along c at all temperatures and fields shown.

### B-04: effective S = 1/2 fit and ratio

**Claim (verbatim).** "The magnetization is described by an effective S = 1/2 model with an anisotropic g-factor ratio of g_c/g_ab = 1.43(1)." (Abstract; p. 4; summary)

**Internal evidence.** Table S2-1 reproduces the quoted numbers. The fit departs visibly from the data. In Fig. 2a the curves lie below the points: at 4.8 K the data are about 0.83 (B//c) and 0.08 (B//ab) x1e-3 cm3/mol, while Eq. (1) with the quoted parameters gives 0.62 and -0.12 (recomputed, 1 muB/f.u. = 5585 emu/mol). Fig. 2b shows the same at low B/T, a saturation value about 5% high for B//c at large B/T, and 2 K points off the common curve. The +/-0.01 is a fit standard error and does not include this model error; the single-orientation g values carry +/-0.1.

**Literature.** No external source is needed.

**Alternatives.** A spread of g values, zero-field splitting, spin above 1/2 (the RMS residual falls from 1.467 to 1.235 as S goes to 5/2), interactions, or a second magnetic species would each give deviations of this kind. The paper does not distinguish them.

**Standard practice.** Residuals should be shown and the uncertainty should reflect model choice (P-14, P-15).

**Strongest reading.** An S = 1/2 form gives an approximate description, with a moment anisotropy of roughly 1.3 to 1.5.

**Defence pass.** The paper calls S = 1/2 an effective parameterization (p. 4, Note S2), and the ratio is the same for every S. Saturation values read from Fig. 2b (about 7.0 and 4.8e-3 muB/f.u.) give 1.46, close to 1.43. The quoted +/-0.01 still is not borne out by the 1 T susceptibility, where adding back the fitted backgrounds gives a c/ab ratio near 1.75 at 4.8 K against 2.0 for the model (g ratio near 1.3 if read the same way). The claim is in the abstract, so a narrowed form is Major under the rubric.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, Table S2-1
- **Would settle it:** A fit that reproduces chi(T) and the 2 K curve (for example with a g or zero-field-splitting distribution), with the ratio and its spread quoted across models and crystals.
- **Summary:** Model misses the data by more than the quoted precision implies; the ratio is approximate.

### B-05: fitted n and g

**Claim (verbatim).** "The global fit gives n = 3.2(2) × 10−3 per formula unit, g_ab = 2.8(1), and g_c = 4.0(1)" (Results, p. 4, Eq. (1), Table S2-1)

**Internal evidence.** The numbers match Table S2-1. n and g vary by a factor of about 2 with the assumed S, as the paper states (p. 4). The uncertainties are fit errors from a model with systematic residuals (B-04).

**Literature.** No external source is needed.

**Alternatives.** Other S values fit slightly better.

**Standard practice.** Uncertainties should include model error (P-15).

**Strongest reading.** Effective S = 1/2 parameters of about these sizes; not a measured Fe concentration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2-1, Fig. 2a
- **Would settle it:** Independent determination of the Fe content, and uncertainties that include model error.
- **Summary:** Values are effective, S-dependent, and carry only fit errors.

### B-06: calculated chi captures trend

**Check.** The wording is qualitative and Fig. 2a bears it out. The curves lie below the data by about 0.2e-3 cm3/mol (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Curves follow the rise and ordering, though offset below the data.

### B-07: B/T collapse

**Check.** 3 to 15 K points fall close together; the 2 K points sit visibly lower than the rest at intermediate B/T. 'Approximately' covers this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Approximate collapse, with the 2 K data the visible exception.

### B-08: ratio insensitive to S

**Check.** Table S2-1 gives 1.43(1) for S = 1/2 to 5/2; the listed g values reproduce it (for example 1.75/1.22 = 1.43).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2-1
- **Summary:** Ratio is 1.43(1) for all five S values.

### B-09: dilute isolated anisotropic moments

**Claim (verbatim).** "These results are consistent with the response of dilute, isolated, anisotropic local moments described by a minimal S = 1/2 model." (Results, p. 4)

**Internal evidence.** A small saturating, anisotropic moment is shown. The departures listed under B-04, and the 2 K non-scaling, leave room for interactions, clustering or more than one species.

**Literature.** No external source is needed.

**Alternatives.** Interacting moments, Fe-rich inclusions or a distribution of sites; none is tested.

**Standard practice.** Dopant analysis (P-20).

**Strongest reading.** Predominantly paramagnetic, dilute, anisotropic moments.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Magnetization on a series of Fe contents, with chemical analysis and ZFC/FC.
- **Summary:** Dilute anisotropic moments yes; the minimal isolated-moment model is only approximate.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
