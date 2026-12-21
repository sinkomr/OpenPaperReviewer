# Group E: Battery experimental maps

Passages re-read for this group: Sec. 3.3 (pp. 9–11), Sec. 2.7 (p. 6), and Figs. 8 and 9 viewed as extracted images at native resolution (about 4 image pixels per data pixel).

How Figs. 8 and 9 were read. As for Fig. 7 (Group D): each data pixel sampled at its centre in every panel (a 220 × 220 sampling grid; the panels as printed show data pixels of exactly 4 image pixels, 219 across the detected panel, so one column is read twice, with no effect on the statistics beyond the stated reading uncertainty) and converted through that panel's colour bar, with the inset disc and red annotations excluded (about 14,740 of the 18,343 masked pixels remain). The bottom rows reproduce |HQNN − Rietveld|/Rietveld recomputed from the upper rows to within 0.007, which checks both the reading and the definition. "Present" below means a Rietveld value above 2% of the colour scale. The tables are in `00_extraction.md`.

### E-01: The jelly-roll is reconstructed with alternating layers resolved

**Check.** In Fig. 8 the HQNN LCO and graphite maps show the same spiral as the Rietveld maps, with the same number of turns and the same alternation, including in the inset. Totals over the pixels where each phase is present agree within 1% (LCO 0.99, graphite 1.01, digitised). The spatial resolution is that of the tomographic reconstruction, since the model treats each pixel separately; the sentence that follows in the paper, crediting "the model's high spatial resolution", describes the data and not the network.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8, LCO and graphite columns
- **Summary:** The HQNN LCO and graphite maps of Fig. 8 reproduce the spiral layer structure of the Rietveld maps.

### E-02: Relative errors well below 5% in the bulk electrodes

**Claim (verbatim).** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers." (Sec. 3.3, p. 9)

**Internal evidence.** The paper gives no statistic; the evidence is the bottom row of Fig. 8 on a 0–1 colour scale (P-3, P-24). Digitised, taking "bulk" as pixels with a Rietveld weight fraction above 50 wt.%:

| Phase | Bulk pixels | Median | Below 0.05 | Below 0.10 | Above 0.25 |
|---|---|---|---|---|---|
| LCO | 6,672 | 0.023 | 58% | 77% | 4% |
| Graphite | 6,327 | 0.005 | 65% | 73% | 10% |

The median is well below 5% for both. But 35–42% of bulk pixels exceed 5% and about a quarter exceed 10%, so the errors do not "remain" below 5% "across" the layers. The root-mean-square differences are 7.5 wt.% (LCO) and 10.2 wt.% (graphite) over all pixels where the phase is present, and about 7 and 9 wt.% over the bulk pixels. The bright specks in the Fig. 8 graphite error panel are visible without digitising.

**Literature.** Not applicable.

**Alternatives.** The very small graphite median reflects pixels where both analyses return close to 100 wt.% graphite: with one phase present, the softmax output and the Rietveld result both saturate, and agreement there is a weak test of quantitative regression.

**Standard practice.** An error distribution per phase (P-24).

**Strongest reading.** In the bulk LCO and graphite layers the median relative difference from Rietveld is 0.5–2%, with a tail: roughly a quarter of pixels differ by more than 10%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, bottom row (digitised, see 00_extraction.md)
- **Would settle it:** Histograms of the per-pixel relative and absolute differences for each phase.
- **Summary:** Digitised from Fig. 8: bulk medians are 2% (LCO) and 0.5% (graphite), but 35–42% of bulk pixels exceed 5% and about a quarter exceed 10%.

### E-03: Error increases at the current collectors are minor and localised

**Claim (verbatim).** "Minor, localized … error increases are restricted to the narrow metallic current collector foils and layer interfaces, where low scattering volumes and steep intensity gradients create challenging boundary conditions." (Sec. 3.3, pp. 9–10)

**Internal evidence.** The location is right: the bright parts of the Fig. 8 error maps are the Al and Cu foils and the layer edges. The size is not minor. Digitised over pixels where each metal is present: Al, median relative error 0.28, with 54% of pixels above 0.25 and 29% above 0.5, and total Al 13% below Rietveld; Cu, median 0.165, with 37% above 0.25. The Al error panel of Fig. 8 is visibly bright along the whole foil, not at isolated points.

