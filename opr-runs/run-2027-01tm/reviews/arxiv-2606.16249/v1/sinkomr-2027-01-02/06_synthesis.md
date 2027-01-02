# Review of "Multiband transport hierarchy and large Nernst effect in EuAuBi: Establishing a Nernst scaling for asymmetric multiband systems"

| | |
|---|---|
| Paper | arXiv:2606.16249, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity, Hall, Seebeck and Nernst measurements on EuAuBi, reads them as a dilute, very mobile electron pocket beside a dense hole pocket, and proposes that the Nernst coefficient follows ν/T ∝ µe/EF,tot. The measurements show a real and striking effect: a Hall step and a sharp low-field Nernst peak whose position follows the Hall electron mobility up to about 100 K. The proposed scaling is not established, and the paper's own data are against it: the measured ν/T stays flat where µe falls by more than half (6-52 K) and drops about 35 times where µe falls 3 times (102.6-302.6 K); the values are only of comparable magnitude to the proposed expression. Fig. 3e shows five low-temperature points, which do not follow the slope of the line, and its comparison points using EF,e are displaced by three to four decades more than the change of energy scale allows. The statement that the electron pocket governs the Nernst effect entirely also fails at high temperature and high field, although it holds for the low-field peak below about 100 K.

**In plain language.** The authors measured how a crystal produces a sideways voltage when heated in a magnetic field. The signal is interesting and fairly large. Their proposed formula gives numbers of roughly the right size, but the measurements do not rise and fall as it says they should, and one comparison graph places points far from where they belong. The idea that a small group of very mobile electrons explains the low-field part below about 100 K remains reasonable.

## 2. What the paper establishes

- A metallic resistivity (B-01), magnetic order near 4 K (A-03) and a polar hexagonal structure (A-01).
- The Hall resistivity changes slope from electron-like to hole-like with field (C-01), and holes carry nearly all the longitudinal current (B-02).
- The Seebeck coefficient changes sign near 30 K (B-04).
- A low-field Nernst peak that follows the electron-like Hall mobility below about 100 K (D-05, in this narrower form).
- A Nernst signal of about 5 µV/K at 1 T and 202.6 K (D-02), comparable in size with anomalous Nernst values in two magnetic semimetals (D-04).
- The two-band low-field Nernst expression is algebraically correct within Boltzmann theory (E-01).
- Fits at every temperature are shown in the supplement, which is good practice and allows them to be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed scaling does not follow from the data (E-05, E-06, E-07, E-09, E-10)

From the low-field fits of Fig. S3, ν/T is 0.79, 0.68, 0.79, 0.81, 0.75, 0.31, 0.11, 0.047 and 0.009 µV K^-2 T^-1 at 6 to 302.6 K, against µe = 11, 7.8, 8.0, 6.6, 4.9, 3.0, 2.7, 2.0 and 1.0 T^-1 (Fig. 2f). Since EF,tot is one constant, the relation requires ν/T proportional to µe, and it is not. The reply open to the paper is that Eq. (5) is approximate: measured over 283 µe/EF,tot (0.6 eV) ranges from 0.22 to 3.8, and Fig. 3e's five stars, at positions matching 6-52 K, lie 1.1-3 times above the line. That is agreement in magnitude for a chosen energy scale, not a scaling: the stars do not rise with µe, and the ratio changes 17-fold with temperature. The temperatures above 52 K are not plotted and the definition of ν is not given. The open stars (EF,e) sit 3e4 to 1.7e5 times to the right of the filled ones, while the energy ratio is 20-30; correctly placed they would miss the line by about one decade, not five. The claimed generality (E-09) and design principle (E-10) rest on this. What would resolve it: a complete Fig. 3e with uncertainties, on crystals of different mobility, and preferably other materials.

