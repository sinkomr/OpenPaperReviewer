# Group F

### F-01: Interface hybridization bound

**Claim (verbatim).** "Quantum lifetimes bound the hybridization of the interface subband to 2–4 meV."

**Internal evidence.** Γ ≤ ħ/2τ_q with the shortest lifetimes gives 1.9–3.8 meV for seven interface branches (recomputed, for example Al 3.3, Ta 2.4 meV). V has no lifetime. The bound is conservative because disorder adds to the width and µ_t → ∞ gives the shortest τ_q.

**Literature.** Additivity of escape and disorder rates is as in [26] [C-001].

**Alternatives.** A strong coherent hybridization would appear as renormalization and not as width; the bound applies to the escape picture.

**Standard practice.** P-8.

**Strongest reading.** For the seven interface branches with a lifetime, Γ is at most about 4 meV in the escape picture.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (10), Table I
- **Summary:** Arithmetic reproduces; V is not covered.

### F-02: Range quoted in the text

**Check.** Table I gives Γ_max = 3.8 meV for Sn; the text range 1.9–3.2 meV excludes it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Table I
- **Would settle it:** Correct the range to 1.9–3.8 meV.
- **Summary:** Text and table disagree for Sn.

### F-03: Induced gap of the interface subband

**Check.** Solving E[(Δ0+E)/(Δ0−E)]^(1/2) = Γ at Table I values gives Δ_max/Δ0 = 0.86–0.98 (412, 620, 238, 407, 367, 734, 425 µeV), so the exclusion is only 2–14% of Δ0, as stated within rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed values match the table.

### F-04: Buried-well coupling ceilings

**Claim (verbatim).** "ΓQW ≤ 0.18 meV beneath Al, 0.28 beneath V, 0.31 beneath Nb and 0.5–0.6 beneath Ta and Re (Methods), and induced-gap ceilings of 0.3–0.8 ∆0"

**Internal evidence.** With B2 as reference the reviewer obtains from the rounded table values 0.16 (Al), 0.28 (V), 0.28 (Nb), 0.54 (Ta), 0.52 (Re 6), 0.50 (Re 1) meV; differences from the paper's values are about 10% or less except Al (13%), consistent with the rounding of the table. The reference disorder rates differ: 1/τ_q = 4.44 (B1) and 3.46 ps^-1 (B2), so ħΔ(1/τ)/2 ≈ 0.32 meV, as large as or larger than the Al, V and Nb ceilings. With B1 as reference the Al, V and Nb differences are negative.

**Literature.** [26] treats the disorder lifetime as a fitted common value across stacks [C-001].

**Paper's own caveat.** The ceilings are said to hold only where the disorder is unchanged (p. 5), and B2, the longer-lived reference, gives the larger of the two ceilings. The caveat is framed around a film changing the disorder; it does not cover the spread between uncapped chips.

**Alternatives.** Differences in disorder between chips, or a film-induced reduction of disorder (which the paper states).

**Standard practice.** P-11: the paper states the no-reduction assumption but does not propagate the spread of the references.

**Strongest reading.** If the hybrid chips had the disorder rate of B2 or less improved, Γ_QW is below about 0.2–0.6 meV; with the observed reference spread, only a ceiling of order 0.5–0.9 meV is secure (reviewer's estimate).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Eq. (11)
- **Would settle it:** Matched references from the same wafer, replicated, with the spread added to Eq. (11).
- **Summary:** The ceilings rest on one reference; the reference spread is comparable to them.

### F-05: Well couples far more weakly than interface

**Claim (verbatim).** "The buried quantum well couples to the metal far more weakly than the interface subband."

**Internal evidence.** Both quantities are upper limits (Γ_QW ≤ 0.2–0.6, conditional; Γ_int ≤ 1.9–3.8 meV). Two ceilings do not order the true values; Γ_int has no lower bound.

**Literature.** Not a literature question.

**Alternatives.** Γ_int could also be small, the interface width being disorder dominated.

**Standard practice.** A lower bound on Γ_int is needed.

**Strongest reading.** The paper's ceiling on the well is about ten times lower than on the interface. A weaker coupling of the deeper state is physically expected (speculation) but not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Eq. (10), (11)
- **Would settle it:** A measured (not bounded) coupling for the interface state, for example from tunnelling on the same stack.
- **Summary:** Upper limits cannot show which coupling is weaker.

### F-06: Range of Z

**Check.** Z = (1+Γ/Δ0)^-1 with Γ/Δ0 = 3–10 gives 0.09–0.24.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed to rounding.

### F-07: Worked example

**Check.** Z = 1/(1+0.87) to 1/(1+0.9) ≈ 0.53, so m*_sub = 0.040/0.53 ≈ 0.075 m_e (0.074 with the paper's Z = 0.54), not 0.08; g_sub = 0.54(−5.5)+0.46(2) = −2.05 agrees. Of the cited sources for Δ_ind = 0.5 Δ0, [21] gives a design range 0.33–0.67 [C-004] and [5] as read gives no such value [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 6, Eq. (7); C-003; C-004
- **Would settle it:** Correct the mass and cite a measured ratio.
- **Summary:** A rounding slip and one citation that does not give the value.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-04
- Registry changes made in this phase: none
