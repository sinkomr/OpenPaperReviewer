# Group B: Single-particle in situ TEM

### B-01: Initial lattice parameters from TEM

**Claim (verbatim).** "At the start of each heating series, the lattice parameter a is 3.88 Å in the CuS NPL, 3.86 Å in the CuS NS and 3.94 Å in the CuSe NS." (p. 4)

**Internal evidence.** Fig. 2a–c show these values. Recomputed from the CuS NS {110} at 5.188 nm⁻¹: d = 1.928 Å, a = 2d = 3.855 Å, consistent. But the same CuS material indexes to covellite with a = 3.794 Å (A-02, Table S1), so the CuS TEM values are 1.7–2.3% high, while the CuSe value matches klockmannite (3.938 Å). The paper does not comment on this offset, and gives no magnification calibration (P-5, P-26).

**Alternatives.** A magnification/calibration error of ~2% (or a change of calibration between sessions) would explain the CuS offset; real expansion of the CuS NPLs is unlikely given the XRD match.

**Standard practice.** Calibration of the FFT scale against a reference lattice or the parent phase's known spacing.

**Strongest reading.** Relative spacings within each series are measured; absolute TEM lattice parameters for CuS carry a ~2% systematic offset not accounted for.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 2a,b; Table S1; p. 5 (5.188 nm⁻¹)
- **Would settle it:** the TEM pixel calibration and its uncertainty for each session.

### B-02: CuS NPL transformation sequence in TEM

**Check.** Fig. 2a shows the hexagonal trace to ~225 °C and the cubic trace from ~218 °C; Fig. S2 shows split spots at 215 °C; Fig. S3a shows the jumps. The values are read from one crystal and the MEMS temperature calibration is not stated (P-24, P-27), which limits comparison with other techniques but not the observation itself.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: CuS NS transformation sequence in TEM

**Check.** Recomputed: 5.188/5.017 = 1.034, the stated 3.4%; ac = 2√2 × (1/5.017 nm⁻¹) = 5.64 Å, as stated. Fig. 2b and S3b show coexistence of hexagonal and cubic traces from ~255 to ~280 °C. One crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: CuSe NS transformation sequence in TEM

**Check.** Fig. 2c shows the hexagonal trace ending near 245–250 °C and the cubic trace starting at ~245 °C; Fig. S3c shows the {100} and {200} lines ending near 250 °C. The 2.03 ratio is close to {440}/{220} = 2. One crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Discontinuous d-spacing jumps of 3.4% and 2.0%

