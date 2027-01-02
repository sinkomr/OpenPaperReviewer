# Phase 3: Group E, Comparison with the crossover scale

### E-01: Crossover temperatures

**Check.** Recomputed: 11.73, 16.52, 20.70 K [C-001]. Ref. [5] gives the exponent as 0.67 ± 0.05, which alone spans about 18.8–22.8 K at 7 T; the paper omits this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Arithmetic reproduces the values from the published fit.

### E-02: Ct at T*

**Check.** Interpolating the markers gives −21.4, about −24 and −28 ppm. The printed precision exceeds what the scatter and T* uncertainty support.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Summary:** Interpolation of the markers agrees.

### E-03: CB at T*

**Claim (verbatim).** "the corresponding values of the derived bulk response are ∆CB /CB ≃ 8.7, 9.8, and 11.4 ppm." (Sec. IV, p. 4)

**Internal evidence.** 0.404 × (21.4, 24.2, 28.3) = 8.65, 9.78, 11.43 ppm: the C11 term is zero to within 0.05 ppm. Fig. 3(a) gives ΔC11/C11 of about +4, −3 and −1 ppm at the three T*, so 1.404 ΔC11 − 0.404 ΔCt ≈ 15, 6 and 10 ppm.

**Literature.** Not a literature question.

**Alternatives.** C11 differences may be noise; then the uncertainty on each value is of order 10 ppm, as large as the value.

**Standard practice.** P-4.

**Strongest reading.** Values of order 10 ppm with an uncertainty of similar size.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3(a), 3(b)
- **Would settle it:** Recompute with the measured C11 differences and uncertainties.
- **Summary:** The three numbers are 0.404 × the Ct values; including the measured C11 gives about 15, 6 and 10 ppm.

### E-04: Common degree of renormalization at T*

**Claim (verbatim).** "This empirical correspondence may suggest that the QC–FL crossover occurs at a comparable degree of renormalization in the isotropic A1g strain channel." (Sec. IV, p. 4)

**Internal evidence.** The plotted values rise 8.7 → 11.4 ppm; with measured C11 they are about 15, 6, 10 ppm. The same 'same order' statement holds for ΔCt (21–28 ppm), so it does not single out A1g. The paper words it as 'may suggest' (Sec. IV, p. 4) and does not repeat it in the abstract or Summary, so those stand without it.

**Literature.** Ref. [5] defines T* from the susceptibility maximum [C-001]; it predicts no elastic invariant.

**Alternatives.** Two quantities that both grow with H and fall with T will give slowly varying values along a curve T*(H) that rises with H.

**Standard practice.** P-18: a constancy claim needs uncertainties and a range of fields wider than 3–7 T.

**Strongest reading.** Along T*(H) the changes stay within about a factor of two.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Figs. 3, 4; block E-03
- **Would settle it:** Test at more fields whether ΔCB(T*) stays constant while other fixed-T or fixed-ratio choices do not.
- **Summary:** Rests on values that change when C11 is included, and on 'same order', which a monotonic 30 percent or larger spread does not test.

### E-05: Continuous across the crossover

**Claim (verbatim).** "the field-induced elastic renormalization develops already in the quantum-critical regime and evolves continuously across the crossover region, without a sharp elastic anomaly or threshold behavior." (Abstract, p. 1)

**Internal evidence.** At temperatures above each T*, ΔCt is finite (for 5 T, about −18 ppm near 20 K) and it evolves smoothly through 11.7, 16.5 and 20.7 K. A 7 T change of slope near 12–13 K and an outlier near 27 K are not at T*.

**Literature.** Ref. [5] presents T* as a crossover in a phase diagram of quantum-critical and Fermi-liquid regions [C-001].

**Alternatives.** A sharp feature of a few ppm would be hidden in the scatter.

**Standard practice.** P-3: no quantitative bound on a kink is given.

**Strongest reading.** No anomaly in Ct larger than a few ppm at T*.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** The Ct curves are finite above T* and show no step larger than a few ppm at T*.

### E-06: Consistent with a crossover

**Check.** Smooth Ct(T,H) agrees with Ref. [5]'s crossover [C-001]; it is a consistency statement, not an exclusion of a weak transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-001
- **Summary:** Smooth data are what a crossover predicts.

### E-07: Close connection to the crossover

**Claim (verbatim).** "This correspondence suggests a close connection between the evolution of the strain-sensitive magnetic/electronic correlations and the QC–FL crossover" (Sec. IV, p. 5)

**Internal evidence.** The signal is nonzero and smooth from 3 K to about 25 K at all fields, a range that contains T* whatever its origin. No scaling test is made. The paper states no causal relation is established (Sec. IV, p. 5), and neither the abstract nor the Summary claims a connection: they claim only that the change is continuous across the crossover (E-05).

**Literature.** Ref. [5] reports H/T^1.5 scaling of magnetization [C-001]; the paper does not apply it.

**Alternatives.** Any magnetoelastic coupling in a paramagnet grows with field and on cooling.

**Standard practice.** P-7.

**Strongest reading.** The elastic changes occur in the same T–H window as the crossover.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Show that the elastic data scale with H/T^1.5, the scaling of Ref. [5], or feature at T*.
- **Summary:** Overlap in temperature and field is no evidence of a link; no elastic feature or scaling follows T*.

## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
