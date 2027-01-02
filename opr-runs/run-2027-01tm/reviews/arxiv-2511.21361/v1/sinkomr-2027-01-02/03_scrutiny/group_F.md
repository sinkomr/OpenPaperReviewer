# Group F: Mechanism and theory

### F-01: Calculated anomalous Nernst conductivity

**Claim (verbatim).** "The calculated anomalous Nernst conductivity (ANC) value in the given CAFM states lies in a large range from 0 to ~1 AK-1m-1, dependent on the details of magnetic structures" (Sec. 2, p. 7)

**Internal evidence.** Sec. 5 gives the functional, cut-off and k mesh. The canting structures, the tensor component computed and the treatment of the CDW are not in the main text.

**Alternatives.** Not applicable.

**Strongest reading.** As stated, the calculation gives values far below the measured one.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 7
- **Would settle it:** Supplementary Figs. S13 and S14 with the tensor component, structures and Fermi level.
- **Summary:** The structures and results are in supplementary figures that were not available.

### F-02: Attribution to Berry curvature from spin texture

**Claim (verbatim).** "These effects are attributed to large Berry curvature arising from the non-collinear spin texture in FeGe" (Abstract; Conclusion)

**Internal evidence.** The calculated values (0 to about 1 A/K·m; about 3.5 only after moving the Fermi level by 0.3 eV) are 4–15 times below the reported value. The text (p. 7) adds that a much larger value might exist for structures not calculated, which is not shown. The magneto-thermopower in the same sentence has no Berry-curvature analysis at all.

**Literature.** Refs. [46], [57] concern annealing and flat-band theory; they were not opened and are not relied on here.

**Alternatives.** Multiband ordinary Nernst and Hall terms (D-05); drag (B-10); field suppression of spin fluctuations (B-08). None is excluded by a shown measurement.

**Standard practice.** P-10: theory and experiment compared for the same component, temperature and Fermi level, with agreement in size.

**Strongest reading.** Berry curvature in the canted state is one possible contribution. The paper does not show that it produces the observed signals.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2, pp. 7–8
- **Would settle it:** A calculation reproducing size, sign and temperature dependence for the measured tensor component, and experimental exclusion of multiband and drag terms.
- **Summary:** The paper's own calculation gives 0–1 A/K·m against a reported 15, and the magneto-thermopower has no Berry-curvature analysis.

### F-03: Spin-flop textures ruled out as the primary cause

**Claim (verbatim).** "Consequently, the observed large anomalous Nernst effect with the B ∥ ab-plane cannot be primarily attributed to such spin textures" (Sec. 2, p. 8)

**Internal evidence.** The preceding sentences (p. 8) say no spin-flop transition is seen for B ∥ ab (Fig. S3a, not available), so "such spin textures" are those a spin-flop produces.

**Literature.** The authors' earlier data show the in-plane magnetization linear up to 14 T, with a spin-flop only for H ∥ c [C-001].

**Alternatives.** The canted structure itself is non-collinear; this sentence does not address it.

**Strongest reading.** As written, for spin-flop textures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 8; C-001
- **Summary:** No spin-flop occurs for an in-plane field, as the authors' earlier magnetization data confirm.

### F-04: Multiband models unimportant

**Claim (verbatim).** "These unusual features where both Sxx and 𝑆𝑧𝑥 simultaneously cross zero near Tcant indicate the less importance of the multiband models for the anomalous TE effect in FeGe" (Sec. 2, p. 8)

**Internal evidence.** The paragraph argues that cancellation makes single-band Nernst signals small; that favours, rather than excludes, multiband origin of a large Nernst signal. No model is fitted.

**Literature.** The authors' earlier work fits two-band Hall conductivity above 20 K for this geometry, finds a joint fit with the magnetoresistance "hardly possible", and leaves the origin open [C-001].

**Alternatives.** Temperature-dependent balance of electron and hole mobilities below the canting transition.

**Standard practice.** P-11.

**Strongest reading.** Szz and Szx both change sign near the canting transition; what this says about band number is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 8; C-001
- **Would settle it:** A quantitative multiband fit of all four transport coefficients, or a demonstration that none fits.
- **Summary:** Simultaneous sign changes do not exclude multiband transport, which produces them when carrier balance changes.

### F-05: Cited DFT for the canted state

**Claim (verbatim).** "the Density Functional Theory (DFT) calculation[41] has demonstrated the sharp change of band structure around εF in the CAFM state" (Sec. 2, p. 8)

**Internal evidence.** The paper's own Fig. 1f shows a 5° canted calculation, which looks close to Fig. 1e.

**Literature.** The preprint of ref. [41] [C-008] has no canted-state band calculation. The published version could not be opened (OpenAlex lists only submitted versions as open; arXiv has v1 only).

**Alternatives.** The calculation may have been added on publication.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 1f; C-008
- **Would settle it:** Point to the canted-state calculation in ref. [41] or cite another.
- **Summary:** The preprint of the cited study has no canted-state calculation, and the published version was not available.

### F-06: Departure from magnetization scaling

**Claim (verbatim).** "the 𝑆𝑧𝑥 of FeGe is also far beyond the linear scaling relationship … This indicates that the origin of ANE in FeGe must be different from the conventional FM" (Sec. 2, p. 9, Fig. 4b)

**Internal evidence.** Fig. 4b puts FeGe at μ0M ≈ 0.009 T at 9 T. From Mab ≈ 0.07 μB per formula unit at 9 T [C-001] and 29 Å³ per formula unit, μ0M ≈ 0.028 T. The point still lies above the conventional band. The sentence that follows in the paper says the signal is "smaller" than in ferromagnets, apparently meaning the magnetization.

**Alternatives.** An ordinary multiband signal would also not scale with M.

**Strongest reading.** The signal is much larger than conventional magnetization scaling predicts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** State the magnetization used and its source.
- **Summary:** FeGe lies above the conventional band, but the plotted magnetization appears about three times too small and the scaling does not by itself fix the origin.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
