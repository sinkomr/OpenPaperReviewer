# Phase 3: Group D: Landauer limit and erasure

### D-01: Adiabatic manipulation at strong, slow drive

**Claim (verbatim).** "and adiabatic manipulation at strong, low-frequency drives" (Abstract)

**Internal evidence.** At the largest drive, work of #3 falls from 1.55e-21 J (150 kHz) to 1.2e-22 J (0.3 kHz) and of #4 from 3.1e-21 to 4.3e-22 J (0.13 kHz); Supp. Fig. 5 shows the same.

**Literature.** Quasi-static cycling of a two-state system dissipates little [C-010].

**Alternatives.** Thermal hopping is the ordinary mechanism and is what the claim means.

**Standard practice.** 'Adiabatic' is used for thermal quasi-equilibrium; the experiment does not reach zero work (P-13).

**Strongest reading.** As written: the approach to the slow limit is observed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,g; Supp. Fig. 5j–l; Fig. 6b
- **Summary:** Strong-drive work falls steadily as frequency drops, roughly tenfold in wells #3 and #4, as two-state theory expects.

### D-02: Below the Landauer limit at slow strong drive

**Claim (verbatim).** "the work is significantly lower than Landauer’s limit, as observed in experiments and simulations" (Discussion p. 9)

**Internal evidence.** The sentence concerns the strong-drive, slow regime. There the measured #3 and #4 work is 3 and 11 times k_BT ln2 at the lowest frequency; Supp. Fig. 5l has one strong-drive point near 5e-23 J (1.2 times). Fig. 6b (simulation) reaches 0.05 times. Measured points well below the limit exist at weak drive (Fig. 5c,g).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-16.

**Strongest reading.** Sub-limit average work is measured at weak drive and simulated at strong slow drive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,g; Supp. Fig. 5l; Fig. 6b
- **Would settle it:** Extend strong-drive measurements below r_k.
- **Summary:** At strong drive the simulations go far below the limit; the measured strong-drive values stay at or above it, and the measured sub-limit points are weak-drive.

### D-03: Erasure work within an order of magnitude of the limit

**Claim (verbatim).** "our numerical analysis demonstrate that the work required for such bit manipulation (erasure) is within an order of magnitude of Landauer" (Abstract; Discussion p. 8 (second paragraph, "using the double-wells presented here"))

**Internal evidence.** Fig. 6b, the only erasure calculation, uses well #3. In units of k_BT ln2 its quarter-cycle curve reads 1.0 (1 Hz), 5.3 (1 kHz), 8.7 (10 kHz), 9.5 (20 kHz), 11.8 (100 kHz). A two-state master-equation model built by this review from Supp. Table 1 reproduces these (1.0, 5.3, 8.5, 9.5, 11.8) and gives 12.3 at 150 kHz; for #1, #2, #4 at 150 kHz it gives 230, 55 and 9.6. The paper's own mapping (continuous work divided by 4, p. 9) applied to measured values gives about 190 (#1), 60 (#2), 10 (#3), 19 (#4). So the simulated low-barrier wells #3 and #4 are at about 10 to 12 times at most, and #1 and #2 are not. The #3 potential's well separation is about 4 times smaller than the measured strong-drive displacement, unless the difference is a projection effect (C-05).

**Literature.** The finite-time erasure bound is k_BT (ln2 + τ0/2τ) and up to 4 τ0/2τ [C-010]; it allows near-limit erasure at these slow rates, so the excess is set by the force needed to remove the barrier, not by a fundamental speed limit.

**Alternatives.** Better-optimised protocols (lowering the barrier, then tilting) could cost less than a tilt alone; the paper does not simulate or measure them.

**Standard practice.** A demonstrated erasure reports success probability, work distribution and retention (P-28, P-29) [C-011, C-012]. No erasure is measured; the paper says so.

**Strongest reading.** For simulated low-barrier wells like #3 and #4, a tilt-only single-shot reset costs roughly 10 times k_BT ln2 or less up to 150 kHz (about 12 for #3 at 100 to 150 kHz). Those bits hop at kHz rates, so they keep their state for well under 1 ms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Fig. 3a–c; Supp. Table 1
- **Would settle it:** Single-shot erasure cost, success and retention time for each well, using potentials that reproduce the measured separations.
- **Summary:** Roughly holds for the simulated low-barrier wells #3 and #4 (at most about 12 times), but not for wells #1 and #2 (tens to hundreds), although the text speaks of the double-wells presented here.

### D-04: About five times the limit at 150 kHz

**Claim (verbatim).** "a memory bit requires an energy penalty of" (Discussion p. 9)

**Internal evidence.** The sentence reads '∼ 5 times Landauer’s limit at Ω/2π = 150 kHz'. The black curve in Fig. 6b (PDF vector path, limit line as scale) is 2.13e-22 J = 5.3 k_BT ln2 at 1 kHz, 9.5 at 20 kHz, 11.8 at 100 kHz (its last point). The review's two-state model of the same potential gives 12.3 at 150 kHz.

**Literature.** Not needed.

**Alternatives.** A different, unplotted calculation at 150 kHz would be needed; the paper describes none. Rounding does not turn 12 into 5.

**Standard practice.** Quoted numbers should be read off the figure they come from (P-17). Not marked headline: the abstract rests on the order-of-magnitude statement (D-03), which does not need the number 5.

**Strongest reading.** About 12 times at 150 kHz, or about 5 times at 1 kHz: still 'roughly an order of magnitude' for this well.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Supp. Table 1
- **Would settle it:** Tabulate the Fig. 6b values and correct the number or the frequency.
- **Summary:** Fig. 6b reads 11.8 times k_BT ln2 at 100 kHz and rising; 5 times is the value near 1 kHz.

### D-05: Origin of the factor of four

**Check.** At 100 kHz the full-cycle curve divided by four (11.75) coincides with the quarter-cycle curve (11.84).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** Two hops per cycle and a one-in-two chance of needing a hop give the ratio, which the curves show.

### D-06: Single-shot work stays above the limit

**Check.** Fig. 6b gives 1.04 at 1 Hz and the review's model 1.0, the Landauer value [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b; C-010
- **Summary:** The black curve tends to 1.0 times k_BT ln2 at 1 Hz; reproduced by this review.

### D-07: Half-cycle returns the entropy

**Check.** White curve: 1.0 at 20 Hz and 0.07 at 1 Hz. A bit that re-randomises on the way back has not been erased, which the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** The half-cycle curve falls to 0.07 times the limit at 1 Hz, as expected when the bit re-randomises.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
