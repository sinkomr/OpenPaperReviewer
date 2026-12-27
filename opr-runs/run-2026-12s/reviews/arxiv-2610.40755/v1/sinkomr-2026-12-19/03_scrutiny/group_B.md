# Group B: Vortex-density measurement

### B-01: Morphology versus cooling rate

**Check.** Fig. 3a (10^-2 K/min) shows large black/white stripe regions with vortex-like centres; Fig. 3c-d (10^0, 10^1 K/min) show finer features at the same 20 µm scale bar; Fig. S5 (p. 15) gives the stripe spatial frequency rising from about 1.0 to 1.8 µm^-1 between 10^-2 and 10^0 K/min. The description is qualitative and consistent with the images. The four panels show different regions; the contrast depends on grain orientation, so the comparison is between different grains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** images and Fig. S5 show finer domains at higher rates.

### B-02: Vortex counting procedure

**Claim (verbatim).** "Vortex cores were identified manually, normalized to the local grain area, and averaged over ∼20 grains per sample following the procedure of Refs. [23, 31]." (p. 4)

**Internal evidence.** The text gives no vortex definition for grains where the c-axis is tilted from the surface normal (Fig. 2a shows random orientation) and where only stripes appear (Fig. 3a-d show many stripe-only grains), no count totals, no statement on whether zero-vortex grains enter the mean, no blinding, and no definition of the error bars in Fig. 3e. 20 grains of the 8894 on the EBSD map are about 0.2%; the selection rule is not given. The PFM grains in Fig. 3a-d appear larger than the mean of 14.9 µm (several 20-40 µm across at the 20 µm bar).

**Literature.** Refs. [23, 31] count vortex cores on single-crystal platelets over the imaged area [C-001, C-002]; the per-grain normalization is new.

**Alternatives.** Sampling bias (large, c-axis-aligned grains hold countable vortices) and observer bias in manual counting would change n and its rate dependence if they differ between samples.

**Standard practice.** A stated vortex criterion, counts, blind or repeat counting, and a rule for choosing grains (P-7, P-9, P-20, P-22, P-24).

**Strongest reading.** Vortex densities were obtained by manual counting in about 20 grains per sample; their precision and selection are not documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Methods B p. 6; Fig. 2a, Fig. 3a-d; C-001; C-002
- **Would settle it:** the vortex counts per grain, the selection rule, and a repeat count by a second person blind to cooling rate.
- **Summary:** the counting rule for tilted and stripe-only grains, the selection of grains and the error definition are not given.

### B-03: "Approximately 400%" increase of vortex density

**Claim (verbatim).** "the experimentally determined vortex density increases by approximately 400% as R is raised from 10−2 to 100 K min−1" (p. 4)

**Internal evidence.** Fig. 3e, panel cropped at 600 dpi (445 px per decade, ±5 px): n(10^-2) = 0.042, n(10^0) = 0.128 µm^-2, a ratio of 3.1 (an increase of 210%, uncertainty about ±10% on the ratio from reading). A 400% increase would be a factor of 5. The ratio to 10^1 K/min is 2.5. The log-log slope between the two points is log10(3.1)/2 = 0.245, which is the quoted µeff, so the exponent is consistent with 3.1 and not with 5 (a factor of 5 gives 0.35).

**Literature.** None needed.

**Alternatives.** "400%" could refer to a different pair or to a ratio of 4 (+300%); no pair of plotted points gives 5.

**Standard practice.** Quoted numbers should be recomputable from the figure (P-17).

**Strongest reading.** The density rises by a factor of about 3 (about +200%) between 10^-2 and 10^0 K/min.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e, p. 5
- **Would settle it:** the tabulated n values with their uncertainties.
- **Summary:** Fig. 3e gives a factor of 3.1 (+210%), not +400%.

### B-04: Stripe periodicity factor of two

**Claim (verbatim).** "the stripe periodicity increases on average by a factor of two when the cooling rate is raised from 10−2 to 100 K min−1 (Fig. S5)" (p. 4)

**Internal evidence.** Fig. S5 plots "Periodicity of stripe-like domains (µm^-1)" at 10^-2, 10^-1, 10^0 K/min: about 1.0, 1.45, 1.8 µm^-1 (±0.05 reading), a factor of 1.8, with error bars of about ±0.5 µm^-1 on each point (the meaning of the bars is not given); the ratio is therefore 1.8 with an uncertainty of order 1. The plotted quantity is a spatial frequency, so the real period falls from about 1 µm to about 0.55 µm, in line with "finer vortex networks with reduced periodicity" two sentences earlier in the paper; in the sentence quoted, the word "periodicity" has the opposite meaning. No 10^1 K/min value is shown.

**Literature.** None needed.

**Alternatives.** None for the number; the interpretation drawn in the sentence ("consistent with reduced domain annihilation and finite-size truncation") is not tested.

**Standard practice.** Quantities named consistently, with the definition of error bars (P-16, P-18).

**Strongest reading.** The inverse stripe period rises by a factor of about 1.8 between 10^-2 and 10^0 K/min, with a large spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, p. 15
- **Would settle it:** a statement of the plotted quantity and of what the error bars are.
- **Summary:** Fig. S5 gives a factor of 1.8 in inverse period, with inconsistent naming of "periodicity".

### B-05: Single-crystal KZ exponent of 0.58

**Claim (verbatim).** "has previously been shown to follow KZ scaling in single crystals with exponent µbulk ≈ 0.58, consistent with the 3D XY universality class [23, 30, 31]" (p. 3)

**Internal evidence.** The value comes from Eq. (1) with ν = 0.672, z = 2, d = 2: 2 × 0.672/(1 + 2 × 0.672) = 0.573.

**Literature.** [23] reports that "the scaling exponent matches exactly the theoretical prediction" [C-001]. [31] uses 0.58 for the Ginzburg regime and reports a vortex-density spread up to a factor of four between batches of the same material at one rate, and annihilation-related deviations at ultraslow cooling in ErMnO3 [C-002]. (Its "huge spread ... in the Kibble-Zurek range", from 1000 to 4, is the spread across the RMnO3 series, not within ErMnO3; corrected in Phase 7.) [30] was not opened.

**Alternatives.** Not applicable (a citation claim).

**Standard practice.** The exponent is a theory value which the single-crystal data are consistent with; the single-crystal scatter is large (Fig. 3e: up to ×8 at fixed R).

**Strongest reading.** Single-crystal ErMnO3 data are consistent with KZ scaling at about 0.58 over the slow-cooling range, with large scatter and an anti-KZ turn-around at faster rates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [23] and [31] support 0.58; [30] was not opened.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
