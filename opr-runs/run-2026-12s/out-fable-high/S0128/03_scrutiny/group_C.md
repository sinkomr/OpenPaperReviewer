# Group C: Transport decomposition near the Curie temperature

Passages re-read for this group: p. 5; Methods pp. 8–9; Figs. 3g and 4; Extended Data Figs. 2–4 (panels cropped at 400 dpi). Units of S are 10⁻⁷ V K⁻¹ throughout.

### C-01: S_xy stays finite across T_C and does not follow M_s

**Claim (verbatim).** "For both samples, the T dependence of Sxy does not follow that of Ms, showing finite values across the ferromagnetic-paramagnetic phase transition." (p. 5; Fig. 4a,b)

**Internal evidence.** Fig. 4a (a = 0, T_C = 480 K): S_xy = −0.50 ± 0.10 at 480 K, −0.23 ± 0.09 at 498 K, −0.16 ± 0.09 at 516 K, −0.11 ± 0.10 at 534 K, −0.06 ± 0.08 at 551 K. Fig. 4b (a = 0.2, T_C = 450 K): −0.39 ± 0.07 at 447 K, −0.13 ± 0.05 at 465 K, −0.07 ± 0.07 at 485 K. So the measured S_xy is non-zero at T_C in both samples, and above it for two or three points in a = 0 and one in a = 0.2; the abstract's "a series of … samples" is two of the four (P-15, P-19). The measurement was made in an in-plane field of 0.33 T (p. 4, Methods), while M_s is the zero-field Arrott intercept. The two are not the same magnetization: at 480 K the a = 0 sample has μ0M ≈ 0.12 ± 0.02 T at 0.33 T (Extended Data Fig. 2a), 17 % of M_s at 335 K (0.72 T). The comparison the claim makes is between an in-field response and a spontaneous one (P-23, P-24).

**Literature.** A Nernst signal from field-induced magnetization around T_C is ordinary: the paper's ref. 52 measured the effect "under an applied magnetic field of 2kOe" and reports a "pronounced Nernst signal near Tc" [C-005]. Ref. 32, where "Syx is zero above Tc", measured hysteresis loops at zero field [C-001].

**Alternatives.** (i) Conventional anomalous Nernst response to M(H = 0.33 T, T). The size is of the right order: S_xy/μ0M (in 10⁻⁷ V K⁻¹ T⁻¹) is 0.93/0.72 = 1.3 at 335 K, 0.82/0.52 = 1.6 at 407 K, 0.65/0.385 = 1.7 at 441 K, 0.61/0.26 = 2.3 at 459 K (using M_s) and 0.50/0.12 = 4.2 at 480 K (using M at 0.33 T). The ratio rises throughout the ordered phase and is about twice as large at 480 K as at 459 K. (ii) A temperature offset between the camera and the magnetometer (B-08): at 470 K, M_s alone is 0.165 T, which would bring the 480 K ratio to 3.0 or below. (iii) A spread of T_C within the sample (A-02, A-03). Nothing in the paper separates these from a new contribution: there is no field dependence of the LIT signal and no M(H) for a = 0.2 near T_C.

**Standard practice.** Compare S_xy and M at the same field, or extrapolate both to zero field (P-23). The one in-field Hall isotherm above T_C (500 K, Extended Data Fig. 4a) reads 0 ± 0.05×10⁻⁸ Ω m at 0.33 T, which taken at face value favours the paper; but its shape, flat to about 0.8 T and then rising, is not that of a paramagnet, the two a = 0.2 curves at high temperature are noisy, and the paper does not use it.

**Strongest reading.** In 0.33 T, S_xy of the a = 0 and a = 0.2 samples is non-zero at T_C and for some tens of kelvin above, and falls more slowly than the zero-field M_s. Whether it departs from the in-field magnetization is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b; Methods p. 8 (0.33 T); Extended Data Fig. 2a,c; C-005; C-001
- **Would settle it:** The LIT signal against field at fixed temperatures just below, at and above T_C, extrapolated to zero field, plotted with M(H, T) of the same bars.
- **Summary:** S_xy measured in 0.33 T is non-zero at and just above T_C, but it is compared with the zero-field M_s; the in-field magnetization is also non-zero there.

