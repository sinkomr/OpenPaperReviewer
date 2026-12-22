# Phase 3: Scrutiny, group C (Double-dot diagram and interdot parameters)

### C-01: Honeycomb from a serial double dot

**Claim (verbatim).** "The Coulomb resonances exhibit clear avoided crossings arising from interdot coupling, giving rise to the honeycomb pattern characteristic of the charge-stability diagram of a serially coupled DQD." (Results; Fig. 3a)

**Internal evidence.** Fig. 3a shows anticrossings. Conductance is also strong along both families far from the crossings (bright QD1 lines over the whole gate range).

**Literature.** For a series double dot with opaque barriers a linear conductance resonance needs three degenerate charge states, so it appears at the triple points [C-001].

**Alternatives.** Dots coupled to both leads (parallel, or mixed) give conducting lines everywhere. Strong cotunneling in a series device could light up lines, but at a detuning of about 0.57 meV for QD2 (0.38 V × α22 at V_G2 = -0.4 V) the hybridization weight (t/δ)² is about 0.02, so lines comparable in brightness to the crossing region are not expected. This estimate assumes t = 80 µeV.

**Standard practice.** A series claim is normally supported by conductance concentrated at triple points or by charge sensing (P-9).

**Strongest reading.** Two tunnel-coupled charge islands (a double dot) in an undetermined series/parallel geometry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 2c; C-001
- **Would settle it:** State which leads couple to which dot in the simulation and compare simulated and measured line intensities on a linear scale.
- **Summary:** Coupled dots are shown; series coupling is not, since whole transition lines conduct.

### C-02: Zero-field anticrossing formula

**Check.** The N = 2 block [[U, 2t],[2t, W]] gives this result. With |U| = 35 and W = 0 it yields 143 µeV for t = 80 and 110 µeV for t = 63, matching the fitted 109 µeV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Exact diagonalization of the stated Hamiltonian reproduces the expression.

### C-03: Splitting formula at the paired-odd degeneracy

**Claim (verbatim).** "the splitting ∆B>BP 02−11 therefore does not depend on t." (Results, Characteristic Energy Scales)

**Internal evidence.** Exact diagonalization of the S9 Hamiltonian (t = 80, U = -35 µeV, g = 1.5, B = 3 T), taking the separation in mean dot energy of the 1→2 and 2→3 electron ground-state transitions. At the renormalized degeneracy, where the singlet and polarized triplet cross (detuning about ±170 µeV, where Fig. 3e marks it), the separation with W = t_SO = 0 is -7 µeV, against -2 µeV at t = 40: nearly independent of t and far below the linewidth. With W ≠ 0 it does depend on t: W = 60 µeV gives 34 µeV, not 60.

**Alternatives.** At the unrenormalized detuning (±225 µeV) the separation is 40 µeV, but the paper places its cut at the renormalized point.

**Strongest reading.** At W = 0 the splitting at the degeneracy is essentially independent of t; a nonzero W appears reduced by t-dependent level shifts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S9 Hamiltonian, Table III, Fig. 3e
- **Would settle it:** Fit the (0,2)-(1,1) region with the full numerical model in place of the closed formula.
- **Summary:** True to within 10 µeV for W = 0; for nonzero W the splitting depends on t and is smaller than W.

### C-04: W and tSO negligible

**Claim (verbatim).** "No such splitting or broadening is observed experimentally and thus we also rule out the W < 0 scenario and conclude that both W and tSO are negligible." (Results; Fig. 3f, Sec. S7, Table I)

**Internal evidence.** Table I: full widths at half maximum 2γ = 136-334 µeV, 196-230 µeV at the degeneracy point. The S7 analysis concludes that no upper bound on the splitting can be extracted, and the main text says the same of W and t_SO, yet both are then called negligible. In the S9 model, at the renormalized degeneracy, t_SO = 60 µeV gives a splitting of about 114 µeV and W = 60 µeV about 34 µeV, both well under the linewidth. The paper states that no upper bound can be set, but its conclusion and abstract drop that caveat.

**Alternatives.** W ≠ 0 or t_SO ≠ 0 below resolution is not excluded. W is also degenerate with t in Δ01-10 = W + 2t.

