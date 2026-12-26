# Group D: Magnetism

Re-read for this group: p. 3 (methods), p. 8, Fig. 4(c,d) (rendered at 220 dpi), Fig. S7.

Reviewer's reference numbers used below (my calculations, stated so they can be checked): Eu density n = 1/a³ = 1.55×10²² cm⁻³ for a = 0.4015 nm; for Eu2+ (g = 2, J = 7/2) at B = 0.1 T, M = 1.41/(T − θ) μB/Eu, so 1/M = 33.3 (μB/Eu)⁻¹ at 50 K for θ = 3 K; saturation demagnetising field of a fully magnetised film μ0Ms = μ0 n 7μB ≈ 1.26 T; dimensionless SI Curie constant C = μ0 n g²J(J+1)μB²/3kB ≈ 2.5 K.

### D-01: Saturation magnetisation 7.9 μB/Eu

**Claim (verbatim).** "The saturation magnetization was 7.9 μB/Eu, which is close to the theoretical magnetic moment of Eu2+ (7.0 μB/Eu)." (p. 8; Abstract s6)

**Internal evidence.** Fig. 4(c): at 2 K the out-of-plane M reaches ≈7.9 μB/Eu at 5 T and is nearly flat above ≈3 T; curves at 4 and 6 K approach the same value. The value exceeds the gJ = 7 μB limit by 13%, which the paper acknowledges and attributes to thickness (D-02). Not stated: how the diamagnetic STO substrate and holder background was removed, how large the film moment is relative to it (P-23), and the uncertainty (P-22). The per-Eu normalisation assumes stoichiometric EuTaO3 (A-02).

**Literature.** EuMoO3 films reached 6.8 μB/Eu [C-004].

**Alternatives.** An error in background subtraction or composition would shift the value; the size of the moment is nonetheless of the Eu2+ scale and not of Eu3+.

**Standard practice.** Background subtraction and normalisation described with uncertainties (magnetometry card items 2, 5). The value beyond the theoretical limit is acknowledged (P-12).

**Strongest reading.** As claimed: the magnetisation saturates at 2 K and high field at a value of the Eu2+ scale, 7.9 μB per assumed Eu, with an unquantified normalisation uncertainty of order 10-30%.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Excess moment from thickness error

**Claim (verbatim).** "The slight discrepancy from the theoretical value is likely attributed to errors in the t measurement (i.e., film volume estimation), as shown in Fig. S7." (p. 8)

**Internal evidence.** Fig. S7 shows stylus thicknesses smaller than RHEED and XRD-fringe thicknesses by up to 36% and 23% for the 12 and 25 nm GSO films. A 13% underestimate would give 7.0 μB/Eu, so the sign and size fit. But the magnetometry film's thickness was measured only by stylus (Fig. S7 shows one stylus point labelled "58 nm On STO", while Fig. 4(c) calls the film 57 nm), and no independent thickness exists for it. Background subtraction and composition, which also shift the value, are not considered. A further internal check: with the same normalisation, the 1/M slope in Fig. 4(d) matches the full Eu2+ Curie constant (≈33 at 50 K, vs 33.3 computed); if the volume were 13% too small, the measured Curie constant would have to be 13% too large, giving ≈29.5 at 50 K. The two normalisation checks therefore disagree by ≈11%.

**Alternatives.** Background over-subtraction; Eu-rich composition. Not excluded.

**Standard practice.** Thickness of the measured film by XRR or fringes (P-31).

**Strongest reading.** Thickness error of the size seen on other films could explain the excess; for this film it is untested, and the Curie-constant check does not support a 13% volume error.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4(c,d), Fig. S7
- **Would settle it:** X-ray reflectivity thickness of the STO magnetometry film and a stated background-subtraction procedure.

### D-03: No hysteresis

**Check.** Fig. 4(c) shows single smooth M(B) curves through the origin at all temperatures, with no visible opening; whether both sweep directions are plotted is not stated. The cited EuMoO3 work also saw no appreciable hysteresis [C-004]; the EuNbO3 abstract does not address hysteresis [C-003]. As an observation it is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Tc = 3 K from the Curie-Weiss extrapolation

**Claim (verbatim).** "The Curie temperature of Tc = 3 K was determined by extrapolating the Curie-Weiss linear fit to 1/M = 0." (p. 8; Abstract: "approximately 3 K")

