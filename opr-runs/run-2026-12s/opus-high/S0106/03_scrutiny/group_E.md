# Phase 3, Group E: Battery experimental maps

Passages re-read: Sec. 3.3 (pp. 9–11); Figs 8 and 9 (embedded images, 4587 × 2925 and 4582 × 2925 px). Values read by colour-bar inversion (`00_extraction.md` §3) with the constant-predictor null defined in Group D. Reading uncertainty on each median about ±0.02.

| Map | Phase | Rietveld median (IQR) | HQNN median relative error | Fraction of pixels < 0.05 / < 0.10 | Constant-predictor median relative error |
|---|---|---|---|---|---|
| Weight fraction (Fig. 8) | LCO | 87 (75–100) wt.% | 0.03 | 0.57 / 0.74 | 0.13 |
| | Graphite | 75 (53–100) wt.% | 0.04 | 0.52 / 0.59 | 0.25 |
| | Al | 19 (14–25) wt.% | 0.28 | 0.11 / 0.19 | 0.28 |
| | Cu | 46 (35–86) wt.% | 0.17 | 0.34 / 0.41 | 0.41 |
| Scale factor (Fig. 9) | LCO | 0.49 (0.35–0.59) | 0.15 | 0.08 / 0.23 | 0.22 |
| | Graphite | 0.56 (0.35–0.68) | 0.19 | 0.04 / 0.12 | 0.23 |
| | Al | 0.57 (0.43–0.70) | 0.67 | 0.07 / 0.12 | 0.23 |
| | Cu | 0.38 (0.27–0.48) | 0.07 | 0.40 / 0.68 | 0.27 |

### E-01: jelly-roll reconstructed

**Check.** The HQNN LCO and graphite maps (Fig. 8, middle row) reproduce the spiral winding, layer count and the central pin region of the Rietveld maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8, p. 10
- **Summary:** The spiral layer structure is reproduced as in the Rietveld maps.

### E-02: LCO and graphite layers separated without overlap

**Check.** In the insets the LCO and graphite layers alternate with sharp edges and no LCO signal inside graphite layers or vice versa; the median relative errors for both phases are 0.03–0.04 and well below the constant predictor's (0.13, 0.25), so the HQNN resolves the variation, not only the regions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 insets
- **Summary:** Layer boundaries are sharp and the layer compositions are tracked.

### E-03: Al and Cu isolated as thin, continuous concentrated bands

**Claim (verbatim).** "the metallic current collectors (Al and Cu) are correctly isolated as thin, continuous concentrated bands embedded within their respective electrode matrices" (Sec. 3.3, p. 9)

**Internal evidence.** Cu bands in the HQNN map are continuous and match the Rietveld map, including the bright central and outermost turns. The HQNN Al bands are at the right places but visibly broken into dashes (Fig. 8 HQNN–Al and its inset), and Al reaches only ≈ 14–25 wt.% in the Rietveld map (IQR), so "concentrated" applies to Cu, not Al.

**Literature.** Not applicable.

**Alternatives.** Partial volume: current-collector foils are typically 10–20 µm thick (general knowledge, not verified in this run) against pixels of ≈ 20 µm (440 steps of 10 µm downscaled to 220 pixels, Sec. 2.6.2), which mixes Al with LCO, which keeps Al fractions low in both maps.

**Standard practice.** Not applicable beyond the figure (P-18).

**Strongest reading.** Both collectors are located correctly; Cu is continuous; Al is patchy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** a profile across and along an Al foil in both maps.
- **Summary:** Collectors are located correctly; the HQNN Al bands are broken, not continuous.

### E-04: LCO and graphite errors well below 5 % in the bulk

**Claim (verbatim).** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers." (Sec. 3.3, p. 9)

