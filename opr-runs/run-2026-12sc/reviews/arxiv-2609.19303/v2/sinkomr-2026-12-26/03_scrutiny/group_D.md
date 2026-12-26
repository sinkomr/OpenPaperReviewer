# Group D: Susceptibility and connectivity

### D-01: Broad diamagnetic transition

**Check.** Fig. 6a shows a departure from the linear background near 71 K and a continuing fall to 27 K, about 38% of the raw signal (1.49 to 0.92×10⁻⁵ at 27 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen directly in the data.

### D-02: Connectivity midpoint

**Claim (verbatim).** "These values indicate that effective magnetic connectivity develops well below the mean transition temperature Tc0 = 84.44 K obtained from the transport analysis." (Sec. IV C)

**Internal evidence.** Screening starts near 71 K and most of the change is below 65 K, well below 84 K: that part is data. TJ = 65.32 K is the midpoint of an error function multiplying (1 − T/Tc0) x0², with x0 free; no uncertainty is given. The model is linear in T at low temperature while the data curve, and it misses them by about 0.46×10⁻⁶ (8%) at 27 K. TJ therefore depends on the assumed λ(T).

**Literature.** Two-coil work on a nanoporous film reports that global shielding appears with zero resistance [C-002], here near 66 to 71 K. That places phase coherence at the screening onset, not at the midpoint of its growth.

**Alternatives.** In a film that is already coherent, screening grows gradually on cooling as λ(T) falls (a two-dimensional screening length 2λ²/d), with no connectivity factor at all. The paper does not exclude it.

**Standard practice.** Screening data in arbitrary units are normally converted to a complex conductivity or λ⁻²(T) before assigning a coherence temperature (P-10, P-11, P-12).

**Strongest reading.** Diamagnetic screening becomes detectable about 13 K below the resistive midpoint, near where resistance vanishes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. IV C; C-002
- **Would settle it:** Calibrated λ⁻²(T) from the two-coil data, with the dissipative component, against R(T) on one thermometer.
- **Summary:** The delayed screening is real; reading the fitted midpoint TJ as where phase connectivity develops is model dependent and not tested against ordinary λ(T) growth.

### D-03: Derivative peak and TJ

**Check.** TJ is a parameter fitted to the same χ(T) whose derivative peaks near 65 K, so the agreement cannot fail for a good fit and is not a test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a inset, Sec. IV C
- **Would settle it:** An independent measurement of the connectivity temperature.
- **Summary:** Circular: the derivative peak and TJ come from the same curve.

### D-04: Imported λ0

**Claim (verbatim).** "Taking λ0 ≈ 400 nm, consistent with reported values for thin, disordered BSCCO films [46, 47]" (Sec. IV C)

**Internal evidence.** λ0 = 400 nm is asserted to agree with reported values for thin disordered BSCCO films.

**Literature.** Ref. [47] measured Bi2Sr2CaCu2O8 single crystals and YBa2Cu3O7−δ thin films [C-005]; ref. [46] measured Bi-2212 and Pb-substituted single crystals by torque magnetometry [C-006]. Neither abstract reports a thin disordered BSCCO film. Only abstracts were read.

**Alternatives.** A large λ0 for a disordered film is plausible, but plausibility is not the cited support.

**Standard practice.** The source of an imported value should be a matching system (P-2).

**Strongest reading.** The cited works report λ measurements on BSCCO crystals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** Cite a penetration-depth measurement on a comparable BSCCO film, or measure it.
- **Summary:** The two cited studies are on single crystals (BSCCO) and YBCO films, not thin disordered BSCCO films.

### D-05: Screening length a

**Claim (verbatim).** "The fit yields x0 = 0.0337. Taking λ0 ≈ 400 nm, consistent with reported values for thin, disordered BSCCO films [46, 47], gives a = x0λ0 ≈ 13.5 nm." (Sec. IV C)

**Internal evidence.** The susceptibility is in arbitrary units because the proportionality factor is unknown (Sec. II). For x = a/λ ≤ 0.034, Z ≈ x²/15, and Eq. 9 reduces to χ ≈ −c_eff x0² (1 − T/Tc0)/(40π). With x0 = 0.0337 this gives −6.15×10⁻⁶ at 27 K, which is what the red curve in Fig. 6b shows: the fit treated the arbitrary numbers as absolute susceptibility. Rescaling the units by k rescales x0 by √k, so x0 and a are set by the unit, not by the film.

**Literature.** None needed.

**Alternatives.** The paper notes the a-λ0 degeneracy, not the degeneracy with the overall scale.

**Standard practice.** Lengths are normally extracted only from calibrated data (P-11). Sec. II says the arbitrary scale does not affect the analysis.

**Strongest reading.** TJ and ΔJ, which depend on shape, are not affected by the scale; x0 and a are.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Eqs. 9-10, Fig. 6b
- **Would settle it:** Calibrate the coils (for example with a reference disc) and refit, or drop x0 and a.
- **Summary:** In arbitrary units the fit amplitude fixes only x0² times an unknown scale, so a = 13.5 nm has no physical meaning.

### D-06: Empirical T³ form

**Check.** χLT,0 + AT³ gives −5.69×10⁻⁶ at 27 K and −3.34×10⁻⁶ at 54 K, matching the Fig. 6b inset. The paper says it is not evidence for a gap symmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A good empirical description, stated as such.

### D-07: Saturation at low T

**Check.** Cs = 1.000 at 54 K and J(54 K) = 0.996, from the stated functions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the fitted parameters.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
