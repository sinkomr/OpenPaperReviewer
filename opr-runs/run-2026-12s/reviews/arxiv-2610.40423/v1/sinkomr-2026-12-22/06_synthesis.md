# Review of "Electric field control of anisotropic spin traffic between spin-filtering and magnon-scattering in a layered antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2610.40423v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary information was not available, so claims that rest on it are not judged.

## 1. Summary

The paper reports magnetoresistance in a dual-gated 30 nm CrSBr channel with current along two crystal axes, and models it with DFT, a magnon-scattering calculation and a resistor ladder. The measurements show a large, gate-reversible magnetoresistance. The stronger conclusions do not all follow. The calculated temperature dependence does not quantitatively match the measured disappearance of positive magnetoresistance by 40 K, and magnon-gap closing is not shown to be its origin, particularly above saturation where it is measured. The claim that displacement field rather than doping governs the effect holds only in part: the paper's own map also shows sign reversal with density, and its line cuts and gate traces disagree with other panels.

**In plain language.** The researchers built a tiny transistor from a layered magnetic crystal and showed that two electrodes above and below it can flip how its electrical resistance responds to a magnet. That effect is visible in the data. The explanations offered for why it happens are only partly tested, and some plots disagree with each other.

## 2. What the paper establishes

- A two-gate CrSBr device (A-01) with anisotropic magnetoresistance: positive for current along a with field along a or c, negative for field along b (B-01, B-02), and a larger negative value for current along b (B-04).
- Positive magnetoresistance disappears near 40 K (M-01); the higher-temperature negative part fits spin-disorder scattering (M-03).
- Gate voltages reverse the sign of the magnetoresistance (D-01, D-09, D-14); the bottom gate dominates resistance at zero field (D-05).
- The DFT band anisotropy and layer splitting are reasonable model results (E-01, E-02); the magnon calculation gives superimposed curves for both directions (M-09) and Eq. (3) has the stated shape (F-01).
- The outlook and the CrPS4 precedent are sound (G-01, G-05).

The two-gate resistance maps and the set of traces over three field directions are a useful dataset.

## 3. Main problems

### 3.1 Critical

#### I-1: The magnon calculation does not account for the measured positive magnetoresistance (M-04, M-05, M-06, M-07)

Fig. 2c, the only calculated temperature dependence, stays above 200% to 175 K and falls by a quarter to a third by 40 K, while the measured MRRa,c falls from above +30% to zero (Fig. 2a); it is a magnon-only quantity, so it shows the direction of the trend and no more. The field calculation stops at 2 T. Using the resonance fields of [C-004] and its equation of motion, solved by this review for the saturated state, the softest mode at 3 T for H∥a is about 0.28 meV against 0.10 meV at zero field, so a gap-controlled mechanism would not by itself give the flat positive value measured at 3 T (this step is an estimate by the review; Medium confidence). A published defect-ordering explanation of the same low-temperature positive magnetoresistance [C-002] is not tested. The model may still describe part of the effect below saturation. To resolve: calculate MRR(H,T) to 3 T and overlay it on data; measure to 9 T and vary defect density.

### 3.2 Major

#### I-2: The D-versus-doping comparison is not secure (A-02, D-04, D-06, D-12, D-13)

In Fig. 4b, at D ≈ −0.28 V/nm the value goes from about +24% to −6% between n = −3 and +3 ×10^12 cm^-2, so density also reverses the sign. The n cut of Fig. 4c reads +34% at n = +6 ×10^12 cm^-2 where the map reads about zero. At the gate voltages where the Fig. 3b sweeps cross zero, the Fig. 4b map reads about +18 and +26%. The plotted axes give the top gate about 8% of its geometric weight in n. The proposed reason, that spin filtering stops charge accumulating at the top surface, is not shown. D is still the larger lever within the measured window. To resolve: state formulas and capacitances, measure density, and sweep D at fixed n.

#### I-3: Panels at nominally equal settings disagree (D-03)

Fig. 3a and 3b differ by up to about 18 points at the same gate voltages, and MRRa,c near zero displacement field ranges from 18 to 35% across Figs. 1b, 3a, 3b, 4a, 4c and 6b. The Fig. 4b map disagrees further: at VTG = +1 V it reads about +7% where Fig. 3b reads −32%, and near D = −0.75 V/nm, n = 2×10^12 cm^-2 about −17% where Fig. 4a reads −53%. Trends agree (D-03); amplitudes and crossing voltages do not. No sweep history or repeat is given.

