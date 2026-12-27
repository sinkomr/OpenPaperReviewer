# Group A: Samples and ambient-pressure characterization

Re-read before this group: pp. 4-7, Fig. 1 (rendered page 6), Fig. 3(c) (page 9).

### A-01: c-axis expansion

**Check.** Fig. 1(a) shows (00l) peaks at lower angle than the pristine markers; (002) near 14.3-14.4° with Cu Kα gives d ≈ 6.16-6.19 Å, c ≈ 12.33-12.39 Å, consistent with 12.32 Å (2θ = 14.37° for c = 12.32 Å). Recomputed expansion: (12.32 − 12.06)/12.06 = 2.16 %, which rounds to 2.2 %, not 2.1 % (cosmetic). No angular calibration standard is mentioned (P-45), but a 2 % shift is far above typical displacement errors.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Mn in the vdW gaps

**Check.** c-axis expansion with intercalant content is the standard signature of intercalation, and [37] (abstract read, C-002) states that Mn sits in the vdW gaps of 2H-TaS2 across the series. The claim is worded as "consistent with".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: 2H framework retained

**Claim (verbatim).** "2H-Mn0.089TaS2 predominantly retains the parent 2H framework" (Abstract; pp. 5-6)

**Internal evidence.** The main powder evidence (Fig. S1) was not supplied. The main text does contain a powder refinement of the same material at 1.6 GPa (Fig. 3(c)), in P63/mmc, with peaks labelled (002), (004), (100), (101), (102), (104), (006), (110) and a flat difference curve at the plotted scale. Single-crystal (00l) data (Fig. 1(a)) are consistent but, as the paper says, cannot fix stacking.

**Literature.** [37] (abstract, C-002) states Mn is intercalated into 2H-TaS2 across 0.089 ≤ x ≤ 0.472; the TEM result for x = 0.282 is not in the abstract.

**Alternatives.** 1T or 3R stacking fractions or stacking faults could be hidden in broad DAC powder peaks; the paper acknowledges "microscopic inhomogeneity cannot be completely excluded" (p. 12). The claim says "predominantly", which allows this.

**Standard practice.** Phase identification needs all reflections assigned (P-42); Fig. 3(c) does this at 1.6 GPa, though refinement indices are not given (P-46).

**Strongest reading.** The bulk powder is described by the 2H structure, as claimed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Fig. 1(a); C-002

### A-04: no ordered Mn superlattice

**Claim (verbatim).** "without forming the ordered Mn superlattices typical of 1/3 or 1/4 intercalation." (Abstract)

**Internal evidence.** The only stated evidence is Fig. S1 ("all diffraction peaks can be well indexed and refined using the 2H-TaS2 structural model"), which was not supplied. (00l) scans (Fig. 1(a)) are blind to in-plane √3×√3 or 2×2 superlattices, and the DAC powder data (Fig. 3) are from a lab source with c-BN peaks and broad lines, so weak superlattice reflections would not be expected to show there.

**Literature.** Not addressed beyond [37].

**Alternatives.** Short-range or partial Mn ordering would produce weak or diffuse superlattice intensity below lab-XRD detection (P-43).

**Standard practice.** An absence claim needs a stated detection limit (P-43), ideally from single-crystal in-plane diffraction or electron diffraction.

**Strongest reading.** Not determinable from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5 (evidence in Fig. S1, not supplied)
- **Would settle it:** Fig. S1, or electron/single-crystal in-plane diffraction showing no superlattice reflections with a stated detection limit.

Severity note: this is a headline sentence, but the paper's superconductivity results do not depend on it; if Mn were partly ordered, the headline would survive with a different structural description.

### A-05: CDW anomaly absent

**Check.** Fig. 1(b) shows a smooth ρ(T) for the Mn sample, with no kink near 75 K where the pristine curve has one. The claim is hedged ("suggests … suppresses or strongly smears"), matching the evidence; no diffraction probe of the CDW was made (P-50), which the hedge reflects.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: field reduces low-temperature resistivity

**Claim (verbatim).** "an applied magnetic field substantially reduces the low-temperature resistivity and suppresses this feature." (p. 7)

**Internal evidence.** Evidence is only in Fig. S2, not supplied.

**Literature.** None cited.

**Alternatives.** Not assessable without the data.

**Standard practice.** Not assessable.

**Strongest reading.** Not determinable.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 7 (Fig. S2 not supplied)
- **Would settle it:** Fig. S2.

### A-07: frequency-dependent χ′ peak

