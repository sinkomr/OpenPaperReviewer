# Group D: Planar Hall effect and AMR measurements

### D-01: PHE angular period

**Check.** Fig. 4a: minima at 45° and 225°, maxima at 135° and 315°, for 2 to 14 T at 2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows exactly this pattern at all fields.

### D-02: Spurious contributions handled

**Claim (verbatim).** "We considered all these factors and plotted the angular dependence of PHE as shown in Fig. 4(a)." (Sec. II, p. 5)

**Internal evidence.** Fig. 4a at 2 K and 14 T is centred on zero (±0.19 µΩcm). Fig. 4c at the same temperature and field runs from -0.11 to +0.27 µΩcm, centred on +0.08. Centres at 50, 100, 200 K are about 0.22, 0.43, 0.70 µΩcm, larger than the signal there. These are field-even offsets of about 0.7 to 2% of rho_xx, as contact misalignment would give. Fig. 4c may be shifted for clarity, but neither the caption nor the text says so, and the 2 K and 10 K traces coincide.

**Literature.** None.

**Alternatives.** Deliberate vertical shifts; longitudinal pickup.

**Standard practice.** State offsets and subtraction; show raw and symmetrised data (P-10).

**Strongest reading.** Field-odd Hall signal was removed by averaging; the even offsets are not explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a,c
- **Would settle it:** Raw transverse data at both field signs and the subtraction applied.
- **Summary:** Large offsets remain in Fig. 4c and the processing applied to each figure is not stated.

### D-03: Definition of the PHE amplitude

**Claim (verbatim).** "where, ∆ρxy = ρ∥ − ρ⊥ ." (Sec. II, p. 5, below Eq. (1))

**Internal evidence.** Eq. (2) at phi = 0 gives rho_par = rho_perp - Delta rho, so Delta rho = rho_perp - rho_par. Fig. 5b has rho_par < rho_perp. With the printed Delta rho_xy = rho_par - rho_perp, Eq. (1) is positive at 45°, but Fig. 4a is negative there. The definition should be rho_perp - rho_par.

**Literature.** None needed.

**Alternatives.** Typographical slip.

**Standard practice.** Consistent definitions (P-6).

**Strongest reading.** Eq. (1) with rho_perp - rho_par matches the sign of the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (2), Figs. 4a, 5b
- **Would settle it:** Correct the definition.
- **Summary:** With this definition Eq. (1) gives the opposite sign to the data and conflicts with Eq. (2).

### D-04: PHE amplitude equals anisotropy

**Claim (verbatim).** "The quantity ∆ρxy , therefore, represents the difference between the resistivities for the two field orientations and determines the amplitude of the PHE." (Sec. II, p. 5; Figs. 4b, 5b)

**Internal evidence.** From Fig. 4b (PHE) against Fig. 5b (rho_perp - rho_par from AMR), both at 2 K, in µΩcm: 2 T 0.027 vs 0.08; 8 T 0.17 vs 0.52; 14 T 0.38 vs 1.14 (reading uncertainty about 0.005 and 0.04). The ratio is about 3 at every field. Relatedly, Fig. 5 has rho = 2.44 to 2.52 µΩcm at 2 T and 2 K, below the zero-field residual value of about 3.9 µΩcm in Fig. 1a although MR is positive; extrapolating Fig. 5b to zero field gives about 2.3, and rho_par rises by about 50% to 14 T against 81% in Fig. 3.

**Literature.** For a conductor isotropic in the rotation plane the identity of the two amplitudes follows from rotating the resistivity tensor; [31] and [32] use it [C-009].

**Alternatives.** Different crystals or contact geometries for the PHE, AMR and Fig. 1 measurements, with geometric factors that are not right; an anisotropic rotation plane (orientation not stated), where the two need not be equal. The paper states neither samples nor orientation.

**Standard practice.** PHE and AMR from the same device, geometry stated, absolute values matching rho(T) (P-11, P-15).

**Strongest reading.** Both PHE and AMR show a sin/cos-type angular anisotropy that grows with field; their absolute magnitudes are mutually inconsistent as presented.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a,b, 5a,b
- **Would settle it:** Sample, contact and orientation table; PHE, AMR and zero-field rho from one device with the same geometric factors.
- **Summary:** The PHE gives a difference three times smaller than the AMR measures at the same temperature and fields.

### D-05: Two field regimes of the amplitude

**Claim (verbatim).** "In the weak-field regime (≤ 8T), the PHE amplitude exhibit a quadratic dependence on the magnetic field, while in the strong-field regime (≤ 8T), it exhibits a linear dependence." (Sec. II, p. 5; Fig. 4b)

**Internal evidence.** Fig. 4b: 8 to 14 T lies on a line. Below 8 T the fit gives about 0.011 at 2 T against 0.027 measured, and a point of about 0.012 is plotted at 0 T, where the amplitude should vanish (and at 2 K the sample is superconducting at zero field). The second range should read above 8 T. No fit quality is given.

**Literature.** None.

**Alternatives.** An offset in amplitude extraction.

**Standard practice.** Fit with uncertainties (P-12).

**Strongest reading.** The amplitude grows faster than linearly at low field and about linearly from 8 to 14 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Amplitude uncertainties and a log-log slope; explain the 0 T point.
- **Summary:** Linear above 8 T holds; the quadratic fit misses the lowest points and one range is misprinted.

### D-06: Amplitude falls with temperature

**Check.** Fig. 4d falls from about 0.365 µΩcm at 2 K to 0.063 at 200 K, matching the peak-to-peak values in Fig. 4c (for Eq. (1) the peak-to-peak signal equals the amplitude).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Summary:** The peak-to-peak signal in Fig. 4c and the values in Fig. 4d fall on warming.

### D-07: Temperature data fitted by Eq. (1)

**Claim (verbatim).** "The experimental data were fitted using eq. 1, with the corresponding fitting is shown as black solid lines." (Sec. II, p. 6; Fig. 4c)

**Internal evidence.** A fit of c0 + c1 sin 2phi + c2 cos 2phi to the digitised points puts the maximum at 153° for 200 K, against about 130 to 135° for 50 and 100 K (and 135° for 2 K by eye). Eq. (1), even with a constant, peaks at 45° or 135°. The 200 K dotted curve follows the data, so another term was fitted.

**Literature.** None.

**Alternatives.** An added cos 2phi term, from longitudinal pickup or an angle offset, not described.

**Standard practice.** State the fit function (P-10).

**Strongest reading.** Lower-temperature traces follow Eq. (1) with a constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; Eq. (1)
- **Would settle it:** The fit function and parameters for each trace.
- **Summary:** The 200 K curve peaks near 153 degrees, which Eq. (1) cannot produce.

### D-08: rho_perp and rho_par both rise

**Check.** Fig. 5b: rho_perp 2.52 to 4.65 and rho_par 2.44 to 3.51 µΩcm from 2 to 14 T. The trend stands; the absolute scale is discussed under D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** Fig. 5b shows both rising, rho_perp faster.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
