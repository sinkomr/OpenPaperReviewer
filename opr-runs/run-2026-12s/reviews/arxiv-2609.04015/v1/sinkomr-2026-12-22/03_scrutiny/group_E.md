# Group E

### E-01: No low-low pixel in the field

**Check.** Fig. 9C shows the empty corner, and the text gives a minimum wall score of 0.53 among low-polarization pixels, consistent with absence at 0.33, 0.40 and 0.50. This is a property of the generated scores on this frame; the polarization score is nearly two-valued (Fig. 7E).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9C, Sec. 3.5
- **Summary:** Shown for these score definitions.

### E-02: System recognized the confound and the missing contrast

**Claim (verbatim).** "The autonomous trajectory also identifies a confounding relationship between polarization state and domain-wall proximity and recognizes that the requested contrast is not independently represented within the available field of view." (Abstract; Sec. 3.5, 5)

**Internal evidence.** The absence is demonstrated by an analysis of the whole frame (E-01, Fig. 9C), presented as part of the audit of the archived run. Sec. 3.5 says 'The agent recognized that polarization state and wall proximity were therefore not being sampled independently' and that it 'retained' the missing contrast as a limitation, but these are the authors' paraphrase: no agent output is quoted; the decision node does not see images (S4.1) and the abridged digest shows marginal band counts only. The action is one criterion with max, min or diverse (Sec. 6.2): with 'min' polarization the picker does not use wall proximity, so repeating it at decisions 7, 8, 12 cannot target low wall proximity.

**Literature.** None needed.

**Alternatives.** The agent may have noted that low-polarization sites sat near walls, without knowing that no alternative existed; repeats of 'min' may be routine gap filling.

**Standard practice.** P-7, P-11: a tier-3 statement about the agent's inference needs its recorded words and the information it had.

**Strongest reading.** The confound exists in this frame and the archived run sampled it repeatedly. What the agent concluded is not shown in the paper.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5, 6.2, S4.1
- **Would settle it:** Quote the decision JSON reasoning and full digest, separating what the agent stated from the later audit.
- **Summary:** The agent's recognition is asserted; its reasoning is only in the deposit.

### E-03: Coupling of wall proximity and heterogeneity

**Check.** Recomputed from Table S10 the sampled correlation is 0.91; the frame value 0.64 matches Fig. 9F. The text cites Fig. 9D; the panel is 9F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S10, Fig. 9F
- **Summary:** Recomputation agrees.

### E-04: Offset varies with polarization state

**Claim (verbatim).** "systematic variations of response offset with polarization state" (Sec. 3.5; Fig. 9D)

**Internal evidence.** Recomputed from Tables S10, S11: offset against polarization score has Spearman 0.82 (permutation p = 0.001), matching Fig. 9D. Offset against wall proximity has Pearson -0.95 but Spearman -0.61, and against phase heterogeneity Pearson -0.84; offset against polarization has Pearson 0.77. The three large offsets (67-75 pm, loops 4, 10, 11) are the three low-wall-proximity sites, two about 0.5 um apart. Partial rank correlation is 0.73 with polarization at fixed wall score and -0.34 the reverse.

**Literature.** Off-field offsets can include injected-charge and electrostatic terms [C-001, C-002].

**The paper's reply.** The next sentence says the trends 'must be interpreted subject to the coupling between descriptors' (Sec. 3.5), Fig. 9D colours points by wall proximity, and Sec. 5 states the two effects cannot be separated here. Neither abstract nor Sec. 5 uses the offset trend.

**Alternatives.** Wall proximity or heterogeneity, spatial clustering, probe or charge state drifting along the sequence.

**Standard practice.** P-17, P-19: 13 sites chosen adaptively from one frame, not independent; no confounder analysis of this trend.

**Strongest reading.** Offset is associated with the criteria at these sites; which criterion drives it cannot be told.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9D, Tables S10, S11; C-002
- **Would settle it:** Sites in another frame where the two scores vary independently, or a dense grid.
- **Summary:** Association is real in these 13 points but confounded, as the paper's coupling caveat allows.

### E-05: Loop width varies across wall-proximity regimes

**Check.** The paper's own Fig. 9E gives Spearman -0.16, p = 0.60, is titled 'Trend unresolved', and its caption says 'no significant trend'. Recomputation from Tables S10, S11 agrees (-0.16, p = 0.59). The figure caption states the null result and neither the abstract nor Sec. 5 uses a width trend, so deleting the clause leaves every other conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9E and caption
- **Would settle it:** Delete the clause, or show a test that supports it.
- **Summary:** The text asserts a variation its own figure rejects.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
