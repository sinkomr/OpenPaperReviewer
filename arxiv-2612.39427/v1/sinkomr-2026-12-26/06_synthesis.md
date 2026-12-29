# Review of "Self-consistent measurement of nanoscale interaction forces"

| | |
|---|---|
| Paper | arXiv:2612.39427v1 |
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

The paper uses the Sader-Jarvis (SJ), hybrid or matrix inversion as the corrector in an iteration closed by a simulated FM-AFM, so that the final force reproduces the measured frequency shift. The construction is sound and useful: on synthetic data it removes formula bias, and on lab data it removes a reproducible SJ/hybrid bias. The general statements go further than the evidence. The quoted agreement and noise-level closure are medians, and the paper's own per-curve captions show 22 of 145 measured curves above 1.5 times the noise estimate, and 11 above 3 times. "Orders of magnitude" is shown on synthetic tests, not on measured curves. The triangulene forces are computed with a constant amplitude that in fact falls near the surface.

**In plain language.** An atomic force microscope does not record force directly; it has to be calculated from how a vibrating tip changes pitch. The paper checks the calculation by simulating the microscope and correcting until the simulation matches the data. This works well in many cases, but not in all, and matching the data does not by itself prove the force is right.

## 2. What the paper establishes

- On synthetic data that obey the model, iteration recovers the force for a soft cantilever, a step and a contact benchmark, with the same accuracy for all three methods (B-01 to B-04, E-04).
- Direct forces often fail to reproduce their own data: median SJ misfit 3.64σ over 145 curves (C-02).
- On the metal-tip approaches the SJ/hybrid bias is systematic and 5-6 times the approach-to-approach scatter; the direct matrix method already fits (D-01, D-02).
- Closure on the CO-tip and triangulene data is as reported, and using the measured amplitude halves the approach-retract difference on one ramp (D-03 to D-06).
- The method is a real, if not independently accuracy-checked, advance in quantitative force measurement (E-07).
- Well-handled method points: the correction on the true closest approach (A-05), the limits set by truncated or coarse data (B-07), the analysis of amplitude error and its invisibility to closure (B-08), and the reported non-convergence near the stability limit (B-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Typical convergence is stated as universal (C-03, E-03, E-06)

The 0.38 pN agreement and 0.84σ closure are medians (SI Note 5.2 says so; the main-text sentence does not). From the captions of repository Figs. R5-R149, 22 of 145 iterated SJ residuals exceed 1.5σ and 11 exceed 3σ (maximum 25.8σ); 21 curves keep a spread above 5 pN (maximum 240 pN). (51 exceed 1σ, but a good fit scatters around 1σ, so that count alone is not a failure count.) The liquid class median is 1.13σ for SJ (SI Table 3), slightly above the noise estimate. The paper also reports loops that do not converge at kA = 2|Fmin|. So "whatever approximations a formula makes, the loop converges" does not hold as written; "for most data, to nearly one force near the noise level" is supported. Resolve with a per-curve table of closure, spread and convergence status, and the causes of the failures.

#### I-2: The size and reach of the improvement are overstated (C-04, E-05)

Self-consistency improves by orders of magnitude on synthetic tests. On measured curves median closure improves 4.3 times (SJ) and 1.5 times (matrix), and the method spread 22.5 times. On emulations with noise, median total error falls 2.5 times (SJ) and 1.1 times (matrix). Formula dependence is reduced, not removed, and no comparison of one system across sensors or amplitudes is presented, so comparability across groups is inferred and not shown. Resolve with per-data-type factors and a cross-amplitude or cross-sensor test with a calibration budget.

#### I-3: Abrupt forces and ill-posedness (B-05, B-06)

"Iteration is a necessity" holds for SJ and hybrid. For the matrix method it helps on the kink and the benchmark (4.43 to 0.94 pN and 15.6 to 1.06 pN), but for the step the direct matrix error is 5.22 pN against 7.87 pN after iteration (SI Table 5). "Ill-posedness no longer limits the reconstruction" rests mainly on noise-free data, for the kinked laws following the same first-order model that closes the loop; ill-posedness concerns amplification of uncertainties [C-002], which such data cannot probe. The noisy double-well test reported for a flagged amplitude shows a larger spread there (3.39 against 1.31-1.94 pN). Resolve with noisy, amplitude-perturbed Monte Carlo on independently generated data.

#### I-4: The 7% literature comparison is not presented (C-06)

The text says the iterated force misses published force values by up to 7% and points to the repository document and SI Note 5.7. Neither contains such a comparison. Resolve with the table of published and iterated values.

#### I-5: Code and data cannot be obtained (E-01)

Both availability statements are placeholders ("[repository and DOI to be added]", "[licence]"), while the text calls the implementation open-source. Resolve by depositing code, data and the emulator.

## 4. Minor and cosmetic points

- Triangulene forces (D-07): for approaches 8-10 the amplitude falls from 341 pm to 229-240 pm at the closest point (SI Fig. 26b and caption), and the reconstruction holds it at 341 pm, as the paper states for all reconstructions. At the quoted minima (d = 0.09-0.18 nm) the fall, read from the inset, is about 9-14%. A rough estimate from the paper's error law (SI Note 15, s = 0.5-1 assumed) gives 4-14% in force, about 0.25-0.8 nN, and 30-45 pm in distance: more than the 143 pN correction. The quoted −5.48 to −5.95 nN need that uncertainty, or a reconstruction with the measured A(d).
- The fixed point is independent of the method only if the method is injective and the forward model determines the force; the SI says so in part, the main text does not (A-02).
- The 133-run Gauss-Newton figure ignores the analytic first-order Jacobian (A-03).
- The SJ stall without product integration is shown only without Anderson mixing (A-04).
- Agreement of the three loops does not show that noise is not being fitted (C-05).
- The −363 pN / 21.8 pN statement: the 21.8 pN is an unsigned emulation error at 50 pm (30.4 pN at 30 pm, 0.44 pN at 100 pm; matrix 0.58 pN at 50 pm), so "deepen" is not shown; the −363 and −8 pN source was not read (C-07).
- "13.0 to 0.025 pN" in liquid is a noise-free result; the sentence does not say so (C-08).
- Similar correction sizes on measured and emulated curves do not show that error was removed on measured data; for the matrix method the sizes differ (P = 0.0027) (C-09).
- The independent simulator is neither described in detail nor supplied (C-12).
- The "95% intervals" cover 78-93% for several quantities and 85-87% pointwise in the paper's own test (E-02).
- Parts of the "remained open" questions had earlier answers (E-08).
- Cosmetic: on p. 5 the clause "which repeated measurements on the same spot imply" does not parse as intended.

## 6. References

Supports: [13], [22], [23], [11], [12] for their use here (13 as a preprint with a different title; its published correction was not read). Supports in part: [8] (it also describes iterative fitting as earlier work), [20]. Could not access: [21], the source of −363 and −8 pN. Not opened: [17] (known here through [8]). All 24 references match their records (identifiers supplied by the reviewer).

## 7. Methods

Sound: the closure residual as a check, the true-axis correction, product-integration discretization, the amplitude-error derivation, per-curve documentation with stated exclusions, open reporting of smoothing bias and numerical jitter. Gaps: medians without failure counts; synthetic tests that share the reconstruction's physics; no calibration uncertainty on forces; constant amplitude where it varies; intervals below nominal coverage; no code or data.

## 8. What would settle the open questions

No Critical findings. In order of weight:

1. Publish per-curve closure, spread and convergence status (I-1).
2. A measurement of one system at several amplitudes or sensors with a calibration budget (I-2).
3. Release code, data and emulator, and the published-versus-iterated table (I-4, I-5).
4. Noisy, amplitude-perturbed tests at flagged amplitudes, including the matrix method as baseline (I-3).
5. Reconstruct triangulene approaches 8-10 with the measured amplitude (D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: soft-cantilever recovery | established |
| B-04: same accuracy in every test case | established |
| C-02: direct forces miss their data | established |
| C-03: iterated forces reproduce data in every class | established in part |
| C-04: formula dependence removed, cross-group comparison | established in part |
| E-03: loop converges whatever the formula | established in part |
| E-05: orders-of-magnitude improvement | established in part |
| E-06: converge to one force at noise level | established in part |
| E-07: advances quantitative force measurement | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | formulas are approximate and disagree near abrupt changes | 1 | Supported | none | High |
| A-02 | fixed point independent of the method | 2 | Partially Supported | Minor | High |
| A-03 | cost against Gauss-Newton | 1 | Partially Supported | Minor | Medium |
| A-04 | product integration needed | 1 | Partially Supported | Minor | Medium |
| A-05 | correction on the piezo axis stalls | 1 | Supported | none | High |
| B-01 | soft-cantilever reconstruction | 2 | Supported | none | High |
| B-02 | force step | 1 | Supported | none | High |
| B-03 | standardized benchmark | 1 | Supported | none | High |
| B-04 | same accuracy in every test case | 2 | Supported | none | High |
| B-05 | iteration a necessity for abrupt forces | 2 | Partially Supported | Major | High |
| B-06 | ill-posedness no longer limits | 3 | Partially Supported | Major | Medium |
| B-07 | limits of what iteration removes | 1 | Supported | none | High |
| B-08 | amplitude errors are invisible to closure | 1 | Supported | none | High |
| B-09 | stability limit | 1 | Supported | none | High |
| C-01 | 145 curves | 1 | Supported | none | Medium |
| C-02 | direct forces miss their own data | 1 | Supported | none | High |
| C-03 | iterated forces reproduce the data in every class | 2 | Partially Supported | Major | High |
| C-04 | formula dependence removed, results comparable across groups | 3 | Partially Supported | Major | High |
| C-05 | correction is not a fit to noise | 2 | Partially Supported | Minor | High |
| C-06 | literature values missed by up to 7% | 2 | Unsupported | Major | High |
| C-07 | Fe adatom chemisorption minimum | 2 | Partially Supported | Minor | Medium |
| C-08 | liquid errors | 1 | Partially Supported | Minor | High |
| C-09 | emulations calibrate the measured correction | 2 | Partially Supported | Minor | High |
| C-10 | magnetic exchange | 1 | Supported | none | Medium |
| C-11 | hydration oscillations | 1 | Supported | none | High |
| C-12 | independent simulator | 1 | Cannot Evaluate | Minor | High |
| D-01 | metal tip | 1 | Supported | none | High |
| D-02 | systematic formula bias | 2 | Supported | none | High |
| D-03 | CO tip approach | 1 | Supported | none | High |
| D-04 | measured amplitude halves approach-retract difference | 2 | Supported | none | Medium |
| D-05 | triangulene closure | 1 | Supported | none | High |
| D-06 | correction at 568 pm | 1 | Supported | none | High |
| D-07 | triangulene minimum at 341 pm | 2 | Partially Supported | Minor | Medium |
| E-01 | open-source implementation | 1 | Unsupported | Major | High |
| E-02 | 95% intervals | 1 | Contradicted | Minor | High |
| E-03 | the loop converges whatever the formula | 3 | Partially Supported | Major | High |
| E-04 | true force recovered in every case of Fig. 2 | 2 | Supported | none | Medium |
| E-05 | orders-of-magnitude improvement | 2 | Partially Supported | Major | High |
| E-06 | converge to one force at the noise level | 3 | Partially Supported | Major | High |
| E-07 | advance in quantitative force measurement | 3 | Supported | none | Medium |
| E-08 | open problem | 2 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Laflamme S., Guner B., Dagdeviren O. E., Standardizing Force Reconstruction in Dynamic Atomic Force Microscopy, J. Phys. Chem. Lett. 16, 12661 (2025) | full_text | confirmed |
| C-002 | Sader J. E., Hughes B. D., Huber F., Giessibl F. J., Interatomic force laws that evade dynamic measurement, Nature Nanotechnology 13, 1088 (2018) | full_text | confirmed |
| C-003 | Berwanger J. et al., Atomically Resolved Chemical Reactivity of Small Fe Clusters, Phys. Rev. Lett. 124, 096001 (2020) | metadata | unverified |
| C-004 | Pielmeier F., Giessibl F. J., Spin Resolution and Evidence for Superexchange on NiO(001) Observed by Force Microscopy, Phys. Rev. Lett. 110, 266101 (2013) | full_text | confirmed |
| C-005 | Higgins M. J. et al., Structured Water Layers Adjacent to Biological Membranes, Biophysical Journal 91, 2532 (2006) | full_text | confirmed |
| C-006 | Welker J., Illek E., Giessibl F. J., Analysis of force-deconvolution methods in frequency-modulation atomic force microscopy, Beilstein J. Nanotechnol. 3, 238 (2012) | full_text | confirmed |
| C-007 | Dagdeviren O. E., Confronting interatomic force measurements, Rev. Sci. Instrum. 92, 063703 (2021) | full_text | confirmed |
| C-008 | Dagdeviren O. E., Schwarz U. D., Accuracy of tip-sample interaction measurements using dynamic atomic force microscopy techniques, Rev. Sci. Instrum. 90, 033707 (2019) | full_text | confirmed |
| C-009 | Sader J. E., Jarvis S. P., Accurate formulas for interaction force and energy in frequency modulation force spectroscopy, Appl. Phys. Lett. 84, 1801 (2004) | metadata | unverified |
| C-010 | Huber F., Giessibl F. J., Experimental use of the inflection point test for force deconvolution in frequency-modulation atomic force microscopy, J. Appl. Phys. 127, 184301 (2020) | full_text | confirmed |
| C-011 | Gotsmann B. et al., Determination of tip-sample interaction forces from measured dynamic force spectroscopy curves, Appl. Surf. Sci. 140, 314 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- Source code and raw data are not available; no reconstruction was re-run.
- Berwanger et al. (ref. 21) was not read, after the publisher, Regensburg repository (blocked), OpenAlex and arXiv title searches.
- Sader and Jarvis (2004) was confirmed by record only.
- Gotsmann et al. (1999), ref. 17, was confirmed by record only; what is said of recursive fitting rests on the preprint of ref. 8.
- Refs. 8, 12, 13, 14 and 23 were read as arXiv preprints.
- Per-curve statistics were parsed from the text of repository captions (SJ only); the repository's curve plots were not inspected one by one.
- The amplitude values near the triangulene minimum were read from a small inset.
- Literature novelty was checked with a few web searches only.
