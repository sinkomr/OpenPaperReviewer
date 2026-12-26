# Phase 3: Group E

### E-01: exponential unseeded growth

**Check.** From 4 to 9.5 µs the unseeded points rise from about 128 to 2,120 atoms (rate 0.5 µs⁻¹), following the model. Below 3 µs they sit a few tens of atoms above the model of Sec. I E (about 35 measured at 1 µs against 2–3), which helps a single exponential look good over the full range; this offset is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Exponential over the decade where the signal is well above the unexplained low-N offset.

### E-02: power law

**Check.** Fig. 4b: the strongest seed follows a straight line in log–log over its short range; the 11.4 and 18 curves bend at late times and the fit interval is not given. 'Close to quadratic' holds, though 2.17(2) differs from 2 by more than its stated error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Near-quadratic growth is visible; fit intervals are not listed.

### E-03: epsilon 0 to 1

**Claim (verbatim).** "As seeding increases, ϵ evolves from 0 to 1, revealing a continuous crossover from exponential to power-law growth." (p.5)

**Internal evidence.** Read from Fig. 4c: ε ≈ 0.08, 0.08, 0.13, 0.42, 0.77, 0.85, 0.97, 0.94, 0.83. It does not start at 0, and it falls at the two strongest seeds while the theory curve stays at 1.

**Literature.** No source needed.

**Alternatives.** The theory curve, fitted the same way, also starts near 0.07; the fall at strong seeding may be depletion or higher orders.

**Standard practice.** P-6.

**Strongest reading.** ε rises from about 0.1 to above 0.9 and then falls to 0.83 at the strongest seed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Say that the last point departs, and why.
- **Summary:** The rise is clear; the endpoints are about 0.1 and 0.83, not 0 and 1.

### E-04: statistics towards Poissonian

**Check.** σ_N/N̄ falls monotonically beyond χs/χ ≈ 0.3, from 0.95 to 0.18. The direction is as stated. The Poisson value 1/√1,209 = 0.029 is not reached: the last point is six times larger, and about twice the paper's own theory curve (the model in Sec. I E gives 0.08 there), so technical fluctuations may dominate. A note for the authors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Monotonic fall towards, though far from, the Poisson value.

### E-05: squeezing lost

**Check.** ζ_V² goes 0.21, 0.20, 0.59, 0.75, 0.82, 0.93, 0.98 (Fig. 4g): loss of correlation with seeding is clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic approach to shot noise.

### E-06: degradation below unity

**Claim (verbatim).** "pair correlations degrade already for χs/χ < 1 (Fig. 4g), as reproduced by our theoretical model" (p.5)

**Internal evidence.** The only measured points below 1 are χs/χ = 0 and 0.31, with ζ_V² ≈ 0.21 and 0.20, each with an error of about 0.05–0.07: no degradation. The first raised point is at 1.01. The theory curve does rise below 1 (0.09 at 0.31 by Sec. I E), from a baseline of 0, not the measured 0.2.

**Literature.** No source needed.

**Alternatives.** Adding the theoretical 0.09 to the measured floor would give 0.29 at 0.31, about 1.3 error bars above the point, so the data do not exclude the model either.

**Standard practice.** A point between 0.31 and 1 is needed.

**Strongest reading.** The model predicts degradation below χs/χ = 1; the data first show it at χs/χ ≈ 1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4g; Table M1; Sec. I E
- **Would settle it:** Measurements at χs/χ ≈ 0.5–0.8 with enough shots to resolve a change of 0.1.
- **Summary:** No measured point below 1 shows degradation; the statement rests on the theory curve.

### E-07: early signature

**Claim (verbatim).** "Number squeezing thus provides an early signature of the crossover towards classical diffraction, preceding appreciable changes in population dynamics and statistics." (p.5)

**Internal evidence.** At χs/χ ≈ 1: ζ_V² has moved from 0.21 to 0.59, about half its range; ε from 0.08 to 0.13, about 5 %; σ_N/N̄ from 0.95 to 0.81, about 18 % of its change. So squeezing is the most sensitive of the three, at one seed value with a large error bar.

**Literature.** No source needed.

**Alternatives.** Growth-law ε is a weak diagnostic by construction; statistics have also begun to move.

**Standard practice.** P-7.

**Strongest reading.** Around χs/χ ≈ 1 squeezing has changed proportionally more than the other two diagnostics; this is shown by one point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Fig. 4g
- **Would settle it:** Denser seed values between 0.3 and 2.
- **Summary:** True relative to ε; statistics have also shifted at the same point, and nothing changes below it.

### E-08: sensitivity to weak seeds

**Check.** (χs/χ)² = n̄s |Δc|²/(η² N_BEC) gives n̄s ≈ 1.0×10⁻³ at χs/χ = 1, matching the upper axis. There ζ_V² = 0.59(13) against 0.21(5), a 2.7σ change. 0.02/10⁻³ = 20. The comparison sets a coherent occupation beside an incoherent one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Seed calibration recomputes and the change at n̄s ≈ 10⁻³ is visible.

### E-09: seed drives crossover

**Check.** A coherent cavity field and the coherent pump give a definite interference pattern (standard electrodynamics), and Fig. 4 shows growth, statistics and correlations moving towards single-particle behaviour. The pattern itself is not imaged, momentum populations do not depend on its phase, and the stability of the seed–pump phase during the pulse is not stated. [C-008] shows the analogous seeding crossover in a spinor gas.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Crossover is measured; the grating profile follows from the coherent fields.

### E-10: three diagnostics

**Check.** Fig. 4c, 4g show all three (E-03 to E-05); the endpoint qualifications there do not change that the crossover is identified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All three diagnostics change with seed strength.

## Group E summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
