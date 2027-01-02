# Group B: Transport

### B-01: Deposited resistivity rises monotonically and is close to linear from 50 to 300 K.

**Check.** Deposited data [C-016]: ρc = 82, 123, 161, 199, 236 µΩ cm at 100-300 K in 50 K steps (near linear); ρa = 11.4, 18.5, 25.9, 33.5, 41.4 (slope rising by about 10%). 'Consistent with' electron-phonon scattering is correctly worded; Xu et al. see the same form [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deposited resistivity rises monotonically and is close to linear from 50 to 300 K.

### B-02: The deposited data give 0.080 and 0.176.

**Claim (verbatim).** "We observe a noticeable anisotropy: ρa/ρc ≈ 0.08 at 1.8 K and ρa/ρc ≈ 0.18 at 300 K." (Sec. III, p. 2)

**Internal evidence.** Recomputed from the deposit [C-016]: 1.77/22.2 = 0.080 (ρc taken at 2.7 K, its lowest point) and 41.4/235.7 = 0.176. No geometry uncertainty is given.

**Literature.** Xu et al. find ρa:ρc of about 1:7 at 320 K and 1:12 at 2 K, with ρc near 100 µΩ cm at 320 K by eye from their Fig. 1(d), less than half the value here [C-001].

**Alternatives.** Contact geometry or current mixing with the much more resistive b axis could change the c-axis value; nothing in the paper tests this.

**Standard practice.** State sample dimensions, contact layout and the geometric-factor uncertainty (P-4).

**Strongest reading.** On these samples the ratios are as stated; their sample-to-sample and geometric uncertainty is unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; C-016
- **Summary:** The deposited data give 0.080 and 0.176.

### B-03: Residual ρ is about 22 against 1.8 µΩ cm and the absolute slope is about five times larger.

**Check.** ρc ≈ 22 µΩ cm and ρa ≈ 1.8 µΩ cm at low temperature; dρ/dT ≈ 0.77 against 0.15 µΩ cm/K [C-016]. 'Stronger' holds for the absolute slope; the ratio ρ(300 K)/ρ(low) is larger along a (about 23 against 11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Residual ρ is about 22 against 1.8 µΩ cm and the absolute slope is about five times larger.

### B-04: All nine deposited values are positive.

**Check.** All nine deposited points (1.7-300 K) are positive [C-016] and match Fig. 1(b). The text says 1.8 K; the file starts at 1.7 K. The field range used to extract RH is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All nine deposited values are positive.

### B-05: The single-band number is arithmetically right but is not a carrier density in a compensated multiband metal.

**Claim (verbatim).** "Assuming a single band, RH = 1/ne, the number of carriers is of the order of magnitude n ≈ 1022 cm−3, consistent with the metallic resistivity." (Sec. III, p. 2 (superscript lost: n ≈ 10^22))

**Internal evidence.** 1/(eRH) gives 2.1×10²² cm⁻³ at 300 K and 5.6×10²¹ at 1.7 K, as in the inset. The paper's own calculation shows many bands at EF (Fig. 4).

**Literature.** Two-band Hall analyses of TaNiTe5 report coexisting electrons and holes [C-008] and carrier compensation [C-007].

**Alternatives.** With compensation, 1/(eRH) can exceed either carrier density by a large factor.

**Standard practice.** Measure ρxy(B) and fit two bands, or call n an apparent value (P-4).

**Strongest reading.** The apparent single-band density is of order 10²² cm⁻³; the true densities are not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-007; C-008
- **Would settle it:** ρxy(B) at several temperatures with a two-band fit.
- **Summary:** The single-band number is arithmetically right but is not a carrier density in a compensated multiband metal.

### B-06: A temperature-dependent RH in a two-carrier metal does not imply a falling density, and the optical plasma frequency is reported constant.

**Claim (verbatim).** "The measured RH(T) implies that n decreases at low temperatures, consistent with a semimetallic band structure." (Sec. III, p. 2)

**Internal evidence.** RH rises by a factor of 3.7 on cooling. The paper also reports ωp = (4πne²/m*)^1/2 roughly temperature independent (p. 3), which at fixed m* means fixed n. The two statements are not reconciled.

**Literature.** Two-carrier transport is reported for this compound [C-007, C-008].

**Alternatives.** A temperature-dependent electron/hole mobility ratio changes RH at constant carrier densities. Nothing in the paper excludes it.

**Standard practice.** Two-band analysis of ρxy(B) (P-4).

**Strongest reading.** RH depends strongly on temperature; whether any density changes is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; p. 3; C-007; C-008
- **Would settle it:** Two-band fits of ρxy(B) against temperature.
- **Summary:** A temperature-dependent RH in a two-carrier metal does not imply a falling density, and the optical plasma frequency is reported constant.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: splits or merges, or none: none
