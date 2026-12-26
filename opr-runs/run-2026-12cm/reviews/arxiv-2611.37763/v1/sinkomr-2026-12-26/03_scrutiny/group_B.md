# Scrutiny, group B: Theory

### B-01: Detailed-balance symmetry

**Claim (verbatim).** "detailed balance forces P(q, t) = P(−q, t), which yields two independent tests: an equality of outcome frequencies and an equality of conditional duration distributions" (p. 1; Eq. (3); SM App. 1)

**Internal evidence.** Under detailed balance the path weight ratio depends only on the end states, which coincide for |A| = 1; reversal flips q and keeps t. I checked each step. For |A|>1 the endpoint-resolved form (8) follows the same way.

**Literature.** Consistent with the excursion fluctuation theorem of C-007 and C-008.

**Alternatives.** None for a theorem. Its converse does not hold: symmetric statistics do not imply detailed balance, and the paper claims only the necessary condition.

**Standard practice.** No checklist gap.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Eqs. (S1)-(S10)
- **Summary:** The path-reversal proof is correct for a single visible state.

### B-02: Affinity lower bound

**Claim (verbatim).** "the log-ratio ln[P(q)/P(−q)] lower-bounds the largest affinity among cycles carrying outcome q in the underlying network" (p. 1; Eq. (5); End Matter; SM App. 2)

**Internal evidence.** Condition 1: with B acyclic each excursion with q ≠ 0 traverses one simple cycle plus retraced edges, so Eq. (14) follows. Condition 2: reversing the y1-to-x branch of each spanning tree is a bijection that changes the weight by exp(−A_c). Both check out. The statement in the introduction omits the conditions; the body states them with Eq. (5) and shows in Fig. 3(a) why they are needed, so it is read with them.

**Literature.** C-005 gives the harmonic tree formula used. C-002 already bounds snippet log-ratios by path extrema, which covers the Condition 1 case; C-003 gives the analogous waiting-time bound.

**Alternatives.** The bound concerns the continuous-time process. Its use on sampled data is a separate claim (C-04).

**Standard practice.** P-17: proven for continuous trajectories only.

**Strongest reading.** The claim, under |A| = 1 and Condition 1 or 2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (14), (S11)-(S13); C-005
- **Summary:** Both proofs hold under the stated conditions for a continuous-time trajectory.

### B-03: Entropy-production lower bound

**Claim (verbatim).** "Third, we derive a lower bound on the total entropy production rate σ̂exc ≤ σ." (p. 1; Eq. (7); End Matter)

**Internal evidence.** σ = K⟨Δs⟩ over excursions when A is one state, and the log-sum inequality gives ⟨Δs⟩ ≥ D_KL(P(q)||P(−q)). Both steps are correct.

**Literature.** Follows also from C-001 by discarding the duration.

**Alternatives.** None for a theorem.

**Standard practice.** Proven for continuous-time Markov dynamics; see C-02 and C-03 for data.

**Strongest reading.** The claim as written, for |A| = 1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (9)-(12); C-001
- **Summary:** Correct log-sum argument for a single visible state.

### B-04: Saturation on unicyclic networks

**Claim (verbatim).** "The latter two results saturate for unicyclic networks" (p. 1; SM App. 4)

**Internal evidence.** The SM proof is correct and states that with equal weights on both boundary edges q ≡ 0 and that a disconnected A breaks saturation. The sentence in the introduction omits both.

**Literature.** Standard unicyclic decomposition.

**Alternatives.** None.

**Standard practice.** No further item.

**Strongest reading.** The bounds saturate on a unicyclic network when B is one path and q records the crossing direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM App. 4
- **Would settle it:** Add the two conditions to the main-text sentence.
- **Summary:** Saturation also needs an observable that resolves the crossing direction and a connected A, as the SM says.

### B-05: Entropy bound for several visible states

**Claim (verbatim).** "A similar result also holds for |A| > 1, we show the proof in [46]." (End Matter; Eq. (13))

**Internal evidence.** Writing σ − σ_A = K⟨Δs + ln(π_start/π_end)⟩ and applying the log-sum inequality to stationary excursion probabilities gives Eq. (13).

**Literature.** C-001 proves the corresponding bound for snippets between several Markovian states.

**Alternatives.** None.

**Standard practice.** No further item.

**Strongest reading.** The bound (13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: Eq. (13)
- **Summary:** Eq. (13) is correct with stationary-weighted P(q), although the printed derivation has a flawed step (B-06).

### B-06: Decomposition used in the |A| > 1 proof

**Claim (verbatim).** "σ = K⟨∆sk ⟩ + σA ." (SM Eq. (S23))

**Internal evidence.** With A = {1,2}, B = {3}, rates W21=5, W31=1, W12=1, W32=3, W13=2, W23=1 (W_yx is x→y), σ = 2.2417. The right side of (S23), with σ_A the A-A terms including π, is 1.8625. Adding K⟨ln(π_x1/π_xN)⟩ restores 2.2417. In the text, Δs is heat only, and the A-path heat rate does not equal σ_A when A exchanges current with B. The End Matter also normalizes P(E) by Γ_x1, which makes ln P(E)/P(Ẽ) differ from Δs when the ends differ. The two omissions cancel in Eq. (13), so the bound stands.

**Literature.** Not needed.

**Alternatives.** A reading in which σ_A absorbs the boundary term is excluded by the paper's definition of σ_A as the A-A sum.

**Standard practice.** P-10.

**Strongest reading.** σ = K⟨Δs + ln(π_start/π_end)⟩ + σ_A.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (S20)-(S23)
- **Would settle it:** Correct Eqs. (S23)-(S24) and the normalization of P(E).
- **Summary:** A three-state example gives σ = 2.242 but K⟨Δs⟩ + σA = 1.862; a ln(π_start/π_end) term is missing.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