**Literature.** Not applicable.

**Alternatives.** The stated cause is not tested. Two others are at hand. In the battery window Al and Cu each have a single reflection (one marker each in Fig. 4), and the Al reflection near 4.14° sits between LCO reflections at 4.10° and 4.20°; with 64 bins of about 0.045° over the window, these are one or two bins apart, so the Al signal is hard to separate from LCO in the input itself. And the reference Rietveld values for rolled metal foils, from one reflection each, are themselves uncertain (P-25). Neither is examined in the paper (P-8).

**Standard practice.** As for E-02.

**Strongest reading.** The larger discrepancies are at the metal foils and interfaces; for Al they are large (a typical pixel differs from Rietveld by about 30%) and for Cu moderate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, bottom row, Al and Cu columns (digitised); Fig. 4
- **Would settle it:** Per-phase error statistics, and the same comparison with more bins or a window that includes further Al and Cu reflections.
- **Summary:** The errors are at the foils as stated but not minor: digitised median relative error is 28% for Al and 16.5% for Cu in Fig. 8.

### E-04: Robust performance across all four phases

**Claim (verbatim).** "the network maintains robust performance across all four phases simultaneously, confirming that the 18-dimensional quantum feature space effectively captures multi-phase structural interference" (Sec. 3.3, p. 10)

**Internal evidence.** Fig. 8 shows all four weight-fraction maps with the right morphology and totals within 2% of Rietveld for LCO, graphite and Cu. For Al the total is 13% low and the typical pixel error about 28% (E-03). "Robust" is given no criterion. "Multi-phase structural interference" is not defined; nothing in the paper measures it.

**Literature.** Not applicable.

**Alternatives.** That a classical network can map 18 numbers to four weight fractions that resemble the Rietveld maps does not show which property of the feature space is responsible; any 18 projections that keep the four strongest peak regions apart might do the same. No comparison is offered (P-22).

**Standard practice.** A stated criterion for "robust", met for every phase.

**Strongest reading.** One network returns weight-fraction maps for four phases at once, close to Rietveld for LCO, graphite and Cu in the bulk and noticeably off for Al.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Sec. 3.3
- **Would settle it:** Per-phase error statistics against a stated tolerance, and the same heads on a classical 18-feature input.
- **Summary:** Three of four weight-fraction maps track Rietveld closely; Al does not, and the inference about the "quantum feature space" has no test behind it.

### E-05: Scale-factor maps closely track Rietveld

**Claim (verbatim).** "the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld … refinement" (Sec. 3.3, pp. 10–11)

**Internal evidence.** In Fig. 9 the HQNN maps place every phase where Rietveld places it. In magnitude they do not track closely, and for three phases the difference is one-sided. Digitised over pixels where each phase is present:

| Phase | ΣHQNN/ΣRietveld | Median relative error | Pixels above 0.25 |
|---|---|---|---|
| LCO | 0.85 | 0.15 | 8% |
| Graphite | 0.73 | 0.20 | 42% |
| Al | 0.53 | 0.67 | 77% |
| Cu | 0.94 | 0.07 | 3% |

The Al difference is plain by eye: the Rietveld Al panel is orange (about 0.6–0.7 on the colour bar) and continuous, the HQNN Al panel dark with scattered bright pixels. The graphite panels differ in the same direction (P-17). The paper gives no statistic (P-3, P-24).

**Literature.** Not applicable.

**Alternatives.** A mismatch in how the two sets of scale factors are normalised to 0–1 could produce one-sided ratios; the normalisation is not described. The paper plots both on the same scale and takes their relative error, so it treats them as directly comparable.

**Standard practice.** As for E-02. This is consistent with the test-set scatter of Fig. 6, where graphite and Al are also the poorly predicted phases (B-05).

**Strongest reading.** The HQNN scale-factor maps reproduce where each phase is. Their magnitudes agree with Rietveld for Cu (about 6% low), and fall short by about 15% for LCO, 27% for graphite and 47% for Al.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, top and middle rows (digitised, Al and graphite visible by eye)
- **Would settle it:** Per-phase scatter plots of HQNN against Rietveld scale factor over all pixels, with the normalisation stated.
- **Summary:** Fig. 9 shows the right spatial patterns, but HQNN scale factors are low by about 15% (LCO), 27% (graphite) and 47% (Al); only Cu agrees.

