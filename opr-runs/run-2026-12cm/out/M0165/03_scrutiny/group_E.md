# Phase 3: Group E, Acoustic term

### E-01: Inertial clamping time

**Check.** 12 nm at about 5 nm/ps is 2.4 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** 12 nm at about 5 nm/ps is 2.4 ps.

### E-02: Overshoot and its suppression by the cap

**Check.** Fig. 3(d) shows the bare film at about −0.63, that is strain 1.63 ηqs, and no overshoot when capped.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Summary:** Fig. 3(d) shows the bare film at about −0.63, that is strain 1.63 ηqs, and no overshoot when capped.

### E-03: Acoustic contributions

**Claim (verbatim).** "yields ∆Tac ≈ 3 K (bare) and ≈ 12 K (capped)" (p. 5)

**Internal evidence.** Digitising Fig. 3(d) and applying Eq. (8) with Bη_qs = 1.17 GPa and 40 K/GPa: bare ⟨δP⟩/(Bη_qs) over 0–4.8 ps = 0.00, ∆T_ac = 0.1 K; capped 0.23, 10.5 K. By hand for the bare film: mean of the segment 1 to −0.63 is 0.19, of −0.63 to 0.27 is −0.18, sum/2 ≈ 0. Capped is consistent with ≈12 K within about 15 %. Averaging only the positive part gives 8 K (bare), averaging over t_l alone 9 K; neither gives 3 K.

**Literature.** None needed.

**Alternatives.** A different averaging rule or a curve other than the one plotted; neither is stated.

**Standard practice.** P-17.

**Strongest reading.** The capped value follows approximately; the bare value does not. The bare 10 mJ/cm² total would be about 15 K instead of 18 K, and 3 mJ/cm² about 7 K instead of 10 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (8); Fig. 3(d)
- **Would settle it:** The averaging code and the δP_ac(t) arrays; then ∆Ttr and the green curves of Fig. 2(a,b) recomputed.
- **Summary:** Averaging the plotted bare-film pressure over the stated 4.8 ps gives about 0 K, not 3 K.

### E-04: Difference between the films from the round-trip time

**Claim (verbatim).** "Assuming that the stabilization takes the round-trip time of the strain, tc ≈ 2tl ≈ 5 ps, yields ∆Tac ≈ 3 K (bare) and ≈ 12 K (capped), which reproduces the difference between the two films" (p. 5)

**Internal evidence.** From Fig. 3(d) the acoustic term is, for bare/capped: t_c = 2.4 ps: 9/23 K; 3 ps: 2/18 K; 4.8 ps: 0/11 K. The difference is 10–16 K over this range and the individual values vary by a factor of two or more. t_c is not measured, and the 17 ps resolution cannot see these times.

**Literature.** None found that fixes t_c for FeRh domains.

**Alternatives.** The films also differ in growth and static Ttr (368 and 396 K), read delay (50 and 250 ps) and heating rate, any of which could produce a different apparent shift.

**Standard practice.** P-11: a sensitivity study of t_c is needed.

**Strongest reading.** Acoustic boundary conditions can plausibly give a larger shift in the capped film; the numbers are model-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); p. 5
- **Would settle it:** An independent estimate of t_c, or films with different FeRh or cap thickness that change t_l and test the predicted shift.
- **Summary:** A capped-minus-bare difference near 10 K follows at 4.8 ps, but it depends strongly on the assumed time.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