**Standard practice.** A null result needs a stated detection limit (P-4, P-11).

**Strongest reading.** No anticrossing is resolved at (0,2)-(1,1); the data are compatible with W = t_SO = 0 and also with values comparable to |U|.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. S7, Table I, Fig. 3f
- **Would settle it:** A forward fit of the two-dimensional data with W and t_SO free, returning upper limits.
- **Summary:** No splitting is resolved, but linewidths near 200 µeV cannot exclude W or t_SO of tens of µeV.

### C-05: Tunnel coupling from field-split anticrossings

**Claim (verbatim).** "A quadruple-Lorentzian fit to the line profile along the energy axis, ε, (Fig. 3f) yields ∆01−10 = 166 ± 1 µeV, corresponding to P t = ∆B>B 01−10 /2 = 83 ± 1 µeV." (Supplement S5; Fig. 3f)

**Internal evidence.** The energy axis is built from lever arms quoted to 4-37%; the fit covariance alone gives ±1 µeV. The 12-21 value, 89 ± 1, differs from 83 ± 1 by several quoted errors, which shows the errors are too small.

**Strongest reading.** Δ01-10 ≈ 166 µeV with at least several percent uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S5, Fig. 3f
- **Would settle it:** Propagate the lever-arm covariance into Δ.
- **Summary:** The central value follows for W = 0; ±1 µeV omits lever-arm uncertainty of several percent.

### C-06: Zero-field estimate of t

**Check.** Δ02-20 = 109 µeV gives t = 63 µeV from the S6 expression with W = 0; the paper widens the error to ±30 µeV for the discrete jumps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fit and its widened error are stated and agree with the formula.

### C-07: Adopted tunnel coupling

**Claim (verbatim).** "The three separate estimates of t are in reasonable agreement, and we adopt t = 80 ± 10 µeV in the following." (Results)

**Internal evidence.** Δ01-10 = W + 2t, so t = (166 µeV - W)/2. The zero-field fit (60 ± 30) is too loose to fix W. A W of +40 µeV would give t ≈ 63 µeV, and W = -40 µeV t ≈ 103 µeV; through the S6 expression these predict Δ02-20 ≈ 174 and 129 µeV against the fitted 109 (±30 in t is about ±55 µeV here). The paper states the assumption W = t_SO = 0 but rests it on C-04.

**Strongest reading.** t ≈ 80 ± 10 µeV conditional on W = t_SO = 0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Sec. S6, S7
- **Would settle it:** An independent bound on W (charge sensing, or a joint fit of B = 0 and 3 T maps).
- **Summary:** The value holds only if W = 0, which the data do not establish.

### C-08: Parameters extracted, including W and tSO

**Claim (verbatim).** "we extract the relevant DQD parameters, including intradot and interdot interactions, interdot tunnel coupling, and spin-orbit-assisted tunnel coupling." (Abstract)

**Internal evidence.** Neither W nor t_SO has a measured value or bound (Sec. S7).

**Strongest reading.** U of QD1 and, assuming W = t_SO = 0, t are extracted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Sec. S7
- **Would settle it:** Report W and t_SO with limits, or say they were assumed zero.
- **Summary:** U (for QD1) and a conditional t are extracted; W and t_SO are set to zero, not measured.

### C-09: Coefficient of tSO

**Claim (verbatim).** "∆B>BP 02−11 = W + 2 2tSO ." (Sec. S6, equation (the 2√2 coefficient))

**Internal evidence.** At B > B_P the (1,1) ground state is the single polarized triplet. From H_t in S9 its matrix element to S(0,2) has magnitude t_SO (spin-orbit vector normal to B), so the level splitting is 2 t_SO. Exact diagonalization gives the same slope. The printed formula reads W + 2√2 t_SO.

**Strongest reading.** Coefficient at most 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S9 Hamiltonian
- **Would settle it:** Correct the formula or define t_SO so that the matrix element is √2 t_SO.
- **Summary:** A singlet coupled to one polarized triplet by t_SO splits by 2 t_SO, not 2√2 t_SO.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-07
- Registry changes made in this phase: none
