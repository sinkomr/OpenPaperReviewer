# Group E: Comparative and significance claims

### E-01: Star-mesh suppresses the probability

**Claim (verbatim).** "star-mesh configurations suppress the probability of undetected breakdown" (Abstract)

**Internal evidence.** In P(A): lower with star-mesh for the measured 79-element windows (0.54 → 0.073), for Design 1 (25 to 45 times) and the ladder (2.85 to 4.3 times, on paths that need internal nodes, D-03); higher for the multi-tier design (46 and 19,000 times) and for the 79-element device at ideal floors (5 times). P(A) is a prior mass, not the probability of undetected breakdown (A-02), and the measured Y-Δ windows still pass any 1 Ω arm fault. The gain is specific to the shunt (C-06).

**Literature.** [13] reports an advantage of star-mesh in element efficiency for arrays of the same quantized resistance [C-001].

**Alternatives.** The measured gain comes from adding a measurement with a smaller effective shunt window (0.145 Ω against 15.75 Ω).

**Standard practice.** P-4, P-11.

**Strongest reading.** Grounded-shunt measurements tighten the constraint on the shunt, lowering P(A) when the series paths are not already much better.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM p. 31, Table S1
- **Would settle it:** A statement of the conditions under which P(A) falls, with the counter-cases.
- **Summary:** True for some window sets; reversed for others in the paper.

### E-02: Suppression by several orders of magnitude

**Claim (verbatim).** "suppressed by several orders of magnitude compared to series subarray measurements alone." (Sec. V)

**Internal evidence.** The sentence is about the experimental comparisons. There P(A) is 0.5408 against 0.0730 (SM p. 31): a factor 7.4, under one order. With a nonnegative prior on both sides it is 0.363/0.0551 = 6.6. The "nearly three orders" comes from the invalid scaling in C-04. In Table S1, compared like with like, star-mesh is favoured by at most 45 (Design 1). The variant rows go further against the Design 1 series row (1.85e-11 against 7.68e-8, about 4000), but they use different arm lengths and more CCC paths and have no series row of their own; most of that gap is the apparatus. Eqs. 3-4 give 760 for windows equal in ohms, which the measured windows are not (A-09).

**Literature.** None.

**Alternatives.** None apply.

**Standard practice.** P-2, P-4.

**Strongest reading.** Narrower statement established: adding the grounded-shunt measurement lowers the measured P(A) by a factor of about 7, and the best like-for-like projection by about 45. "Several orders of magnitude" is not supported, and the paper's own integrals are inconsistent with it for the measured case.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.B p. 15, SM p. 31; Table S1
- **Would settle it:** Replacing "several orders of magnitude" with the computed factors.
- **Summary:** Holds only as a factor of about 7 measured (45 projected), not several orders.

### E-03: Approaching or surpassing 5σ

**Claim (verbatim).** "comfortably approaching or surpassing a proposed 5σ metrological threshold." (Abstract)

**Internal evidence.** 5σ here means P(A) of order 6e-7 (paper: 99.99994 %). Projections at ideal floors pass it (7.05e-8 and Table S1). The measured result is P(A) = 0.073, five orders short. With µ = 0.1 Ω the 79-element projection also fails (4e-5).

**Literature.** The paper takes 5σ from particle physics, where CMS reported a new boson at that significance [C-010]; its use as a metrology threshold is this group's proposal [C-001].

**Alternatives.** None apply.

**Standard practice.** P-4, P-10, P-12.

**Strongest reading.** Under assumed floors and µ = 1 Ω, the projections surpass 5σ; the measurements do not approach it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: SM p. 31, Table S1; C-010
- **Would settle it:** A measured data set reaching the threshold.
- **Summary:** Only hypothetical noise floors reach 5σ; measured data give 92.7 %.

### E-04: Adaptable to quantum-information diagnostics

**Claim (verbatim).** "These efforts may also have their topological fault-amplification principles adapted to low-pin-count diagnostic verification in emerging quantum information and nanoelectronic circuits." (Sec. V)

**Internal evidence.** Asserted; no model or example of such a system.

**Literature.** None cited.

**Alternatives.** Not an observation.

**Standard practice.** Outlook statements are usual.

**Strongest reading.** An untested suggestion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** A worked example for one such system, with its fault model.
- **Summary:** Speculative outlook with no supporting analysis.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
