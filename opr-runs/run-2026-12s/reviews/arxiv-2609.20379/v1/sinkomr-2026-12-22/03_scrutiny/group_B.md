# Group B

### B-01: sub-100 nm lines

**Check.** Against the 200 nm bar, section widths in Fig. 7(a) read about 75-165 nm (±20 nm). Narrow features exist, but not all are below 100 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a)
- **Would settle it:** A linewidth distribution per layer.
- **Summary:** Some cross-sections read from the figure are wider than 100 nm.

### B-02: wire κ curves

**Check.** The model and parameters of the curves are not stated. The "No GB" curve ends slightly above the drawn bulk value of 401 W/m-K (about 406 ±5), which boundary scattering alone should not allow (P-7). [C-006] treats 3-30 nm metal nanowires from first principles, which fits its use at small w.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(b); C-006
- **Would settle it:** State the size-effect expression and parameters.
- **Summary:** Curves show the expected size effect, but the model is unstated and one curve passes the bulk value.

### B-03: EMT extraction

**Internal evidence.** Five layer values are fitted. With one common TBR there are three unknowns, but M1 κ_die rests on a single value and M2-M5 span only f = 0.16-0.23. Unknowns are κ_die for M1, κ_die for M2-M5 and TBR (per layer or common, not stated; Fig. 8d reports "~20" for this work). M1 κ_die = 1.5 equals the imposed upper bound. The fit curve is compared with the 5x values only. The EMT expression, inclusion shape and orientation are not given.
**Literature.** [C-002] treats several geometries, so the citation does not fix the model.
**Alternatives.** κ_die and TBR trade off.
**Standard practice.** State model, free parameters, uncertainties and correlation (P-13).
**Strongest reading.** Some parameter set is compatible with the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(c,d); C-002
- **Would settle it:** The model, free parameters and a κ_die-TBR confidence contour.
- **Summary:** Five values weakly constrain κ_die and TBR; one parameter sits at its bound, and no equation or uncertainties are given.

### B-04: TBR consistent with [8]

**Check.** The grey bars of Fig. 8(d) have no axis or labels. The abstract of [C-007] does not mention single-interface measurements. The ~20 m^2-K/GW quoted does lie within the range of [C-004].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(d); C-007; C-004
- **Would settle it:** The numerical values and conditions behind the grey bars.
- **Summary:** The comparison chart has no scale and the cited source was readable only as an abstract.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
