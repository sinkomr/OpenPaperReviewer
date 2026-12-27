# Review of "Infinite-Temperature Spin Transport in a Strongly-Interacting Two-Dimensional Ensemble of Color Centers in Hexagonal Boron Nitride"

| | |
|---|---|
| Paper | arXiv:2612.02567v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes VB− ensembles in 3 nm and thicker isotope-purified hBN, reports that XY-8 saturation can be nuclear-limited, finds a lower stretch exponent (0.69) in the densest thin flake, and measures local spin autocorrelations by disorder winding. The measurements and the dilute-sample controls are valuable. The two headline readings are established only in part: by the paper's own numbers the nuclear background is comparable to the dipolar term in the 3 nm sample, each about half of the decay (C-04, C-05), and the 2D-versus-3D transport comparison does not correct for a sample-dependent extrinsic decay that was not measured in 2D (E-03). No finding is Critical.

**In plain language.** The authors built a very thin layer of tiny quantum magnets inside a crystal and watched how their orientation spreads. The layer behaves differently from a thick one. However, another source of noise is about as strong as the magnets' interaction, and part of the slower spreading could come from measurement imperfections that were not shown to be checked in the thin layer.

## 2. What the paper establishes

- Dilute ensembles saturate near 850 ns and gain nothing from DROID (B-01, B-02), so saturation alone does not show an interaction limit.
- M3 is substantially interaction-limited, shown by a 1.8-fold DROID extension (C-09).
- The 3 nm flake is thinner than the estimated defect spacing (A-02), and its XY-8 decay has a lower exponent than the thick flake (C-03).
- The disorder-winding method isolates local autocorrelations (D-01, D-02), and in H3 the conserved component decays more slowly than the transverse one (E-01).
- The paper includes useful controls: a dilute non-interacting sample (E-05), a spin-lock test, and simulations showing that both nuclear and dipolar terms matter (B-06) and that diffusion is out of reach (E-06, with a caveat).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 2D sample is not shown to be interaction-dominated (C-04, C-05)

H2 has T2 = 470±30 ns. The 3 nm background sample L2 has 870±50 ns. At the H2 1/e time the background supplies about 54% of the decay. In the paper's own simulation (Fig. 8b) the interaction term alone has β = 0.53 and T2 = 1.31 µs, it supplies about 54% of the decay at the simulated 1/e time, and including the nuclear term gives β = 0.83, not 2/3. Removing an 870 ns exponential from the fitted H2 curve leaves an effective exponent of about 0.3–0.45, depending on the window (review's estimate from the fitted curve). The agreement of the raw β = 0.69 with D/3 is therefore not the evidence it is presented as. Neither DROID nor a pulse-spacing sweep was shown for H2 (or H3; C-06). What holds: a 3 nm ensemble whose decay differs from the thick one, with a sizeable dipolar share. Resolution: DROID and τ0 sweeps on H2; background-divided exponent.

#### I-2: The XX/ZZ hierarchy alone does not demonstrate transport (E-02)

In the dilute sample L3, where the paper finds interaction dynamics negligible, C^ZZ still decays far more slowly than C^XX (Fig. 13). H3 C^ZZ does match a model with a measured envelope and a DTWA term (Fig. 14b), so transport is plausibly present; but the separation rests on that factorized model, not on the hierarchy, and the curve without the interaction term is not shown. Its lower value than in L3 is not by itself evidence, since H3's envelope is also lower. Resolution: C1·C2 without C3, or background-corrected C^ZZ, against the H3 data.

#### I-3: The 2D–3D transport difference includes an unmeasured extrinsic part (E-03)

At 1 µs the data give H2/H3 ≈ 4 (about 2.5–6 from scatter), while the paper's intrinsic simulation (Fig. 17) gives ≈ 1.7. H3's spin-lock factor is about 0.25 at that time (Fig. 16); no H2 spin-lock measurement is shown, and H2 is extracted with H3's coefficients. The direction (slower in 2D) is what simulation predicts; the measured size of the effect is not established as transport. Resolution: a spin-lock measurement and coefficient check on H2.

## 4. Minor and cosmetic points

- A-01: flux × time gives fluences 3.9 times below those stated.
- A-03, A-04, A-05: densities lack uncertainty; H2 density is inherited from fluence; the E-splitting cross-check uses a tuned donor ratio (and the Fig. 7 ratio is worded inversely to the text); 26/27/28 ppm and 34% vs 3/8.
- B-03: saturation without an interaction limit is measured; attribution to electron-mediated nuclear flip-flops is modelled, with no run that removes nuclear dynamics, and the additive model gives 0.61 µs and β = 0.94 for M2 against 0.83±0.04 µs and 1.04. The paper calls it a possible explanation.
- C-06: saturation with pulse spacing is not shown for H2 or H3.
- B-04: nuclear-limit estimates span 0.5–0.9 µs. B-05: γe/2π is 28 GHz/T, not 176.
- C-01: β = D/3 holds only before the correlation time [C-001]. C-02: β ≈ 1 also occurs in nuclear-limited samples. C-08: the model misses M2.
- D-03: the winding-time scan is not shown. D-04: dynamic disorder is not "minor". D-05: cross terms up to 0.12 dropped; H2 uses H3's coefficients. D-06: sign of Eq. (2).
- E-04: C^XX departs from the model. E-06: onset times are ~30 µs and ~300 µs. E-07: no diffusive law is observed.
- F-02: ref. [60] does not concern disordered clusters. F-04: platform statement follows I-1 and I-3.
- Table II of the supplement labels distances in nm; the values (1.51, 2.48 …) are of ångström size. Table I of the main text labels M3 (30 nm) under "> 30 nm". The supplement link is the placeholder "[URL]".