### E-06: Scale-factor errors show good bulk agreement and slight edge deviations

**Claim (verbatim).** "The relative error distributions for the scale factors (Figure 9, bottom row) mirror the weight fraction trends, exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries." (Sec. 3.3, p. 11)

**Internal evidence.** The bottom row of Fig. 9 shows otherwise. The Al error panel is orange, 0.6–0.8 on its 0–1 colour bar, along the entire foil and not at its edges; digitised, the median is 0.67 and 65% of Al pixels exceed 0.5. The graphite panel, one of the two "bulk active materials", is red to orange over much of the electrode: median 0.20, 42% of pixels above 0.25, 27% above 0.5. The LCO panel is uniformly purple: median 0.15, and only 15% of bulk LCO pixels are below 0.10. Only Cu (median 0.07) fits "good agreement".

Nor do the errors mirror the weight-fraction trends: for the weight fractions (Fig. 8) Cu was among the worse phases (median 0.165) and bulk LCO and graphite the best (0.02 and 0.005); for the scale factors Cu is the best and LCO and graphite are several times worse.

**Literature.** Not applicable.

**Alternatives.** None changes what the panel shows. A normalisation mismatch (E-05) would explain the offsets but would then make the plotted error maps, and this sentence about them, uninformative.

**Standard practice.** Text that matches the figure it cites (P-13, P-17).

**Strongest reading.** Good agreement for Cu only. For the two active materials the scale factors differ from Rietveld by typically 15–20%, and for Al by typically 60–80% along the whole foil.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9, bottom row (Al panel 0.6–0.8 along the whole foil, graphite panel); Fig. 8, bottom row
- **Would settle it:** The per-phase error distributions, stated in the text.
- **Summary:** Fig. 9's own error maps show Al errors of 0.6–0.8 along the whole foil and typical errors of 15–20% in LCO and graphite, not good agreement with slight edge deviations.

### E-07: The decoder accurately maps features and pattern maximum to scale factors

**Claim (verbatim).** "By concatenating the global pattern maximum with the extracted QNN feature vector, the classical dual-head decoder accurately maps the compressed quantum state representations to continuous, unconstrained physical scale parameters." (Sec. 3.3, p. 11)

**Internal evidence.** Two assertions are joined here: that the mapping is accurate, and that it works by combining the two inputs. On accuracy, the experimental maps are low by 15–47% for three of four phases (E-05, E-06) and the synthetic test shows wide scatter for graphite and Al (B-05). On mechanism, no result separates the two inputs.

**Literature.** Not applicable.

**Alternatives.** The patterns are normalised to unit length before encoding (Eq. 4), so the 18 features cannot carry absolute intensity; all of it enters through the one classical number, the pattern maximum. A scale factor is an absolute intensity. The heads may therefore be estimating each scale factor as roughly (pattern maximum) × (a relative share inferred from the features), which would work for the phase that sets the maximum and less well for the others. This matches the pattern of results (Cu and LCO, the strongest peaks in Fig. 4, are the better-predicted phases) but is untested (P-6, P-8).

**Standard practice.** An ablation: heads with the maximum alone, with the features alone, and with both.

**Strongest reading.** With both inputs the heads give scale-factor maps of the right shape, accurate for Cu and biased low for the other phases; what each input contributes is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Fig. 6; Eq. (4)
- **Would settle it:** The ablation above, with per-phase test metrics.
- **Summary:** Scale-factor predictions are accurate for Cu only and biased low for the other phases; no ablation shows what the features add to the pattern maximum.

### E-08: Current collectors isolated as thin continuous bands

**Check.** In the Fig. 8 weight-fraction maps the HQNN Al and Cu columns show thin spirals in the same positions as the Rietveld maps, and the Cu centre tab and outer wrap appear in both. The HQNN Al band is noisier and in places broken where the Rietveld band is continuous, in line with the Al errors noted in E-03; "correctly isolated" holds for position, and "continuous" holds for Cu more than for Al.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Al and Cu columns
- **Summary:** The HQNN Al and Cu weight-fraction maps place the foils where Rietveld does; the Al band is noisier.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-05, E-06 (F-04); E-07 (F-06)
- Registry changes made in this phase: none
