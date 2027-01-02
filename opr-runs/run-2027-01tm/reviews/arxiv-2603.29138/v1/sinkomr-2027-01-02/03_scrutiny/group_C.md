# Group C: Anomalous Hall effect and transport parameters

### C-01: Anomalous Hall resistivity values

**Claim (verbatim).** "The anomalous Hall resistivity undergoes a twentyfold increase from 0.15 mΩ cm at 2 K to 3.2 mΩ cm at 300 K." (Results, p. 5; Fig. 2a)

**Internal evidence.** Fig. 2a is in µΩ cm: about 3.2 µΩ cm at 300 K, about 0.15 at the 2 K peak. The text's mΩ cm is 1000 times too large; the ratio 21 is right.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Units. (P-3)

**Strongest reading.** Values hold in µΩ cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Correcting units.
- **Summary:** Units should be µΩ cm.

### C-02: Measured AHC up to 1400 S/cm, twice earlier

**Claim (verbatim).** "not only reaches up to 1400 S/cm" (Results, p. 5; Fig. 2b; Abstract ('giant intrinsic'))

**Internal evidence.** From Fig. 2a and rho_xx: 300 K, 3.2/(53^2+3.2^2) (µΩ cm)^-1 = 1140 S/cm; 2 K peak, 0.165/10.85^2 = 1400 S/cm. The 1400 is the total Hall conductivity at the 1.5 T knee at 2 K, which includes the ordinary term; by 9 T it is about 600-700 S/cm (Fig. 2b). No ordinary Hall term is subtracted and no uncertainty is given. Sample 2 gives about 1300 S/cm (Fig. S16).

**Literature.** Earlier single crystals: about 600 S/cm [C-001, C-006].

**Alternatives.** Ordinary Hall contribution at 2 K; geometry-factor error in rho.

**Standard practice.** Extrapolate the high-field Hall data to zero field; state the geometric uncertainty. (P-3, P-2)

**Strongest reading.** A large anomalous Hall conductivity of about 1100-1300 S/cm, about twice the earlier value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-b; C-001
- **Would settle it:** An anomalous-Hall extraction with ordinary term removed and contact-geometry error.
- **Summary:** About 1100-1300 S/cm is shown; 1400 is the peak of the total Hall response at 2 K.

### C-03: Intrinsic AHC from the 3D nodal flat band

**Claim (verbatim).** "This strongly supports that the intrinsic AHC in Fe₃Ga originates from the 3D nodal flat-band rather than extrinsic mechanisms, such as the side-jump" (SI S1; Fig. S5; Summary)

**Internal evidence.** Fig. S5 shows the AHC nearly independent of sigma_xx, which is the usual mark of the intrinsic-type (rho_xy proportional to rho_xx^2) regime. Side jump scales the same way, so this scaling does not exclude it, although the text says it does.

**Literature.** By the argument of SI S1 itself, any term with rho_xy proportional to rho_xx^2 gives a sigma independent of sigma_xx; the side-jump term scales this way (general transport theory, reasoning not sourced here), so the scaling does not separate the two.

**Alternatives.** Side jump; Berry curvature spread over many bands.

**Standard practice.** Fit rho_xy = a rho_xx0 + b rho_xx^2 and compare b with a calculation. (P-3, P-4)

**Strongest reading.** The AHC is consistent with an intrinsic-type (scattering-independent) mechanism; its band origin is not identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; paper: Fig. S13a
- **Would settle it:** A calculation at the measured cell reproducing sigma(T).
- **Summary:** Scattering independence is shown; exclusion of side jump and a flat-band origin are not.

### C-04: Two-carrier fit parameters

**Claim (verbatim).** "yielding majority electrons: nₑ = 4.25 × 10²³ cm⁻³, μₑ = 10 cm² V⁻¹ s⁻¹; minority holes: nₕ = 2.27 × 10²⁰ cm⁻³, μₕ = 4300 cm² V⁻¹ s⁻¹." (Results, pp. 5-6; Fig. 2d (n_e = 4.25e23 cm^-3, n_h = 2.27e20 cm^-3, mu_h = 4300 cm^2/Vs))

**Internal evidence.** With the printed values, e(n_e mu_e + n_h mu_h) = 1.602e-19 x (4.25e24 + 9.76e23) = 8.4e5 S/cm, so rho_xx(0) = 1.19 µΩ cm; the paper's measured value is 10.85 µΩ cm, 9 times larger. The printed values give rho_yx peaking at 0.13 µΩ cm near 3 T and 0.029 at 15 T, against the plotted fit of 0.155 near 2 T and 0.06 at 15 T. The same model gives about +23% MR at 33 T against +2% measured (Fig. 2c). The model has no anomalous Hall term although the sample is a ferromagnet whose Hall signal saturates with M. The fit stops at 15 T; Fig. 2c shows rho_yx rising again to 0.2 µΩ cm at 33 T, where the printed model is slightly negative. n_e is 21 electrons per formula unit.

**Literature.** None needed.

**Alternatives.** The low-field knee is the anomalous Hall saturation, not a second carrier.

**Standard practice.** Separate the anomalous term, fit rho_xy and rho_xx together, use the full field range. (P-3, P-6)

**Strongest reading.** No carrier density or mobility is established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c-d; paper: pp. 5-6
- **Would settle it:** A joint fit with an anomalous term to 33 T.
- **Summary:** The printed parameters give rho_xx = 1.2 µΩ cm against 10.8 measured, and the fit omits the anomalous Hall term and the data above 15 T.

### C-05: Hall slope change and MR show EF near Weyl points

**Claim (verbatim).** "The exceptionally large AHC, the slope transition observed in the Hall effect, and the distinctive MR under high steady magnetic fields together provide compelling evidence that the Fermi level nearly intersects Weyl points" (Results, p. 6)

**Internal evidence.** The knee is at about 1.3-1.5 T at all temperatures. A magnetisation of 6.5 µB per 50 Å^3 (a = 5.85 Å) gives mu0 M = 4 pi 1e-7 x 6.5 x 9.27e-24 / 5.0e-29 = 1.5 T, the field at which a thin plate magnetised along its normal saturates (sample dimensions are not given; a thicker bar would saturate at a lower field). A large AHC and a few-percent MR occur in many ferromagnets.

**Literature.** None needed.

**Alternatives.** Demagnetisation-limited saturation for the knee; ordinary orbital and magnetic-scattering MR.

**Standard practice.** Exclude the saturation field first. (P-4, P-16)

**Strongest reading.** The knee marks magnetic saturation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: Fig. 3c
- **Would settle it:** Show that the knee does not move with sample shape.
- **Summary:** The Hall knee coincides with the demagnetising field of a thin plate from the measured moment, so it need not indicate Weyl points.

### C-06: MR quadratic then linear to 33 T

**Check.** Fig. S4: a quadratic follows the data up to about 12-15 T and a straight line above. Below about 2 T there is a separate step from magnetisation rotation. As claimed above the saturation field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** Fig. S4 shows it above saturation.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
