# Review of "Same-spin Andreev reflections in the quantum Hall regime: the role of loss"

| | |
|---|---|
| Paper | arXiv:2607.26487v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses gate-defined spin filters to show that a graphene quantum Hall edge running along a MoRe contact returns holes in the same spin channel as the injected electrons, including at ν = 1, and that the downstream signal has exponential tails. These central observations hold, and the deposited data support them. The claim that ν = 1 and ν = 2 give nearly identical distributions does not hold as written. In the experiment the ν = 1 distribution is narrower, by 30% on the electron side in the field range shown and by up to a factor of four at higher field. In the simulation figure the ν = 1 values are multiplied by 2 in the plotting script, which neither the text nor the caption says. The single most important correction is to these two comparisons and the explanation built on them.

**In plain language.** An electron moving along the edge of a graphene sheet past a superconductor can come back out as a "hole", even with the same spin, which is only possible because many particles are lost into the superconductor. That part is well shown. The paper also says one-channel and two-channel cases look the same; its own data show they differ.

## 2. What the paper establishes

- Same-spin holes are emitted downstream, at ν = 2 and at ν = 1 (B-03, B-05, D-03, F-04).
- The lossless single-channel case forbids this at zero energy, so non-unitarity is needed, and the device is strongly lossy (D-01, D-04, D-08, A-08).
- The measured same-spin signal has close-to-exponential tails on both sides in all five field ranges; a stretched-exponential fit to the deposited data gives exponents 0.90–1.09 (C-02, C-03).
- A lossy random-matrix description accounts for this to good approximation (C-04, C-06, C-12).
- The Landauer–Büttiker conversion and the subtraction that gives the spin-down signal are consistent with two independent checks (A-03, A-04, A-05).
- The simulation output reproduces the qualitative features (E-01, E-03).
- The data and code are openly deposited (F-01), which is what made the checks here possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured ν = 1 and ν = 2 distributions are not nearly identical (D-05, D-06)

Page 5 and the conclusion say the two distributions are nearly identical. From the deposited data [C-010], the ratio of the mean positive P_eh, ν = 1 to ν = 2, is 0.70, 0.93, 0.66, 0.44 and 0.25 in the five field ranges from 1.5–1.7 T to 2.3–2.5 T; for the hole side it is 0.92, 0.83, 0.49, 0.45 and 0.46. In the range shown in Fig. 4b the electron-side ratio has a 95% interval of about 0.63–0.80. The paper's own Fig. S3 shows the narrower ν = 1 curves at 2.3–2.5 T. What holds is that both fillings give two-sided, exponential-like distributions, with similar hole-side scales at the two lowest field ranges. The explanation that one extra channel is insignificant next to many lossy channels (D-06) predicts a match that is not seen, and needs a fit at each filling and field.

![Histograms of P_eh at nu = 1 and nu = 2 in three field ranges and the ratio of their scales in five](figures/nu1_vs_nu2_by_field.png)

*What to look at: the magenta (ν = 1) curves narrow relative to the yellow (ν = 2) curves as field increases. Redrawn by this review from the data deposit of C.-C. Chen, doi:10.5281/zenodo.21436565, CC BY 4.0, using the windows and bins of FigureS3plot.m; the ratio panel is new.*

#### I-2: Simulated ν = 1 values are rescaled by 2 in Fig. 4d (E-02)

The deposited Figure4allplot.m plots the ν = 1 histogram as `plot(centers_up1*2, ...)`; the ν = 2 histograms are not rescaled [C-010]. The simulation deposit's own plotting script applies no factor [C-011]. Redrawing the stored data with the factor matches the published panel; without it ν = 1 sits well inside ν = 2. The arrays are identical to the simulation deposit's large-loss files [C-011]. From the stored values, the mean positive P_eh at ν = 1 is 0.78 (0.71–0.87) of that at ν = 2 and the mean negative is 0.46 (0.39–0.54). The statement that the simulated distributions are nearly identical is therefore not supported by the stored output. The other qualitative features of the simulation stand. Either plot the stored values, or state the factor and its physical reason.

![Fig. 4d redrawn with and without the factor of 2 on the nu = 1 axis](figures/fig4d_scaling_check.png)

*What to look at: the magenta points with (left, as published) and without (right, as stored) the factor. Redrawn by this review from doi:10.5281/zenodo.21436565, CC BY 4.0; 120 bins as in Figure4allplot.m.*

## 4. Minor and cosmetic points

