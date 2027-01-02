# Phase 3: Group C, MOKE and magnetization

### C-01: Kerr rotation falls by up to 40%, strained film only

**Claim (verbatim).** "only the strained sample exhibits a rapid decrease in Kerr rotation (equivalently, magnetization, see Supplementary Information) of up to 40%" (Results, p. 5; Fig. 3a)

**Internal evidence.** Fig. 3a fit plateau -0.36 (points to -0.5); Fig. 5a -0.36 ± 0.01 at 38 mJ/cm2 and 11 ps. The unstrained trace averages zero with scatter near ±0.1.

**Literature.** Not needed.

**Alternatives.** Whether this is magnetization is judged in C-04.

**Standard practice.** Unstrained control present (P-6).

**Strongest reading.** As written, for Kerr rotation: a decrease of order 36-40% at the highest fluence. Note that the 11 ps loops of Fig. 3b imply only about 15-20% at an unstated fluence, and the figures should state fluences.

- note: the difference may be a fluence difference; it is not counted against the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 3a and 5a show a Kerr decrease near 36% at top fluence in the strained film only.

### C-02: Kerr change saturates within ~5 ps

**Claim (verbatim).** "that saturates within ~5 ps." (Results, p. 5; Fig. 3a)

**Internal evidence.** The Fig. 3a fit leaves zero near -1.5 ps and is about -0.09 at time zero, while the pump is about 0.4 ps wide. The onset shape is therefore not reliable; data points before 0 ps are compatible with zero.

**Literature.** Not needed.

**Alternatives.** A symmetric smooth-step fit function, a time-zero offset, or a long probe.

**Standard practice.** A causal fit convolved with the instrument response (P-9).

**Strongest reading.** The change is complete within about 5 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** A causal fit with time zero measured in the MOKE geometry.
- **Summary:** Plateau by about 4 ps is shown, but the fitted curve starts falling before the pump arrives.

### C-03: Long-lived MOKE change is hysteretic like equilibrium

**Check.** The 11 ps change loop is hysteretic with coercivity close to Fig. 2c, on a small linear slope. Its height (about 0.07 mrad remanent) is discussed under C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3b shows a hysteretic change loop with the static coercive field.

### C-04: Kerr change equals magnetization change

**Claim (verbatim).** "Kerr rotation (equivalently, magnetization, see Supplementary Information)" (Results, p. 5)

**Internal evidence.** Methods eqs. 12-17 give δM from both δθ and δε, with a coefficient α that depends on an assumption, δA = γΔφ, with γ not given. The text says equality of δθ and δε is what permits δM = δθ and defers the data to the supplement. Eqs. 10-11 assume an unchanged β′, unlike eqs. 12-17.

**Literature.** Razdolski et al. [C-006], cited by the paper, argue that rotation and ellipticity are both needed, on sub-picosecond timescales (the paper's delays are 2 and 11 ps); Koopmans et al. [C-007] found the first hundreds of femtoseconds in nickel dominated by optical effects.

**Alternatives.** Pump-induced changes of β or of the reflectivity at 400 nm; a transient change of effective optical thickness in a 25 nm film.

**Standard practice.** Show θ and ε transients side by side (P-26).

**Strongest reading.** A field-odd, hysteretic Kerr rotation is reduced after pumping; at picosecond times this probably includes a magnetization change, but its size is not established here.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 18-19; C-006; C-007
- **Would settle it:** Time-resolved Kerr ellipticity under the same conditions.
- **Summary:** Rotation alone cannot separate magnetization from magneto-optical constants; no ellipticity data are shown.

### C-05: Thermal and electronic causes are excluded

**Claim (verbatim).** "the remarkably large changes (up to ~40%) cannot be explained by thermal or electronic effects (see Supplementary Information)." (Results, p. 7)

**Internal evidence.** No estimate appears in the main text. The unstrained film, pumped with no MOKE change, is the one argument available in favour.

**Literature.** Shirk and Buessem [C-012] measured Ms(T) of BaM up to the Curie point (740 K), with 380 G at room temperature.

**Alternatives (calculation; assumptions: volumetric heat capacity 3.7 J cm-3 K-1, uniform heating of 25 nm, no heat loss).** ΔT = A F/(C d) ≈ 4100 K x A at F = 38 mJ/cm2. Absorbed fraction A = 0.01, 0.03, 0.1, 0.3 gives ΔT ≈ 40, 120, 410, 1200 K. A few percent absorption near a phonon resonance would already change Ms substantially. A was not reported. The two films differ in substrate, so absorption and cooling may differ.

**Standard practice.** Absorbed energy density and a static M(T) comparison (P-27).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; C-012
- **Would settle it:** Absorbed fraction of each film at 17.4 THz and the resulting temperature rise against M(T).
- **Summary:** The exclusion is argued only in the supplement, and a rough estimate does not rule heating out.

### C-06: Linear-quadratic fluence dependence implies coupling

**Claim (verbatim).** "Both the SHG and MOKE responses exhibit a combination of linear and quadratic fluence dependence, suggesting a possible coupling between the pump‑induced structural distortion and the magnetic degrees of freedom." (Results, p. 7; Fig. 5a)

**Internal evidence.** Fig. 5a: dashed curves through 6-8 points; the 2 ps MOKE data are consistent with a line within errors except perhaps at low fluence. No coefficients or comparison with linear fits are given.

**Literature.** Nova et al. [C-005] found the effective field to scale linearly with fluence (quadratic in E) in ErFeO3, in its studied range; Fechner et al. [C-013] model phonon-driven exchange changes. Neither establishes that no other mechanism gives a quadratic term.

**Possible reply.** The text says only "suggesting a possible coupling"; the Fig. 5 caption nevertheless calls the dependence "corroborating" the bilinear coupling.

**Alternatives.** Since F ∝ Q², a term quadratic in F is Q⁴, allowed in bulk as well; heating with a nonlinear M(T) or a threshold also gives upward curvature.

**Standard practice.** Fit comparison with coefficients and uncertainties (P-9, P-21).

**Strongest reading.** The responses grow faster than linearly at high fluence in places; this does not identify a P-M coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-005
- **Would settle it:** Fit coefficients with uncertainties and the same fluence scan on the unstrained film.
- **Summary:** Quadratic fluence terms arise from Q⁴ or nonlinear M(T) as well, and no fit coefficients are given.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
