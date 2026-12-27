# Group A: Structure and thickness

Passages re-read: Sec. 3.1–3.1.2 (pp. 2–5), Figs. 1–4, Table 1. Recomputations are in `05_methods.md`.

### A-01: Composite 48° feature

**Check.** From the caption's own positions and λ = 1.7906 Å, d(Ir 111) = 2.216 Å and d(Co 100) = 2.171 Å, so the two reflections lie 1.06° apart and a 2° wide feature would indeed merge them; the reading is the ordinary one and is stated as "consistent with". The 0.5° shift above Ir(111) is treated with appropriate caution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reflection positions recomputed; a composite Ir(111)/Co(100) feature is the plain reading of a 2° wide peak.

### A-02: Scherrer size 4.9–6.6 nm

**Check.** Table 1 gives 4.98, 5.22, 6.19 and 6.57 nm, matching Fig. 2 and the text. The implied FWHM is 2.1° (2 nm) to 1.55° (10 nm) at 2θ ≈ 48°. No uncertainty and no statement on instrumental broadening (P-3, P-33), but the paper treats D only as an effective lower bound (A-03), and nothing depends on its precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values agree across Fig. 2, text and Table 1; used only qualitatively.

### A-03: D is an effective value and a lower bound

**Check.** Unresolved overlap of two reflections and any strain or instrumental broadening all widen the feature, so a Scherrer size from it can only underestimate the coherent domain size; the caveat is the standard one [C-012]. The GIXRD scattering vector in coplanar geometry is tilted from the film normal by roughly θ − α, so "out-of-plane" is approximate, which the paper does not discuss; it does not affect any conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Overlap and extra broadening only reduce a Scherrer size, so "lower bound" is correct.

### A-04: XRR thickness vs nominal

**Check.** Inset table, Fig. 3b: measured − nominal = +2.1 (2 nm), +3.1 (4 nm), +0.9 (6 nm), −0.4 nm (10 nm), with fit uncertainties of 0.2–0.3 nm. The slopes I recompute from the plotted end points give L ≈ 11.2, 16.2, 17.6, 24.7 nm, in agreement. The description "reasonable agreement" for 6 and 10 nm and "appreciable deviations" for the thinner samples is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Inset table and fit slopes agree with the description.

### A-05: Deviations from oxidation and roughness

**Claim (verbatim).** "Such deviations may be associated with surface oxidation and roughness of the film [9, 43]" (Sec. 3.1.1, p. 3)

**Internal evidence.** Oxidising 1.1 nm of Co into ≈ 2 nm of CoO (Sec. 3.1.3) adds ≈ 0.9 nm to the total thickness. That accounts for the +0.9 nm of the 6 nm stack but not for +2.1 nm (2 nm stack) or +3.1 nm (4 nm stack, 24% above nominal), while the 10 nm stack, assumed to carry the same oxide, is 0.4 nm below nominal. Roughness changes fringe damping more than fringe period, so it is not an obvious source of a 3 nm offset.

**Literature.** [9] and [43] are cited; [43] (Holý et al.) treats X-ray reflection from rough multilayers. Neither was opened.

**Alternatives.** Rate drift for the thin films (thicker Co or Ir than nominal), or a misindexed fringe order. Nothing in the paper separates these.

**Standard practice.** A full reflectivity fit (Parratt-type, [41]) would give layer-resolved thicknesses and roughness; the paper uses only fringe periods (P-9). Because MS is normalised to a volume the paper does not state (Q-7), an unexplained 24% thickness excess in the 4 nm stack carries straight into its MS and its layer thicknesses (see C-06, C-09).

**Strongest reading.** XRR confirms the expected trend of total thickness; the excess of the 2 and 4 nm stacks is not explained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b inset table; Sec. 3.1.3, p. 4
- **Would settle it:** A full XRR fit of each stack giving the two Co layers' thicknesses and the oxide thickness separately.
- **Summary:** Oxide expansion (~0.9 nm) explains the 6 nm stack but not the +2.1 and +3.1 nm excesses of the thinnest stacks.

### A-06: TEM grain sizes

**Check.** The values exist in Fig. 4, but the labels disagree: the caption pairs histogram (c) with image (a) = 6 nm, yet (c) shows Dc = 3.3 nm, which the text assigns to 2 nm; (c)'s fit box gives w = 0.29, not σ = 0.2; and (i) is labelled 2.6 nm while caption and text say 2.5 nm. Histograms contain about 23–41 grains each. The trend (smaller grains in the thinner stack) survives whichever pairing is right, because it is asserted by the text and the two values differ by more than their spread allows (σ/√n ≈ 6%).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4c, 4f, 4i and caption; Sec. 3.1.2, p. 3
- **Would settle it:** Corrected panel labels and the fitted σ values.
- **Summary:** Median sizes exist, but caption, panel labels and quoted σ disagree.

### A-07: No crystalline secondary phase

**Check.** SAED rings index to fcc Ir for the trilayers and to hcp Co for the single Co film; the stated near-coincidences (Co(100)–Ir(111) 2%, Co(101)–Ir(200) 0.2%) recompute from the Fig. 1 caption positions to 2.05% and 0.21%. The claim is worded as "not detected", and the paper itself notes a thin or poorly crystalline oxide would not show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ring indexing and the coincidence arithmetic check out; worded as a non-detection.

### A-08: Sizes comparable to L0 ≈ 6 nm

**Check.** √(A/K1) with the given A = 1.5×10⁻¹¹ J m⁻¹ and K1 = 4.5×10⁵ J m⁻³ is 5.8 nm. Grain sizes 2.5–4.7 nm and D 5.0–6.6 nm are indeed comparable. Herzer's random-anisotropy treatment [C-008] concerns Fe-based nanocrystalline alloys with grains of 10–300 nm; the paper uses only the length-scale comparison, which is generic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3; C-008
- **Summary:** L0 recomputes to 5.8 nm; the comparison is correct.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04, A-08
- Registry changes made in this phase: none