- A-02: Spin-filter leakage is not measured. The test in Fig. S2 (average of the two filtered curves equals the unfiltered one) is satisfied for any symmetric leakage.
- B-06: The mirrored spin-down distribution is about 20% wider (standard deviation) than the spin-up one, not almost identical.
- C-05: Eq. (S10) is the law for a real Gaussian element; taken literally it does not give the exponential of Eq. (2).
- C-08: α_h/α_e is 0.44–0.49 with the paper's fit (95% intervals about ±0.1), but 0.31–0.60 with two other estimators of the same quantity.
- C-09: The Fig. 3 caption says α_h and α_e grow with field; both decrease.
- C-10, C-11: The attribution of spin flips to heavy-metal spin–orbit coupling, and the exclusion of an interfacial origin, are not demonstrated.
- D-10: The picture of two coupled modes is a proposal that no measurement here tests.
- D-11: The two spin channels are weakly correlated (r = 0.12, about 0.08–0.15), not strictly independent.
- E-04: The survival probabilities said to be reproduced are not given.
- E-05: The stored simulation output records a scale factor of 20 (text: 10), disorder ±2.5 t̃ (text: ±3t̃) and a spin–orbit strength of 14 meV that the paper does not state.
- A-01: "Substantial fraction" reflected is a few per cent.
- A-06: The P12 convention in the supplement's text is the reverse of the one in Eq. (S2).
- Not tied to a claim: the measurement temperature and excitation are not stated; Fig. 1c–e traces are 3-point averages; the magnon line is yellow in Fig. 4a and "white" in the text; [11] described the spin-unresolved histogram as roughly triangular, which is not discussed.
- Context to add: [41], which the paper cites, derived a two-sided exponential conductance distribution for a lossy ν = 1 system [C-002], and [8] reported negative crossed-Andreev resistance at ν = 1 [C-003].

## 6. References

Thirteen sources were read in full text (as preprints where published): [11], [27], [28], [21], [16], [39], [13], [14], [8], [26], [41] and the two data deposits. [26], [27], [28], [39], [13], [14], [16], [11] and [8] support their use, [8] as background; [21] and [41] support their use in part. The two deposits contain what they are cited for. All other references had their records checked and match; their content was not checked.

## 7. Methods

The measurement scheme is well designed and cross-checked, and the data deposit is complete enough to redo the analysis. The gaps are: no bound on filter leakage; no uncertainties or fit windows; comparisons judged by eye; undisclosed processing (smoothing, a hand-set offset, the factor of 2); simulation parameters that disagree with the stored files; and no stated temperature or excitation.

## 8. What would settle the open questions

