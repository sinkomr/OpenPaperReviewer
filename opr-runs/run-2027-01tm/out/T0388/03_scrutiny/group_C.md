# Phase 3: Group C: Symmetry analysis

### C-01: Device symmetry group

**Check.** Checked against the lead labelling in Fig. 1(b). Real devices break it slightly (B-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.A
- **Summary:** For an ideal bar magnetised out of plane the group {I, C2, MxT, MyT} is correct, and Eqs. 2-4 map the leads correctly.

### C-02: Reciprocity relation

**Check.** Textbook relation, and consistent with the sum rule and transport equation in C-001.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.A
- **Summary:** The standard Onsager-Casimir relation for multiterminal resistances.

### C-03: Worked example of equivalence

**Claim (verbatim).** "The two measurements are therefore symmetry-equivalent" (Sec. III.A)

**Internal evidence.** The paper states (1,3;2,8)+ is equivalent to (1,3;2,8)-. The Onsager step to (2,8;1,3)- is right. Eq. 2 maps leads 2,8,1,3 to 6,4,5,7, so C2 gives (6,4;5,7)-. Check: random 8x8 conductance matrices with zero row and column sums, symmetrised as in methods Topic 2, give (1,3;2,8)+ = (6,4;5,7)- but differing from (1,3;2,8)-.

**Strongest reading.** (1,3;2,8)+ equals (6,4;5,7)-. The general rule stated before the example is correct, and no fitted datum uses the example.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A, Eqs. 2-4
- **Would settle it:** Replace the example.
- **Summary:** C2 maps (2,8;1,3) to (6,4;5,7), not to (1,3;2,8); the pair is not equivalent.

### C-04: Seventeen independent measurements

**Claim (verbatim).** "there are a total of 17 independent measurements for the system" (Sec. III.A; Appendix A)

**Internal evidence.** Appendix A counts distinct entries of the symmetrised T matrix. Off-diagonal orbits number 17 (Burnside: (56 + 0 + 6 + 6)/4), but conductance matrices also obey zero row and column sums (the sum rule stated in C-001). With those, the symmetry-allowed space has dimension 16: the average over I, C2, MxT, MyT of the traces of their action on reduced 7x7 matrices is (49 + 1 + 7 + 7)/4 = 16, and the numerical rank of random zero-sum matrices symmetrised as in methods Topic 2 is 16.

**Alternatives.** Counting 17 transmission probabilities is a different quantity from independent resistance measurements.

**Strongest reading.** T has 17 distinct off-diagonal entries, subject to one sum-rule relation; 16 independent measurements exist.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix A; C-001
- **Would settle it:** Redo the count on the 7-dimensional reduced conductance matrix.
- **Summary:** Current conservation removes one relation; the number of independent quantities is 16.

### C-05: Fifteen independent measurements

**Claim (verbatim).** "By comparing 15 independent transport measurements to different transport models" (Abstract)

**Internal evidence.** Fig. 2 and Fig. 6 give nine configurations at +M and -M; three pairs are self-equivalent, leaving 15. Linearity (voltage addition and current superposition), reciprocity and the stated symmetry impose exact linear relations among them. Evaluating the 15 on many random zero-sum conductance matrices symmetrised as in methods Topic 2 gives a matrix of rank 8. Example: R(4,5;8,5)- = R(8,1;2,1)- - R(8,5;2,4)- + R(1,5;2,4) (measured 1.0143 against 1.0149 RK). The paper itself says these constraints are used when counting independent measurements.

**Literature.** The sum rule used is in C-001.

**Alternatives.** "Independent" could mean separately acquired or symmetry-inequivalent; both are true of the 15, but the F test treats them as 15 independent data.

**Standard practice.** P-7, P-10: the redundant values are a consistency test of the data, which the paper does not use.

**Strongest reading.** Fifteen symmetry-inequivalent configurations were measured; they carry 8 independent linear quantities and 7 redundancy checks. The model comparison still has more data than parameters.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.A, Figs. 2 and 6
- **Would settle it:** State the rank, report the identity residuals, and redo the statistics with it; measure configurations that cover the other 8 of 16.
- **Summary:** The 15 values are symmetry-inequivalent but span only 8 linearly independent quantities; seven are fixed by the others.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
