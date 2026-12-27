# Group B: Solver and framing

### B-01: Ideal equilibrated-edge LB model

**Check.** The statement is the standard ideal LB edge-channel network for the ν = 2 plateau (each edge carries two channels, so the conductance quantum is 1/R_H with R_H = h/2e²). Williams et al. [13] (full text opened) report plateaus at 1 and 3/2 e²/h across a graphene p-n junction "consistent with recent theory" of equilibrated edge states [C-001]. My own implementation of the model from Supplement Section 2 reproduces the paper's counts of unique fractions for the 2 × 2 grid (3 at ≤ 3 terminals, 7 at ≤ 4), so the model as described is well defined and consistent with what the paper's code produced.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard ideal LB model; reproduced independently for the 2 × 2 grid.

### B-02: Reverse engineering is "mathematically intractable"

**Claim (verbatim).** "Directly reverse-engineering a device layout from a target CER is mathematically intractable due to three factors" (p. 5)

**Internal evidence.** Factors (1) degeneracy and (2) gaps in the spectrum are visible in the paper's own Supplement: at N = 5 on the 7 × 7 grid there are 18.75 million configurations and 79,656 distinct fractions, with q = 1 alone accounting for about 3.6 × 10^5 of them (p. 141), and the number line has large gaps above q ≈ 3. Factor (3), "factorial scaling of matrix permutations", is not what the paper's counts show: all 10 total-configuration counts I checked (pp. 91–160, e.g. 18,754,218; 3,978,450; 97,960; 27,522) equal Σ_t C(P,t)·w(t) with w(t) = 2, 12, 50, 180 for t = 2…5 terminals and P boundary segments (recomputed: P = 28 and 21 give exactly 18,754,218 and 3,978,450). For fixed maximum N that grows as a polynomial of degree N in P, and the authors themselves enumerated all of it, so "intractable" overstates a computational cost they paid. Also, "mapping is degenerate" and "gaps exist" do not prevent reverse lookup; they make it a search, which is what the paper proposes.

**Strongest reading.** Mapping from target to layout is many-to-one with gaps, so it is best done by enumeration. "Mathematically intractable" and "factorial scaling" are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 5, 141; counts recomputed
- **Would settle it:** a statement of the actual scaling (polynomial in P for fixed N) and a softened wording.
- **Summary:** Degeneracy and gaps are shown; "intractable" and "factorial" are not.

### B-03: A searchable database for reverse lookup

**Claim (verbatim).** "This searchable database directly addresses the issue of output arbitrariness by allowing metrologists to deterministically look up and select the exact multi-terminal arrangement required to yield a specific target resistance from the dense spectrum of available states." (p. 5)

**Internal evidence.** Asserted. No database, lookup interface, example query (target q → terminals) or code is provided, there is no data or code availability statement, and the Supplement holds histograms only. The "dense spectrum" is dense only for the larger grids; for the 4 × 4 Corbino grid at N = 4 there are 21 fractions (Fig. 4(a)), and the paper's own text says target values may not exist (gaps).

**Literature.** None needed.

**Alternatives.** The statement is plausible as a computational proposal; whether it works for a given target (e.g. a particular decadic ratio) is not tested.

**Standard practice.** Release the code and the configuration list, and show one reverse lookup (P-1, P-2).

**Strongest reading.** The paper describes how such a lookup could be built from an exhaustive enumeration; it does not provide or demonstrate one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, no database or code supplied
- **Would settle it:** the code and a worked example mapping a target q to a terminal set.
- **Summary:** The lookup database is described, not provided or demonstrated.

### B-04: Corbino and triangular example CERs

**Claim (verbatim).** "calculated analytically from the Landauer-Büttiker matrix solving Python code" (Fig. 3 caption)

**Check.** Fig. 3 lists seven large fractions (e.g. 1776/881 and 1411/196 ≈ 7.2, the largest value in the L = 7 triangular panel, p. 160, so that one is consistent with the Supplement). But the grid sizes, contact numbers and terminal assignments are not given, so none can be reproduced, and no check against the Supplement is possible for the others. The reader cannot tell whether "calculated analytically" means exact rational arithmetic (consistent with the exact fractions) or floating point rationalised.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the configurations behind each fraction, or the released code.
- **Summary:** The inputs behind the Fig. 3 values are not given, so they cannot be reproduced.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
