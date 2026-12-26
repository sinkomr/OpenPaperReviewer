# Review of "Superresolution Interferometric Tracking Distinguishes Environment-Driven and Intrinsic Photodegradation in 2D Perovskites"

| | |
|---|---|
| Paper | arXiv:2612.21829v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper tracks degradation fronts in (PEA)2PbI4 flakes with interferometric scattering (iSCAT) and photoluminescence (PL). The measurements show a clear and useful contrast: bare edges under a 385 nm LED move at about 100 nm/s and slow down, PMMA-coated edges move at a few nm/s, and fronts inside a flake around a 405 nm spot settle to a few nm/s. What is not established is the step in the title, that the slow fronts are intrinsic and independent of environmental species: the atmosphere is never changed, the interior of a bare flake has an open top face, and the PMMA film is not shown to be a barrier. Several quantitative statements about the laser experiment also disagree with the paper's own figures.

**In plain language.** The researchers filmed a light-sensitive material breaking down and saw it happen fast at exposed edges and much more slowly when coated or away from the edges. They conclude that the slow breakdown does not need air or moisture. They did not test that by taking air and moisture away, so it remains a possibility and not a result.

## 2. What the paper establishes

- iSCAT follows degradation fronts in these flakes and agrees with PL for about the first 150 s of the LED experiment; it also gives data where PL is too weak (A-03, E-03).
- Bare-edge fronts in the flake shown start near 100 nm/s and decelerate (B-01, B-02).
- Fronts around a point source are slow, depend on direction, and differ between flakes; the slow mean speed does not rise with power across three flakes, and it is stable against the detection threshold (C-03, C-04, C-07, C-12, C-13).
- PMMA-coated edges move at 1.5-6 nm/s, roughly ten times slower than bare edges (D-04).
- The fitted diffusivity is far above the cited iodide-ion value (B-07).
- Methods worth noting: simultaneous two-channel imaging, a written-out LED edge pipeline with a stated jitter bound, a threshold scan, a measured pump profile, and linked code and data (not opened here).

## 3. Main problems

### 3.1 Critical

#### I-1: "Independent of environmental species" is not tested (E-02)

No experiment in the paper changes or removes the atmosphere during illumination (samples were made and coated in N2, p. 12; runs are in air, p. 11). The inference rests on two configurations, the interior of a bare flake and a PMMA-coated edge, whose isolation is assumed (I-2). No defect is imaged, so "defect-assisted" rests on anisotropy. The laser and LED experiments also differ in wavelength and in irradiance at the front. A slow linear front is what a supply-limited reaction with environmental species could also give. This does not show the attribution is wrong; it has not been shown. Point-source and coated-edge runs in dry inert gas, vacuum or under hBN would decide it.

### 3.2 Major

#### I-2: The environmental comparison is not controlled (E-01, D-01, D-02)

The interior is described as "shielded from the environment by the surrounding material" (p. 10), but the flakes are bare on top. The paper's own reference [34] reports degradation that "starts at the surface", with slower layer-by-layer loss in the flake centre [C-001], and [18] reports initiation at edges and from the surface [C-002, abstract]. The PMMA film's thickness and barrier action are not shown, and coated flakes were also re-exfoliated, solution-coated and heated to 100 °C (p. 10, 12). LED irradiance and humidity are not stated. The tenfold slowdown (Fig. 4b) is real for these flakes; that atmosphere alone causes it is likely in part but not isolated.

#### I-3: The Deal-Grove mechanism rests on curve shape in one flake (B-04)

The fit is self-consistent and plausible. The change to linear fronts under PMMA fits outside supply but compares unmatched groups (I-2). No residuals or uncertainty on the crossover time are given, the same front gives about 30 s from iSCAT and 2 s from PL (the latter indistinguishable from √t), and no dependence on oxygen, humidity or irradiance tests transport through the degraded layer.

#### I-4: The crossover dose is not about 1 µJ/µm² (C-10)

![Measured pump profile and dose at the final radius](figures/figS7_pump_dose.png)

*What to look at: the filled circles (dose) lie at about 2-9 µJ/µm², not 1; the measured profile (black) stays at several percent of peak where the fronts move. From Fig. S7 of Arévalo Rodríguez et al., arXiv:2612.21829v1; CC BY 4.0; cropped.*

The text says the dose at crossover is about 1 µJ/µm² "in all datasets" (p. 10). Fig. S7 shows doses of about 2.3, 8.5 and 7 µJ/µm². The values agree far better than with a Gaussian pump, but a spread of nearly four over a 14-fold power range does not establish a common dose.

#### I-5: Power dependence of the fast stage is confounded (C-08)

