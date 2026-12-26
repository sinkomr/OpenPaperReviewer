# Review of "Polymer Dynamics in Low-cis Polybutadiene Probed by Diamagnetic Muon Spin Relaxation: Molecular Weight Dependence"

| | |
|---|---|
| Paper | arXiv:2612.16162v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses diamagnetic muon spin relaxation on four low-cis polybutadienes (Mn 0.45k to 3.3M) and reports a wider static linewidth, a higher narrowing temperature T* and more Johari–Goldstein (JG) motion in short chains, explained by denser local packing. The raw data do show that the 0.45k sample begins to narrow at a much higher temperature than the others although its Tg is the lowest, and that the 3.3M sample has the smallest low-temperature width. The packing explanation, the barrier mechanism and the multiple-mode picture are not established. The most important reasons are that the linewidth alone cannot fix packing (and the 32.5k entangled sample is as wide as the oligomer), and that the printed parameters for νeff(T) do not reproduce the plotted fits or data.

**In plain language.** Muons stuck to a rubber-like polymer act as tiny magnetic sensors. They show that very short chains start moving, as seen by this probe, at a higher temperature than long ones. The paper's explanation, that short chains pack more tightly, is not shown by these measurements. Some numbers from the model fits do not match the paper's own graphs.

## 2. What the paper establishes

- The diamagnetic yield at room temperature is the same for the four samples (A-01), consistent with the radical fraction reported earlier (A-02).
- T* is markedly higher for 0.45k than for 3.3M, opposite to the Tg order; this is visible in the raw Λeff points (D-01). The quoted empirical fits for Tg and T* against Mn reproduce the four points (D-03, D-04).
- Narrower statements also stand: the 3.3M sample has a smaller width near 90 K than the others (from C-01); all four samples show low-temperature νeff (from E-01); short chains have larger νeff at about 150–200 K (from E-03).
- Methods done well: a longitudinal-field series with a transverse-field cross-check, a stated background, a composition and Tg table, and equations and parameter table explicit enough to be tested.

## 3. Main problems

### 3.1 Critical

#### I-1: Denser packing and a higher barrier are not shown (C-02, D-05, C-03, C-04)

The only evidence for packing is the low-temperature width. The explanation offered (entangled chains leave voids, unentangled ones pack tightly) predicts a narrow line for the 32.5k sample, which is about 16 times Me; it has 0.76±0.09 MHz, against 0.80 for 0.45k (Fig. 4a). The 0.83 distance ratio assumes uniform compression, which would mean about 1.75 times the density, and ignores the quadrature subtraction the paper itself states (0.81 with it). The paper's own chain-end free-volume argument lowers, not raises, the density of short chains. The quoted intra-chain width (0.196 MHz) is below the value this review calculates for the single proton geminal to Mu (about 0.30 μs⁻¹ at 1.78 Å), so the share of inter-chain field is open. The fitted activation energies do not rise consistently with shorter chains; the higher-mode energies of 0.45k are lower than those of 3.3M. What would resolve it: density and structure-factor data, second-moment sums on modelled melts, and independent barrier measurements.

### 3.2 Major

#### I-2: Only a stronger higher-energy response is shown, not multiple cooperative JG modes (E-04)

Table III gives two higher modes to the longest chain and two to the shortest (the latter 0.44±0.55 and 0.44±0.39 MHz), and one each to the others, so the count does not favour short chains. What the fits do show is a larger higher-energy amplitude in the short chains (Sec. V), which is the narrower statement in E-03. Nothing measured bears on cooperativity. A model comparison on denser data would resolve the number of modes.

#### I-3: The νeff parameters do not reproduce the fits, so the E-process description is unsupported (E-02, E-01, E-07)

With Eqs. 6, 7 and 10 and the lower rows of Table III, the low-temperature (m = 0) term is below 0.001 MHz, where the curves and data show 0.25–0.4 MHz. The upper rows do reproduce the Λeff curves, so the method of checking works. E0 (0.05–0.08 eV) is also about half the 0.118 eV that defines the E process. A broad low-temperature signal is present; its energy, distribution width and chain-length independence are not established. This may be a transcription error or an unstated fit form; releasing the fitted function would settle it.

