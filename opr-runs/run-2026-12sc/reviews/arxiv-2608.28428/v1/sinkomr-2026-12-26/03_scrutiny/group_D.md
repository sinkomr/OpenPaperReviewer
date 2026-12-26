# Phase 3: Group D, Andreev-bound-state model

### D-01: qualitative Andreev model

**Claim (verbatim).** "An effective model based on Andreev bound states qualitatively captures the observed trends." (Abstract)

**Internal evidence.** Eq. 1 fits δωr; with those parameters the curves of Eqs. 2 and 3 show the sign pattern, peak positions and growth of K and g3 (Fig. 2d, e). Departures (factor of up to about 1.5 in g3, wrong sign of the two-channel K at π in III) are consistent with 'qualitatively', and the text states the Dataset III one. The model curves evidently use the ground-state energy, −U_ABS (see D-02).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-003; C-001
- **Summary:** Trends reproduced; limits stated.

### D-02: sign of the potential in the nonlinearity formulas

**Claim (verbatim).** "where c3(4) = d3(4) UABS /dφ3(4) and c̃2 = (Φ0 /2π)2 /Ls + c2 ." (p.5, Eqs. 2–3)

**Internal evidence and derivation.** UABS = Δ√(1 − τ sin²(φ/2)) = Δ[1 − τφ²/8 + (τ/96 − τ²/128)φ⁴ + …], so d⁴UABS/dφ⁴ at φ = 0 is positive (0.08 Δ for τ = 0.8). With c4 so defined, Eq. 3 gives K > 0 at φ = 0, where gc = 0 and c3 = 0. The data and the plotted curves are negative there. The ground-state energy is −UABS, and Eq. S11 does carry the minus sign.

**Literature.** The formulas of Schrade and Fatemi [C-003] use the derivatives of the potential itself.

**Consequence.** A sign error in the main-text definition; the figures appear unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, Eq. S11, Fig. 2d; C-003
- **Would settle it:** Define c_n from the ground-state energy, −U_ABS plus the inductive term.
- **Summary:** c_n defined from +U_ABS gives the wrong sign of K at zero phase.

### D-03: two-channel K in Dataset III

**Check.** Fig. 2d III: the dashed curve is positive at π where the data are negative. Stated by the paper; its suggested causes are offered as possibilities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated limitation, visible in the figure.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