Each power is a different flake, and at one power the fitted fast speed changes 15-fold with the detection threshold (Fig. S3). The reported trend (about 22, 47, 125 nm/s) may well be real; these data do not separate it from flake and analysis effects.

## 4. Minor and cosmetic points

- The sample is not lit by the probe alone outside the spot (p. 8): Fig. S7 shows pump tails beyond 1 µm. For 6.3 µW this review estimates a peak near 1.8 kW/cm², so 4 % of peak is about 70 W/cm² (digitised profile; 1.8-2.6 kW/cm² depending on how the tail below one camera count is treated). That the slow speed does not rise with power rests on p. 10 and Fig. S1, not on darkness (C-01).
- Fast speed quoted as 47.2-74.7 nm/s; Fig. 3d shows about 34-112 nm/s, and 47 is the median (C-09).

![Fitted speeds against direction](figures/fig3d_velocities.png)

*What to look at: the upper (orange) curve spans a factor of about 3.3. From Fig. 3d of Arévalo Rodríguez et al., arXiv:2612.21829v1; CC BY 4.0; cropped.*

- Velocities written in cm²/s (D-05); "over an order of magnitude" is about 9 for coated edges (D-06).
- PL and iSCAT fronts differ by about 2 µm late in Fig. 2a, and Fig. 2b has backward motion, not discussed (A-06). The stated SNR advantage of iSCAT is not quantified, and its jitter bound is the larger one (A-04, B-05).
- Spot FWHM from Fig. S7 is about 0.36 µm, not 0.25 µm (C-02); the Gaussian dose estimate works for one power, not two (C-14).
- Fig. S5 shows Deal-Grove matching or beating the shared two-step fit in several directions (C-05); ΔBIC = +955 assumes independent residuals (C-06).
- Figs. 3c-d (median v_f 47 nm/s, t_c 7.2 s) and Figs. S2, S3, 4b (77 nm/s; t_c 5.7 s in S2) report different fits of one dataset.
- [38] reports no substantial degradation under N2 over hours (D-07).
- √t was tested only with zero onset (B-03); "localized at the edges" omits slower surface loss (A-05); diffusivity bound needs its assumption stated (B-06); porosity is inferred (B-08); slow-speed power independence rests on three flakes (C-11); no Deal-Grove fit is shown for coated edges (D-03); "perovskites" generalizes from one compound and coating (E-04).
- The code and data link was not checked (E-05).
- Cosmetic: "perovksite" (Fig. 1, p. 7); "larger cr." (p. 12); "an over an order"; "PbI" for PbI2; "dichoric"; "The 2D fit applies 2" (p. 10); Fig. S2 caption says 16 directions and shows 12; the announced SI section on laser edge detection is missing.

## 6. References

Reference [37] supports its use. [35] supports the form of the law (abstract). [40] supports the analogy. [34] and [36] support in part: [34] also reports surface degradation, which bears against the shielding premise. [38] supports only in part the statement on inert atmospheres. [39] could not be judged from a one-line abstract. [18] was read as an abstract only.

## 7. Methods

The LED tracking is described well and the threshold scan and measured pump profile are useful checks. The gaps are environment control, irradiance reporting, replication, and consistency of the laser fits (see the methods file, topics 1-6).

## 8. What would settle the open questions

1. Point-source and coated-edge measurements in dry inert gas or vacuum, and on hBN-sealed flakes. (Resolves I-1 and much of I-2.)
2. Bare-edge speeds against O2 pressure and humidity at fixed, stated irradiance. (I-2, I-3.)
3. Several flakes per laser power, or power steps per flake, analysed at several thresholds. (I-5.)
4. Irradiance at the front for LED and pump; a single parameter table for the laser fits. (I-4.)