![Redrawn Nernst data against the paper's own model and scaling](figures/nernst_checks.png)

*What to look at: (a) measured |Sxy| (dots) far above the electron-pocket term (lines) at high field; (b) measured ν/T (black) does not follow 283 µe/EF,tot (green). Redrawn by this review from the vector data and fit parameters of Figs. 2f, 3b, 3d and S3 of Quan et al., arXiv:2606.16249v1; model curves and the scaling line computed by this review.*

#### I-2: The stated origin of the scaling is not established (E-02, E-03, E-04)

The derivation replaces σe/σh by EF,e/EF,tot. From the paper's fits σe/σh is 0.008-0.042 and changes by a factor of 5 with temperature; EF,e/EF,tot is a constant 0.033-0.05. A conductivity ratio contains mobilities set by scattering, and no argument ties it to Fermi energies. EF,e = 20-30 meV is of the order of the calculated band depth near A (Fig. 1b), but for the fitted ne = 1e16 cm^-3 it needs a mass near 0.007 me. EF,tot = 0.6 eV uses γ = 0.51 mJ mol^-1 K^-2 attributed to Ref. [16]; the preprint of that work computes 0.47-1.17 from DFT and reports no measured value [C-001], and a Pb-flux study fits 0.1 [C-002]. Quantum oscillations and specific heat on the measured crystals would settle the inputs; samples of different disorder would test the ratio.

### 3.2 Major

#### I-3: The electron pocket accounts for only part of the Nernst signal (D-05, D-06, D-08)

With the paper's own Se and µe the electron term is about 0.36 µV/K at 9 T at 102.6-302.6 K; the measured values are 0.74, 2.3, 4.2 and 6.9 µV/K. At 202.6 K and 1 T it gives 2.5 of 5.3 µV/K. At 302.6 K there is no peak at all. The peak field departs from 1/µe above 150 K. The hole term, linear in this range, does not have the shape of the excess either. The agreement of |Smax| with -Se follows from the fitting (D-08, a minor point by itself), and above 150 K |Smax| is only the value at 0.5 T. What stands is that the low-field peak below about 100 K follows the electron mobility (Fig. S3; summary, p. 5). A full-range multi-carrier fit consistent with σxx and σxy would resolve the rest.

#### I-4: Carrier parameters are not consistent with the raw transport data (C-02)

The fitted values give ρxx 1.6-1.8 times the measured one and nh 1.5-2 times the high-field Hall value, and the plotted σxy is 4-7 times below ρyx/ρxx² with zero-field ρxx. Two carrier populations of very different mobility are indicated; their densities are not secure. A secondary conducting phase as the source of the minority carriers is not excluded (hypothesis; see section 7). ρxx(B), a joint fit and a phase analysis would settle it.

#### I-5: The Seebeck assignment is asserted (B-05)

No decomposition is shown. At 6-11 K the Nernst-fit amplitude matches Sxx, which is some support; at 52-103 K the same assignment needs hole thermopowers of +6 and +11 µV/K, nearly three times a degenerate estimate. Drag and magnetic scattering are not considered.

#### I-6: A semiclassical origin is plausible but not shown (D-09)

The sharp low-field peak below 100 K looks like an ordinary Nernst effect of mobile carriers. The argument actually offered (the scaling) fails, the high-field signal is unexplained, and no magnetisation-scaled term is tested.

## 4. Minor and cosmetic points

- Superconductivity is shown only by resistivity; later preprints attribute it to Au2Bi or flux inclusions (A-04).
- EDS shows ~49 at% oxygen and Eu:Au:Bi ≈ 0.99:0.91:1.10; neither is discussed; "Tab. S2" does not exist (A-05).
- "Very low carrier density" of the calculated pocket is not quantified (A-02).
- nh µh ∼ 1e22 and ne µe ∼ 1e20 understate the plotted values (B-03); "nearly five orders" is 4.3-5.0 (C-03).
- No low-field peak at 302.6 K (D-01); the 202.6 K peak is about 6 µV/K near 2 T, not 5 near 1 T (D-03).
- |Smax| tracking -Se is not an independent test (D-08).
- The EF,e points of Fig. 3e are misplaced, although the stated deviation survives a replot (E-07).
- The one-parameter fits are visibly poor above 150 K, and the Fig. 3c legend is swapped (D-07).
- The single-band relation is an order-of-magnitude, low-temperature estimate, not a rigorous law (E-08).
- Fig. 2e axis unit wrong; σyx/σxy labels inconsistent; ne at 302.6 K given as 4.9e16 and plotted at 6.0e16.
- No thermoelectric setup is described; data are available only on request.

## 5. Concerns raised at intake

None (standard review; the intake question was not asked because the run is automated).

## 6. References

Ref. [23] supports its use; [22], [18] and [14] support theirs in part; [17] supports the phase-diagram use, and its Hall data (another field geometry) show holes only, n ≈ 6.1e20 cm^-3. Ref. [16] supports superconductivity; its preprint does not contain the γ = 0.51 attributed to it. The paper does not cite arXiv:2604.25365, which disputes the superconductivity. All sources were read as arXiv versions.

## 7. Methods

Sample purity is not established (no XRD, unexplained EDS); a conducting inclusion such as residual Bi could imitate a dilute high-mobility pocket (hypothesis, falsified if phase-pure crystals show the same features). The Hall fit is not checked against σxx. The thermoelectric measurement is not described. Fit ranges and the points of Fig. 3e are selective or unexplained. No quantity has an uncertainty. The two-band algebra is sound, and showing all fits is a strength.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) Fig. 3e with every temperature, the definition of ν, consistent units and uncertainties; (2) measured EF,e, γ and EF,tot; (3) ν/T at low temperature on crystals of different mobility.

