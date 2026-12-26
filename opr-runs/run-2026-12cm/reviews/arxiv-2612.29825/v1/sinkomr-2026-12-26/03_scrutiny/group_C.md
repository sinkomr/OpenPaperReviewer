# Group C: Local structure under pressure

### C-01: local and lattice volume agree

**Claim (verbatim).** "At 2.1 and 5.8 GPa, the EXAFS volume coincides with the lattice volume (|δRloc | < 0.02%)." (Sec. III C, Fig. 4c)

**Internal evidence.** Both points sit at zero in Fig. 4c, with error bars of about ±0.12%.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** A bound of 0.02% would need errors six times smaller than those plotted. (P-2)

**Strongest reading.** δRloc is consistent with zero within about 0.1%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** State the values with their uncertainties.
- **Summary:** Agreement holds within the plotted error of about ±0.12%, not to 0.02%.

### C-02: offsets in ω and β

**Check.** Fig. 4c shows about -0.35 to -0.5% in ω and +0.16 to +0.25% (error about ±0.15%) in β. Both depend on the fixed c/a and single-shift fit model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** The plotted points match the stated offsets within their errors.

### C-03: origin of the offsets

**Claim (verbatim).** "Offsets of this size are expected from the asymmetric (positively skewed) distance distribution, which EXAFS projects onto a shorter apparent distance [9], and from the fixed axial ratios used in the models." (Sec. III C, p. 2)

**Internal evidence.** No estimate is given. Calculation: the lowest-order phase shift from a third cumulant is ΔR ≈ -(2/3) C3 k²; with C3 = 1.2e-4 Å³ and k = 8 Å⁻¹ this is -0.005 Å, about -0.16% of 3.2 Å, and it is negative. The ω offset is two to three times larger and the β offset is positive.

**Literature.** Fornasini and Grisenti note that the EXAFS and crystallographic expansions differ through the perpendicular MSRD [C-008], which lengthens the EXAFS distance; the paper does not mention it.

**Alternatives.** Fixed c/a could produce either sign, but no test with c/a varied is shown.

**Standard practice.** An offset is explained by refitting with cumulants free and c/a varied (P-10). (P-10)

**Strongest reading.** The offsets are small compared with the α anomaly; their origin is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; C-008
- **Would settle it:** A refit with C3 and c/a free in ω and β.
- **Summary:** Skew shortens apparent distances, so cannot give the positive β offset; no estimate is shown.

### C-04: 2.3% longer first-shell bond

**Claim (verbatim).** "at 13.8 GPa, before ω is detectable, the mean first-shell bond is 2.3% longer than the lattice predicts" (Abstract; Sec. III C, Fig. 4c)

**Internal evidence.** The local-R fit gives +2.30(16)%, up from +0.52(11)% at 9.7 GPa. The same text says the distribution at this pressure is "broader than Gaussian or multimodal". A mean distance and σ² from a model with one radial shift per shell then depend on the model; the ±0.16% does not include that. The EOS-fixed fit is worse and needs σ² = 0.017(2); its failure shows the average-lattice model does not fit, not that 2.3% is the mean distance. The ratio method is used to confirm an amplitude loss only; no ratio-method phase (distance) result is reported.

**Literature.** No outside measurement of this local distance was found.

**Alternatives.** (i) Model bias from a split or skewed shell: not tested. (ii) Coexisting ω, not excluded (A-04). Estimate: with fixed c/a = 0.623, the ω first-shell mean (14 and 11 neighbours) at equal volume is only about 0.6% longer than α, and about 0.1% at equal pressure given the 1.5% volume drop, so simple mixing is unlikely to give 2.3% if the fit returned the true mean; a one-shift α model fitted to a mixture with a split ω shell need not return it, and this was not tested. (iii) Pressure or ruby error: would need a lattice volume wrong by about 7%, unlikely.

**Standard practice.** A second analysis with higher cumulants or a two-distance model, and the ratio-method phase difference (P-9). (P-2, P-3, P-9)

**Strongest reading.** The 13.8 GPa spectrum departs strongly from an α model compressed by the EOS, and a free-distance fit prefers a longer bond.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C-D, Figs. 4a,c
- **Would settle it:** Ratio-method first cumulant and a two-shell or cumulant fit at 9.7 and 13.8 GPa, with fit-model spread as uncertainty, on a repeat loading.
- **Summary:** A single-shift Gaussian-width fit to a distribution the paper calls non-Gaussian; only the statistical error is given.

### C-05: 9% volume against 1% bond

**Claim (verbatim).** "at 13.8 GPa the lattice has contracted by 9% in volume relative to 2.1 GPa, while the mean Zr–Zr bond has contracted by only 1%." (Sec. III C, p. 2)

**Internal evidence.** Calculation: V from 22.81 to 20.71 Å³ is -9.2%; the linear contraction is 1 - (20.71/22.81)^(1/3) = 3.2%; with δRloc = +2.3% the bond contracts by 0.9%.

**Literature.** Not applicable.

**Alternatives.** As for C-04.

**Standard practice.** Compare like with like. (P-5)

**Strongest reading.** Lattice lengths contract 3.2% while the fitted bond contracts about 1%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** State the 3.2% linear figure.
- **Summary:** The numbers recompute, but set a volume change against a length change.

### C-06: ratio-method intercept

**Claim (verbatim).** "Relative to 2.1 GPa, it gives a k-independent amplitude loss ln Ns /Nr = −0.13 (9.7 GPa) and −0.15 (13.8 GPa), compared with +0.04 at 5.8 GPa (Table S3)." (Sec. III C, p. 2-3, Fig. 4c)

**Internal evidence.** Fig. 4c crosses match the three values.

**Literature.** Reading a negative intercept as a sign of a non-Gaussian or multimodal distribution is the reviewer's knowledge of the ratio method; no source opened in this run states it.

**Alternatives.** Phase coexistence also lowers the apparent coordination. Intercepts within ω and β, relative to each phase's first point, rise to about +0.08 and +0.19, so shifts of this size occur elsewhere in the series; the paper does not discuss them.

**Standard practice.** No uncertainty on the intercepts in the main text. (P-9)

**Strongest reading.** The α spectra above 6 GPa lose amplitude in a way a Gaussian width does not absorb. This says nothing about the 2.3% distance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** The plotted intercepts match and show an amplitude anomaly, though not a distance one.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
