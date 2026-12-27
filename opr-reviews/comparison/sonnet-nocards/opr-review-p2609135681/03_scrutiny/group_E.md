# Group E: Upper critical field and coherence length

### E-01: not described by BCS or WHH

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; Sec. III, p. 4; Fig. 4b)

**Internal evidence.** Fig. 4b fits Hc2(T) from the resistive midpoint for one film over 2.0 to 3.05 K (reduced temperature 0.65 to 1.0; the text says data above 1.8 K) with three forms. (a) The "BCS/Gorter-Casimir interpolation" is Eq. 1, H(0)[1-(T/Tc)^2], which the paper itself says describes "the thermodynamic critical field of a type-I superconductor"; that is the temperature dependence of the thermodynamic critical field Hc, not a BCS expression for the upper critical field Hc2 of a type-II film, so rejecting it is not a test of BCS. (b) The WHH form used (Eq. 2) is the orbital-only, spin-free curve; the cited paper (ref. 26, C-008, abstract) is the extension "to include the effects of Pauli spin paramagnetism and spin-orbit impurity scattering", and the paper fits neither. (c) The text says WHH "performs better (R2 = 0.983), consistent with dirty-limit orbital pair breaking", while the abstract says the data are "not well described" by it; the text and abstract differ. R^2 values of 0.968, 0.983 and 0.999 are compared across forms with 1, 1 and 2 free parameters, and no uncertainty or F-test is given. Over a 35 % portion of the reduced-temperature range, nearly any smooth monotonic curve with an adjustable curvature reaches R^2 of 0.99 or above (the reviewer's own check in 05_methods.md, a free-exponent fit to a synthetic WHH curve over the same range gives R^2 of 0.9996). The measured Hc2 near 5 T at 1.8 K is close to the Pauli paramagnetic value that BCS weak-coupling theory gives for Tc of 3.05 K (about 5.7 T, 1.86 T/K times Tc; reviewer's recollection, not verified in this run). That makes spin-paramagnetic limiting an ordinary explanation of curvature stronger than orbital WHH, which the paper does not consider.

**Literature.** C-008 (abstract). No source for the Pauli limit was opened.

**Alternatives.** Spin-paramagnetic and spin-orbit effects; granular or two-dimensional-to-three-dimensional crossover; inhomogeneous Tc making the midpoint criterion field-dependent.

**Standard practice.** Fit the full WHH form with alpha and lambda_so, fit down to low T (P-26, P-4).

**Strongest reading.** An orbital-only WHH curve with no free parameter and a parabolic thermodynamic-field law describe the Hc2 data of this film over 2.0 to 3.05 K less closely than a two-parameter power law; this does not show that BCS or WHH theory fails.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Eqs. 1-3, Sec. III p. 4 (WHH R^2 = 0.983 and "consistent with dirty-limit orbital pair breaking"); C-008
- **Would settle it:** Hc2 down to 0.1 K (dilution data exist for some films) and the full WHH fit with spin terms.

### E-02: failure of the parabola indicates no type-I scaling

**Claim (verbatim).** "this failure indicates that the films do not follow type-I scaling."

**Check.** Eq. 1 is the thermodynamic critical field law for a type-I superconductor; nobody expects an Hc2 measured in fields of several tesla to follow it. That the films are not type I follows from Hc2 of about 5 T, not from the misfit of Eq. 1. The conclusion is not in doubt; the inference is.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III p. 4

### E-03: free-exponent law with n = 3.47

**Claim (verbatim).** "the free-exponent form gives the closest description of the data (R2 = 0.999) with n = 3.47" (Sec. III, p. 4; Abstract; Fig. 4b)

**Internal evidence.** Fig. 4b: the free-exponent curve passes through the data (about 12 points, 2.0 to 3.05 K). The fit has one more parameter than the competing forms (the authors say so). No uncertainty is given for n or Hc2(0), whether Tc was fixed or free is not stated, and the midpoint criterion is not varied. As a description of the plotted points the claim holds. As a quantity ("n = 3.47"), its reliability is unquantified, and the exponent is correlated with Hc2(0) in a fit that covers only the upper third of the temperature range.

**Literature.** None needed for the fit; a power-law exponent above 2 has no theoretical standing in the paper ("only empirically").

**Alternatives.** Any flexible form.

**Standard practice.** Report parameter covariance and a fit over varied ranges (P-3, P-11, P-26).

**Strongest reading.** Over 2.0 to 3.05 K the plotted Hc2 points are well fitted by the empirical form with n of about 3.5; the value carries no stated uncertainty and is not a property of the material.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Sec. III p. 4 ("We treat Eq. 3 only empirically")
- **Would settle it:** the fit with parameter uncertainties and with Hc2 data to low temperature.