### C-02: ρ_AHE and S_II fall to zero exactly at T_C

**Claim (verbatim).** "On the other hand, ρAHE (Extended Data Fig. 4) and thus SII decrease to zero exactly at TC following Ms." (p. 5)

**Internal evidence.** Extended Data Fig. 4c: for a = 0, ρ_AHE falls from 2.0 (389–407 K) to 1.07 (459 K) and 0.2 (480 K) ×10⁻⁸ Ω m; for a = 0.2 from 2.5 (344 K) to 0.5 (447 K). The last plotted points are at or just below T_C and are not zero (10 % and 20 % of the maxima); no point is plotted above T_C, although Fig. 4a,b shows S_II = 0 at every temperature above it. ρ_AHE is "defined as the intercept value of linear fitting for ρxy_odd in the range of 2–3 T" (Methods), that is, the spontaneous part; like M_s it vanishes above T_C by construction and says nothing about the Hall response at 0.33 T (P-10, P-24). The plotted ρ_AHE temperatures coincide with the LIT temperatures (335, 353, … 480 K), while the isotherms shown in Extended Data Fig. 4a,b are about a dozen per sample with only 500 K labelled above 380 K; how values at the LIT temperatures were obtained near T_C is not stated (P-8).

**Literature.** Extraction of the anomalous part by extrapolating the high-field Hall data to zero field is the usual practice [C-002], and it is the right definition for a fully magnetized sample. Ref. 10 states the condition: "we assume a fully magnetized ferromagnet and disregard the magnetic-field-dependent contributions" [C-002]. Near and above T_C that condition does not hold.

**Alternatives.** Not an alternative but a consequence: the contrast "surviving S_xy, vanishing ρ_AHE" is partly built into the two definitions, one in-field and one extrapolated to zero field.

**Standard practice.** Compare like with like: ρ_xy_odd at 0.33 T (with the same demagnetizing correction) against S_xy at 0.33 T (P-24). The data to do so exist in Extended Data Fig. 4a,b but are not tabulated near T_C.

**Strongest reading.** The zero-field-extrapolated anomalous Hall resistivity falls steeply towards T_C and is small there (0.2×10⁻⁸ Ω m at 480 K for a = 0). "Exactly at TC" and the values above T_C are not shown, and the in-field Hall response at 0.33 T is not reported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 4a–c; Methods p. 9; Fig. 4a,b; C-002
- **Would settle it:** ρ_xy_odd at the LIT field for closely spaced isotherms through T_C, shown with the isotherms themselves.
- **Summary:** The zero-field intercept does fall towards T_C, but it is the spontaneous part by definition, is not shown above T_C, and is not the Hall response at the field where S_xy was measured.

### C-03: The anomaly belongs to α_xy, not ρ_xx