#### I-4: The interlayer-confinement explanation is not demonstrated (E-03, E-04, E-05)

The band calculation is for six undoped layers in a uniform field; the channel has about 38 layers [C-001] and carries enough charge to screen the field. The in-plane current direction does not select which momentum states cross between layers. Negative magnetoresistance from interlayer spin filtering is well supported [C-006, C-002]; the intralayer origin of the positive part and the split between them rest on a fit.

#### I-5: The circuit model is sufficient at best, not diagnostic (F-04, F-05, F-06)

Parameters are refitted at each D, ten layers stand for about 38, and the current-along-b fits are only in the missing supplement. No layer current is measured and no competing model is tried.

#### I-6: Claims that rest only on missing material or are not shown (D-11, M-11, G-02)

The second definition of n and the sign-reproducing ladder calculation are only in the supplement. No calculation shows that the model captures the earlier thickness-dependent data.

## 4. Minor and cosmetic points

- Zero crossings in Fig. 3b are near +0.3 and −45 V, not +0.5 and −55 V (D-02).
- At D = +1.2 the H∥a value is about 50%, not 60% (D-08).
- The monolayer Curie temperature is 146 K, not 160 K [C-001] (M-02).
- Fig. 6c intralayer value at D = −0.7 is about 42%, not below 40% (F-03).
- Current along b shows low-field positive excursions, so "exclusively negative" holds only at high field (B-03).
- D ordering is not monotonic for H∥a (D-07); the fit differs by about 10 points in places (F-02).
- Side contacts are not what [C-003] describes (G-04); [19] does not report magnetoresistance.
- Easy-axis explanation lacks a shown calculation (M-08); consistency with [21] is asserted (G-03).
- Supplement-only items: SQUID data, memory-effect repeats, b-axis D dependence, 19-fold anisotropy (A-03, B-05, D-10, M-10).
- Eq. (6) defines a fraction while percentages are plotted.

## 6. References

[14] and [10] support their use. [18] and [16] support it in part. [19] does not support the magnetoresistance statement it is grouped under. [4] gives a different temperature from the one stated. [21], [27] were read only as abstracts and could not settle their use; [30] abstract supports its use.

## 7. Methods

Sound: two-gate mapping, three field orientations, two current directions, both sweep directions, DFT and spin-wave workflow described. Gaps: dual-gate formulas and capacitances absent from the text; probe configuration, bias and contact geometry unstated; one channel without repeats; magnon calculation not compared over the measured range; circuit fit without uncertainties; data on request.

## 8. What would settle the open questions

