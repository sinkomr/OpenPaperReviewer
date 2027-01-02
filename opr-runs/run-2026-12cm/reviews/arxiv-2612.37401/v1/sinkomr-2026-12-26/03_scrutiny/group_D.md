# Group D: adhesion force on approach and retraction

The values below come from marker and line coordinates read from the vector graphics of Fig. 4.

### D-01: agreement with weak-deformation theory on approach

**Claim (verbatim).** "The measured values of FEHA agree reasonably well with the weak-deformation prediction (3.6) on approach" (§4.2, p. 7)

**Internal evidence.** Data are within a factor of 1.5 of the plotted curves from about 0.5 to 0.9 µm (PDMS10), 0.57 to 1.4 µm (PDMS20, 2 Hz) and 0.39 to 0.96 µm (PDMS20, 1 Hz), and within a factor of 2 from about 0.3-0.45 µm to 1 µm or more. Farther out, values of a few nN scatter widely.

**Literature.** The formula is verified (B-02).

**Alternatives.** Origin alignment (A-03) and calibration could move the window; the slope there is near that predicted.

**Standard practice.** No fit parameter is used; uncertainty from calibration and origin is not shown (P-4).

**Strongest reading.** As written, over roughly 0.4-1 µm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** A finite window of parameter-free agreement is visible on approach.

### D-02: agreement with weak-deformation theory on retraction

**Claim (verbatim).** "Over a range of separations, our measurements are in reasonable quantitative agreement with weak-deformation theory for both directions of motion." (Abstract; judged here for retraction; approach is D-01)

**Internal evidence.** Fig. 4b shows no sustained agreement. At the data maxima the values are 1.6-2.6 times the curve (PDMS10 2 Hz: 2.26 vs 1.40 µN; PDMS20 2 Hz: 1.52 vs 0.80 µN; PDMS10 1 Hz: 1.73 vs 0.68 µN; PDMS20 1 Hz: 1.11 vs 0.55 µN). The data reach up to 3.9 times the curve, then fall below it, to between 0.01 and 0.3 of it, somewhere between 0.6 and 1.5 µm, and mostly exceed it again beyond 1.5 µm. Points within a factor of 1.5 come in runs of at most four, out of 32-41 points per set, at the crossings. Between about 0.32 and 0.54 µm all four sets are within a factor of 4 of the curve. The disagreement occurs where the theory should apply: PDMS20 1 Hz at 0.5 µm has kappa_n about 0.09 and data 3.9 times theory. The body text says agreement on retraction is "restricted to a narrower range" (§4.2), which also overstates it.

**Literature.** Eq. (3.6) is the constant-velocity limit [C-001]; it has no memory of the deformation left by the approach.

**Alternatives.** (i) The omitted acceleration term: from |U|(d) implied by the curves it is typically 10 % of the main term or less (at most about 25 %), too small. (ii) Origin error: a shift cannot turn a slope of −3.5 into a rise and a steeper fall. (iii) History of the deformation: a full approach-retraction simulation by the reviewer (elastic half-space, lubrication, cantilever; turnaround at −1.6 to −2 µm as in Fig. 2) gives retraction maxima of 1.8, 2.7, 1.3 and 1.9 µN at 0.30, 0.40, 0.43 and 0.57 µm, against 1.7, 2.3, 1.1 and 1.5 µN at 0.27, 0.30, 0.37 and 0.48 µm measured. Elastic lubrication theory therefore predicts a rise and maximum of this size, though the data then fall faster than the simulation.

**Standard practice.** A statement of agreement needs a stated interval and tolerance (P-11, P-15).

**Strongest reading.** Quantitative agreement on approach (D-01). On retraction, only the order of magnitude of eq. (3.6) near the maximum: within a factor of 4 for about 0.32-0.54 µm, with a different dependence on d.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 7
- **Would settle it:** A plot of data divided by eq. (3.6) against d for retraction, with a stated tolerance.
- **Summary:** On retraction the data cross eq. (3.6) with a different shape; only its order of magnitude near the maximum is shown.

### D-03: slower increase than predicted on approach

**Check.** Data are 0.5-1.0 of the curves at 0.4-0.6 µm and 0.04-0.36 at 0.1-0.2 µm (Fig. 4a). The full elastic solution predicts this.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Clear in all four data sets.

### D-04: maximum on retraction

**Check.** Maxima read at 0.27, 0.30, 0.37 and 0.48 µm (Fig. 4b), inside the quoted range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** All four sets show a maximum where stated.

### D-05: F_EHA can become negative

**Check.** Fig. 4b cannot show negative values, but in Fig. 3 the retraction γ on PDMS falls below mica at small d (PDMS20 below about 0.2 µm, PDMS10 near 0.1 µm) while F stays negative in Fig. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** Follows from Fig. 3.

### D-06: acceleration term small at large separations

**Check.** Not shown directly. Inverting the plotted theory curves gives |U| at d above 0.3 µm within 7 % of the stage speed on approach and 17 % on retraction, and the implied ratio of the two terms is typically 0.1 or less (at most about 0.25).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Consistent with the velocities implied by the theory curves.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: D-02 is quoted from the abstract sentence and judged for retraction only; D-01 covers approach
