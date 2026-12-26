# Review of "The Tasaki-Crooks fluctuation theorem for the heavy Fermi polaron"

| | |
|---|---|
| Paper | arXiv:2612.16534v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper identifies injection and ejection spectra of Cs impurities in a 6Li Fermi sea with the forward and backward work distributions of the Tasaki–Crooks theorem, extracts the free energy ΔF from the amplitude relating them, and builds an equation of state. The identification is established theory, the spectra are clearly presented, and ΔF follows the theoretical trend. The demonstration is weaker than worded: the transformed spectra in Fig. 2a miss the measured points by several standard errors, the two directions give free energies differing by 0.13 EF on average, and the data prefer a much smaller exponent than the measured temperature implies, even after allowing for resolution. The most important reason is that the exponential relation is assumed in the fit and its quantitative agreement is not shown.

**In plain language.** The experiment checks a physics rule linking two measurements: adding a particle into an interacting state and pulling it back out. The two measurements do line up roughly in the way the rule predicts. They do not match as closely as the paper says, so the rule is shown approximately, and the energy derived from it carries larger uncertainty than plotted.

## 2. What the paper establishes

- The mapping of injection and ejection onto forward and backward processes (A-02), and the reduction to the impurity limit (A-03).
- ΔF is negative and falls with 1/kFa (C-03), and the finite resolution contributes to the two-direction difference (C-02).
- The paper's simulation accounts for about 40% of the two-direction difference, and a repeat by this review is consistent (B-05).
- Eq. (2) follows from scaling for the case studied (D-01); TΔS is small in the theory (D-05); the tail-fit prefactor is correct (D-03).
- The fit procedure reproduces the plotted ΔF when re-implemented (B-02); broad-resonance conditions hold (E-05); the other cited statements checked hold (E-02, E-03).
- Methods done well: single-shot data are shown, saturation is calibrated against drive power, and systematic effects are simulated with a determinant method.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The spectra satisfy the theorem only approximately (A-01, B-03, B-04)

The text says the transformed and measured spectra "agree within the experimental uncertainties". Extracted from Fig. 2a, smoothed data differ from the lines and bands by 3 to 6 combined standard errors over several frequencies (for example at W = −0.5 EF, 0.66±0.05 against 0.35±0.03). Fig. S2 shows the same sign of deviation at the other couplings analysed: the transformed curve is too steep. With the exponent left free, the data prefer about 0 to 4 EF⁻¹ rather than 5.3. Static-impurity spectra simulated with the stated resolution and processed the same way give 1.9–5.9, above the data in all 16 directions analysed (05_methods, Topics 2–3; approximate, from figure-read points; this fit fixes the exponent only loosely). ΔF̃fit also lies above ΔFfit at all nine couplings, by 1.3–3.7 combined error bars at five of them. The theorem is exact for thermal spectra [C-001, C-002], so this is a limit of the measurement or analysis, not of the theorem.

What stands: a qualitative to semi-quantitative mapping, with ΔF consistent to about 0.1–0.2 EF. Resolution: residuals and χ² from raw data, a slope test, and a forward model reproducing the mismatch.

![Fig. 2a of the paper](figures/fig2a_crop.png)

*Compare the blue line with the orange points near W/EF = −0.3 to −0.2, and the orange line with the blue points near −0.6 to −0.4. From Fig. 2 of Krom et al., arXiv:2612.16534v2; cropped to panel a.*

#### I-2: Free-energy accuracy and the equation-of-state claim (C-01, E-04)

ΔF̃fit lies 0.15–0.22 EF above theory for couplings from −1.03 to −0.02 (3.8 to 8.4 error bars), and at four couplings both estimates lie above theory. At 1/kFa = −1.03 the two estimates are −0.17 and −0.03 EF, against −0.18 theory. The trend agrees; agreement at the level of the error bars does not, and the route to an equation of state is shown only to about 0.2 EF. Resolution: one estimator with a calibrated systematic error, tested against this exactly solvable case.

## 4. Minor and cosmetic points

- A-04: stationarity of the interacting state is shown at one coupling only.
- B-01: desaturation uncertainty (factor up to about 2.3) is not propagated.
- B-06: no fit to non-equilibrated spectra is shown.
- C-04: the dimer limit is not reached or plotted.
- D-02: the "no assumptions on the bath" statement needs an ideal bath with no other length scale.
- D-04: contact deviates by 9 and 4 error bars at 1/kFa = 0.54 and 0.96; approach to the dimer value is not shown.
- D-06: ΔN errors omit the two-direction spread of ΔF.
- E-01: reference [26] tests a heat-exchange fluctuation theorem, not the Tasaki–Crooks work relation; reference [30] still reads "[URL will be inserted by publisher]"; no data or code statement was found.

## 6. References

[15], [50], [60], [68], [25], [17] support their use. [26] supports it in part (heat exchange), and [74] supports the thermalization of the reference state only. All were read as arXiv versions. Cerisola et al. [C-007], a cold-atom Jarzynski test, would be a natural addition to the survey.

## 7. Methods