1. (Smallest set for I-1) Magnon MRR(H,T) to 3 T overlaid on data, and measurements to 9 T.
2. State D and n formulas and capacitances; regenerate Fig. 4b,c from one array; repeat Fig. 3 traces with sweep history.
3. Four-probe measurements with matched contacts on both axes.
4. A thickness series, and samples of differing defect density.
5. Self-consistent electrostatics for the real thickness; held-out test of the circuit model.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Independent control of n and D | established in part |
| B-01: Anisotropy for I along a | established |
| M-05: Calculated magnetic-field dependence | established in part |
| M-06: Calculated temperature and anisotropy dependence | established in part |
| M-07: Magnon gap as the origin of PMR | not established |
| D-12: D rather than doping governs MRR | established in part |
| D-14: D as a control parameter | established |
| E-05: Mechanism assignment and quantification | established in part |
| F-05: One model for both current directions | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device | 1 | Supported | none | High |
| A-02 | Independent control of n and D | 2 | Partially Supported | Major | Medium |
| A-03 | SQUID and Raman quality | 1 | Cannot Evaluate | Minor | High |
| B-01 | Anisotropy for I along a | 2 | Supported | none | High |
| B-02 | NMR for H along b | 1 | Supported | none | High |
| B-03 | I along b | 2 | Partially Supported | Minor | High |
| B-04 | NMR larger along b | 1 | Supported | none | High |
| B-05 | Memory effect | 2 | Cannot Evaluate | Minor | High |
| M-01 | PMR below 40 K | 1 | Supported | none | High |
| M-02 | 160 K as monolayer Curie temperature | 1 | Contradicted | Minor | High |
| M-03 | High-temperature NMR origin | 1 | Supported | none | Medium |
| M-04 | Field closes the gap and adds magnons | 2 | Partially Supported | Major | Medium |
| M-05 | Calculated magnetic-field dependence | 2 | Partially Supported | Major | Medium |
| M-06 | Calculated temperature and anisotropy dependence | 2 | Partially Supported | Major | Medium |
| M-07 | Magnon gap as the origin of PMR | 3 | Unsupported | Critical | Medium |
| M-08 | No PMR along easy axis explained | 2 | Partially Supported | Minor | Medium |
| M-09 | Calculated MRR independent of current direction | 1 | Supported | none | High |
| M-10 | 19-fold resistivity anisotropy | 2 | Cannot Evaluate | Minor | High |
| M-11 | One anisotropy gives opposite signs | 2 | Cannot Evaluate | Major | High |
| D-01 | Single-gate trends | 1 | Supported | none | High |
| D-02 | Zero-crossing voltages | 1 | Contradicted | Minor | High |
| D-03 | Fig. 3b confirms the gate dependence | 2 | Partially Supported | Major | High |
| D-04 | Opposite slopes identify D | 3 | Partially Supported | Major | High |
| D-05 | Bottom gate dominates at 0 T | 1 | Supported | none | High |
| D-06 | Spin filtering blocks top-gate accumulation | 2 | Unsupported | Major | Medium |
| D-07 | D order follows MRR; n does not | 2 | Partially Supported | Minor | High |
| D-08 | PMR at maximum positive D | 1 | Contradicted | Minor | High |
| D-09 | NMR at maximum negative D | 1 | Supported | none | High |
| D-10 | No D effect for I along b | 2 | Cannot Evaluate | Minor | High |
| D-11 | Both n definitions agree | 2 | Cannot Evaluate | Major | High |
| D-12 | D rather than doping governs MRR | 3 | Partially Supported | Major | Medium |
| D-13 | Line cuts of the map | 2 | Contradicted | Major | High |
| D-14 | D as a control parameter | 2 | Supported | none | Medium |
| E-01 | Band anisotropy from DFT | 1 | Supported | none | Medium |
| E-02 | Stark staircase | 2 | Supported | none | Medium |
| E-03 | D sign and confinement for I along a | 3 | Unsupported | Major | Medium |
| E-04 | No energy penalty along b | 3 | Unsupported | Major | Medium |
| E-05 | Mechanism assignment and quantification | 2 | Partially Supported | Major | Medium |
| F-01 | Shape of Eq. (3) | 1 | Supported | none | High |
| F-02 | Fit quality | 2 | Partially Supported | Minor | High |
| F-03 | Intralayer saturation values | 1 | Contradicted | Minor | High |
| F-04 | Current distribution over layers | 2 | Partially Supported | Major | Medium |
| F-05 | One model for both current directions | 2 | Cannot Evaluate | Major | High |
| F-06 | Model success as support | 2 | Unsupported | Major | Medium |
| G-01 | CrPS4 precedent | 1 | Supported | none | High |
| G-02 | Earlier results fully captured | 2 | Unsupported | Major | High |
| G-03 | Consistency with high-doping regime | 2 | Unsupported | Minor | Medium |
| G-04 | Opposite sign in side-contact work | 1 | Partially Supported | Minor | High |
| G-05 | Multi-gate outlook | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al., doi:10.1021/acs.nanolett.1c00219 | full_text | confirmed |
| C-002 | Telford et al., doi:10.1038/s41563-022-01245-x | full_text | confirmed |
| C-003 | Wu et al., doi:10.1002/adma.202109759 | full_text | confirmed |
| C-004 | Cham et al., doi:10.1021/acs.nanolett.2c02124 | full_text | corrected |
| C-005 | Chou et al., doi:10.1103/hpmq-rnh4 | abstract | confirmed |
| C-006 | Telford et al., doi:10.1002/adma.202003240 | full_text | confirmed |
| C-007 | Yao et al., doi:10.1038/s41565-025-01872-w | full_text | confirmed |
| C-008 | LeClair et al., doi:10.1063/1.1436284 | abstract | confirmed |
| C-009 | Samanta et al., doi:10.1021/acsnano.6c03448 | abstract | confirmed |
| C-010 | Taychatanapat et al., arXiv:1009.0714 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary information (all S figures and tables) was not available.
- Raw data and calculation files were not available.
- Full text of [21], [27], [30] and the correction to [14] were not read; published versions of preprints read were not compared. References [1]–[3], [5]–[9], [11], [13], [15], [17], [20], [22]–[26], [28], [29], [31]–[44] were not opened.
- Values from plots carry about ±2 to ±4 points; colour-map readings were matched to the colour bar, and gate voltages were placed on the Fig. 4b map assuming a linear transformation with the corners of the plotted region at the gate extremes.