The first item addresses the Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: superresolution front tracking | established (as precision) |
| B-01: 80-100 nm/s slowing below 50 nm/s | established |
| B-04: Deal-Grove, transport-limited | established in part |
| C-07: slow, near-linear, anisotropic stage | established |
| C-08: power-dependent fast stage | established in part |
| D-04: coated edges linear at 1-10 nm/s | established |
| E-01: atmosphere sets edge dynamics | established in part |
| E-02: slow fronts independent of environment | not established |
| E-03: iSCAT complements PL | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PL readout drives degradation | 1 | Supported | — | Medium |
| A-02 | Below-gap probe does not photoexcite | 1 | Supported | — | Medium |
| A-03 | Superresolution tracking precision | 1 | Supported | — | Medium |
| A-04 | iSCAT preferred for higher SNR | 1 | Unsupported | Minor | Medium |
| A-05 | Degradation localized at edges | 1 | Partially Supported | Minor | High |
| A-06 | PL and iSCAT fronts agree throughout | 1 | Contradicted | Minor | High |
| B-01 | Edge speed under LED | 1 | Supported | — | Medium |
| B-02 | Front decelerates | 1 | Supported | — | High |
| B-03 | Square-root law rejected | 1 | Partially Supported | Minor | Medium |
| B-04 | Deal-Grove, transport-limited edge kinetics | 2 | Partially Supported | Major | Medium |
| B-05 | PL crossover difference due to SNR | 1 | Unsupported | Minor | Medium |
| B-06 | Diffusivity lower bound | 2 | Partially Supported | Minor | Medium |
| B-07 | Comparison with ionic diffusion | 1 | Supported | — | High |
| B-08 | Transport through porous degraded region | 2 | Partially Supported | Minor | Medium |
| C-01 | Only the probe outside the spot | 1 | Contradicted | Minor | High |
| C-02 | Spot width 250 nm | 1 | Contradicted | Minor | Medium |
| C-03 | Interior degradation is slow | 1 | Supported | — | High |
| C-04 | Anisotropy differs between flakes | 1 | Supported | — | Medium |
| C-05 | Two-step model beats Deal-Grove everywhere | 1 | Contradicted | Minor | Medium |
| C-06 | Residuals and BIC | 1 | Partially Supported | Minor | Medium |
| C-07 | Slow, linear, anisotropic stage | 2 | Supported | — | Medium |
| C-08 | Fast stage depends on laser power | 2 | Partially Supported | Major | Medium |
| C-09 | Fast speed range | 1 | Contradicted | Minor | High |
| C-10 | Crossover at a common dose of 1 µJ/µm² | 2 | Contradicted | Major | High |
| C-11 | Slow speed independent of power | 2 | Partially Supported | Minor | Medium |
| C-12 | Slow speed varies with direction | 1 | Supported | — | High |
| C-13 | Slow speed insensitive to threshold | 1 | Supported | — | High |
| C-14 | Gaussian dose estimate for two lower powers | 1 | Contradicted | Minor | High |
| D-01 | Interior shielded from environment | 2 | Partially Supported | Major | High |
| D-02 | PMMA isolates flakes | 2 | Unsupported | Major | Medium |
| D-03 | Linear fronts under PMMA | 2 | Partially Supported | Minor | High |
| D-04 | PMMA edge speeds and match to interior | 1 | Supported | — | Medium |
| D-05 | Velocity units in the comparison | 1 | Contradicted | Minor | High |
| D-06 | More than an order of magnitude slower | 1 | Partially Supported | Minor | High |
| D-07 | Degradation under inert atmosphere | 1 | Partially Supported | Minor | Medium |
| E-01 | Atmosphere sets edge dynamics | 2 | Partially Supported | Major | Medium |
| E-02 | Slow front is environment-independent, defect-assisted | 2 | Unsupported | Critical | High |
| E-03 | iSCAT as a complementary kinetics probe | 1 | Supported | — | High |
| E-04 | Encapsulation changes perovskite kinetics | 2 | Partially Supported | Minor | Medium |
| E-05 | Data and code are available | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Seitz et al. (2019) | full_text | corrected |
| C-002 | Fang et al. (2018) | abstract | confirmed |
| C-003 | Zu et al. (2020) | full_text | confirmed |
| C-004 | Aristidou et al. (2017) | full_text | confirmed |
| C-005 | Eames et al. (2015) | full_text | confirmed |
| C-006 | Deal et al. (1965) | abstract | confirmed |
| C-007 | Macpherson et al. (2022) | full_text | confirmed |
| C-008 | Taylor et al. (2019) | full_text | confirmed |
| C-009 | deQuilettes et al. (2016) | full_text | confirmed |
| C-010 | Juarez-Perez et al. (2018) | abstract | unverified |
| C-011 | Khenkin et al. (2020) | abstract | corrected |

## Appendix C: Limits of this review

- The code and data repository was not opened; this session may read only its own repository.
- [18], [35], [39] and the ISOS statement were read as abstracts only; repository hosts for [18] and [39] were not reachable. [34] and [40] were read as preprints.
- References without identifiers in the list were not record-checked.
- No value for the oxygen permeability of PMMA was verified; no finding rests on one.
- Numbers read from plots carry the reading errors stated; the pump integral uses a hand-digitised profile.
- The full text of the stability-reporting consensus [C-011] could not be opened (publisher returned 503), so it supports no specific reporting item here.
- No raw movies were available, so edge detection could not be tested.
