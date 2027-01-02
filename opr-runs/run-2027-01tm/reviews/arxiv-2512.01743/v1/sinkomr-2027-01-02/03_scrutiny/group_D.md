# Group D: Thickness dependence

### D-01: Saturation and bulk SHE

**Claim (verbatim).** "appears to saturate when 1T’-MoTe₂ exceed 10 nm, compatible with a predominant spin current accumulation generating due to bulk-like SHE" (Sec. 3, p. 6; Fig. 3C)

**Internal evidence.** Only three MoTe2 thicknesses: α ≈ 57, 100 and 91·10⁻³ at 6, 10 and 22 nm (Fig. 3C). The 10 nm film is the highest and lies about 24·10⁻³ above the fitted curve, with ±1 error bars. The data show a rise and no further rise, not a resolved saturation law.

**Literature.** Saturation of pumping damping with sink thickness reflects spin relaxation and backflow in the sink [C-001]; it does not identify how spin is converted to charge.

**Alternatives.** Thickness-dependent roughness or grain structure changing two-magnon damping; a thickness-independent interface mechanism once the film is continuous.

**Standard practice.** More thicknesses, with morphology for each, and voltage against thickness (P-6, P-12).

**Strongest reading.** Damping is larger at 10 and 22 nm than at 6 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C; C-001
- **Would settle it:** SP-FMR voltage and damping for five or more thicknesses including below 6 nm.
- **Summary:** Three scattered thicknesses cannot show saturation, and damping saturation would not identify bulk spin Hall conversion.

### D-02: g and λ from the thickness fit

**Claim (verbatim).** "(1.63 ± 0.45) ∙ 1020 𝑚−2 and 𝜆S = 8.5 𝑛𝑚" (Sec. 3, p. 7; Eq. 4, Fig. 3C)

**Internal evidence.** A least-squares refit of Eq. 4 plus the reference offset to α = 17.7, 57, 100, 91 gives λ ≈ 6 nm, approximate range 3–15 nm (one residual variance on the profiled sum of squares); without the 22 nm point λ is unbounded, and without the 10 nm point it is about 9 nm. No uncertainty on λ is given. Eq. 4 as printed omits α_ref and uses e^(−t/λ); g uses one Ms although Meff runs from 626 to 789 emu/cc between the films.

**Literature.** In the diffusive treatment backflow enters through tanh(t/λ) [C-001], which approaches its limit as e^(−2t/λ). With that exponent the same data give λ about twice as large (about 12 nm, roughly 6–29 nm).

**Alternatives.** The damping may be extrinsic (C-02), in which case λ has no spin-diffusion meaning.

**Standard practice.** State the fit form, weights and uncertainty (P-3, P-7).

**Strongest reading.** If the excess damping were spin pumping, λ would be of order 10 nm, poorly constrained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3C, Table 2, Eq. 4; C-001
- **Would settle it:** A denser thickness series fitted with a backflow model and quoted with its covariance.
- **Summary:** λ = 8.5 nm has no uncertainty, shifts by a factor of two with the exponent, and inherits the g problem.

### D-03: Two analyses agree

**Check.** 1.63±0.45 and 1.55±0.02 agree numerically. Both use the same 10 nm damping and reference in Eq. 3, so the agreement is not independent evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 3C
- **Would settle it:** A determination of g by a different route, such as a Co-thickness series.
- **Summary:** Numerically consistent but not an independent check.

### D-04: Safeer's λ range

**Claim (verbatim).** "an estimation of 𝜆S is reported by Safeer et al.31, being in the 1-20 nm range" (Sec. 3, p. 7)

**Internal evidence.** Cited only.

**Literature.** Ref. 31's preprint states that λ could not be extracted from its experiments and that the data were fitted for 1 nm < λ < 20 nm [C-005].

**Alternatives.** The published version may differ from the preprint read here.

**Standard practice.** Cite measured values, or say the range was assumed.

**Strongest reading.** Ref. 31 used 1–20 nm as an assumed interval.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-005
- **Would settle it:** Comparison with the published version of Ref. 31.
- **Summary:** The 1–20 nm range was an assumption of the cited work, not its estimate of λ.

### D-05: WTe2 λ value

**Check.** The abstract of Ref. 14 reports λ ≈ 14 nm for Td-WTe2 from spin-pumping damping [C-008]. It is a different material, which the sentence states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** The cited abstract reports the value.

### D-06: λ difference from crystal quality

**Claim (verbatim).** "a fluctuation in 𝜆S can be ascribed to the different crystalline quality of the deposited 1T’-MoTe2 material" (Sec. 3, p. 7)

**Internal evidence.** No defect density or other structural comparison with Ref. 15 is given.

**Literature.** Ref. 15 could not be opened [C-009].

**Alternatives.** The difference (8.5 against 13.96 nm) is within the uncertainty of the present fit (D-02) and depends on the exponent used.

**Standard practice.** A structural comparison (P-6).

**Strongest reading.** The two quoted λ values differ numerically.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; paper: Fig. 3C
- **Would settle it:** λ with uncertainty and defect characterization for both kinds of film.
- **Summary:** No evidence for the cause, and the difference is not shown to be significant.

### D-07: Larger transparency than Ref. 15

**Check.** The comparison uses the present g, which is not established as a mixing conductance (C-02). Ref. 15 could not be opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 7; C-001
- **Would settle it:** An established g for both film types, analysed the same way.
- **Summary:** An unestablished g cannot show higher transparency.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
