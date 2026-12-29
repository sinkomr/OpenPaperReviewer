# Review of "Tailoring Ni2+ and Cr3+ Luminescence through Spinel Compositional Engineering for Near-Infrared Thermometry"

| | |
|---|---|
| Paper | arXiv:2612.39038, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures eight Cr3+/Ni2+ co-doped spinel powders from 93 to 573 K and compares intensity-ratio and lifetime thermometry. The spectroscopic trends are mostly visible in its figures, and it is well shown that the best readout and temperature range depend on the host. The quoted peak sensitivities of about 2 and 2.5 %/K (dual-ion and Ni2+-only) are weaker than they look: they are taken where one spectral window holds very little signal, with no uncertainty, background procedure or repeat measurement. Several text, equation and unit errors need correction, chiefly that all three single-window ratio definitions (Eqs. 4-6) are upside down relative to the plots (which leaves the sensitivities unchanged).

**In plain language.** The authors made eight related powders that glow in the infrared and asked how well each one can serve as a remote thermometer. Changing the recipe clearly changes the answer. The most impressive numbers come from very faint signals, and we are not told how reliable they are. A few labels and formulas are wrong and should be fixed.

## 2. What the paper establishes

- Single-phase spinels by XRD, with lattice parameters following the cation sizes and a larger Zn effect in gallates (A-01, A-02, A-03). The cation-distribution background agrees with sources read as preprints (A-05).
- Ni2+ emission shifts blue with Zn in aluminates and red in gallates (B-01, B-02); lattice size alone cannot explain the aluminate shift (F-03). Intensity ratios and Cr3+ lifetimes are as plotted (B-04, B-07); excitation spectra suggest Cr3+ to Ni2+ transfer (B-06, B-09).
- Thermal behaviour: 4T2 emission grows with temperature, Ni2+ quenches faster than Cr3+, gallates quench later (C-01, C-02, C-05, C-06, C-07).
- The Cr3+-only ratio of MgGa2O4 reaches about 1.1 %/K from a large, smooth change (D-02, D-03, D-04); different readouts serve different temperature ranges (D-07, F-01).
- Lifetime-based sensitivity reaches about 1.4 %/K at the top of the scan, from the Cr3+ decay (E-03 to E-06). Using an intensity-weighted average lifetime and restricting LIR2 to monotonic ranges are sound choices.
- The statement that few systematic studies combine composition and thermometry in this system is reasonable (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Peak ratiometric sensitivities rest on weak windows and unexplained range ends (D-05, D-06)

SR3 = 2.0 %/K for ZnAl2O4 is the last point of a curve that stops at about 353 K while still rising (Fig. 4f). There the integrated Ni2+ signal is below about 0.1 of its 93 K value (Fig. 3c). Some integrals in the same panel reach -0.04, which an emission intensity cannot do. For a weak signal I with a constant offset b, the apparent sensitivity is SR_true × I/(I+b); with b comparable to I it can change by a factor of two or more. SR4 = 2.5 %/K for Mg0.5Zn0.5Ga2O4 is the first plotted point of its curve (133 K), where the ratio is a few hundredths; the ratio is plotted from 93 K but the sensitivity below 133 K is not, and no reason is given. The next points are about 1.93 and 1.62 %/K, and the first is roughly in line with their trend; the concern is the weak window, not an isolated point.

What stands: the plotted ratios have relative slopes near 2 %/K at those temperatures (ZnGa2O4 also gives about 1.7 %/K for SR3 near 400 K and 2.0 %/K for SR4 at 93 K, the latter with an equally small ratio). What is not shown: that these values are reproducible, usable thermometer sensitivities. Resolve with the baseline procedure, signal-to-noise per window, uncertainty bands from repeated runs, and a stated rule for the temperature ranges.

The pattern in Fig. 3 that shows the baseline and also the sample mix-up of C-03:

![Integrated Ni2+ (c) and Cr3+ (d) intensities against temperature](figures/fig3cd.jpg)

*What to look at. Panel (c) (in fact Ni2+) dips below zero at high temperature; in panel (d) (Cr3+) the curves that rise are ZnAl2O4 (dark green) and ZnGa2O4 (navy), not ZnAlGaO4 (dark red). From Fig. 3c,d of Szymczak et al., arXiv:2612.39038v1; cropped.*

#### I-2: "Rational design of highly sensitive thermometers" goes beyond a screening (F-02)

Eight powders are measured and the best is picked per readout. The paper does report composition trends for the lifetime readout (Mg raises the largest SR in all three pairs; Zn-only hosts move the largest SA to higher temperature), but their margins carry no uncertainty, they do not carry over to the ratiometric readouts, and none is tested on a new composition. So no rule is shown to predict the choice for another composition, no temperature uncertainty or repeatability is reported, and no earlier thermometer is compared. Cr3+/Ni2+ intensity-ratio thermometry with 4.21 %/K at 453 K in ZnGa2O4 [C-004] and 5.26 %/K in β-Ga2O3 [C-005] has been reported (abstracts only were read; definitions and conditions may differ), and the preprint of ref 12 gives up to about 2.1 %/K for ZnGa2O4 [C-003]. What stands: host and readout can be chosen empirically to place the largest sensitivity in a wanted range.

## 4. Minor and cosmetic points

- Eqs. 4, 5 and 6 are the reciprocals of what Fig. 4b,c,d plot (D-01). Please fix before anyone uses the calibration curves.
- The rise of Cr3+ emission to about 400 K is in ZnAl2O4 and ZnGa2O4, not ZnAlGaO4 (C-03).
- MgGa2O4 keeps about 26% of its Cr3+ intensity at 573 K, not 35% (C-04).
- SA is in ms/K, not K^-1; Fig. 5f says %/K (E-02).
- The gallate redshift is close to what lattice expansion predicts (about 1297 nm estimated against 1302 nm), so inversion is not required to explain it (B-03).
- The Ni/Cr ratio follows crystal field within the end series but not across hosts (B-05).
- Aluminate LIR1 curves differ about twofold in value; "nearly identical" refers at best to shape (C-08).
- Cr and Ni EDS maps are near background (A-04).
- Ni2+ lifetimes: ZnGa2O4 gives 2.29 ms here and 1.36 ms in the preprint of ref 12 for the same nominal composition, more than the spread between hosts (B-08) [C-003].
- Non-exponential decay is attributed to site disorder without a test; energy transfer is not considered there (E-01).
- State that SA and SR in Fig. 5 are for Cr3+, give the Ni2+ values, and give SR for LIR1.
- Cosmetic: the captions of Fig. 3c,d are swapped; p. 20 and p. 21 say LIR2/LIR3 where the other is meant; "ZnAlGalO4" in the Fig. 5 caption; refs 23 and 31 are identical; ionic radii are attributed to a Cr3+ local-structure study.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs 22 and 27 (read as preprints) support the inversion statements; the radii attributed to ref 27 are not in its preprint. Ref 12 (preprint) supports what it is cited for and is the source of the lifetime comparison. Refs 13, 15 and 25 support their use at abstract level. Ref 7 could not be read. All 35 reference records match.

## 7. Methods

Synthesis and XRD are adequate for the structural statements. Spectral processing (detector correction, background, excitation power) is not described. Ratio definitions need correcting and the sensitivity ranges explaining. Lifetime averaging is standard but fit windows are missing. There is no uncertainty or replication anywhere, no data statement, and the cited Supplementary Information is not available.

## 8. What would settle the open questions

1. Repeated heating and cooling runs (ideally a second batch) for ZnAl2O4, Mg0.5Zn0.5Ga2O4, ZnAlGaO4 and MgAlGaO4, with SR and temperature uncertainty. (With item 2, the smallest set that resolves the Major findings on D-05 and D-06.)
2. Background procedure and signal-to-noise for every integration window; SR4 from 93 K and SR3 beyond the present cut.
3. Corrected Eqs. 4-6, sample names, percentages, units and captions.
4. SR for LIR1 and for the Ni2+ lifetime, and a table against earlier Cr3+/Ni2+ thermometers.
5. A test of the structure-sensitivity rule on a ninth composition.
6. Ni local structure or Dq and B values; singly doped controls; release of the SI and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-02: SR2 1.13 %/K, MgGa2O4 | established |
| D-05: dual-ion about 2 %/K | established in part |
| D-06: Ni2+-only 2.5 %/K | established in part |
| E-05: lifetime 1.44 %/K, MgAlGaO4 | established |
| F-01: strong host and readout dependence | established |
| F-02: rational design of highly sensitive thermometers | established in part |

"Established" for D-02 and E-05 means the value follows from the plotted data; neither has an uncertainty or a repeat.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase spinels | 1 | Supported | none | Medium |
| A-02 | Smaller cells for Al spinels | 1 | Supported | none | High |
| A-03 | Stronger Zn effect in gallates | 1 | Supported | none | High |
| A-04 | Homogeneous dopant distribution | 1 | Partially Supported | Minor | High |
| A-05 | Cation distribution in gallates | 1 | Supported | none | High |
| B-01 | Blueshift in aluminates | 1 | Supported | none | High |
| B-02 | Redshift in gallates | 1 | Supported | none | High |
| B-03 | Cause of the gallate shift | 2 | Partially Supported | Minor | Medium |
| B-04 | Ni/Cr intensity ratios | 1 | Supported | none | Medium |
| B-05 | Ratio follows crystal field | 2 | Partially Supported | Minor | High |
| B-06 | Energy transfer | 1 | Supported | none | Medium |
| B-07 | Cr lifetimes in aluminates | 1 | Supported | none | Medium |
| B-08 | Ni lifetimes nearly host independent | 2 | Partially Supported | Minor | Medium |
| B-09 | Cr as sensitizer | 1 | Supported | none | Medium |
| C-01 | Growth of 4T2 emission | 1 | Supported | none | High |
| C-02 | Ni quenching | 1 | Supported | none | High |
| C-03 | Which sample Cr emission rises | 1 | Contradicted | Minor | High |
| C-04 | Cr quenching in MgGa2O4 | 1 | Contradicted | Minor | High |
| C-05 | ZnAl2O4 retains Cr emission | 2 | Supported | none | Medium |
| C-06 | T50 trends | 1 | Supported | none | High |
| C-07 | Non-monotonic LIR1 | 1 | Supported | none | High |
| C-08 | Al series LIR1 alike | 1 | Partially Supported | Minor | High |
| D-01 | LIR3 and LIR4 definitions | 1 | Contradicted | Minor | High |
| D-02 | SR2 of MgGa2O4 | 2 | Supported | none | Medium |
| D-03 | Host trend for SR2 | 1 | Supported | none | High |
| D-04 | LIR3 shapes | 1 | Supported | none | High |
| D-05 | Dual-ion sensitivity near 2 %/K | 2 | Partially Supported | Major | Medium |
| D-06 | Ni-only sensitivity 2.5 %/K | 2 | Partially Supported | Major | Medium |
| D-07 | Complementary ranges | 1 | Supported | none | High |
| E-01 | Origin of non-exponential decay | 2 | Unsupported | Minor | Medium |
| E-02 | Largest absolute lifetime sensitivities | 1 | Contradicted | Minor | High |
| E-03 | Zn shifts the SA maximum | 1 | Supported | none | Medium |
| E-04 | Mg favours relative sensitivity | 1 | Supported | none | Medium |
| E-05 | Lifetime sensitivity 1.44 %/K | 2 | Supported | none | Medium |
| E-06 | Still rising at the scan limit | 1 | Supported | none | High |
| F-01 | Dependence on host and readout | 1 | Supported | none | High |
| F-02 | Rational design of thermometers | 2 | Partially Supported | Major | Medium |
| F-03 | Size alone is not enough | 1 | Supported | none | High |
| F-04 | Limited prior systematic work | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basavaraju et al., PCCP 17, 10993 (2015), read as arXiv:1503.07979v1 | full text | confirmed |
| C-002 | Basavaraju et al., PCCP 17, 1790 (2015), read as arXiv:1412.8310v1 | full text | confirmed |
| C-003 | Szymczak and Marciniak, Mater. Horiz. (2026), read as arXiv:2603.02778v1 | full text | confirmed |
| C-004 | Fang et al., Dalton Trans. (2024) | abstract | confirmed |
| C-005 | Zhang et al., ACS Appl. Mater. Interfaces (2024) | abstract | confirmed |
| C-006 | Chen et al., Adv. Opt. Mater. (2025) | abstract | confirmed |
| C-007 | Miao et al., ACS Appl. Mater. Interfaces (2023) | abstract | confirmed |
| C-008 | Chen et al., Dalton Trans. (2024) | abstract | confirmed |
| C-009 | van Swieten et al., ACS Appl. Nano Mater. (2021) | full text | confirmed |
| C-010 | Ueda et al., Opt. Mater. (2018) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information (Figs. S1-S5) was not available; all emission spectra and decay curves of the other hosts were not inspected.
- Values from plots were read by eye from 350-400 dpi crops.
- Ref 7 was not read; refs 13, 15, 25 and the two uncited benchmarks were read as abstracts only; refs 12, 22 and 27 as preprints.
- The other references were checked as records only, not for content.
- No search for further competing thermometers beyond a few queries; the comparison is not exhaustive.
- Checklist-card benchmark sources were not opened in this run; no finding rests on them.