#### I-4: Process weights and model validity (B-02, B-03, E-05, E-03)

The effective-parameter relations were simulation-tested in the cited preprint for one Gaussian mode; its supplement applies them to one Lorentzian ion dataset, and no multi-mode test was found. The E/JG split is assumed. A refit of the digitized Λeff points shows ΦE is undetermined for three of four samples. Larger νeff in short chains at 150–200 K is seen, but the JG weights near 1 are not.

#### I-5: The linewidth trend with Mn rests on one sample (C-01, C-06)

The widths are 0.80, 0.60, 0.76 and 0.47 MHz from short to long, not monotonic. Without 3.3M the fitted exponent is 0.005±0.05. There are no data below 90 K, and microstructure, supplier and sample state vary along the series.

#### I-6: Lost diamagnetic signal in the transition region (A-05)

Up to about 60 % of the diamagnetic asymmetry disappears between 125 and 200 K, where T* and the νeff structure are extracted. The explanation given is not tested.

#### I-7: Capability claim (F-01)

The data show that diamagnetic μSR is sensitive to chain length. They do not show unique resolution of spatial and temporal correlations.

## 4. Minor and cosmetic points

- ΦE = 0.42 against ΦJG = 0.58 is not E dominance (E-06).
- The 3.3M width is extrapolated from one 90 K point; Fig. 4a gives 0.47, the text 0.45 (C-05).
- Only the 0.45k point resolves the T*–Tg anticorrelation (D-02); the meaning given to T*∞ is untested (D-07); "cage" character is not measured (D-06).
- One fit is shown, without χ² (B-01); no analysis without the EA term is compared (B-04); the high-cis contrast compares different analyses (E-08).
- θ arithmetic is right; the polystyrene value is unsourced (C-07).
- Mu⁺ DFT and the cis/trans equivalence are not shown (A-03, A-04); the novelty statement was not checked (F-02).
- Outside the claim list: PM3 and PM7 are both named for geometries; EJG ranges differ between p.5 and p.7; Fig. 5 omits the Ed term of Eq. 10; the time unit in Eq. 5 is not stated.

## 6. References

Ref. [6] (arXiv version) supports the E energy and yields; a Mu⁺ calculation was not found in its main text, and it does not test for an energy distribution. Ref. [9] supports the single-mode form of the model (simulation-tested for a Gaussian line shape), not the multi-mode extension. Ref. [3] was read as an abstract, which gives no energy. Every source in Appendix B was opened. The record notices for refs. [14] and [21] (C-008, C-009) come from registry records only and are unverified. A study a reader would expect, Arbe et al., Phys. Rev. E 54, 3853 (1996), attributes the β relaxation of 1,4-polybutadiene mainly to intrachain motion (abstract). Refs. [14] and [21] carry a corrigendum and an erratum (C-008, C-009, texts not read); both are background citations here. Other references were checked as records only, and refs. 1 and 24 were not checked.

## 7. Methods

Samples vary in more than Mn. The raw measurement design is reasonable, but goodness of fit and facility per data set are missing. The model fits are the weakest part: unvalidated form, no uncertainties on weights and barriers, and lower-row parameters that do not regenerate the curves. Thermal-analysis fits are arithmetically sound, without DSC conditions. No data or code statement.

## 8. What would settle the open questions

