# Group E scrutiny

### E-01: experimental realization of incompatible gradients

**Check.** The claim is hedged ("seems", "approximate"). The 12 variants are pairwise incompatible (C-02), they are identified by EBSD with traces matching theory (A-10) and meet in all 66 pairs (B-01), and their area average is near the identity (E-04). That supports the sentence as worded. Limits: gradients are assigned from orientations, not measured, which the paper says ("belonging approximately", p. 9; "not in fact stress-free", p. 6); one grain, one section; 74 % of junctions are between pairs within 0.55° of compatibility, below the 1.1° orientation spread. The claim does not say that the microstructure realizes the degenerate T12 construction, and the data do not show that. [25] had already reported junction incompatibility in a β-Ti alloy [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The hedged claim holds; gradients are inferred from orientations on one grain, not measured.

### E-02: exact austenite-martensite interfaces

**Check.** γ is 1 within the measurement accuracy (A-05), so crystallographic theory permits an untwinned habit plane, and the plate traces fit (A-10). [25] treats such habit planes as invariant planes in a β-Ti alloy [C-001]. Nucleation was not observed in this alloy, so this rests on theory plus plate morphology.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with standard theory and the measured lattice parameters.

### E-03: identity average confirmed experimentally

**Claim (verbatim).** "An additional prediction, confirmed experimentally, is that the macroscopic deformation gradient equals the identity everywhere." (Abstract)

**Internal evidence.** Fig. 5 plots D from area fractions for ten discs on one surface. The whole-grain value 0.0046 is 8 % of the 0.058 a single variant gives, and the ten discs approach values of about 0.0025 to 0.006 at their largest radii. This review's pixel count of Fig. 3, inside the grain mask stored in the PDF, gives D ≈ 0.0052 with fractions of 5 % to 13 %.

**Literature.** No outside source needed.

**Alternatives.** D tests mainly that the fractions are roughly even. Randomly reassigning the estimated fractions among the 12 variants gives a median D of 0.0044 to 0.0049, close to the authors' 0.0046. With this review's estimates, 57 % to 99 % of assignments (depending on the colour-matching threshold) give D no larger than the true one, so the real labelling is no closer to the identity than a random one. A reply from the paper is that 0.0046 is small beside a single variant; that shows the fractions are not dominated by a few variants, which is weaker than confirming the prediction. The paper's reasons for the residual (p. 13) do not address what the test could have rejected.

**Standard practice.** P-3: no null value is given. P-2: no uncertainty on D. EBSD gives orientations, so D uses theoretical Vi rather than measured gradients.

**Strongest reading.** On this surface the area-weighted theoretical gradients average to near the identity at grain scale, as any roughly even mixture would: consistent with the prediction, not a discriminating confirmation of it, and for one grain surface only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: eq. 4; paper: p. 13
- **Would settle it:** A null distribution for D, more grains and sections, and a displacement measurement across the grain.
- **Summary:** The test is consistent with the prediction but has little power.

### E-04: radius dependence of D

**Check.** Fig. 5 shows D falling from about 0.02 at 1 µm toward about 0.005; two centres dip to about 0.002. This review's pixel count gives a whole-grain D of 0.0052 against 0.004556, agreement within what colour classification allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plot and approximate recomputation agree.

### E-05: reasons for the residual

**Claim (verbatim).** "That this value is not exactly zero can be attributed to a combination of various factors such as (i) the average is taken over a single two-dimensional disk ... (ii) the gradients are not exactly equal to the Vi (iii) the transformation is not exactly volume-preserving." (Sec. 2.2, p. 13)

**Internal evidence.** D is computed from the theoretical Vi and area fractions (eq. 4). Reason (ii) can matter: if the actual gradients differ from the Vi, fractions satisfying the prediction for the actual gradients need not satisfy it for the Vi. Its size is not estimated. For reason (iii), equal fractions give D = 3e-5 with the p. 14 parameters (0.0012 with the refitted Table 3 values), a small part of 0.0046. Reason (i) is not quantified, and eqs. 51-52 expect the prediction to hold on a slice.

**Literature.** No outside source needed.

**Alternatives.** Classification error in the variant map is not listed.

**Standard practice.** P-2.

**Strongest reading.** The listed factors may contribute; none is sized, and volume change alone accounts for little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: eq. 4; paper: p. 13; paper: eqs. 51-52
- **Would settle it:** An error budget for D.
- **Summary:** Plausible contributors, none sized; volume change alone explains little of D.

### E-06: regions dominated by eight variants

**Claim (verbatim).** "In fact in Figure 3 one can observe regions dominated by just 8 of the variants." (Sec. 6.2, p. 41)

**Internal evidence.** Fig. 3 is patchy, but no region is marked and no local fractions are given.

**Literature.** No outside source used.

**Alternatives.** Patchiness from a few large plates can look like domination by a subset.

**Standard practice.** P-4.

**Strongest reading.** Local variant content is uneven.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Mark the regions and give their 12 area fractions.
- **Summary:** Stated without identifying the regions.

### E-07: stress from exact interfaces

**Check.** Two variants with no rank-one connection cannot meet at a sharp stress-free interface with both gradients exact, so some strain is needed. The observation of the interfaces is that of Figs. 3 and 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from incompatibility; magnitude not estimated.

### E-08: consistency with As below θc

**Claim (verbatim).** "That the microstructure is slightly stressed is also consistent with the austenite start temperature As being less than θc." (Sec. 6.4, p. 43)

**Internal evidence.** As = 375 K is given; θc is never given.

**Literature.** No outside source used.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** Cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14; paper: Appendix, p. 45
- **Would settle it:** State θc and how it was found.
- **Summary:** The temperature being compared with is missing.

### E-09: colonies of three variants

**Claim (verbatim).** "These observations suggest that the martensite first forms colonies consisting of three variants with very small incompatibility." (Sec. 6.4, p. 43)

**Internal evidence.** Cited to [26]; this paper shows no dynamic data.

**Literature.** Only the bibliographic record of [26] could be read [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** The full text of [26].
- **Summary:** The source could not be opened.

### E-10: moving mask consequence

**Check.** The abstract and introduction of the arXiv version of [18] state that the deformation gradient must be of the form 1 + a ⊗ n a.e. in the martensite under the moving mask approximation [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited source says this.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