## 6. References

Refs. [25], [26], [46], [51] support their use. [19] supports β = D/α in one time regime. [12] supports the disorder remark. [60] does not support the sentence it is attached to. No notices were found on the records looked up.

## 7. Methods

Sound: matched-fluence thick/thin design, a dilute control, spin-lock check of dynamic disorder, DROID on four samples. Gaps: background not removed from the exponent; no DROID or spacing sweep on H2/H3; no spin-lock calibration shown for H2; no data or code statement; replicate numbers not given.

## 8. What would settle the open questions

No finding is Critical; the smallest set for the Major ones is items 1 to 3.
1. DROID-12 and τ0 sweep on H2.
2. Spin-lock measurement and coefficient check on H2, then corrected C^ZZ for H2 and H3 against DTWA.
3. Background-divided H2 exponent with fit-window variation, on several flakes.
4. Field or isotope dependence of dilute-sample T2 and a frozen-bath simulation.
5. An independent density measurement on 3 nm flakes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: thickness below defect spacing | established |
| C-04: H2 identified as strongly interacting 2D | established in part |
| C-05: dipolar-dominated 2D dynamics | established in part |
| E-02: transport distinguished from transverse decay | established in part |
| E-03: slower transport in 2D | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fluence from flux and time | 1 | Contradicted | Minor | High |
| A-02 | Thickness below defect spacing | 2 | Supported | none | Medium |
| A-03 | Densities from T2 | 2 | Partially Supported | Minor | Medium |
| A-04 | ODMR cross-check of density | 1 | Unsupported | Minor | High |
| A-05 | Driven-spin fraction | 1 | Partially Supported | Minor | Medium |
| B-01 | Saturation near 850 ns | 1 | Supported | none | High |
| B-02 | No DROID enhancement in dilute samples | 1 | Supported | none | High |
| B-03 | Saturation alone is not diagnostic | 2 | Partially Supported | Minor | Medium |
| B-04 | Model agrees with 850 ns | 1 | Partially Supported | Minor | High |
| B-05 | Electron gyromagnetic ratio | 1 | Contradicted | Minor | High |
| B-06 | Both processes matter in 2D | 1 | Supported | none | High |
| C-01 | Stretch exponent equals D/3 | 1 | Partially Supported | Minor | High |
| C-02 | H3 decays as 3D | 1 | Partially Supported | Minor | Medium |
| C-03 | H2 stretch exponent | 2 | Supported | none | Medium |
| C-04 | H2 identified as interacting 2D | 3 | Partially Supported | Major | Medium |
| C-05 | Dipolar-dominated 2D dynamics | 3 | Partially Supported | Major | Medium |
| C-06 | Saturated times below nuclear limit | 2 | Partially Supported | Minor | High |
| C-07 | Noise spectroscopy probes dimensionality | 1 | Supported | none | High |
| C-08 | M3 versus M2 | 1 | Partially Supported | Minor | Medium |
| C-09 | M3 is interaction-limited | 2 | Supported | none | High |
| D-01 | Disorder winding isolates local terms | 1 | Supported | none | High |
| D-02 | Echo revival | 1 | Supported | none | High |
| D-03 | Winding time optimum | 1 | Unsupported | Minor | High |
| D-04 | Dynamic disorder is minor | 1 | Contradicted | Minor | High |
| D-05 | Extraction of C^XX and C^ZZ | 2 | Partially Supported | Minor | Medium |
| D-06 | XXZ Hamiltonian | 1 | Partially Supported | Cosmetic | High |
| E-01 | ZZ slower than XX in H3 | 2 | Supported | none | High |
| E-02 | Transport distinguished from decay | 2 | Partially Supported | Major | Medium |
| E-03 | Slower transport in 2D | 2 | Partially Supported | Major | Medium |
| E-04 | Model agrees with experiment | 2 | Partially Supported | Minor | High |
| E-05 | Dilute sample shows no interaction effect | 1 | Supported | none | Medium |
| E-06 | Diffusive regime only at long times | 1 | Partially Supported | Minor | High |
| E-07 | Consistent with spin diffusion | 2 | Partially Supported | Minor | High |
| F-01 | Lower dimensions remain a challenge | 1 | Supported | none | Medium |
| F-02 | Long memory in clusters | 1 | Partially Supported | Cosmetic | High |
| F-03 | Isotope comparison in the literature | 1 | Supported | none | High |
| F-04 | New platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Davis et al. 2023 | full_text | confirmed |
| C-002 | Gong et al. 2023 | full_text | confirmed |
| C-003 | Gong et al. 2024 | full_text | confirmed |
| C-004 | Zu et al. 2021 | full_text | confirmed |
| C-005 | Bulchandani et al. 2017 | full_text | confirmed |
| C-006 | Martin et al. 2023 | full_text | confirmed |
| C-007 | Peng et al. 2023 | full_text | confirmed |

## Appendix C: Limits of this review

Sources were read as arXiv versions. No raw data or code were available. Values read from log plots carry about ±20%. The DTWA and diagonalization were not rerun. References outside the reading list were checked at record level at most; one lookup (ref. [54]) failed. No search for the authors or earlier reviews was made. No person has checked this review.