Spectroscopy and tail analysis are sound in outline. The main gaps are the lack of a goodness-of-fit or slope test, uncertainties that omit desaturation and calibration and the two-direction spread, and equilibration shown at one coupling.

## 8. What would settle the open questions

1. Residuals and χ² of the transformed curves, and a fit with β free, from raw data (resolves I-1; smallest set with 2).
2. A forward model of the full pipeline that reproduces the 0.13 EF difference (resolves I-1, I-2).
3. Spectra with longer pulses at one coupling: the two ΔF values should converge.
4. Drive-strength and hold-time series at several couplings.
5. Deposit data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TCFT demonstrated for heavy polarons | established in part |
| A-02: injection/ejection are forward/backward | established |
| B-04: distributions satisfy the theorem | established in part |
| C-01: ΔF agrees with static-impurity theory | established in part |
| E-04: TCFT gives access to the equation of state | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The demonstration as a whole | 2 | Partially Supported | Major | High |
| A-02 | Identification of the processes | 1 | Supported | none | High |
| A-03 | Impurity limit | 1 | Supported | none | Medium |
| A-04 | Common temperature of both initial states | 2 | Partially Supported | Minor | Medium |
| B-01 | Desaturation and conversion to probabilities | 1 | Partially Supported | Minor | Medium |
| B-02 | Fit procedure | 1 | Supported | none | High |
| B-03 | Agreement within uncertainties | 2 | Contradicted | Major | High |
| B-04 | The theorem is satisfied across couplings | 2 | Partially Supported | Major | High |
| B-05 | Explanation of the mismatch | 2 | Supported | none | Medium |
| B-06 | Non-equilibrium control | 2 | Unsupported | Minor | High |
| C-01 | Free energy against theory | 2 | Partially Supported | Major | High |
| C-02 | Partial attribution | 1 | Supported | none | Medium |
| C-03 | Qualitative trend | 1 | Supported | none | High |
| C-04 | Approach to the dimer | 2 | Unsupported | Minor | Medium |
| D-01 | Equation of state identity | 1 | Supported | none | High |
| D-02 | Generality of the identity | 1 | Partially Supported | Minor | High |
| D-03 | Tail fit | 1 | Supported | none | Medium |
| D-04 | Contact against theory and dimer limit | 2 | Partially Supported | Minor | High |
| D-05 | Small entropy term | 1 | Supported | none | High |
| D-06 | Excess bath atoms | 2 | Partially Supported | Minor | Medium |
| E-01 | Prior experimental tests | 1 | Partially Supported | Cosmetic | High |
| E-02 | Novelty of ΔN versus coupling | 2 | Supported | none | Medium |
| E-03 | Relation to Kubo-thermalization | 1 | Supported | none | High |
| E-04 | Route to the equation of state | 2 | Partially Supported | Major | High |
| E-05 | Zero-range condition | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Heyl and S. Kehrein, Crooks Relation in Optical Spectra: Universality in Work Distributions for Weak Local Quenches, Physical Review Letters 108, 190601 (2012) | full_text | confirmed |
| C-002 | W. E. Liu, Z.-Y. Shi, M. M. Parish, J. Levinsen, Theory of radio-frequency spectroscopy of impurities in quantum gases, Physical Review A 102, 023304 (2020) | full_text | confirmed |
| C-003 | T. Krom et al., The heavy Fermi polaron II: injection and ejection spectroscopy (2026) | full_text | confirmed |
| C-004 | M. Rautenberg et al., The heavy Fermi polaron I: The Lithium-Cesium experiment (2026) | full_text | confirmed |
| C-005 | T. B. Batalhão et al., Experimental Reconstruction of Work Distribution and Study of Fluctuation Relations in a Closed Quantum System, Physical Review Letters 113, 140601 (2014) | full_text | confirmed |
| C-006 | K. Micadei et al., Experimental Validation of Fully Quantum Fluctuation Theorems Using Dynamic Bayesian Networks, Physical Review Letters 127, 180603 (2021) | full_text | confirmed |
| C-007 | F. Cerisola et al., Using a quantum work meter to test non-equilibrium fluctuation theorems, Nature Communications 8, 1241 (2017) | full_text | confirmed |
| C-008 | Z. Yan et al., Boiling a Unitary Fermi Liquid, Physical Review Letters 122, 093401 (2019) | full_text | confirmed |
| C-009 | S. Huang et al., The Kubo-Thermalization Correspondence (2026) | full_text | confirmed |
| C-010 | D. Collin et al., Verification of the Crooks fluctuation theorem and recovery of RNA folding free energies, Nature 437, 231 (2005) | full_text | confirmed |

## Appendix C: Limits of this review

- Numbers from Figs. 2, 3 and S2 were read from the PDF's vector graphics; raw data were not available. The refits and the determinant simulation are this review's approximations (unweighted fits, own smoothing, no α cut, s-wave box), and the ninth coupling of Fig. S2 was not refitted.
- Published versions of the cited journal articles were not opened; arXiv copies were read.
- References without identifiers in the background list, and [31], were not record-checked; no finding relies on them.
- The search for other ΔN measurements and other Crooks tests was brief.
- Benchmark sources printed on the method's checklist cards are not relied on for any finding here and were not re-verified.
