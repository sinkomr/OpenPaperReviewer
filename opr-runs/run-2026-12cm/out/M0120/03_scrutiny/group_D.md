# Group D: entanglement entropy

### D-01: area law in line-gap phases

**Check.** Fig. 3(e): W = 1 and 0 are flat; Fig. 4(e): W = 2 changes from 2.81 to 2.76 and levels off. Recomputed theory agrees. These are the cases where logarithmic growth should be absent (P-4).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3(e), 4(e)
- **Summary:** Line-gap entropies saturate.

### D-02: logarithmic scaling in point-gap phases

**Internal evidence.** Point-gap entropies rise with LA. My least-squares fits of values read from the plots, against ln[(L/π) sin(πLA/L)], give 0.36 (W = 1/2, t3 = 0), 0.35 (W = 1/2) and 0.34 (W = 3/2), against 1/3. The paper's fitted prefactor is not reported.

**Alternatives.** With LA = 3–10 at L = 15 or 21, data alone separate a logarithm weakly from other saturating forms: a 1/LA form has rms residual 0.003–0.018 against 0.002–0.016 for the logarithm. The model settles it: for the stated filling I find a slope of 0.33 (0.329–0.334, depending on the fit window) at L = 201 and 401 in all three cases.

**Standard practice.** Report the coefficient and a test against size (P-10).

**Strongest reading.** The measured H, filled as stated, gives entropies that match a model with c = 1 logarithmic scaling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(e), 4(e); C-007
- **Summary:** Data follow the model, whose large-size slope is 1/3; small sizes alone would not fix the form.

### D-03: same scaling as the trivial critical state

**Check.** For the Hermitian point t1 = t2 I compute a slope of 0.334 at L = 15, matching the point-gap asymptotic value of 1/3. The slope is asymptotically independent of where the branch is cut, but the offset is not: for W = 1/2 at t3 = 0, S_A(LA = 3) is 1.17 with the cut at k = 0 and 1.48 with it at π.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(e)
- **Summary:** Same asymptotic coefficient as the Hermitian critical chain.

### D-04: experimental demonstration of critical entanglement

**Internal evidence.** What is measured is the voltage response of a classical circuit. From it H(k) is reconstructed, a filling is applied and S_A is computed (Eqs. 4–6). The paper says so: the abstract states the reconstruction, and p. 4 gives the filling rule and speaks of "corresponding fermionic Gaussian states".

**Robustness to the filling.** With W half-integer, E = ±√(q+q−) changes sign once around the zone, so every one-state-per-momentum filling has an odd number of jumps in the occupied projector. A logarithm is therefore present for any such filling. Its coefficient is set by the number of jumps: 1/3 for one (the paper's continuity rule, or occupying Re E < 0), and about 1.0 for a three-jump filling I tried. Offsets and several ξ values move with the position of the jump (methods, topic 2).

**Literature.** For point-gap phases it is not clear which ground state to use [C-001]. Measuring phononic entanglement entropy from measured modes and a chosen filling has precedent [C-005].

**Alternatives.** The experiment tests that the circuit implements H; the entanglement follows from H and the filling.

**Standard practice.** State that the filling is a convention and show what depends on it (P-9). The paper states the rule but not the dependence.

**Strongest reading.** As written, read with the abstract's next sentences: a circuit demonstration by reconstruction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; p. 4, Eqs. (4)–(6); C-001; C-005
- **Summary:** Established as a reconstruction-based circuit demonstration under the stated filling; the logarithm is forced by the half-integer winding.

## Group D summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
