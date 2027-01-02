# Review of "Network Formation in Dairy Gels Revealed with Time-Resolved Very Small-Angle Neutron Scattering"

| | |
|---|---|
| Paper | arXiv:2611.37482v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows chymosin and acid (GDL) gelation of skim milk in D2O at four concentrations with slit-smeared VSANS, in 20 min frames, and fits the gel data with a fractal structure factor. The measurements show real, concentration- and coagulant-dependent changes. The quantitative structure drawn from them is not established: no fit to any gel curve is shown, the fractal dimension changes the model curve little in the measured window, and a reviewer reimplementation does not follow the dilute acid data. The abstract's statement that cluster growth is consistent with diffusion-limited reaction is contradicted by the paper's own fitted dimensions of 2.15 to 2.85.

**In plain language.** The researchers watched milk turn into gel by bouncing neutrons off it. The raw signals do change in different ways for the two ways of setting the milk. The numbers describing how compact the gel is are much less certain than their small error bars suggest. One sentence in the summary about how the particles stick together disagrees with the paper's own numbers.

## 2. What the paper establishes

- The multi-slit instrument records gelation in 20 min frames over about 5×10⁻⁴–7×10⁻³ Å⁻¹, and the model is smeared rather than the data desmeared (A-03).
- Ungelled dispersions at four concentrations give normalized curves of similar shape with peaks near 2.5–2.7×10⁻³ Å⁻¹ and a modest concentration dependence (B-01, B-02); the paper words the cause of the radius variation cautiously (B-04).
- A lognormal hard-sphere fit gives radii of 43–54 nm (B-03). These are model outputs with fit errors only and no stated scale factor.
- The raw curves evolve differently under chymosin and GDL, with larger shape changes under GDL, and the chymosin change is largest at 0.05 g/mL (C-04, C-05).
- Both agents are standard coagulants (E-04), the GDL contributions are correctly said to be unresolved (E-06), and earlier work does report reaction-limited-like dimensions (E-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Diffusion-limited aggregation is contradicted by the paper's own values (E-02)

The abstract ends: "The fractal dimension of cluster growth is consistent with diffusion limited reaction." Diffusion-limited cluster aggregation gives d ≈ 1.7–1.8 and reaction-limited 1.9–2.1 ([C-001], arXiv full text). Every fitted Df in Fig. 6 is between 2.15 and 2.85, and the body never discusses diffusion limitation. The number 1.8 appears only as the slit-smeared slope, which the paper itself converts to Df ≈ 2.8. Removing the sentence, or showing an early stage with Df near 1.8 and matching kinetics, would resolve it.

### 3.2 Major

#### I-2: The fitted fractal dimensions and correlation lengths are not established (A-01, D-01, D-02, D-04, D-05, E-01, E-03)

No gel curve is shown with its fit, and scale, background, bounds and goodness of fit are not given (Sec. 2.6, Fig. 6). With R ≈ 440–540 Å the window below the particle scale spans about half a decade, and ξ = 3600–4400 Å lies beyond the lowest datum. In a reviewer reimplementation, moving Df from 2.15 to 2.85 changes the smeared curve by about 7 % rms after rescaling (Topic 3; the authors' SasView settings are not known). Seven of eight late-stage values equal 2.85 and one is 2.70. The authors' own USANS preprint with powder from the same supplier and the same doses and model reports 2.50 and 2.48 at 10 % w/w and 30 °C ([C-002]), and an X-ray study of enzymatic gels 2.0–2.2 ([C-003]); the paper compares with neither. An order-of-magnitude estimate, (ξ/R)^(Df−3) ≈ 0.7, implies clusters far denser than the 3–15 % micelle fraction, hard to reconcile with a sample-spanning gel unless it is strongly heterogeneous. Fits with residuals, parameter correlations, repeat runs and a comparison with the USANS values would settle it. The narrower statement that survives: late-stage curves at 0.10–0.15 g/mL have similar slit-smeared slopes of −1.8 to −2.0 for both coagulants, and the fits return values near 2.85.

#### I-3: The stated slope of about −1.8 does not hold for the dilute acid gels (C-02)

Digitized from Fig. 1H, the 0.025 g/mL GDL curves fall as Q^−2.5 ± 0.1 (both first and last frames); Fig. 7C gives about −2.4 at 0.05 g/mL; the other six series give −1.7 to −2.0. The reimplemented model with the fitted parameters gives about −1.8 at low Q and does not follow these data (D-05). A table of slopes with ranges and errors, and the fits, would settle it.

#### I-4: The ungelled data are not shown to be the starting state of the gelling samples (C-06)

At about 3×10⁻³ Å⁻¹ the first frames lie roughly 1.2–2.4 times below the ungelled curves in Fig. 1 (digitized from the figure), although chymosin addition dilutes by only about 1.5 %. The paper takes the change to be early coagulation (Sec. 3.2) without testing it, and the gel fits hold R and PD at ungelled values. A blank time series through the same protocol would show whether this is early aggregation or a handling or reduction difference.

## 4. Minor and cosmetic points

- A-02: only 20 min frames are shown, although rebinning is offered.
- A-04: the micelle SLD is that of dry casein (3.08×10⁻⁶ Å⁻²) while the micelle volume includes solvent (4 mL/g; a solvated value would be near 5.6×10⁻⁶). With the stated inputs a reviewer calculation gives ungelled intensities 8 to 12 times those in Fig. 1 (depends on the smearing normalization; Topic 4), and no scale factor is stated.
- A-05 (cosmetic): Q = (4π/λ) sin(θ/2), not 2π/λ.
- C-01: intensity falls at all Q in the 0.025 g/mL GDL series, against "all the gelling samples exhibit an increase".
- C-03: no time constant supports chymosin being faster.
- C-07 (cosmetic): the labels of Fig. 1 E–H (and Sec. 3.2's panel list) are exchanged: E/F are 0.05 and G/H 0.025 g/mL.
- D-03: "modest to no change in Df" at the two lower concentrations conflicts with 2.50 → 2.85 at 0.05.
- E-05: late ξ differs by 47 % between coagulants at 0.15 g/mL.
- E-08: the cited preprint's rheological lengths are larger than its USANS ones by about 1.5 to 8 times (its Fig. 11), not clearly tenfold.
- F-01: better time resolution comes with a lowest Q about ten times higher than USANS.
- F-02: the claim of unique capability and benchmark has no comparison.
- Also: Fig. 3 caption "X-axis shift" for intensity shifts; "Fig. 4" cited for Fig. 5; Table 1 SLD units and missing densities; GDL frame 29 implies 10 h against "6-8 h"; which samples gelled is not reported; no data or code statement; reference "2015a" is labelled a correction but has the original's pages.

## 6. References

Supports: [C-004] instrument, [C-003] method, [C-006] concentration dependence. Supports in part: the authors' preprint [C-002] (factor of ten only roughly, at most), [C-005] and [C-007] (abstracts only). Supports: Gu & Mildner [C-008] for the exponent rule (m = n − 1 for n > 2). Han et al., Zhu et al. and background references were not opened.

## 7. Methods

Sound: smearing applied to the model; absolute calibration by reference to the instrument paper; consistent concentrations throughout. Gaps: no fits shown for gels, no sensitivity test, inconsistent micelle contrast and no stated scale, no blank kinetic run, no replicates, no pH, no data or code statement, figure labelling errors (Topics 1–6).

## 8. What would settle the open questions

1. Data, fits, residuals, scale and bounds for every fitted gel frame, with a χ² map in Df and ξ. (Smallest set for I-1: remove or support the diffusion-limited sentence.)
2. Refit with a solvated-micelle contrast and report the scale factor.
3. No-coagulant time series and repeat preparations.
4. Slopes with ranges for all series; pH and gel times in D2O at 25 °C.
5. Direct comparison with the USANS results on the same system.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: range suited to the fractal dimension | established in part |
| B-03: radii 43–54 nm | established (as fitted model values) |
| C-04: routes evolve differently | established |
| E-01: both end at Df ≈ 2.85 | established in part |
| E-02: diffusion-limited growth | contradicted |
| E-03: Df and ξ evolve differently | established in part |
| E-04: gels produced | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Range suited to fractal dimension | 2 | Partially Supported | Major | Medium |
| A-02 | Variable temporal resolution | 1 | Partially Supported | Minor | Medium |
| A-03 | Smearing applied to model | 1 | Supported | none | Medium |
| A-04 | Micelle contrast and volume fraction | 2 | Unsupported | Minor | Medium |
| A-05 | Q definition | 1 | Contradicted | Cosmetic | High |
| B-01 | Shape and peak position | 1 | Supported | none | High |
| B-02 | Concentration dependence | 1 | Supported | none | Medium |
| B-03 | Micelle radii | 1 | Supported | none | Medium |
| B-04 | Cause of radius variation | 1 | Supported | none | Medium |
| C-01 | All series rise at low Q | 1 | Contradicted | Minor | High |
| C-02 | Slope of −1.8 | 1 | Contradicted | Major | Medium |
| C-03 | Chymosin faster | 2 | Unsupported | Minor | Medium |
| C-04 | Different evolution of the two routes | 2 | Supported | none | Medium |
| C-05 | Dependence on concentration | 1 | Supported | none | Medium |
| C-06 | Ungelled reference as t = 0 | 2 | Partially Supported | Major | Medium |
| C-07 | Fig. 1 labels | 1 | Contradicted | Cosmetic | High |
| D-01 | Chymosin fits at high concentration | 2 | Partially Supported | Major | Medium |
| D-02 | Chymosin fits at low concentration | 2 | Partially Supported | Major | Medium |
| D-03 | Small Df change at low concentration | 1 | Contradicted | Minor | High |
| D-04 | GDL fits at high concentration | 2 | Partially Supported | Major | Medium |
| D-05 | GDL fits at low concentration | 2 | Partially Supported | Major | Medium |
| E-01 | Common late-stage Df ≈ 2.85 | 2 | Partially Supported | Major | Medium |
| E-02 | Diffusion-limited growth | 3 | Contradicted | Critical | High |
| E-03 | Df and ξ evolve differently | 2 | Partially Supported | Major | Medium |
| E-04 | Gels produced | 1 | Supported | none | Medium |
| E-05 | Comparable Df and ξ | 2 | Partially Supported | Minor | High |
| E-06 | Contributions not resolved | 1 | Supported | none | Medium |
| E-07 | Earlier dimensions | 1 | Supported | none | Medium |
| E-08 | Tenfold length difference | 1 | Partially Supported | Minor | Medium |
| F-01 | Beyond Bonse-Hart | 2 | Partially Supported | Minor | Medium |
| F-02 | Unique and benchmark | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jungblut et al., arXiv:1901.09816 | full_text | confirmed |
| C-002 | Ramya et al., arXiv:2611.34194 | full_text | corrected |
| C-003 | Bauland et al. 2024 | full_text | confirmed |
| C-004 | Zuo et al. 2024 | full_text | confirmed |
| C-005 | van Heijkamp et al. 2010 | abstract | confirmed |
| C-006 | Moitzi et al. 2011 | abstract | confirmed |
| C-007 | Teixeira 1988 | abstract | confirmed |
| C-008 | Gu & Mildner 2016 | full_text | confirmed |

## Appendix C: Limits of this review

- Curve slopes and some intensities were read or digitized from raster figures; no numerical data are available.
- The model calculations use the sasmodels kernels with assumed settings (which model was chosen, slit length convention, hard-sphere radius mode, scale); they are indicative, not a refit.
- The casein specific volume of 0.73 mL/g is recalled, not checked against a source.
- Bauland et al. was read as its arXiv version; Teixeira, van Heijkamp and Moitzi as abstracts. Han et al. and Zhu et al. (smearing function) were not opened.
- The checklist card benchmarks are the method's own and were not re-verified.