1. Replot Fig. 4d from stored values, or justify the factor (I-2). Smallest set for the Major findings: this and item 2.
2. Tabulate α_e and α_h for ν = 1 and ν = 2 in all five field ranges with intervals (I-1), and revise the statement and its explanation.
3. Measure spin-filter cross-talk in the main device.
4. State temperature, excitation and noise floor.
5. Vary loss or the superconductor to test the roles of loss and spin–orbit coupling directly.
6. Deposit the simulation script and parameters that generate the plotted files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: minority signals prove spin-flip processes | established |
| B-05: holes in the same spin channel | established |
| C-03: exponential distribution of reflection probabilities | established |
| C-12: random matrix theory accounts for independence and shape | established |
| D-03: Andreev reflection at ν = 1 | established |
| D-04: enabled by particle loss | established |
| D-05: ν = 1 and ν = 2 nearly identical | established in part |
| F-02: non-Hermiticity matters for hybrid design | established |
| F-04: both electrons and holes in one spin-polarized channel | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reflected fraction | 1 | Partially Supported | Cosmetic | Medium |
| A-02 | Spin filters | 2 | Partially Supported | Minor | Medium |
| A-03 | Subtraction check | 1 | Supported | none | Medium |
| A-04 | Second-device check | 1 | Supported | none | High |
| A-05 | Rd to probability | 1 | Supported | none | High |
| A-06 | Index convention | 1 | Contradicted | Cosmetic | High |
| A-07 | Sign of Rd | 1 | Supported | none | High |
| A-08 | Loss | 1 | Supported | none | Medium |
| B-01 | Reproducible fluctuations | 1 | Supported | none | Medium |
| B-02 | Unpolarized signal | 1 | Supported | none | High |
| B-03 | Spin flips seen | 2 | Supported | none | Medium |
| B-04 | Bias range | 1 | Supported | none | High |
| B-05 | Same-spin holes | 2 | Supported | none | High |
| B-06 | Mirror symmetry | 1 | Partially Supported | Minor | Medium |
| B-07 | Earlier histograms | 1 | Supported | none | High |
| C-01 | Ensemble by field | 1 | Supported | none | Medium |
| C-02 | Log-linear histograms | 2 | Supported | none | High |
| C-03 | Exponential probabilities | 2 | Supported | none | Medium |
| C-04 | RMT element law | 1 | Supported | none | Medium |
| C-05 | Element distribution in supplement | 1 | Contradicted | Minor | High |
| C-06 | Convolution | 1 | Supported | none | High |
| C-07 | Hole side | 2 | Supported | none | Medium |
| C-08 | Ratio αh/αe | 2 | Partially Supported | Minor | High |
| C-09 | Caption direction | 1 | Contradicted | Cosmetic | High |
| C-10 | Origin of spin flips | 2 | Unsupported | Minor | Medium |
| C-11 | Interface alternative | 2 | Unsupported | Minor | Medium |
| C-12 | RMT account | 2 | Supported | none | Medium |
| D-01 | Expected suppression | 1 | Supported | none | High |
| D-02 | Map at both fillings | 1 | Supported | none | High |
| D-03 | Andreev reflection at ν = 1 | 2 | Supported | none | High |
| D-04 | Enabled by loss | 2 | Supported | none | Medium |
| D-05 | Similarity of ν = 1 and ν = 2 (experiment) | 2 | Partially Supported | Major | High |
| D-06 | Why the fillings look alike | 2 | Unsupported | Major | Medium |
| D-07 | Magnon threshold | 2 | Supported | none | Low |
| D-08 | Doping does not lift the zero | 1 | Supported | none | High |
| D-09 | Two interface modes | 2 | Supported | none | Medium |
| D-10 | Mode-coupling picture | 2 | Partially Supported | Minor | Medium |
| D-11 | Independence of channels | 2 | Partially Supported | Minor | High |
| E-01 | Qualitative agreement | 2 | Supported | none | High |
| E-02 | Simulated ν = 1 and ν = 2 | 2 | Contradicted | Major | High |
| E-03 | Simulated correlation | 1 | Supported | none | High |
| E-04 | Loss calibration | 2 | Unsupported | Minor | Medium |
| E-05 | Simulation parameters | 1 | Contradicted | Minor | High |
| F-01 | Data availability | 1 | Supported | none | High |
| F-02 | Implication for design | 2 | Supported | none | Medium |
| F-03 | Majorana outlook | 1 | Supported | none | Low |
| F-04 | Both signs in one channel | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Zhao et al., Loss and decoherence at the quantum Hall - superconductor interface, Phys. Rev. Lett. 131, 176604 (2023) | full_text | confirmed |
| C-002 | V. D. Kurilovich and L. I. Glazman, Criticality in the crossed Andreev reflection of a quantum Hall edge, Phys. Rev. X 13, 031027 (2023) | full_text | confirmed |
| C-003 | Ö. Gül et al., Andreev reflection in the fractional quantum Hall state, Phys. Rev. X 12, 021057 (2022) | full_text | confirmed |
| C-004 | B. Béri, Dephasing-enabled triplet Andreev conductance, Phys. Rev. B 79, 245315 (2009) | full_text | confirmed |
| C-005 | J. A. M. van Ostaay, A. R. Akhmerov, C. W. J. Beenakker, Spin-triplet supercurrent carried by quantum Hall edge states through a Josephson junction, Phys. Rev. B 83, 195441 (2011) | full_text | corrected |
| C-006 | M. P. A. Fisher, Cooper-pair tunneling into a quantum Hall fluid, Phys. Rev. B 49, 14550 (1994) | full_text | corrected |
| C-007 | A. Bondarev, G. Zhang, H. U. Baranger, Transparent graphene-superconductor interfaces: Quantum Hall and zero field regimes, Phys. Rev. B 111, 235444 (2025) | full_text | confirmed |
| C-008 | V. D. Kurilovich, Z. M. Raines, L. I. Glazman, Disorder-enabled Andreev reflection of a quantum Hall edge, Nat. Commun. 14, 2237 (2023) | full_text | confirmed |
| C-009 | D. S. Wei et al., Electrical generation and detection of spin waves in a quantum Hall ferromagnet, Science 362, 229 (2018) | full_text | confirmed |
| C-010 | C.-C. Chen, Same-spin Andreev reflections in the quantum Hall regime: the role of loss (experimental data and figures), Zenodo (2026) | full_text | confirmed |
| C-011 | A. L. Rigotti Manesco, Same-spin Andreev reflections in the quantum Hall regime: the role of loss (numerical simulations and data), Zenodo (2026) | full_text | confirmed |
| C-012 | L. Zhao et al., Nonlocal transport measurements in hybrid quantum Hall-superconducting devices, Phys. Rev. B 109, 115416 (2024) | full_text | confirmed |
| C-013 | A. L. R. Manesco, I. M. Flór, C.-X. Liu, A. R. Akhmerov, Mechanisms of Andreev reflection in quantum Hall graphene, SciPost Phys. Core 5, 045 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the sources were not opened; preprints were read.
- [35]–[37], [31]–[34], [2], [42] and the background references were not read for content. C-04 was checked by derivation.
- The simulation code was read but not run. Raw instrument files are not deposited, so processing before the .mat arrays was not checked.
- The match between the factor-of-2 redraw and the published Fig. 4d was judged visually.
- Confidence intervals are from resampling field rows or blocks of rows of correlated data and are approximate.
- No human has checked this review.