1. The fitted νeff function and parameters that regenerate Fig. 3c, with covariances (smallest set, with item 2, for the Critical and leading Major points).
2. Density, X-ray or neutron structure factor and a second-moment calculation for these samples.
3. Λeff down to 20–50 K and intermediate Mn samples of matched microstructure.
4. TF asymmetry against temperature, or refits with Ad fixed.
5. Dielectric β-relaxation data on the same four samples.
6. Simulation test of the Lorentzian multi-mode approximation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Λ increases with decreasing Mn | established in part |
| C-02: direct evidence of denser local packing | not established |
| D-01: T* rises from 100 to 150 K, opposite to Tg | established |
| D-05: densification raises the barrier | not established |
| E-01: broad E mode at all Mn | established in part |
| E-03: JG-type response enhanced in short chains | established in part |
| E-04: multiple cooperative modes, mainly short chains | established in part |
| F-01: unique capability of μSR | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Diamagnetic yield independent of sample | 1 | Supported | none | High |
| A-02 | Yields in high-cis PB | 1 | Supported | none | Medium |
| A-03 | DFT: stable C–Mu bond | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Same structure for Mu+ in cis and trans | 2 | Cannot Evaluate | Minor | Medium |
| A-05 | Cause of Ad dip | 2 | Unsupported | Major | Medium |
| B-01 | LKT reproduces spectra | 1 | Partially Supported | Minor | High |
| B-02 | Effective-parameter model | 2 | Partially Supported | Major | High |
| B-03 | E/JG assignment rule | 2 | Unsupported | Major | Medium |
| B-04 | EA term essential | 2 | Unsupported | Minor | Medium |
| C-01 | Λ rises as Mn falls | 2 | Partially Supported | Major | High |
| C-02 | Denser packing | 3 | Unsupported | Critical | High |
| C-03 | Distance ratio 0.83 | 3 | Unsupported | Major | High |
| C-04 | Λ exceeds intra-chain value | 2 | Unsupported | Major | Medium |
| C-05 | Endpoint widths | 2 | Partially Supported | Minor | High |
| C-06 | Power law β=0.07 | 2 | Partially Supported | Major | High |
| C-07 | Excess free volume | 2 | Partially Supported | Minor | Medium |
| D-01 | T* opposite to Tg | 2 | Supported | none | High |
| D-02 | Anticorrelation below 33k | 2 | Partially Supported | Minor | High |
| D-03 | Tg Fox–Flory fit | 1 | Supported | none | Medium |
| D-04 | T* fit | 1 | Supported | none | High |
| D-05 | Densification raises barrier | 3 | Unsupported | Critical | High |
| D-06 | T* as local barrier | 2 | Partially Supported | Minor | Medium |
| D-07 | Meaning of T*∞ | 2 | Unsupported | Minor | Medium |
| E-01 | Broad E mode at all Mn | 2 | Partially Supported | Major | High |
| E-02 | Table III reproduces fits | 1 | Contradicted | Major | High |
| E-03 | JG enhanced in short chains | 2 | Partially Supported | Major | Medium |
| E-04 | Multiple cooperative modes | 3 | Partially Supported | Major | Medium |
| E-05 | ΦJG near 1 | 2 | Unsupported | Major | Medium |
| E-06 | E dominates in 3.3M | 2 | Contradicted | Minor | High |
| E-07 | E intrinsic, chain independent | 2 | Unsupported | Major | Medium |
| E-08 | Distribution from amorphous structure | 2 | Unsupported | Minor | High |
| F-01 | Unique capability | 2 | Partially Supported | Major | Medium |
| F-02 | EA absent in earlier studies | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takeshita et al., arXiv:2506.05665v2 | full_text | confirmed |
| C-002 | Kadono, arXiv:2610.16006v3 | full_text | confirmed |
| C-003 | Arbe et al., PRE 54, 3853 (1996) | abstract | confirmed |
| C-004 | Kanaya et al., JCP 140, 144906 (2014) | abstract | confirmed |
| C-006 | Hayano et al., PRB 20, 850 (1979) | abstract | confirmed |
| C-007 | Van Vleck, Phys. Rev. 74, 1168 (1948) | abstract | confirmed |
| C-008 | Mashita et al., corrigendum, Polymer 341, 129357 (2025) | metadata | unverified |
| C-009 | Hiraishi et al., erratum to J. Appl. Phys. 132, 105701 (2025) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists with the preprint; items "not shown" are unavailable.
- The supplemental material of ref. [6] was not read.
- The data are not public; Fig. 3 values were read from the figure, so refits and χ² are approximate.
- The reconstruction of Fig. 3c assumes the equations and νm0 as printed.
- Refs. [1], [2], [4], [5], [7], [8], [10]–[29] were not read, except record checks (refs. 1 and 24 not checked); Me, Fox–Flory and Simha–Boyer values were not verified at source. C-02 uses the paper's own Me.
- The geminal-proton estimate assumes r(H–Mu) 1.75–1.80 Å and the paper's equating of Λ with the Gaussian Δ.