### E-04: Hc2(0) of 6.4 T

**Claim (verbatim).** "the free-exponent fit yields µ0 Hc2 (0) ≈ 6.4 T" (Sec. III, p. 4; Abstract: "extrapolates to µ0 Hc2 (0) ≈ 6.4 T")

**Internal evidence.** The paper itself states "all three fits are constrained only by data above 1.8 K, none of them is anchored near T = 0, and their extrapolated zero-temperature critical fields differ substantially" (6.4, 10.9, 13.0 T) and the caption says "illustrating the model-dependence of the zero-temperature extrapolation". The extrapolation is a factor of about two across forms; the abstract states one number without the others. A free exponent of 3.47 forces a flat Hc2 at low T; that is the assumption which fixes 6.4 T, and the fit quality (R^2) does not select it (the reviewer's check: a power law fitted to a synthetic WHH curve with H(0) of 10.4 T over 2.0 to 3.0 K returns R^2 of 0.9996 with H(0) of about 11 T; see 05_methods.md). A measurement of Hc2 at 100 mK is possible with the dilution refrigerator the Methods mention and was not shown. The value 6.4 T also coincides with the 6.40 T critical field reported for a ZrN film of Tc 7.32 K in ref. 8 (C-003, abstract); the paper does not note that its film has a Tc less than half as large.

**Literature.** C-003 (abstract only).

**Alternatives.** Pauli limiting would make Hc2(0) lower than the orbital WHH value; the free-exponent value lies near the Pauli estimate (E-01).

**Standard practice.** P-4, P-26: either measure to low T or report a range.

**Strongest reading.** Hc2 is about 5 T at 1.8 K; the zero-temperature value is between about 6 T and 13 T depending on the form, as the paper itself says in the body.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III p. 4 ("none of them is anchored near T = 0"), Fig. 4b caption
- **Would settle it:** Hc2 at 0.1 to 1 K for this film.

### E-05: coherence length of 7 nm

**Claim (verbatim).** "The films have an extracted coherence length of 7 nm." (Abstract; Sec. III, p. 4)

**Internal evidence.** The arithmetic is right: with Phi0 of 2.068e-15 Wb and mu0 Hc2(0) of 6.4 T, xi = (Phi0/(2 pi x 6.4))^(1/2) = 7.2 nm; 10.9 T gives 5.5 nm and 13.0 T gives 5.0 nm, as the paper says (recomputed in 07_verification.md). So the coherence length is about 5 to 7 nm depending on the Hc2(0) form, a spread of 40 %. The abstract states "The films" (plural) while a single film (not identified: R□, flow, power not stated) provides Fig. 4. No uncertainty is given.

**Literature.** C-003 reports 7 nm for another film.

**Alternatives.** Hc2(0) with spin paramagnetic effects gives a larger xi.

**Standard practice.** P-3, P-4.

**Strongest reading.** For one film, xi(0) is between about 5 and 7 nm.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Sec. III p. 4 (xi of 5.5 and 5.0 nm for the other forms)
- **Would settle it:** Hc2(0) with uncertainty, and the same for several films.

### E-06: agreement with reference 8

**Claim (verbatim).** "in agreement with the 7 nm reported for reactively sputtered ZrN."

**Check.** Ref. 8 reports a coherence length of 7 nm for ZrN (abstract only read, C-003), for a film of Tc up to 7.32 K and Hc2 of 6.40 T. The numbers are equal, the films are not alike (Tc here about 3.05 K), and the paper's best-fit value is the one of its three forms that agrees; the other two give 5.5 and 5.0 nm. "Agreement" is a numerical match, not an independent confirmation, and in the dirty limit one expects xi to follow Hc2 rather than Tc alone.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 4; C-003

### E-07: repeated in fields up to 9.8 T

**Claim (verbatim).** "Measurements repeated in fields up to 9.8 T gave similar results and were again best described by the free-exponent form." (Sec. III, p. 4)

**Check.** No data are shown. Fig. 4 reaches 5 T. A field of 9.8 T exceeds the 6.4 T Hc2(0) the paper claims, so it would suppress superconductivity at every temperature of the cryostat in the claimed picture, and it is unclear what extra Hc2 points a 9.8 T sweep would add unless a lower base temperature was used (which is not said).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the 9.8 T data and the temperatures at which Hc2 was determined.

## Group E summary

- Verdicts: 0 Supported, 0 Unsupported, 6 Partially Supported, 0 Contradicted, 1 Cannot Evaluate (E-01 to E-06 Partially Supported, E-07 Cannot Evaluate)
- Claims that other groups depend on: E-04, E-05 (used in D-04)
- Registry changes made in this phase: none
