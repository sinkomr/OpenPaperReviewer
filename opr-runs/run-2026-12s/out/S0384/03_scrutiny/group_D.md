# Group D: Harmonic Hall method and controls

### D-01: SHH analysis as used

**Claim (verbatim).** "the harmonic Hall analysis can be used as a linear-response method to a small electrical perturbation of the FM layer magnetization." (p. 7)

**Internal evidence.** Eq. 5 splits the cos φ amplitude into a part ∝ 1/(B_ext + B_sat) (DL) and a constant (ANE). Fields reach only 1.05 T against B_sat of 1.5-2.6 T, so 1/B_eff spans a short interval and the intercept is far extrapolated (Fig. 2b: intercept about −1.26 µV, data −0.53 to −0.31 µV). No term linear in B_ext is fitted or bounded. In-plane M still rises with field up to 7 T in the Cr/Gd/Co(5) sample at 300 K (Fig. 4a), so moment and ANE need not be field-independent there. Temperature of the measurement is not stated.

**Literature.** The separation assumes thermal terms independent of field and a saturated magnetization [C-003]. The ordinary Nernst effect, linear in B, has the DL angular dependence [C-002]; in Cr(10)/Co(2) bilayers, fields below 1 T cannot separate it from the DL term and including it shifts the efficiency by about 0.5-0.8 ×10^5 Ω^-1 m^-1 [C-001, preprint].

**Alternatives.** Ordinary Nernst voltage in Cr; field-dependent ANE; heating drift near compensation. Nothing in the paper excludes them. Pt/CoFeB controls (D-02) have a different heat flow, resistivity and signal size.

**Standard practice.** Wide field range or a term linear in B_ext; an FM-free Cr control (P-12, P-13).

**Strongest reading.** The method yields a well-defined fitted coefficient; identifying it with the DL torque needs the thermal terms to be field-independent, which is not shown for these Cr stacks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 5, Figs. 2b, 4a; C-001, C-002, C-003
- **Would settle it:** SHH on Cr(10)/TaOx without a ferromagnet, and fits to several tesla with a linear-in-B term.
- **Summary:** A known field-linear thermal term in Cr is neither fitted nor bounded.

### D-02: Pt reference samples reverse sign

**Check.** Fig. 8a shows +43 and −32 ×10^-9 T m/V for Pt(8)/CoFeB(3) and CoFeB(3)/Pt(8). This checks sign handling and alignment; it does not test a thermal term specific to the Cr stacks (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reference pair shows the expected reversal.

### D-03: Not a Co/Gd self-torque

**Claim (verbatim).** "It can not be explained with a self torque of the stack without Cr(10), since a Co(3)/Gd(2) reference sample exhibited only small self-torque effective fields…" (p. 7)

**Internal evidence.** 1.26 ×10^-9 T m/V against 10 or more in the Cr stacks. One thickness and one order; no Co-only (t_Gd = 0) sample without Cr, and t_Gd = 0 is where no Gd is involved.

**Literature.** [16] reports small self-torques in Co/Gd controls [C-004].

**Alternatives.** Oxide- or Ta-cap-interface torques, which differ between the two orders; thermal terms (D-01).

**Standard practice.** Self-torque controls bracketing the series (P-4).

**Strongest reading.** A Co(3)/Gd(2) self-torque is too small to explain the signals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-004
- **Would settle it:** Co(3)/TaOx and Co(3)/Gd(5) controls.
- **Summary:** One control supports the narrower statement.

### D-04: Self-torque efficiencies

**Claim (verbatim).** "The self torque efficiencies are ξEDL = (0.145 ± 0.020) × 105 Ω−1 m−1 and ξEFL = (−0.035 ± 0.007) × 105 Ω−1 m−1." (p. 7)

**Internal evidence.** The preceding sentence gives B_FL/E = +0.305 ×10^-9 T m/V. Eq. 6 multiplies by the positive factor (2e/ħ) Ms t, which the DL pair fixes at 0.145×10^5/1.262×10^-9 = 1.15×10^13. That gives ξ_FL = +0.035×10^5: magnitude as quoted, sign opposite.

**Literature.** None needed.

**Alternatives.** A separate sign convention for FL, not stated.

**Standard practice.** Consistent signs (P-10).

**Strongest reading.** The DL value and the FL magnitude follow; one of the two FL signs is wrong or a convention is missing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Eq. 6
- **Would settle it:** a correction of the sign or a stated convention.
- **Summary:** Field and efficiency of the same FL torque have opposite signs.

### D-05: Additional field-like torque opposes the Oersted field

**Claim (verbatim).** "This value is significantly larger than the measured FL effective field, BFL/E, for both stack sequences… This indicates an additional FL torque with a sign opposite to that of the Oersted field." (p. 8)

**Internal evidence.** µ0 t_Cr/(2ρ) with ρ = 33 µΩ cm gives 19.0 ×10^-9 T m/V (recomputed). Measured magnitudes are about 8-16. Current in the Gd layer would add a little to the Oersted field, strengthening the conclusion. No uncertainty on ρ is given.

**Literature.** Standard Ampère estimate.

**Alternatives.** A lower Cr conductivity near the interface would reduce the estimate; it would have to be too high by at least 16 % (largest value, 16.0) and by 25-60 % for most other points.

**Standard practice.** State how ρ was measured (P-2).

**Strongest reading.** The claim as written, given ρ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 8b
- **Summary:** Estimate recomputes and exceeds every measured value.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
