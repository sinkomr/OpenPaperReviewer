# Group A: Devices and measurement

### A-01: Differential-resistance method

**Check.** Fig. 2a shows R_AC and the reconstructed R_DC behaving as integration of a differential resistance requires (R_AC rises faster than R_DC). The reconstruction details are in the missing supplement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard method; Fig. 2 is consistent with it.

### A-02: Quoted current densities and their definition

**Claim (verbatim).** "current densities reaching ≈ 10 MA cm−2" (Sec. I; Abstract)

**Internal evidence.** The figures reach 9.3 MA/cm² (Fig. 4). J is never defined. Fig. 2b ends at 2.3 mA where Fig. 2a ends at 7 MA/cm²: with w = 220 nm and t = 50 nm, I/(wt) would be 21 MA/cm² and I/(3wt) 7.0. Fig. 5c ends at 0.3 mA where Fig. 5d ends near 4.5 MA/cm²: with t = 10 nm, I/(wt) would be 13.6 and I/(3wt) 4.5. Two independent devices agree on a factor of three.

**Literature.** No outside source is needed.

**Alternatives.** J could be an average over the three branches of a valve. The paper does not say so, and the injection points and links between valves have width w.

**Standard practice.** A definition of J is needed to compare TVs with bridges at equal J (P-7, P-12).

**Strongest reading.** The quoted numbers are reproducible as branch-averaged densities I/(3wt); the peak local density is then higher than quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; Fig. 5c,d; Fig. 4
- **Would settle it:** A stated definition of J for TVs and bridges, with the local value in the single-width sections.
- **Summary:** J matches I/(3wt); single-width sections would carry about three times the quoted value.

### A-03: Films slightly overdoped

**Claim (verbatim).** "reference bridges fabricated from slightly overdoped YBCO films" (Sec. I)

**Internal evidence.** Fig. 2c shows one transition near 88–90 K for a 50 nm device, which occurs on both sides of optimal doping. Nothing is shown for the 10 nm films. The simulation takes 6.81 as the undisturbed oxygen content (p. 6).

**Literature.** In YBCO crystals Tc peaks near x = 0.9 [C-001], so 6.81 would lie below optimal doping.

**Alternatives.** A film's nominal oxygen label may differ from crystal values; the paper gives no calibration.

**Standard practice.** Doping is normally tied to Tc or c-axis length (P-19).

**Strongest reading.** The films are superconducting with T-linear-like resistance above Tc.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I; Fig. 2c; Sec. III
- **Would settle it:** Tc, ρ(T) and a doping estimate for both film thicknesses.
- **Summary:** No doping characterisation is shown, and the model uses oxygen content 6.81.

### A-04: 10 nm devices remain superconducting

**Check.** The only evidence cited is Jc/J0(T) in Supplemental Material IV, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Supplemental Material IV (Jc(T)).
- **Summary:** Evidence is only in the missing supplement.

### A-05: 10 nm devices reach comparable J

**Claim (verbatim).** "This modification enables to reach current densities comparable to those achieved in the 50 nm-thick devices" (Sec. III)

**Internal evidence.** 10 nm devices reach 4.35 (STV) and 5.1 MA/cm² (2w-STV); 50 nm devices reach 7 to 9.3 MA/cm².

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Matched J matters when thicknesses are compared (P-12).

**Strongest reading.** The 10 nm devices reach roughly half to two thirds of the 50 nm values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 6; Fig. 3b
- **Would settle it:** State the maximum J per device.
- **Summary:** About 4.4–5 MA/cm² against 7–9 MA/cm².

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