**Check.** Fig. 1(c) shows a χ′ peak near 14-15 K that moves slightly up in temperature and down in height from 1 to 1488 Hz, the standard signature of glassy freezing (P-47). Normalisation is per gram (P-71); sample mass and orientation-dependent demagnetisation are not given but do not affect a peak position.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: critical slowing-down parameters

**Claim (verbatim).** "TSG= 13.8 K is obtained by extrapolating Tf to f = 0 … yields τ₀ = 3.044×10-9 s and zν’ = 4.036" (p. 7)

**Internal evidence.** Fig. 1(d): six points, log τ from 0 to −3.17 against log(Tf/TSG − 1) from about −2.12 to −1.37; the drawn line has slope ≈ −4.2, consistent with zν′ = 4.04, and its intercept at log(Tf/TSG − 1) = 0 near log τ ≈ −8.5, consistent with τ0 ≈ 3×10⁻⁹ s. The values are reproduced from the figure. The scatter about the line is up to about 0.3 decades (the 100 Hz point).

**Literature.** Standard method [42]-[44].

**Alternatives.** Not applicable to a fitted value; the issue is robustness. TSG is fixed by extrapolation and the lowest-frequency Tf lies only about 0.1 K above it, so the fitted zν′ and τ0 depend strongly on TSG (P-60, P-62).

**Standard practice.** Uncertainties on τ0, zν′ and TSG, and how they move together, are not given (P-18, P-21, P-63). Quoting four significant figures without uncertainty overstates precision. This is a reporting gap, not a reason to doubt the order of magnitude.

**Strongest reading.** The fit gives τ0 of order 10⁻⁹ s and zν′ ≈ 4, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d)

### A-09: values typical of a cluster spin glass

**Claim (verbatim).** "Both values fall within the typical range for cluster spin glass systems [44], supporting a cluster spin glass ground state in 2H-Mn0.089TaS2." (p. 7)

**Internal evidence.** Relies on A-08.

**Literature.** [44] (full text, C-004) gives τ0 of 10⁻⁷-10⁻¹⁰ s for cluster glasses (τ0 = 3×10⁻⁹ s is inside) and zν between 4 and 12 for spin glasses in general (zν′ = 4.04 is at the lower edge). The same source gives a Mydosh parameter δTf of 0.005-0.01 for canonical and about 0.03-0.08 for cluster glasses. The paper does not report δTf; from Fig. 1(d), Tf runs from 13.8 × (1 + 10^−2.12) ≈ 13.91 K at 1 Hz to 13.8 × (1 + 10^−1.37) ≈ 14.39 K at 1488 Hz, so δTf = 0.48/(13.91 × 3.17) ≈ 0.011, just above the canonical range and well below the cluster range quoted in [44].

**Alternatives.** A canonical (dilute-moment) spin glass would also give zν′ ≈ 4; the "cluster" label rests mainly on τ0, which is itself sensitive to TSG (A-08).

**Standard practice.** Glass-type assignment usually combines δTf, τ0, zν′ and Vogel-Fulcher analysis, plus dc memory or ageing tests (P-47, P-48); here only τ0 and zν′ are used, with more detail deferred to [37].

**Strongest reading.** Both quoted values lie within the ranges [44] gives, as stated; the review's own δTf estimate points nearer canonical behaviour, a tension for an expert to weigh, not a contradiction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-004

### A-10: cluster spin glass ground state

**Claim (verbatim).** "2H-Mn0.089TaS2, whose ambient-pressure ground state is a cluster spin glass." (Abstract)

**Internal evidence.** Fig. 1(c) shows frequency-dependent freezing (A-07); Fig. 1(d) gives τ0 and zν′ (A-08, A-09). No dc ZFC/FC magnetization, memory or ageing data are shown here.

**Literature.** [37] (abstract, C-002) states a cluster spin glass for x ≤ 0.206 in this series, which includes x = 0.089; the paper defers detailed analysis to it. [44] (C-004) supports the τ0 range.

**Alternatives.** Canonical spin glass (see the δTf estimate under A-09); superparamagnetic blocking of Mn-rich clusters, which also gives a frequency-dependent χ′ peak, usually with a larger frequency shift and τ0 nearer 10⁻⁹-10⁻¹³ s; the small shift here argues against simple blocking. Nothing in this paper tests these further, but [37] reportedly does.

**Standard practice.** P-47, P-48, P-49: a ground-state claim normally rests on several glass tests; this paper presents a subset and cites the fuller study.

**Strongest reading.** Glassy spin freezing near 14 K is shown here; the cluster character rests on τ0 and on the cited study [37], whose abstract states it for this composition range.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-002; C-004

## Group A summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-10 (E-01, E-03)
- Registry changes made in this phase: none
