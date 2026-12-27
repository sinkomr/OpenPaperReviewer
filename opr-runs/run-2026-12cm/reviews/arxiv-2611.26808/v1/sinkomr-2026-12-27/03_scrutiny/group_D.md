# Group D

### D-01: BLS D at 0.3 nm

**Claim (verbatim).** "From the measured Stokes and anti-Stokes frequency shifts, we extract DMI magnitudes of 1.50 ± 0.10 mJ/m2 and 1.49 ± 0.10 mJ/m2 , respectively." (Sec. III C, p. 5, Fig. 5)

**Internal evidence.** Δf = 2γDk/(π Ms) reproduces 1.50 and 1.49 from 1.71 and 1.69 GHz only with k = 4π sin θ/λ = 16.7 rad/µm and Ms = 1650 kA/m. The text prints k = 2π sin θ/λ, which would give 3.0 mJ/m2; this is a misprint. With the measured 936 kA/m of Fig. 1(d), D = 0.85. The stated ±0.10 is smaller than the 9% uncertainty of 1650±150 shown at 0 nm.

**Literature.** The relation and k = (4π/λ) sin θ agree with [C-003]; see also [C-002].

**Alternatives.** Anisotropy differences between the two interfaces can add non-reciprocity, but scale with thickness squared and are negligible for a film this thin (judgement).

**Standard practice.** Fit uncertainties of peak positions and Ms uncertainty should enter (P-3, P-4, P-20).

**Strongest reading.** D = 1.50 mJ/m2 given Ms = 1650 kA/m for the live layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III C, Figs. 1(d), 5; C-003
- **Would settle it:** An independent Ms of the live layer (see A-02).
- **Summary:** The value holds only for an assumed Ms of 1650 kA/m; the uncertainty omits that assumption.

### D-02: Ms is independently measured

**Claim (verbatim).** "Notably, in this dispersion relation, the extracted DMI values depend only on the saturation magnetization of the film, which is independently measured for our samples." (Sec. III C, p. 5)

**Internal evidence.** All ten BLS values of Fig. 6(a) follow from the Δf of Figs. 5 and S8 with one Ms, 1650 kA/m, the value cited to a thesis for a Pt/CoFeB/Pt film. The measured magnetizations of Fig. 1(d) for 0.1–0.4 nm are 1437, 1478, 936 and 710 kA/m. Using them gives D = 0.53, 1.00, 0.85 and 0.62 mJ/m2 (means of Stokes and anti-Stokes).

**Literature.** The dispersion relation contains Ms [C-003].

**Alternatives.** One could argue the live-layer Ms is 1650 and the measured values only reflect lost thickness. That is the assumption of A-02, not a measurement on these samples. Fig. 1(d) plots 1650±150 for the 0 nm film, which supports the value for that film only; Sec. II itself says the constancy is assumed.

**Headline status.** Set to no in Phase 3: neither the abstract nor the conclusion depends on this sentence.

**Standard practice.** The Ms used should be stated beside each D (P-13, P-14).

**Strongest reading.** BLS needs only Ms (besides k and γ); the Ms used was assumed, not measured, for the Ta-inserted samples.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II (Mref), Fig. 1(d), Fig. 6(a), Fig. S8
- **Would settle it:** State the Ms used, and measure the live-layer Ms.
- **Summary:** The published D values use the control-film value 1650 kA/m for every sample, not the measured magnetizations.

### D-03: Monotonic rise from 0.27 to 1.50

**Claim (verbatim).** "The DMI increases monotonically with Ta thickness, from 0.27 mJ/m2 at tTa = 0 nm to a maximum of approximately 1.50 mJ/m2 at tTa = 0.3 nm." (Sec. IV, p. 5, Fig. 6(a))

**Internal evidence.** Δf (Stokes, anti-Stokes) rises 0.35/0.28, 0.67/0.71, 1.24/1.28, 1.71/1.69 GHz from 0 to 0.3 nm, then 1.54/1.73. So D/Ms rises monotonically to 0.3 nm. D does too only with a fixed Ms. With measured Ms it is 0.28, 0.53, 1.00, 0.85, 0.62: a maximum at 0.2 nm and about 3–3.6 times rise, not "nearly sixfold". At 0 nm the lines are broad and the +H/−H intensity order is opposite to all other samples (Figs. S8(a),(b) against 5 and S8(c)–(h)) while the peak order is not. A label swap in either would change the sign of this small shift.

**Literature.** Intermixing reducing Ms is reported [C-004].

**Alternatives.** Ms convention (above); a mislabelled field polarity at 0 nm.

**Standard practice.** One film per thickness; no repeats (P-16).

**Strongest reading.** Non-reciprocity grows with Ta up to 0.3 nm; D rises from 0 to 0.2 nm under either Ms choice.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(d), 6(a), S8
- **Would settle it:** Live-layer Ms per sample, and a check of the 0 nm field polarity.
- **Summary:** The monotonic trend and the sixfold factor hold only for a fixed Ms; measured Ms gives a peak at 0.2 nm.

### D-04: Saturation above 0.3 nm

**Check.** One point lies above 0.3 nm, and its Stokes and anti-Stokes values differ (1.36, 1.53). With measured Ms it is lower than at 0.3 nm. No data support a statement about thicker Ta.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)
- **Would settle it:** BLS at 0.5 and 0.6 nm.
- **Summary:** A single point beyond 0.3 nm cannot establish saturation.

### D-05: Origin of DMI in the 0 nm film

**Check.** A non-zero D in nominally symmetric Pt/ferromagnet/Pt is reported [C-002]. No measurement here tests growth or mixing as the cause; [28] was not opened [C-012]. The reversed intensity order at 0 nm (D-03) should be excluded first. The claim is hedged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; C-002
- **Would settle it:** Interface analysis and repeated 0 nm spectra.
- **Summary:** Plausible and precedented, but the cause is not tested and the 0 nm spectra need checking.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