**Check.** S_I = ρ_xx α_xy, and Extended Data Fig. 3b shows ρ_xx of a = 0 varying smoothly from about 3.9 to 4.05×10⁻⁶ Ω m between 453 and 493 K (a = 0.2: 5.4 to 5.5), with no feature that could produce a 50 % change in S_I. The attribution is arithmetic and holds whatever the origin of the S_I feature (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 3b; Eq. (2)
- **Summary:** ρ_xx changes by a few per cent through T_C, so any feature of S_I there is a feature of α_xy.

### C-04: Peak-like behaviour of S_I around T_C

**Claim (verbatim).** "the SI term in Eq. (2) exhibits a peak-like behavior around TC for both the samples" (p. 5; Fig. 4a,b, middle panels)

**Internal evidence.** S_I is not measured; it is S_xy − S_II (the plotted values add up: at 335 K, −0.58 − 0.37 = −0.95 against S_xy = −0.93). For a = 0 the sequence is −0.17 (441 K), −0.28 ± 0.07 (459 K), −0.44 ± 0.11 (480 K), −0.24 ± 0.10 (498 K): a local maximum made by one point, which exceeds its neighbours by 0.16 and 0.20, that is 1.2 and 1.3 combined error bars. It is not the largest |S_I| in the panel: −0.58 at 335 K and −0.49 at 353 K are larger. For a = 0.2 the sequence is −0.27 (396 K), −0.33 ± 0.07 (414 K), −0.34 ± 0.07 (430 K), −0.28 ± 0.07 (447 K), −0.13 (465 K): a broad maximum 20–35 K below T_C, about one error bar above the low-temperature level of −0.20 to −0.22 (P-21). The error bars of S_I equal those of S_xy, so the uncertainty of S_II is not included (P-4).

**Literature.** None needed.

**Alternatives.** The maximum follows from the subtraction: S_xy is monotonic in both samples, and S_II is forced to zero at T_C by the definition of ρ_AHE (C-02) while S_xy, measured in field, is not (C-01). Any in-field Nernst signal that outlasts the zero-field Hall intercept gives a bump in S_I at T_C. Its existence also depends on the sign given to S_II (C-06) and its position on the temperature registration (B-08).

**Standard practice.** A feature claimed as a peak is normally shown with several points across it and tested against the error bars (P-21); robustness to the definition of ρ_AHE would be shown (P-10).

**Strongest reading.** The derived S_I does not vanish at T_C; for a = 0 it has a one-point local maximum there of about 1.2–1.3 error bars, and for a = 0.2 a broad maximum below T_C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Extended Data Fig. 4c; Methods p. 9
- **Would settle it:** Temperature steps of 2–5 K through T_C, with S_II computed from the Hall response at the LIT field and its uncertainty propagated.
- **Summary:** S_I is S_xy minus S_II; its maximum is one point of about 1.2 error bars for a = 0, lies below T_C for a = 0.2, and follows from subtracting a zero-field quantity from an in-field one.

### C-05: Peak of α_xy near T/T_C = 1

**Claim (verbatim).** "Figure 4c shows αxy as a function of T normalized by TC for the Mn1-aCraSb samples with a = 0 and 0.2, which shows the peak near T/TC = 1" (p. 5; Fig. 4c)

**Internal evidence.** The plotted values reproduce as S_I/ρ_xx: at 480 K, −0.44×10⁻⁷ V K⁻¹ / 4.0×10⁻⁶ Ω m = −1.1×10⁻² A K⁻¹ m⁻¹ (plotted −1.11); at 389 K, −0.32×10⁻⁷/3.53×10⁻⁶ = −0.91×10⁻² (plotted −0.91) (P-16). For a = 0 the point at T/T_C = 1.00 is −1.11 ± 0.27, its neighbours −0.73 ± 0.19 (0.955) and −0.59 ± 0.26 (1.035): differences of 0.38 and 0.52, or 1.2 and 1.4 combined error bars. The panel is cut at T/T_C = 0.8. The three a = 0 points below that, taken from Fig. 4a and Extended Data Fig. 3b, are −0.58/3.27 = −1.77, −0.49/3.36 = −1.46 and −0.39/3.45 = −1.13 ×10⁻² A K⁻¹ m⁻¹ at T/T_C = 0.70, 0.735 and 0.77: all as large as or larger than the "peak". With them, α_xy of a = 0 falls from −1.8 to −0.45 between 0.70 and 0.92 T_C, rises to −1.1 at T_C on one point, and falls again (P-10, P-20). For a = 0.2 the largest values are −0.66 ± 0.16 at T/T_C = 0.92 and 0.955; the point nearest T_C (0.993) is −0.52 ± 0.13, and the low-temperature level is −0.44 to −0.48. That is a maximum below T_C of about one error bar, not a peak at T/T_C = 1. The caption's "both of which show the peak near T/TC = 1" holds for a = 0 in the sense just given, not for a = 0.2 (P-17).

**Literature.** None needed.

**Alternatives.** As for C-04, of which this is a rescaling: the subtraction of a zero-field S_II from an in-field S_xy, the sign of S_II (C-06) and the temperature registration (B-08).

**Standard practice.** Show the whole measured range, several points through the feature, and uncertainties that include every input (P-4, P-21).

**Strongest reading.** The derived α_xy is non-zero at T_C in both samples. In a = 0 one point at T_C stands 1.2–1.4 error bars above its neighbours; in a = 0.2 there is no maximum at T_C.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 4a,b,c; Extended Data Fig. 3b
- **Would settle it:** α_xy over the full measured range with 2–5 K steps through T_C for a = 0, 0.2 and 0.4, with propagated uncertainties.
- **Summary:** For a = 0 the peak is a single point 1.2–1.4 error bars above its neighbours and smaller than the unplotted values below 0.8 T_C; for a = 0.2 the maximum lies below T_C.

### C-06: How S_xy, S_I and S_II were obtained

**Claim (verbatim).** "Sxy is analyzed from the LIT results (see Methods), SI and SII by measuring the T dependence of Sxx, ρxx, and ρAHE as shown in Extended Data Figs. 3 and 4" (p. 5)

**Internal evidence.** Magnitudes reproduce. For a = 0 at 407 K, ρ_AHE S_xx/ρ_xx = 2.02×10⁻⁸ Ω m × 9.9×10⁻⁶ V K⁻¹ / 3.6×10⁻⁶ Ω m = 5.6×10⁻⁸ V K⁻¹, against |S_II| = 0.55×10⁻⁷ plotted (P-16). The sign does not follow from what is printed. Eq. (2) reads S_II = −ρ_AHE α_xx; ρ_AHE is plotted positive (Extended Data Fig. 4c) and S_xx, hence α_xx, is negative (Extended Data Fig. 3a), so Eq. (2) gives S_II > 0. Fig. 4a,b plots S_II negative, the same sign as S_xy. Either ρ_AHE is plotted in a convention opposite to that of Eq. (2), or the sign of S_II is not the one Eq. (2) gives; the paper states no convention linking the Hall geometry (out-of-plane field, PPMS) to the LIT geometry (in-plane field), and the sign of S_xy is itself fixed by comparison (B-04). The point decides the result: with S_II of the opposite sign, S_I = S_xy − S_II for a = 0 would be −1.30, −1.37, −1.13, −0.94, −0.57, −0.23 at 335, 407, 441, 459, 480, 498 K, monotonic through T_C with no maximum. Also missing: the conversion from A_odd to S_xy (B-01), the origin of ρ_AHE at the LIT temperatures (C-02), and any uncertainty on S_II (P-2, P-4, P-8).

**Literature.** Ref. 10 uses the same decomposition and reports the sign of each input and term separately: its anomalous Hall resistivities are stated to be negative and its second term positive for all its magnets [C-002]. The present paper gives no such statement.

**Alternatives.** Not applicable.

**Standard practice.** One stated sign convention for all transverse coefficients, checked on a reference sample (P-22).

**Strongest reading.** The analysis is the standard decomposition and its magnitudes reproduce; the relative sign of its two inputs is not documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); Fig. 4a,b; Extended Data Figs. 3a, 4c; Methods pp. 8–9; C-002
- **Would settle it:** The sign convention written out for both geometries, with the Hall and Nernst signs of one bar measured in a single geometry.
- **Summary:** Magnitudes reproduce, but Eq. (2) with the plotted signs gives S_II positive while Fig. 4 plots it negative; with the other sign S_I has no maximum at T_C.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02 (D-02, D-06, E-04); C-05 (E-03, E-04)
- Registry changes made in this phase: none