**Internal evidence.** Median relative errors are 0.03 (LCO) and 0.04 (graphite), consistent with "below 5 %" as a typical value, but only 57 % and 52 % of phase-bearing pixels are below 0.05 and the 90th percentiles are ≈ 0.21 and 0.46. Some of the larger values sit at layer edges, which the paper excludes from "bulk"; at 220 × 220 pixels the colour-bar inversion cannot separate bulk from edge reliably, so this check cannot say how much of the excess is interfacial.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A stated region definition and an aggregate metric (P-21).

**Strongest reading.** Median relative errors of 3–4 % for LCO and graphite, with a substantial tail.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 bottom row
- **Would settle it:** the distribution of relative error over a defined bulk mask.
- **Summary:** Median 3–4 % holds; "well below 5% across the bulk" overstates a distribution with a heavy tail.

### E-05: only minor, localised errors on the foils and interfaces

**Claim (verbatim).** "Minor, localized error increases are restricted to the narrow metallic current collector foils and layer interfaces, where low scattering volumes and steep intensity gradients create challenging boundary conditions." (Sec. 3.3, pp. 9–10)

**Internal evidence.** The larger errors are indeed on the foils and interfaces. They are not minor: on Al-bearing pixels the median relative error is ≈ 0.28 and on Cu-bearing pixels ≈ 0.17, with only 11 % and 34 % of such pixels below 0.05. For Al the HQNN is no better than the constant predictor (0.28 vs 0.28). Since the Al and Cu phases exist only on the foils, "restricted to the narrow metallic current collector foils" means these two of the four phases are recovered with errors of tens of percent throughout. The cause offered (low scattering volume, gradients) is asserted, not tested.

**Literature.** Not applicable.

**Alternatives.** The small Al fraction (≈ 20 wt.%) and partial volume make Al hard for any method; the reference itself may be uncertain there (no per-pixel Rietveld uncertainty is given).

**Standard practice.** Per-phase aggregate metrics with reference uncertainty (P-21, P-28).

**Strongest reading.** Errors concentrate on the minority metallic phases and at interfaces, where they are tens of percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 bottom row
- **Would settle it:** per-phase median and percentile errors against Rietveld, with Rietveld uncertainties.
- **Summary:** Errors are on the foils as stated, but are ≈ 17–28 % (median), not minor; for Al no better than a constant.

### E-06: robust performance across all four phases

**Claim (verbatim).** "Nevertheless, the network maintains robust performance across all four phases simultaneously, confirming that the 18-dimensional quantum feature space effectively captures multi-phase structural interference." (Sec. 3.3, p. 10)

**Internal evidence.** Performance is good for LCO and graphite (E-02, E-04), moderate for Cu (median 0.17, better than a constant), and for Al no better than a constant predictor. "Across all four phases" does not hold for Al. The inference to "effectively captures multi-phase structural interference" has no test behind it beyond this map.

**Literature.** Not applicable.

**Alternatives.** The majority phases may be recovered largely from which reflections dominate each pattern; that would not require resolving overlapping ("interfering") reflections.

**Standard practice.** Per-phase metrics (P-21).

**Strongest reading.** Weight fractions of the two majority phases are recovered well, Cu moderately, Al not beyond its regional level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** per-phase metrics, and a test on patterns with strongly overlapping reflections.
- **Summary:** Holds for LCO and graphite, partly for Cu, not for Al.

### E-07: scale-factor maps closely track Rietveld

**Claim (verbatim).** "As shown in Figure 9, the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld refinement." (Sec. 3.3, pp. 10–11)

**Internal evidence.** Spatial distribution: the HQNN maps put each phase in the right place. Values: median relative errors are 0.15 (LCO), 0.19 (graphite), 0.67 (Al) and 0.07 (Cu). For graphite the HQNN is barely better than the constant predictor (0.19 vs 0.23); for Al it is much worse (0.67 vs 0.23): the HQNN Al map (Fig. 9 middle row) is dark and fragmented where the Rietveld Al map is continuous at ≈ 0.4–0.7. The Al ceiling at ≈ 0.82 seen in the simulated test (B-04) is a related symptom. Close tracking holds for Cu and, more loosely, LCO.

**Literature.** Not applicable.