**Check.** The CuS NS jump recomputes to 3.4% (B-03). For CuSe, Fig. 2c shows a from ~3.96 Å just before to ac/√2 ≈ 5.72/1.414 = 4.045 Å after, ≈2.1%, consistent with 2.0%. Being ratios within one series, these do not depend on the absolute calibration (B-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Product expands an order of magnitude faster than thermal expansion

**Claim (verbatim).** "the product continues to expand after the parent phase has gone, with an expansion coefficient an order of magnitude faster than a lattice expands thermally." (p. 5)

**Internal evidence.** Read from Fig. 2a: the NPL cubic ac rises from ~5.65 Å at ~220 °C to ~5.80 Å at ~300 °C, i.e. ~2.6% over ~80 K ≈ 3.3 × 10⁻⁴ K⁻¹, consistent with the stated 3.6 × 10⁻⁴ K⁻¹ (p. 12). Fig. 2b,c show similar rises for the NSs. The fit (Fig. S7) is cited but not supplied. The traces are step-like (quantised by the FFT pixel grid), and no uncertainty is given. The ensemble does not reproduce the factor of ten: the paper's own XRD gives a 1.3% shift of the NPL product (220) between 240 and 400 °C (p. 12), ≈ 8 × 10⁻⁵ K⁻¹, about 2.4 times the quoted parent rate — about four times smaller than the TEM value for the same sample.

**Literature.** The comparison rate 3.4 × 10⁻⁵ K⁻¹ is for the parent; the paper's ref [56] reports unit-cell parameters of Cu1.8S (digenite) as functions of temperature [C-003, abstract], so the product's own thermal expansion was available as the relevant benchmark but is not used.

**Alternatives.** (i) Intrinsic thermal expansion of the superionic cubic product, which can exceed that of the parent; (ii) relaxation of coherency strain once the parent is gone; (iii) temperature-dependent magnification or specimen-height change on the MEMS chip; (iv) beam effects (P-22, P-28). None is tested.

**Standard practice.** Uncertainty on the slopes, the product phase's own thermal expansion as the reference, and agreement between TEM and XRD (P-3, P-30).

**Strongest reading.** In the single crystals, the cubic product's in-plane spacing rises faster than the parent's did; the ensemble shows a smaller excess (~2.4×), and "an order of magnitude" compares with the parent, not with the product's own thermal expansion.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–c; p. 12; C-003
- **Would settle it:** Fig. S7 with slope uncertainties, plus the product phase's thermal expansion measured on cooling (or from literature) for comparison.

### B-07: NPL ends on the cubic [112] zone, probably after a tilt

**Claim (verbatim).** "The NPL gives a rectangular pattern, which among all fcc zones matches only to [112], with a cell of 5.73 ± 0.06 Å (Figure 2g). … This suggests that the platelet might have tipped on the membrane by this angle during the transformation" (p. 5)

**Internal evidence.** Fig. 2g shows a pattern different from the six-fold one; [111] and [112] both contain ⟨220⟩ and lie 19.5° apart (correct geometry). The indexing figure the SI points to (Fig. S7) is not supplied. The tilt is offered as "might"; no tilt series or image of the platelet orientation is shown.

**Alternatives.** The product could have nucleated in a different orientation variant within the platelet, or the platelet may not have been lying flat; only a tilt series would distinguish these.

**Strongest reading.** The final NPL pattern is consistent with the cubic [112] zone; the cause (tilt) is a conjecture.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; SI p. 21
- **Would settle it:** a tilt series of the transformed platelet, or the missing Fig. S7 indexing.

### B-08: Selective extinctions establish (001)hex ∥ {111}fcc

**Claim (verbatim).** "These selective extinctions distinguish the two structures despite their similar projected symmetry and establish the orientation relationship (001)hex ∥ {111}fcc." (Discussion, p. 10)

**Internal evidence.** For the CuS NS and CuSe NS, the [001] hexagonal patterns (Fig. 2e,f) turn into six-fold [111]-type patterns (Fig. 2h,i) in which only the N = 3 ({110}) family survives, moving to the cubic {220} position, while N = 1, 4, 7 disappear (Fig. S3b,c). In an [111] fcc zone, allowed reflections are {220}, {422}, {440}…, which are exactly N = 3, 9, 12 in hexagonal indexing, so the extinction rule is geometrically correct. The ensemble XRD of flat-lying NSs (Fig. 3b) shows basal (00l) reflections replaced by the cubic (111), consistent with the hexagonal c-axis becoming ⟨111⟩. Two independent techniques agree. The NPL ends on [112] (B-07), which is compatible with the relation after a tilt but does not show it independently.

**Literature.** Ref [50] explains formally forbidden 1/3{422} reflections in plan view of fcc plates by {111} twin planes [C-006, abstract], supporting the premise that such reflections vanish in perfect ABC stacking. Ref [36] is about lithiation of sulfide nanocrystals, not thermal transformation [C-007, abstract], so it supports the orientation relationship only by analogy. Covellite-to-digenite topotaxy with this orientation is also widely known from the field; not separately verified here.

**Alternatives.** A thin twinned or faulted fcc product would retain weak 1/3{422}-type spots; their absence is consistent with well-ordered ABC stacking. Detection limits of the FFT spot finder for weak spots are not stated (P-41), but the conclusion uses the survival of strong {220}, not only the absence.

**Standard practice.** Orientation relationships are routinely fixed from zone-axis patterns before and after; done here for two of three crystals plus XRD texture (P-19, P-23).

**Strongest reading.** For the nanosheets, the basal plane of the parent becomes a {111} plane of the cubic product.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f,h,i; Fig. S3b,c; Fig. 3b; Fig. 6; C-006

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05, B-06, B-08
- Registry changes made in this phase: none
