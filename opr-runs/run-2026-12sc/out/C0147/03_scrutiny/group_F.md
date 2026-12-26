# Group F: Model and symmetry analysis

### F-01: What the GL model demonstrates

**Claim (verbatim).** "demonstrating that the intertwining of magnetic and triplet superconducting orders can stabilize an odd-parity FFLO state." (abstract)

**Internal evidence.** This review re-minimized Eq. (1) with the App. B parameters: Δ(0) = 3.54 and a q ≠ 0 window from 32.82 to 34.6 T are reproduced, matching Fig. 4. The window arises where the q² coefficient a2 + γ2 M = 1 − 66 M turns negative, i.e. M > 0.015, a sign set by the chosen γ2. With other parameters fixed, no finite-q solution appears for γ2 = −33 or weaker; the window narrows at −50 and reaches 30 T or below at −99 (scan 30–36 T). The paper does say γ2 must be 'sufficiently negative' (§III). No data fix γ2 or the other coefficients. Δ is a scalar amplitude: nothing in the computation carries spin, a d-vector or parity, so 'triplet' and 'odd-parity' are not outputs. In the finite-q state M ≤ 0.14 against about 0.7 in the polarized normal state, so the state does not coexist with the polarized phase. With one |Δ|, the term γ2 q² M |Δ|² is odd under time reversal; computed for negative H (negative M) it gives q = 0, hence no diode, unlike Fig. 3. The paper's remark that the coefficients stand for multicomponent cross terms, whose relative phase could follow the field sign, would cure this but is not carried out (§III).

**Literature.** The symmetry appendix argues which multicomponent pairs allow such a coupling; that argument was not checked against an outside source.

**Alternatives.** Not applicable to a model.

**Standard practice.** Fix parameters from data and show sensitivity (P-28); give the code (P-2).

**Strongest reading.** A phenomenological GL functional with a suitably negative q² M |Δ|² coefficient has a finite-q ground state in a field window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), App. B, Fig. 4
- **Would settle it:** A two-component calculation with a time-reversal-even mixing term, both field signs, and a parameter scan.
- **Summary:** Finite q is put in by the chosen coefficient; triplet and parity are not in the model.

### F-02: Transition fields in the model

**Check.** Re-minimizing Eq. (1) with App. B parameters, the normal-state magnetization jumps between 32.50 and 32.55 T, not at 33 T (Hm = 33 is the centre of the fluctuation term). The q ≠ 0 state starts at 32.82 T, above that jump; in the superconducting state the jump is at about 34.65 T. Following the low-M branch instead would move the jump up, to its spinodal near 36.3 T, not to 33 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. B parameters, Eq. (1)
- **Would settle it:** The authors' minimization code.
- **Summary:** The stated parameters give a normal-state jump near 32.5 T, below the q ≠ 0 onset.

### F-03: Model efficiency against experiment

**Claim (verbatim).** "In the experiment, one thus expects η to be large but below its perfect value close to the transition into the mixed phase." (App. B)

**Internal evidence.** The computed η jumps to about 1 at the onset (32.8 T) and falls to zero near 34.6 T (Fig. 4 inset). The measured |η| is 0.5–5% from 33.0 to 33.4 T, peaks at 33% at 33.6 T and vanishes at 34.0 T (Fig. 1e). App. B argues that near the onset the system can hop the shrinking barrier. That would lower η there, and could even give a rise from zero like the measured one, but it is not computed. So the expected size and field dependence of η are not established either way.

**Literature.** No outside source is needed.

**Alternatives.** An extrinsic asymmetry acting on a rapidly changing Jc could also give a peak.

**Standard practice.** Compare computed and measured η(H) on one axis (P-28).

**Strongest reading.** The model has a nonzero η in a field window near a transition; with barrier escape its shape might approach the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e), Fig. 4, App. B
- **Would settle it:** Computed η(H) including barrier escape, overlaid on the data.
- **Summary:** The computed curve differs from the data, and the barrier-escape correction that might reconcile them is not computed.

### F-04: Where superconductivity ends in the model

**Check.** Fig. 4 has Δ and η vanish near 34.6 T, and this review's global minimization gives 34.65 T, where the polarized normal state has the lower energy at all q. Following the metastable low-M branch instead, finite-q solutions persist to about 35.6 T, and the energies match Fig. 7(e, f). So the Fig. 7 caption holds, approximately, for metastable solutions, but does not say that they are metastable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 7, App. B
- **Would settle it:** State which M branch Fig. 7 follows.
- **Summary:** The ~36 T endpoint applies to a metastable branch; the ground state loses superconductivity near 34.65 T.

### F-05: Time-reversal requirement at zero field

**Check.** M is odd under time reversal and γ(q) even, so γ M|Δ|² is allowed only if the superconducting bilinear standing for |Δ|² is time-reversal odd, which needs two components with an imaginary relative phase. The argument is correct. It also means the single-amplitude form used in the computation needs the multicomponent reading (F-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §IV, App. C
- **Summary:** Follows from time-reversal symmetry.

### F-06: Excluding two pairing combinations

**Check.** Within the model, q² ∈ B3g means a qy qz coupling, which cannot break inversion along a; so a diode for J∥a would exclude it and the listed pairs. This holds only if the measured diode comes from that coupling. The paper limits the statement to 'our model', not to the intrinsic origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: App. C
- **Would settle it:** Establish the intrinsic origin first.
- **Summary:** Conditional on the diode being intrinsic and from this coupling.

### F-07: Parity of the four irreps

**Check.** In App. D.2.a the 'product of 4 irreps' that must give B2g consists of two superconducting irreps (Au, B1u, B2u, B3u) and the two momentum factors of q². All four are ungerade, and M (B2g, gerade) is the target, not one of the four. The sentence is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. D.2.a, Eqs. (C1)–(C3)
- **Summary:** The four factors are two pairing irreps and two momentum irreps, all ungerade.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
