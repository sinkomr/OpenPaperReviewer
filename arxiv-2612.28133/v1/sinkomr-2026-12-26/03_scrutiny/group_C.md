# Group C: stopping depth and cross-run scaling

### C-01: near-surface signal in M II and M III

**Claim (verbatim).** "Consequently, the muons stop at shallower depths immediately after passing through the top Ag foils, meaning the µSR signal might be dominated by the near-surface lattice." (Appendix A)

**Internal evidence.** Table S1 gives ranges inside NBCP of 275–313 µm (M II) and 274–320 µm (M III), against 332–381 µm (M I), for crystals "less than 0.3 mm" thick. By these numbers M II and M III muons stop about as deep as the crystals are thick, only about 15–20 % shallower than in M I, not just behind the foil. The paper says SRIM overestimates the range but gives no corrected value; a near-surface (micrometre-scale) profile would need an error of more than an order of magnitude.

**Literature.** Not needed for the comparison of the paper's own numbers.

**Alternatives.** Muons stopping at the back of the crystals or in the Ag plate, changing the sample fraction. A rear face is also a surface, and the authors could mean it; but the same table puts M I, the run treated as bulk, deeper still (332–381 µm), so it gives no surface/bulk contrast between runs. The paper also states that SRIM overestimates the range (Appendix A) and words the claim as "might", so the table fails to show near-surface stopping rather than disproving it.

**Standard practice.** Range check against thickness, or a momentum scan (P-19).

**Strongest reading.** M II and M III had lower effective momentum-plus-degrader stopping depth than M I by some amount.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1, Appendix A
- **Would settle it:** fs for each run and a momentum scan showing λ1 against depth.
- **Summary:** The paper's own range table does not show near-surface stopping and contrasts M II and M III little with M I.

### C-02: surface defects explain the λ1 differences

**Claim (verbatim).** "Near the surface, spin fluctuations are strongly suppressed by structural defects, which explains the observed variations in λ1" (p. 4)

**Internal evidence.** Unscaled rates near 0.1 K are about 11.5 (M I), 2.5 (M II) and 1.47 (M III) µs^-1. The order does not follow momentum: M III (28.13 MeV/c) is slower than M II (26.96 MeV/c). M I and M III used the same 50 µm of foil and differ by 4 % in momentum, yet λ1 differs by about 8–10 times. Appendix A attributes the M II–M III difference to broadening by two foils, but M I also had two. No measurement shows where the muons stopped or that the surface is defective. λ2 is the same in all runs.

**Literature.** [33] is a textbook on surfaces; not opened.

**Alternatives.** Differences in mounting, alignment, sample fraction or background treatment between runs; calibration of the asymmetry; a fit degeneracy between λ1, fs and the fixed fractions; thermometry or thermal contact. None is examined.

**Standard practice.** Control the cause by varying it within one run (P-8, P-19).

**Strongest reading.** The three runs give very different λ1 for reasons not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Table S1; paper: Fig. 3a
- **Would settle it:** a momentum scan at fixed temperature in one cooldown.
- **Summary:** A tenfold difference is attributed to depth without a test, and does not follow momentum.

### C-03: pseudo-Goldstone gap from defects

**Claim (verbatim).** "this explicit symmetry breaking can heavily pin the phase coherence, opening a finite pseudo-Goldstone gap in the low-energy excitation spectrum" (Appendix B)

**Internal evidence.** No measurement of a gap.

**Literature.** [35] studies magnetic impurities (weakened exchange, which keeps U(1) symmetry) and finds the gapless Goldstone mode remains robust [C-006]; it does not report a pseudo-Goldstone gap from defects. [34] concerns ground states of Ising spin glasses under single-bond changes [C-007] and does not treat U(1) breaking.

**Alternatives.** Not applicable.

**Standard practice.** A cited mechanism should be in the cited work (P-9).

**Strongest reading.** Random transverse anisotropy could in principle pin an XY phase; neither cited work shows it for this system.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-006; C-007
- **Would settle it:** a calculation or measurement showing a gap for defects that break U(1) in this model.
- **Summary:** Neither cited work reports the gap; [35] finds the mode stays gapless with its impurities.

### C-04: cross-calibration factors

**Claim (verbatim).** "a cross-calibration was performed using data within overlapping temperature regions, yielding scaling factors of ∼ 5.5 for Measurement II and ∼ 9.5 for Measurement III" (p. 4)

**Internal evidence.** The only direct M I–M II overlap is M I at 0.1 K and M II at 0.099 K. Unscaled M II = 13.65/5.5 = 2.48; matching M I (11.45) requires 11.45/2.48 = 4.6 ± 0.3 (from the two error bars), not 5.5. As plotted, the two points differ by 2.2 µs^-1, about 3 combined standard errors. The value 5.5 is consistent with 9.5 through the M II–M III overlap (14.0/9.5 against 13.65/5.5), so the two overlaps disagree. With 4.6, M II becomes 11.45, 9.9, 6.5 and 3.9 µs^-1 at 0.099, 0.233, 0.392 and 0.703 K. The method of fitting the factors and their uncertainties are not given and are not in the plotted error bars.

**Literature.** None.

**Alternatives.** The runs are not related by one constant, so no factor is right.

**Standard practice.** Show unscaled data, state the matching rule, propagate its uncertainty (P-12, P-13, P-14). The paper says the scaled curve "primarily illustrates the overarching dynamical trends" (p. 4), but its abstract and summary draw an enhancement from it, so that caveat does not reduce the finding.

**Strongest reading.** 9.5 roughly matches M III to M I at 0.05–0.07 K; 5.5 matches M II to M III, not to M I.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: p. 4
- **Would settle it:** the unscaled λ1 values, the matching procedure and an uncertainty on each factor.
- **Summary:** The direct M I–M II overlap implies a factor 4.6, not 5.5.

### C-05: scaling recovers the bulk rate

**Claim (verbatim).** "Applying the scaling factors extrapolates these attenuated boundary rates back to the intrinsic pristine bulk limit." (Appendix B)

**Internal evidence.** A constant factor assumes the surface changes only the magnitude of λ1 and not its temperature dependence. The same appendix proposes a gap at the surface, which would change the temperature dependence. M I alone does not cover 0.1–1.75 K to test this.

**Literature.** None.

**Alternatives.** See C-02.

**Standard practice.** Demonstrate scaling over several common temperatures (P-12).

**Strongest reading.** The scaled curve is a display convention.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02, C-04
- **Basis:** paper: Appendix B; paper: Fig. 3a
- **Would settle it:** one run covering 0.02–2 K at the M I settings.
- **Summary:** Nothing shows the scaled rates equal what the bulk would give.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
