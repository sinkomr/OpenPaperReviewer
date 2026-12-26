# Phase 3: Group C, Vortex-parameter extraction

### C-01: Parameters are extracted

**Claim (verbatim).** "The vortex parameters (vortex viscosity η, characteristic frequency fc and creep factor χ) are extracted" (Abstract; Sec. III B, V)

**Internal evidence.** For this review Eqs. 3 and 6, with λ(t,b) of Eq. 4, λ0 = 150 nm, Tc = 91 K and Bc2(T) = 140 T·(1 − T/Tc) (assumed), were solved for sample #2 at 1 T from ΔRs(16), ΔRs(26) and ΔXs(16) read from Fig. 5. Result: η = 2.1×10⁻⁷ N s/m², kp = 7.9×10⁴ N/m², χ = 0.087 at 76 K (paper: 1.8×10⁻⁷, 7.0×10⁴, 0.082) and 8.8×10⁻⁸, 3.1×10⁴, 0.112 at 82.5 K (paper: 7.7×10⁻⁸, 2.7×10⁴, 0.107). A second re-inversion (Phase 7, at 1.02 T) gave η 19–26 %, kp 15–18 % and χ within 3 % of the paper's. η is the most sensitive output; the differences are of the size that reading error and unstated inputs allow. fc is not plotted; fp is, and fc follows from Eq. 7.

**Literature.** The model is the Coffey–Clem form; Pompeo and Silva discuss its determination from complex resistivity [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-1: inputs used in the fit (Tc, Bc2) are not stated.

**Strongest reading.** The parameters were obtained and are reproducible from the plotted data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Re-inversions of values read from Fig. 5 reproduce η and kp to within about 25 % and 20 %, and χ closely.

### C-02: Three observables give a unique solution

**Check.** Single-frequency data give bounds on the parameters [C-001], so a second frequency is needed for a point solution. With exactly three observables the solve leaves no residual to test the model (see C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Three equations for three unknowns close the system; single-frequency data give only bounds.

### C-03: Check against the fourth curve

**Claim (verbatim).** "we checked that the results were consistent with those obtained with all four curves" (Appendix, p.12)

**Internal evidence.** Nothing of the four-curve analysis is shown. Re-inversion for this review (C-01 model, 1.02 T): at 82.5 K the three-curve parameters predict ΔXs(26.5) of 15.1, 14.8 and 15.6 mΩ for samples #1–#3 against 14.05, 12.7 and 13.6 read, 8–17 % high. At 76 K the excess is 6, 1 and 14 %. ±0.15 mΩ on the three inputs gives 14.0–15.4 mΩ for #2 at 82.5 K. λ0 = 120–180 nm, Tc = 90 K or no pair breaking do not remove the gap. A four-curve fit at 82.5 K fits within 0.3 mΩ, with η 25–55 % higher, χ 0.04–0.09 instead of 0.10–0.11, and kp within 10 %.

**Literature.** No outside source needed.

**Alternatives.** The paper says the fourth curve is noisier, from gas-pressure oscillations (Appendix); that could produce the mismatch. So could inputs that differ from those assumed here.

**Standard practice.** P-9: this is the only redundant datum that tests the model.

**Strongest reading.** Three curves give usable parameters; the stated agreement with four is not shown.

**Severity.** Under either fit η stays at or above the literature values, kp stays large and creep stays non-zero, so no conclusion changes. The finding calls for the comparison to be shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Eqs. 3, 4, 6, Appendix
- **Would settle it:** Plot measured ΔXs(26.5 GHz) against the three-curve prediction at every temperature, and give the four-curve parameters.
- **Summary:** No four-curve result is shown; in a reconstruction the three-curve parameters over-predict the fourth curve by 8–17 % at 82.5 K.

### C-04: Glassy crossover in films

**Check.** The abstract of [20] reports a crossover frequency with scaling below and mean-field behaviour above it, over 45 MHz–50 GHz [C-008]. It gives no value, field or temperature, and the full text was not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** Full text of [20].
- **Summary:** The abstract of [20] confirms a crossover to mean-field behaviour; the 5 GHz value was not seen.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
