# Group B: XAS and XMCD at 300 K

### B-01: g-factor from sum rules

**Check.** 2q/(9p − 6q) with p = −0.040, q = −0.006 gives 0.037, and g = 2.07; both recompute. The text already attributes the excess over L = 0 to systematic error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic recomputes from the quoted p and q.

### B-02: g slightly outside the YIG/GGG value

**Claim (verbatim).** "The g-factor is close to 2, but slightly outside the value reported for YIG/GGG thin films [26]." (p.4)

**Internal evidence.** The paper does not quote the value from [26].

**Literature.** The abstract of [26] says the XMCD and resonance g-factors agree within error, without giving the number [C-006]. The full text was not reached.

**Alternatives.** Not applicable.

**Standard practice.** A comparison should give both values and uncertainties (P-3).

**Strongest reading.** g = 2.07 ± 0.03 is close to 2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** the value and uncertainty from [26].
- **Summary:** The comparison value is neither quoted nor in the accessible abstract.

### B-03: crystalline Td:Oh of 62:38

**Claim (verbatim).** "agrees well with the experimental XMCD data from the YIG/YAG film at the L3 edge for a relative occupation of Fe sites (Fe3+ Td : Fe3+ Oh ) of 62:38, with a 5% tolerance on each." (p.4)

**Internal evidence.** Fig. 3(a) shows the calculated curve following the three L3 features in sign, position and relative size. The fit criterion behind the 5 % tolerance is not stated.

**Literature.** 3:2 is the garnet stoichiometry.

**Alternatives.** The energy shift and intensity scale of the calculation are not stated, but neither changes a two-component ratio much when the two lineshapes are this distinct.

**Standard practice.** A stated residual and shift (P-2, P-21). Optional here, since the result recovers a known ratio.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** The calculated curve matches the L3 data and recovers the expected site ratio.

### B-04: a-YIG XMCD an order of magnitude weaker

**Check.** Fig. 3(b) plots the a-YIG XMCD ×10 and it is still smaller than the crystalline curve; Fig. 8 (×10) agrees at 10 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 3 and 8 show it directly.

### B-05: Oh-coordinated Fe dominates in a-YIG

**Claim (verbatim).** "the magnetism in a-YIG is dominated by Oh coordinated Fe species, in contrast to the crystalline YIG which is dominated by Td coordinated Fe3+ ." (p.4)

**Internal evidence.** At 300 K the a-YIG dichroism is negative at 709.5 eV (the Oh position) and positive at 708.4 eV (near the Td position), opposite to crystalline YIG. In the 300 K curve of Fig. 5(b) the negative area exceeds the positive one, so the net moment along the field follows the Oh-like feature. No a-YIG site fractions are given, and the multiplet model does not fit well (B-06, B-07).

**Literature.** No outside source needed for the sign argument.

**Alternatives.** Reduced surface Fe under the Pt cap (see D-10) would add intensity near 707 eV, not at 709.5 eV, so it does not explain the reversal. The result is for the top few nanometres under 2 nm of Pt; the paper states the 6 nm TEY depth.

**Standard practice.** Fitted fractions with a residual (P-21) would be needed for a number, not for the sign.

**Strongest reading.** In the probed near-surface region of the as-deposited film, the Fe3+ net moment along the field is Oh-like. The paper states its probing depth, so this is read as the claim's scope.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 5(b)
- **Summary:** The reversed signs at the two site energies show Oh-like dominance in the probed layer.

### B-06: Fe3+-only calculations fail

**Claim (verbatim).** "Multiplet calculations using the same input parameters as for the crystalline YIG fail to reproduce the XMCD lineshape, even when allowing the Oh to Td ratio to vary." (p.4)

**Internal evidence.** Asserted. No Fe3+-only calculation for a-YIG is shown.

**Literature.** Not applicable.

**Alternatives.** A fixed energy shift, widths or crystal field could be the cause of a failure.

**Standard practice.** Show the best Fe3+-only fit and its residual (P-21).

**Strongest reading.** The authors found no satisfactory Fe3+-only fit with those parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4, Fig. 3(b)
- **Would settle it:** plot of the best two-site Fe3+ fit with residual.
- **Summary:** The failed fit is not shown.

### B-07: adding Oh Fe2+ improves the fit slightly

**Claim (verbatim).** "A slightly better fit is obtained with an Fe2+ Oh contribution, as shown in figure 3(b)." (p.4)

**Internal evidence.** Fig. 3(b) shows one calculated curve, visibly off above 710 eV and on L2. No curve without Fe2+, no fractions and no fit measure are given.

**Literature.** Not applicable.

**Alternatives.** An extra free component improves most fits.

**Standard practice.** Compare residuals with and without the component (P-21).

**Strongest reading.** A three-component calculation roughly follows the L3 signs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** fractions and residuals for fits with and without Fe2+.
- **Summary:** No comparison is shown for the claimed improvement.

### B-08: hopping and resistivity attributed to [10], [31], [32]

**Claim (verbatim).** "which has been proposed to explain non-local signals in a-YIG [10] and its low room-temperature resistivity of 104 Ωm, five to six orders of magnitude lower than single crystal YIG [31, 32]." (p.4)

**Internal evidence.** Citation only.

**Literature.** The preprint of [10] (arXiv:1911.06061v2) attributes the non-local voltage to leakage current as the a-YIG resistivity falls with Joule heating; it does not mention Fe2+ or Fe2+–Fe3+ hopping [C-001]. The 10^4 Ω m value is its own measurement on sputtered a-YIG on SiO2, six orders below the single-crystal 10^10 Ω m. [31] reports epitaxial crystalline YIG, not a-YIG, and discusses Fe2+ conduction only for doped YIG [C-002]. [32] was not reached.

**Alternatives.** Not applicable.

**Standard practice.** Cite the measurement where it was made.

**Strongest reading.** a-YIG resistivity near 10^4 Ω m has been reported (in [10]), far below single-crystal YIG, and it explains non-local voltages there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** the published text of [10].
- **Summary:** The accessible version of [10] gives the resistivity but proposes no Fe2+ hopping.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
