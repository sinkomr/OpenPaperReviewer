# Review of "Evidence for a low-gap component in compressively stressed niobium thin films"

| | |
|---|---|
| Paper | arXiv:2609.26714, v1 |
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

The paper reports that Nb films with flat dc Tc (9.0 ± 0.2 K) give very different microwave resonators, and reads the temperature dependence as a second, low-gap component (Tc about 2.4 K) that grows with compressive stress. The observation that the two most compressive films behave anomalously while transport does not change is well supported, and a refit of the plotted loss data reproduces 2.4 K. The stress trend and the universality of 2.4 K are weaker than written: the response is a step between two films and three, from five recipes with one chip each in which stress is not separated from deposition conditions, and the common 2.4 K is fixed by the -542 MPa film alone. The reactive amplitudes plotted in Fig. 4b are at least 2.1 times smaller than the curves of Fig. 3 require at the stated 2.4 K. The plotted error bars are fixed fractions of the values, with no stated origin.

**In plain language.** Some niobium films that look identical in ordinary electrical tests make much lossier microwave circuits. The two most squeezed films are the bad ones, and the data fit the idea that a small part of them superconducts only weakly. The study has too few samples to show that squeezing itself is the cause.

## 2. What the paper establishes

- Transport Tc is flat and RRR shows no trend across the series (A-03, A-04), and XRD independently tracks the measured stress (A-01, A-02).
- The -737 and -542 MPa chips have much larger temperature-dependent shifts, and higher loss, than the other three (B-01, B-03), and the drive was in the saturated TLS regime as characterised by power sweeps (B-05).
- A Mattis-Bardeen fit to the loss data gives Tc near 2.4 K (C-01), which a uniform gap reduction cannot produce (C-02); the bcc-Nb term is negligible (C-08).
- For the compressive films the data are consistent with a low-gap subsystem invisible to dc transport (E-01). Transport metrics therefore did not predict microwave loss here (E-06).
- Adding trapped flux raises the loss floor tenfold and leaves the thermal amplitudes comparable (D-02, D-03), a well-designed test.
- The cryogenic stress-shift estimate reproduces (E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A step across five confounded recipes is presented as a stress dependence (B-02, C-05)

Each stress is one recipe and apparently one chip. Pressure and throw distance change with stress, and the +100 MPa film was made in another system. The three films from -371 to +100 MPa are alike (the least lossy is -371); only -542 and -737 differ. In the authors' favour, the two come from different recipes and neither pressure nor throw alone orders the films as stress does. The amplitudes of the three weak films are not resolved by their loss data (a 3e-6 amplitude predicts about 1e-8 in 1/Qi at 0.9 K, at or below the plotted error bar), and the error bars of Fig. 4 reflect only the Tc range. What stands: two compressive films are strongly anomalous and three are not. Replicate chips, intermediate stresses and equal-stress films from different recipes would resolve it.

#### I-2: The common 2.4 K is set by one film, and shared amplitudes misfit the frequency data (C-03)

In a refit of the plotted points, the -542 MPa loss data give 2.50 K (2.34-2.68). The -737 MPa data alone prefer 1.3 K (1.16-2.12, up to about 4 K at two sigma), the other three films allow anything from 1 to 6 K, and all films except -542 together give 1.3 K. With one amplitude per film, the frequency shifts of the two compressive films are not reproduced: the -542 resonators spread from about -7.7 to -13.3 ppm at 1 K (chi-square 400 for 44 points), and for -737 one resonator offset from 200 mK onwards accounts for most of a chi-square of 1475 for 28. Separate amplitudes per resonator rescue -542 but not that -737 resonator. The plotted error bars (8% of Qi; the larger of 0.1 ppm and 5% of the shift) are used as 1-sigma, so chi-square is indicative only. Per-film and per-resonator fits with residuals and measured uncertainties would resolve it.

![Refit summary](figures/refit.png)

*Left: only the -542 MPa loss data constrain Tc. Right: the reactive amplitudes of Fig. 4b against those the curves of Fig. 3 require. Redrawn by this review from Figs. 3 and 4 of Paustian et al., arXiv:2609.26714v1.*

## 4. Minor and cosmetic points

- C-04 (Contradicted, Minor): Fig. 4b's values are 2.15-2.3 times smaller than those needed to draw the curves of Fig. 3 with Eqs. (5), (7) and a tanh gap formula (2.5-2.7 with a solved BCS gap). A factor 1/2 of Eq. (7) omitted in the fit code would explain most of it. The stress pattern is unaffected.
- D-01: the unstitched chip is from the -371 MPa film, which barely shows the effect, and its data are not shown. That bonds alone do not cause the anomaly still follows from the three stitched chips without it and from the 2.4 K scale. An unstitched -542 MPa chip would test it directly.
- Error bars in Fig. 3 are exactly 8% of Qi, and the larger of 0.1 ppm and 5% of the shift; their origin is not stated, and the quoted ±0.2 K and the fits' weighting depend on them.
- C-06: loss and shift from one quasiparticle population must have equal amplitudes [C-001]. With curve-consistent values (tanh gap) A/B is 1.4 and 0.64 for the compressive films (a fair agreement worth reporting) and 0.11-0.24 for the other three.
- B-04: in the measured points of the three weak films the high-temperature redshift is at most about two error bars, and absent for -371 MPa.
- C-07: the TLS amplitudes said to show no stress trend are not reported.
- E-02: the two-peak XRD preference is reported without ΔAIC or per-film values and occurs in every scan.
- E-03: the accepted manuscript of Ref. [22] gives about 2.5 K (read from its plot) for ideal ω-Nb and 1.1 K for the vacancy-stabilized form, and its text states no 2.3 K [C-002]; its supplement was not read.
- E-04: the ω-grain explanation of the temperature-independent loss has no estimate behind it.
- Appendix F quotes saturation factors of 5-35%, while Fig. S6a goes down to about 2%.
- No data or code availability statement.

## 6. References

The four references read in depth ([2], [22], [23], [35]) were opened as preprint or accepted-manuscript copies. [2], [23] and [35] support their use. [22] supports a reduced-Tc ω phase but in part for the specific 2.3 K. Record lookups of the references with identifiers found no mismatch once the identifiers were taken from the PDF's own links, and no notices were reported.

## 7. Methods

Stress metrology with an XRD cross-check, power-dependent TLS characterisation and the field-cooling test are sound. Gaps: one chip per recipe, a bond control on a film that barely shows the effect, unexplained error bars, no goodness-of-fit or residuals, no loss-shift consistency condition, XRD model comparison without numbers, and no data or code.

## 8. What would settle the open questions

1. Repeat chips at -371 and -542 MPa and films of equal stress from different recipes (I-1).
2. Per-film and per-resonator Tc fits with A = B imposed, with residuals, measured uncertainties and released data and code (I-2, C-04, C-06).
3. An unstitched -542 MPa chip measured above 1 K (D-01).
4. Tunnelling or other gap spectroscopy, and TEM of the -737 MPa film (E-01, E-04).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Tc and RRR flat across stress | established |
| B-01: compressive films show more loss and shift | established |
| B-02: stress strongly correlated with microwave response | established in part |
| C-01: effective Tc 2.4 K | established |
| C-03: one Tc captures all films | established in part |
| C-05: amplitudes increase with compressive stress | established in part |
| D-03: vortices not the cause of thermal loss | established |
| E-01: data consistent with a low-gap component | established |
| E-06: transport metrics insufficient predictors | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stress set by pressure and throw | 1 | Supported | - | High |
| A-02 | Stress tracks XRD peak | 1 | Supported | - | High |
| A-03 | Flat Tc and RRR | 1 | Supported | - | High |
| A-04 | No loss correlation with RRR, Tc | 1 | Supported | - | Medium |
| B-01 | Compressive films more lossy and shifted | 2 | Supported | - | High |
| B-02 | Stress correlates with response | 2 | Partially Supported | Major | Medium |
| B-03 | -737 degraded at base temperature | 1 | Supported | - | High |
| B-04 | All lose Q and redshift | 1 | Partially Supported | Minor | Medium |
| B-05 | TLS saturated | 1 | Supported | - | High |
| C-01 | Effective Tc 2.4 K | 2 | Supported | - | High |
| C-02 | Uniform gap reduction excluded | 1 | Supported | - | High |
| C-03 | One Tc captures everything | 2 | Partially Supported | Major | Medium |
| C-04 | Fig. 4b amplitudes | 2 | Contradicted | Minor | High |
| C-05 | Amplitudes increase with stress | 2 | Partially Supported | Major | High |
| C-06 | Similar trends strengthen model | 2 | Partially Supported | Minor | Medium |
| C-07 | TLS term stress independent | 1 | Cannot Evaluate | Minor | High |
| C-08 | bcc term negligible | 1 | Supported | - | High |
| D-01 | Bonds not responsible | 2 | Partially Supported | Minor | High |
| D-02 | Field cooling adds loss | 1 | Supported | - | High |
| D-03 | Vortices unlikely cause | 2 | Supported | - | Medium |
| E-01 | Consistent with low-gap component | 2 | Supported | - | Medium |
| E-02 | XRD two-peak | 2 | Partially Supported | Minor | Medium |
| E-03 | Agrees with ω-Nb prediction | 2 | Partially Supported | Minor | Medium |
| E-04 | ω grains explain floor loss | 2 | Unsupported | Minor | Medium |
| E-05 | -371 least stressed when cold | 1 | Supported | - | Medium |
| E-06 | Transport metrics insufficient | 2 | Supported | - | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McRae et al., Rev. Sci. Instrum. 91, 091101 (2020) | full_text | confirmed |
| C-002 | Lee et al., Phys. Rev. Materials 7, L063201 (2023) | full_text | confirmed |
| C-003 | Song et al., Phys. Rev. B 79, 174512 (2009) | full_text | confirmed |
| C-004 | Bahrami et al., Phys. Rev. B 113, 054505 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Refit numbers come from points extracted from Fig. 3, with frequencies inferred from marker colour, an an assumed gap formula and error bars that are fixed fractions of unstated meaning. Raw data were not available.
- All four sources were read as preprint or accepted copies; the supplement of Ref. [22] was not read, and its published version may differ.
- The Mattis-Bardeen forms and the sputter-stress references were not checked against their sources. One review article copy ([10]) could not be fetched because the network refused the host; Eq. (I1) was checked by arithmetic only.
- Data "not shown" (field-cooled offsets, unstitched chip) could not be assessed.