Then: full-field fits of Sxy, σxx and σxy with one set of carriers; ρxx(B); XRD and repeat crystals including Pb-flux; a description of the thermoelectric setup; a test for a magnetisation-scaled Nernst term.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: holes dominate ρxx | established |
| C-01: Hall crossover with field | established |
| C-02: densities of the two pockets | established in part |
| B-05: Seebeck hierarchy | established in part |
| D-02: ∼5 µV/K near 1 T at 202 K | established |
| D-05: Nernst governed entirely by electrons | established in part |
| D-09: semiclassical, not Berry curvature | established in part |
| E-02: compensation as origin | not established |
| E-05: ν/T ∝ µe/EF,tot | contradicted |
| E-09: scaling for asymmetric multiband systems | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Polar hexagonal structure | 1 | Supported | none | High |
| A-02 | Small electron pocket near A in band calculations | 1 | Partially Supported | Minor | Medium |
| A-03 | Antiferromagnetic order near 4 K | 1 | Supported | none | High |
| A-04 | Superconductivity below 2.1 K | 1 | Partially Supported | Minor | Medium |
| A-05 | Composition by EDS | 1 | Partially Supported | Minor | High |
| B-01 | Metallic resistivity | 1 | Supported | none | High |
| B-02 | Holes dominate longitudinal conduction | 1 | Supported | none | Medium |
| B-03 | Values of nµ | 1 | Partially Supported | Minor | High |
| B-04 | Shape of the Seebeck coefficient | 1 | Supported | none | Medium |
| B-05 | Which pocket sets the Seebeck coefficient | 2 | Partially Supported | Major | Medium |
| C-01 | Hall crossover with field | 1 | Supported | none | High |
| C-02 | Two carrier populations and their densities | 2 | Partially Supported | Major | Medium |
| C-03 | Density and mobility contrast over temperature | 1 | Partially Supported | Minor | High |
| D-01 | Low-field peak | 1 | Partially Supported | Minor | High |
| D-02 | Signal of about 5 µV/K at 202 K | 2 | Supported | none | Medium |
| D-03 | Position of the 202.6 K peak | 1 | Contradicted | Minor | High |
| D-04 | Comparable with anomalous Nernst values | 1 | Supported | none | Medium |
| D-05 | Nernst effect attributed entirely to the electron pocket | 2 | Partially Supported | Major | High |
| D-06 | Peak at µeB ∼ 1 | 2 | Partially Supported | Major | High |
| D-07 | One-parameter low-field fit | 2 | Partially Supported | Minor | High |
| D-08 | |Smax| tracking −Se | 2 | Unsupported | Minor | High |
| D-09 | Semiclassical rather than Berry-curvature origin | 2 | Partially Supported | Major | Medium |
| E-01 | Two-band low-field Nernst formula | 1 | Supported | none | High |
| E-02 | Compensation of conductivity and Fermi-energy ratios | 3 | Unsupported | Critical | High |
| E-03 | Electron pocket Fermi energy | 2 | Partially Supported | Major | Medium |
| E-04 | Hole Fermi energy from γ | 2 | Partially Supported | Major | Medium |
| E-05 | The scaling ν/T ∝ µe/EF,tot | 3 | Contradicted | Critical | Medium |
| E-06 | Collapse with EF,tot | 3 | Partially Supported | Major | Medium |
| E-07 | Deviation with EF,e | 2 | Partially Supported | Minor | High |
| E-08 | Single-band scaling "derived rigorously" | 1 | Partially Supported | Minor | Medium |
| E-09 | A scaling for asymmetric multiband systems | 3 | Unsupported | Critical | High |
| E-10 | Design principle | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi et al., arXiv:2212.00925 (preprint of Ref. 16) | full_text | confirmed |
| C-002 | Lipika et al., arXiv:2604.25365 | full_text | confirmed |
| C-003 | Lipika et al., arXiv:2601.17475 (preprint of Ref. 17) | full_text | confirmed |
| C-004 | Behnia and Aubin, arXiv:1601.06647 (Ref. 14) | full_text | confirmed |
| C-005 | Chi and Xu, arXiv:2312.01922 (Ref. 18) | full_text | confirmed |
| C-006 | Ding et al., arXiv:1907.05565 (Ref. 22) | full_text | confirmed |
| C-007 | Sakai et al., arXiv:1807.04761 (Ref. 23) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of Refs. [14], [16], [17], [18], [22], [23] were not opened; the γ finding rests on the preprint of Ref. [16].
- Refs. [13], [19], [20], [28], [29] were not read; no finding rests on them.
- The depth of the calculated band near A (Fig. 1b) was read by eye.
- How ν was obtained for Fig. 3e is not stated; the temperatures of its stars were inferred from their positions.
- Plotted values were taken from the vector paths of the figures; they are the plotted points, not raw data. Fit parameters are as printed or plotted.
- ρxx values were read by eye from Fig. 1c (about ±3 µΩcm).
- The field direction and thermoelectric setup are not stated, so geometry-dependent comparisons with other work are limited.
- The secondary-phase explanation is a hypothesis with no direct evidence either way.