**Internal evidence.** Fig. 4(d): 1/M at 0.1 T is linear from ≈5 to 50 K and extrapolates to zero near 2-3 K; the lowest point (2 K) lies just above the line's end. The slope agrees with a full Eu2+ Curie constant (see preamble), which supports the Eu2+ picture. Three limits: (1) the intercept of a Curie-Weiss fit is the Weiss temperature θ, a measure of net exchange; equating it with the ordering temperature is an approximation, and no ordering signature is shown (no M(T) kink or spontaneous moment, no zero-field-cooled/field-cooled curves, no heat capacity) with data stopping at 2 K; (2) the field is out-of-plane on a thin film and no demagnetising correction is stated. For N = 1 the measured 1/M extrapolates to θ − C, so the apparent intercept lies about C ≈ 2.5 K below the intrinsic θ (my estimate, assuming full Eu2+ density); the intrinsic θ could be ≈5 K; (3) fit range, residuals and uncertainty are not given.

**Literature.** The EuMoO3 precedent determined its Curie temperature the same way, "deduced from a linear fit to the 1/M data" [C-004]; the method is common practice for these compounds, but it inherits the same limits.

**Alternatives.** Nothing changes the conclusion that the interactions are net ferromagnetic (positive intercept); the numerical value is uncertain by at least the demagnetising shift.

**Standard practice.** State the Curie-Weiss range and corrections (P-24, magnetometry card item 7), apply the demagnetising correction (item 6), and show a direct ordering signature (P-19).

**Strongest reading.** A positive Curie-Weiss intercept of ≈3 K in uncorrected out-of-plane data, implying net ferromagnetic Eu-Eu exchange with a Weiss temperature of a few kelvin; an ordering temperature of 3 K is not measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), p. 8; C-004
- **Would settle it:** in-plane low-field M(T) (zero-field-cooled and field-cooled) down to about 0.5 K, or heat capacity, on the same film, with the demagnetising correction stated.

### D-05: EuTaO3 is a ferromagnetic metal with Tc ≈ 3 K

**Claim (verbatim).** "Magnetization and electrical transport measurements revealed that EuTaO3 is a ferromagnetic metal with a Curie temperature of approximately 3 K." (Abstract s2; Summary)

**Internal evidence.** Metallic: shown for the GSO and LSAT films (B-01). Ferromagnetic: the evidence is a positive Weiss intercept (D-04), near-saturation of M at 2 K and 5 T (D-01), an AHE that follows M (E-02) and a 1.5% resistivity drop on GSO only (B-06, B-07). None of these shows a spontaneous, long-range ordered moment: there is no remanence or hysteresis (D-03), no M(T) anomaly, and the lowest temperature, 2 K, is only 1 K below the stated Tc. Saturation at 2 K and 5 T does not by itself discriminate: a free Eu2+ paramagnet at 2 K has gJμBB/kBT ≈ 12 at 5 T and is also near saturation. In an out-of-plane thin film, demagnetisation (≈1.26 T at full Ms, my estimate) suppresses remanence even for a true ferromagnet, so the absence of hysteresis is not evidence against order either; an in-plane measurement would be informative. Magnetisation was measured only on the STO film (700 °C) and transport only on GSO and LSAT films (900 °C), so the "ferromagnetic metal" combines properties of different films (P-39).

**Literature.** Sister compounds EuNbO3 [C-003] and EuMoO3 [C-004] are reported as ferromagnetic metals with Tc of about 6 and 5 K, and an Eu2+-Ta oxynitride orders ferromagnetically near 7 K [C-008]; ferromagnetic order in EuTaO3 is therefore plausible. The cited EuMoO3 work could not measure magnetisation on GSO because "GSO itself is magnetic" [C-004].

**Alternatives.** A paramagnet with ferromagnetic correlations that orders below 2 K (or not at all); for the GSO transport anomaly, a substrate effect [C-009].

**Standard practice.** CL-EXOTIC-GROUND-STATES item 1 and CL-PHASE-TRANSITIONS items 1 and 3 (P-19, P-21) ask for a measurement coupling to the order parameter below Tc and a thermodynamic signature.

**Strongest reading.** Metallic EuTaO3 films contain Eu2+ local moments with net ferromagnetic exchange (Weiss intercept ≈3 K, uncorrected) that couple to the conduction electrons; long-range ferromagnetic order at ≈3 K is plausible but not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4(c,d), Fig. S5, p. 8; C-004; C-009
- **Would settle it:** in-plane M(T) and M(B) of a metallic film down to well below 3 K showing a spontaneous moment, ideally with heat capacity or a field-dependent resistivity anomaly on the same film.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (E-02), D-04 (B-07), D-05 (E-03, F-01, F-05)
- Registry changes made in this phase: none
