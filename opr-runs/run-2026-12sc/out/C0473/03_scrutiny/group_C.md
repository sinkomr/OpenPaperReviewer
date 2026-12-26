# Group C: Even and odd manifolds

### C-01: Oscillations in both manifolds

**Claim (verbatim).** "We observe coherent parity oscillations in both manifolds" (abstract)

**Internal evidence.** Fig. 3a,h and ED8 show odd-manifold oscillations with contrast and decay like the even ones (refit: amplitude 0.37 and T2 27 ns odd, 0.33 and 25 ns even for Fig. 3h). That the parity switch really selects another manifold is shown by the opposite orientation of the degeneracy lines (Fig. 3c, ED4).

**Literature.** Operating the two manifolds is the test proposed in [C-002].

**Alternatives.** A failed parity switch would reproduce the even behaviour; Fig. 3c,i,j excludes this.

**Standard practice.** The switch fidelity is not quoted; optional.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, ED8; C-006
- **Summary:** Both manifolds oscillate and behave differently under hybrid detuning.

### C-02: "Equal" frequencies

**Claim (verbatim).** "with equal oscillation frequencies at the Majorana sweet spot, as predicted for isolated Majorana zero modes" (abstract)

**Internal evidence.** The frequencies are close but not equal. Fig. 3h quotes 113.4 ± 0.5 and 117.7 ± 0.4 MHz, a difference of 4.3 MHz (3.7 %) against a combined error of 0.64 MHz. In Fig. 3b the difference is not centred on zero: the refit gives (f_odd−f_even)/(f_odd+f_even) positive at 24 of 28 voltages below 11.25 mV, mean +0.026 (f_odd about 5 % higher), median +0.024, range −0.046 to +0.083. The body says the frequencies "typically agree" to about 5 % (p. 6) and the Fig. 3 caption says "nearly equal"; the abstract and conclusion say "equal" and "matching". The paper does not say the even and odd lines were interleaved: the two maps are separate datasets, with pulse amplitudes calibrated separately (Methods V), so the 28 points can share one offset and are not 28 independent tests. Nominally identical settings give even-manifold frequencies between about 105 and 116 MHz across datasets (B-02, assuming Fig. 3h–j used 9.8 mV), so run-to-run reproducibility appears no better than several percent.

**Literature.** For ideal Majoranas the two frequencies coincide and their difference measures the overlap [C-002].

**Alternatives for the offset.** (i) Residual overlap: from Eq. (22), |ε14/ε23| ≈ 0.026. (ii) A residual longitudinal term in the odd manifold: f_odd/f_even = √(1+x²) = 1.054 needs x ≈ 0.33. (iii) A systematic change between the two protocols (parity-switch dot pulsed, compensation). Nothing in the paper separates these.

**Standard practice.** Quote the difference with its sign and an uncertainty that includes reproducibility (P-19).

**Strongest reading.** The two frequencies agree to about 5 %, with the odd manifold typically higher.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3h, p. 6; C-006
- **Would settle it:** Interleaved even/odd measurements, repeated, giving the mean difference with its run-to-run error.
- **Summary:** Frequencies agree to about 5% with a systematic offset; they are not shown to be equal.

### C-03: Diagonal and antidiagonal mixing lines

**Check.** Fig. 3c (and ED7j, ED8d) shows the lines at opposite slopes in the two manifolds, as Eqs. (1), (2) require.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The lines have opposite slopes as predicted.

### C-04: Single hybrid-gate detuning

**Check.** Fig. 3d,e and ED7k,l show fringes that fade and bend to higher frequency away from the centre in both manifolds. Judged from the maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Contrast and decay fall with frequency rising, as the maps show.

### C-05: Parity-selective preservation

**Check.** Fig. 3f,g show the fringes spanning the whole antidiagonal (even) or diagonal (odd) cut, and Fig. 3i,j show one oscillating and one flat manifold.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Antisymmetric and symmetric detuning preserve different manifolds.

### C-06: Both manifolds needed to find the sweet spot

**Check.** Eqs. (1), (2) allow ε12 = ∓ε34 ≠ 0 to be degenerate in one manifold only; Fig. ED4c,e shows it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One manifold alone admits compensating splittings.

### C-07: Coupling approximately parity independent

**Claim (verbatim).** "the effective inter-chain coupling is approximately parity independent, consistent with a small overlap between Majorana wavefunctions" (p. 8)

**Internal evidence.** An offset of about 5 % supports "approximately". By Eq. (22) the difference depends on the product of the two chains' overlaps, so it is small if either chain is at its sweet spot; Methods XI says exactly this, and Methods VIII says the low-energy model cannot show spatial separation.

**Literature.** As [C-002].

**Alternatives.** See C-02.

**Standard practice.** Adequate for a "consistent with" statement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods VIII, XI
- **Summary:** The wording is modest and the Methods state the limits.

### C-08: Frequency formula in Methods XI

**Claim (verbatim).** "These frequencies are feven/odd = h1 (ε23 ± ε14), where the + (−)-sign holds for the even (odd) manifold." (Methods XI)

**Internal evidence.** H = (ε23 ± ε14)X has eigenvalues ±(ε23 ± ε14), so the splitting and h·f are 2(ε23 ± ε14). Eq. (24) uses cos(t_LR λ t/ħ), consistent with f = 2ε/h and not ε/h. The ratio in Eq. (22) is unaffected.

**Literature.** Not needed. **Alternatives.** A different definition of ε would have to replace Eq. (9). **Standard practice.** Not applicable.

**Strongest reading.** f = 2(ε23 ± ε14)/h.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. (9), (10), (24)
- **Would settle it:** Correct the factor of two.
- **Summary:** A factor of two is missing relative to Eqs. (9) and (24).

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
