# Group D scrutiny

### D-01: Finite resistance plateau

**Check.** Fig. 3c,d show R(T) levelling below about 0.3 K at 0.05 to 0.1 T. The size of the saturated values is not reproduced in Fig. S10c (for example at 0.04 T, about 0.05 against 0.43), and current and filtering are not stated; the origin is judged under D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Summary:** Resistance saturates at low temperature in the plotted data.

### D-02: Vanishing Hall response

**Claim (verbatim).** "magnetotransport uncovers a novel magnetic-field-induced anomalous metallic state characterized by finite dissipation yet a vanishing Hall response" (Abstract p.1; Fig. 3a)

**Internal evidence.** Fig. 3a,b: "Rxy/RN" equals +1 at both +0.2 and -0.2 T and is mirror-symmetric, with the same shoulders near 0.03 T as Rxx. A Hall resistance is odd in B and vanishes at B = 0 only by that oddness. If instead Rxy was divided point by point by its 3 K value at the same field (the legend of Fig. 3e suggests a 3 K reference), the ratio could be even, but it would then be 0/0 at B = 0, where the trace is smooth. A ratio of two antisymmetrized Hall values would also be even, with the same difficulty at B = 0. The trace is not identical to Rxx (it rises at lower field). Neither normalization, raw values nor noise floor are given. Also, between B1 and B2 the trace is small but not zero (about 0.02, against Rxx about 0.05).

**Literature.** The cited criterion rests on a Hall resistivity that is zero within a stated noise floor while longitudinal resistance is finite, then turns finite at a higher field [C-003].

**Alternatives.** Longitudinal voltage picked up by misaligned Hall contacts, without antisymmetrization, would give an even trace of this kind. Not excluded.

**Standard practice.** P-11, P-5.

**Strongest reading.** Both voltage channels show a similar field dependence; as presented, nothing about the Hall response follows.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; C-003
- **Would settle it:** Rxy antisymmetrized from +B and -B, in ohms, with noise floor, showing a finite value above the metal range and zero within it.
- **Summary:** The trace labelled Rxy is even in field and resembles Rxx, with no processing described, so it does not establish a Hall response.

### D-03: Particle-hole symmetric bosonic transport

**Claim (verbatim).** "This distinct absence of a Hall signal alongside finite longitudinal dissipation strongly suggests preserved particle-hole symmetry — a hallmark of bosonic transport" (p.11; Conclusion p.14)

**Internal evidence.** No other probe of Cooper pairs or particle-hole symmetry.

**Literature.** [C-003] draws this inference from antisymmetrized Hall data.

**Alternatives.** As D-02.

**Standard practice.** P-11.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3a
- **Would settle it:** As for D-02.
- **Summary:** Rests entirely on the Hall trace of D-02.

### D-04: Quantum-fluctuation-driven anomalous metal

**Claim (verbatim).** "This low-temperature resistance flattening confirms the transition into a quantum-fluctuation-driven AMS" (p.11; Fig. 3d)

**Internal evidence.** Saturation below the Arrhenius line (Fig. 3d). No excitation current, filtering or thermometry is stated. The zero- and low-field data show a shoulder near 0.04 RN, and Fig. S10c saturates at very different values from Fig. 3c. The phase diagram draws the "AM" region up to 1.37 K at B = 0 although R goes to zero there at low T.

**Literature.** Filtering external radiation removed the metallic state in InO and NbSe2 films [C-004].

**Alternatives.** Noise or electron overheating; granular or two-phase network with incomplete percolation; neither excluded.

**Standard practice.** P-12, P-4.

**Strongest reading.** Established narrower statement: at 0.05 to 0.1 T the measured resistance departs from activated behaviour and saturates, a candidate anomalous metal (D-01). Neither a quantum-fluctuation origin nor an intrinsic metallic state is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d, Fig. S10c; C-004
- **Would settle it:** R(T) and V(I) with low-pass filtering at room temperature and base temperature, at several currents, on a single-transition crystal.
- **Summary:** Low-temperature saturation is shown; its quantum-fluctuation origin is not, since heating, noise and inhomogeneity are not excluded.

### D-05: Thermal fluctuations suppress the metal

**Claim (verbatim).** "Upon raising the temperature to 1 K (Fig. 3(b)), both Rxx and Rxy emerge concurrently with increasing magnetic field, indicating that thermal fluctuations suppress the AMS" (p.11)

**Internal evidence.** Fig. 3b shows both traces rising with field at 1.0 K, with the same even symmetry.

**Literature.** [C-003].

**Alternatives.** As D-02.

**Standard practice.** P-11.

**Strongest reading.** The field range of small resistance shrinks on warming.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3b
- **Would settle it:** Antisymmetrized Hall data at both temperatures.
- **Summary:** The comparison relies on the Hall trace of D-02.

### D-06: BAM close to B2

**Claim (verbatim).** "The crossover into the AMS is defined by BAM — the boundary at which the R-T transport deviates from classical Arrhenius thermal activation (this boundary is close to B2 derived from the Hall signal)" (p.11; Fig. 3e)

**Internal evidence.** Fig. 3e: at 0.4 K, B2 about 0.041 T and BAM about 0.080 T; at 0.8 K, about 0.021 and 0.039 T; at B = 0, 1.2 K against 1.37 K. Reading uncertainty about 0.002 T.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-7.

**Strongest reading.** Both boundaries fall with temperature; they do not coincide. BAM is defined from the R-T data (p.11), so the phase diagram stands without the parenthetical comparison.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** A corrected phase diagram, or a statement of what "close" refers to.
- **Summary:** In Fig. 3e the two boundaries differ by about a factor of two.

### D-07: Emulates monolayer quantum criticality

**Claim (verbatim).** "further demonstrating that the AA-stacked bulk crystal successfully emulates the quantum critical behavior of the true 2D monolayer limit" (p.11)

**Internal evidence.** No critical field, exponent or scaling is extracted.

**Literature.** The paper cites refs. [32]-[36] for this; they were not opened in this review.

**Alternatives.** As D-04.

**Standard practice.** P-6.

**Strongest reading.** Qualitative resemblance in R(T).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p.11
- **Would settle it:** Finite-size scaling of R(B,T) with exponents compared with monolayers.
- **Summary:** No scaling analysis; resemblance of a resistance saturation is not criticality.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