**Alternatives.** The two maps may be normalised differently (the normalisation is not defined; `00_extraction.md` §4, unstated item 5); a systematic factor would produce a uniform relative error, which is what the Al error map looks like. The paper would need to rule that out or correct it.

**Standard practice.** A defined normalisation, applied identically to both maps (P-9).

**Strongest reading.** Phase locations are reproduced; values track closely for Cu, loosely for LCO and graphite, and not for Al.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Fig. 6
- **Would settle it:** the normalisation used for both maps, and per-phase errors after applying it identically.
- **Summary:** Locations agree; values agree for Cu, loosely for LCO and graphite, and Al is underestimated by ≈ 2/3.

### E-08: scale factors account for differences in scattering power

**Claim (verbatim).** "The model successfully accounts for the vast differences in scattering power between the strongly scattering crystalline LCO and metallic Cu components versus the weakly scattering carbonaceous graphite matrix." (Sec. 3.3, p. 11)

**Internal evidence.** Each phase's scale factor is shown "normalised" on its own 0–1 scale (Fig. 9 colour bars; Fig. 6 axes), so differences in scattering power between phases are removed from what is plotted and cannot be seen in Fig. 9. No unnormalised values or ratios between phases are given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Show the quantity the statement is about (P-9).

**Strongest reading.** Within each phase, the relative spatial variation of the scale factor is reproduced to the extent in E-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Fig. 6
- **Would settle it:** unnormalised scale factors, or the ratios between phases, from both methods.
- **Summary:** Per-phase normalisation removes the inter-phase differences the claim is about.

### E-09: scale-factor errors mirror weight-fraction errors, with slight edge deviations

**Claim (verbatim).** "The relative error distributions for the scale factors (Figure 9, bottom row) mirror the weight fraction trends, exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries." (Sec. 3.3, p. 11)

**Internal evidence.** Fig. 9's bottom row shows the Al foils orange along their whole length (median relative error ≈ 0.67; only 12 % of Al pixels below 0.10), not slight deviations at edges. The scale-factor errors do not mirror the weight-fraction errors: for LCO and graphite they are about five times larger (0.15 and 0.19 against 0.03 and 0.04), and for Cu smaller (0.07 against 0.17).

**Literature.** Not applicable.

**Alternatives.** A normalisation mismatch (E-07) would explain a uniform Al error but would itself contradict "good agreement".

**Standard practice.** As E-07.

**Strongest reading.** Scale-factor errors are small for Cu and moderate for LCO and graphite; for Al they are large throughout.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9 bottom row, p. 11; Fig. 8 bottom row
- **Would settle it:** per-phase error statistics for both maps.
- **Summary:** Al errors are ≈ 0.67 along the whole foils, and SF errors are 5× the WF errors for LCO and graphite.

### E-10: demonstrates practical utility of PQCs for chemical imaging

**Claim (verbatim).** "Successfully extracting both compositionally constrained weight fractions and unconstrained scale factors across a complex, real-world four-phase battery system demonstrates the practical utility of parametrised quantum circuits for processing noisy chemical imaging data." (Sec. 3.3, p. 11)

**Internal evidence.** Extraction succeeds for majority phases and Cu, not for Al (E-06, E-07, E-09). "Practical utility" is not compared with anything; the paper says on p. 2 that it does not claim speed or accuracy advantages, so the statement is bounded by its own disclaimer, which it does not repeat here.

**Literature.** [C-001] for why utility claims for QML need classical baselines.

**Alternatives.** The same heads on classically computed features (A-11) would likely give similar maps; untested.

**Standard practice.** A classical baseline (P-24).

**Strongest reading.** A PQC-based pipeline can produce usable maps for three of four battery phases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 8, 9; Sec. 1, p. 2; C-001
- **Would settle it:** the same pipeline with classically computed features as a baseline.
- **Summary:** Usable maps for three of four phases; utility relative to classical processing is not assessed.

## Group E summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05, E-06, E-07
- Registry changes made in this phase: none
