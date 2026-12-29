# Review of "Oxygen Penetration and Transport Kinetics in Al1-xScxN Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.31682v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares oxygen depth profiles of one MOCVD and three sputtered Al1-xScxN films after air exposure and annealing. The qualitative observations largely stand: the MOCVD film's near-surface oxygen barely changes with exposure, and the sputtered films gain deeper oxygen signal with time and temperature. The quantitative kinetics do not. The diffusion coefficients come from straight lines on curved profiles, fitted over depth ranges that differ between films. When the profiles digitized from the figures are refitted over equal ranges, the 31% and 38% Sc films give nearly the same value, and the value does not rise with temperature. So the activation energies and the composition and template trends are not established.

**In plain language.** The study shows that oxygen gets into these films, and further into the sputtered ones. The numbers for how fast it moves depend mostly on which part of each curve was measured. Some graphs labelled as the same sample also disagree with each other.

## 2. What the paper establishes

- The MOCVD film's characteristic depth stays near 3 nm from 1 hour to 2 months in air (B-03), consistent with a passivating oxide (B-04), and its annealing changes stay within about 10 nm (C-01).
- The sputtered films' depth or deep signal grows with exposure time and temperature (B-05, C-02), the higher-Sc films reach deeper at room temperature (B-06), and the pattern is consistent with a grain-boundary contribution, without showing it (C-03).
- Growth conditions matter and capping is advisable (E-03, E-04).
- Methods done well: in-situ capping; a separate capped reference profiled for each film; Sc content calibrated against RBS references; limitations on composition, thickness, polarity and the Type-C approximation are stated (D-07, E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The kinetic numbers follow the fit window (D-01, D-02, D-03, D-04, D-05)

Calculation from the paper's figures. The tails are close to power laws, I ∝ x^-n (n ≈ 0.7–1.4), not Gaussians. The local slope of ln I against x² is then −n/(2x²), so D = 1/(4t|k|) = x²/(2nt): it grows with the square of the depth at which the line is drawn. The paper's lines sit near 15–34 nm for the 31% film (80 nm thick) and near 50–210 nm, mostly beyond 80 nm, for the 38% and Pt films, with no stated rule.

Digitized profiles (about ±15% in intensity) refitted over equal windows, D in cm²/s:

| Comparison (773 K) | Window | First | Second | Reported ratio |
|---|---|---|---|---|
| 38% vs 31% Sc, Fig. S10a, 24 h | 15–35 nm | 3.5e-17 | 3.4e-17 | 11 |
| same | 35–70 nm | 1.4e-16 | 1.1e-16 | 11 |
| Pt vs GaN, Fig. 3d, 24 h | 15–35 nm | 3.5e-17 | 5.8e-17 | 3.5 |
| same | 35–70 nm | 1.4e-16 | 2.3e-16 | 3.5 |

For the 38% film (Fig. S9b) at 373, 573 and 773 K the values are 1.2e-16, 6.9e-17, 6.5e-17 (35–70 nm) and 2.1e-16, 2.0e-16, 2.1e-16 (80–150 nm). The tail grows in height with temperature but its slope does not flatten, so no barrier follows. This test is possible only for the 38% film; together with the window dependence, it means the 0.04–0.11 eV values do not measure a mobility barrier. The tabulated pre-factors, 5e-17 to 5e-15 cm²/s, are also many orders below the usual hopping scale (order of magnitude, general knowledge). Time dependence points the same way: D from Fig. 4b falls from 2.1e-16 to 1.1e-16 between 12 and 96 h, and for the Pt film equal-window values differ 3 to 6 times between 24 and 96 h. The Gaussian form of Eq. (1) also corresponds to a fixed amount of diffusant, whereas an oxide- or air-fed surface is nearer a constant source.

![Redrawn profiles and equal-window fits](figures/redrawn_profiles.png)

*Left: curves carrying the same sample and condition labels in different figures. Right: 31% and 38% Sc films fitted over the same depth ranges. Digitized and redrawn from Figs. 3c, 3d, S9a and S10a of Zhang et al., arXiv:2612.31682v1; dashed fits and numbers added by this review.*

The authors could reply that most windows still give 1e-17 to 1e-15 cm²/s. That range follows from the depths (15–200 nm) and times (days) used, and does not fix a value for any film or temperature.

What would resolve it: identical windows or a global fit of the whole profile with a solution matched to the source condition, showing one D per temperature that holds across windows and anneal times.

### 3.2 Major

#### I-2: Curves with the same labels disagree (C-05)

At 773 K for 24 h, the Pt film reads 4.6e3 counts/cm² at 10 nm in Figs. 3c and S9a and 2.5e4 in Fig. 3d. The 38% GaN film reads 5.5e3 in Fig. 3d and 1.9e4 in Fig. S10a. The first Pt curve resembles the Fig. 3d GaN curve. The text and the Fig. 3 caption call the Fig. 3c film 31% Sc; if so, the two Pt curves are different samples, but the GaN-template conflict remains. Fig. S10b repeats Fig. 3d with a 48 h caption. Either curves are mislabelled or repeatability is a factor of several; in both cases the template contrast is not established. Resolve by naming the run behind every curve and repeating the profiles.

## 4. Minor and cosmetic points

- A-01: Fig. 1d shows about 0.35° for the GaN-template peak, not the stated 0.11° (Pt, 0.55°, agrees); the Scherrer size would be about 24 nm, not 77 nm, still above 16 nm for Pt. The narrower peak in Fig. 1c, which carries another composition label (Al0.68Sc0.32N), may be the source of the number.
- A-04: a θ-2θ (0002) width measures vertical coherence length, not the lateral grain size that sets grain-boundary density. The paper offers the link only as a possibility.
- B-02: the capped reference contains no intense surface oxide, so it cannot test for mixing or redeposition tails. The growth of the tail with temperature shows it is not all artefact; an oxidized no-penetration reference would tell how much is.
- A-03: the Pt film is 200 nm in Sec. 2.1 and 300 nm in Table S1 and the Summary.
- A-05: the AFM height image of the 38% film suggests about 2 nm rms, not 0.85 nm (low confidence).
- C-04: the time-series film is called 31% Sc in text and caption and 39% Sc in the panel title.
- D-06: the pre-factor "compensation" is a property of the same three-point fit.
- E-01: the polarities of the films are asserted without measurement or reference.
- Fig. S3a is labelled Al0.31Sc0.69N; reference [31] is a book review, not Crank's book; [32] concerns residual stress and is cited for the √t law.
- Annealing atmosphere is not stated anywhere, and there is no data availability statement.

## 6. References

Outside support for the qualitative points holds at abstract level: oxygen at grain boundaries [C-001], surface oxide [C-002], Sc-favoured oxidation [C-003], Sc enrichment [C-004]. The ScN passivation report supports the point only for ordered films [C-005]. One polarity source states moisture oxidation [C-006]; the other concerns adsorption [C-007]. Harrison's paper [C-010] and references [39], [10], [32] could not be read; [31] was seen only as a book review.

## 7. Methods

Depth profiling is described too briefly to judge depth resolution; capped references are good practice but do not cover surface-fed artefacts; the diffusion analysis lacks stated windows, time-independence and a regime check; several figures disagree; replication, annealing atmosphere and data are not reported.

## 8. What would settle the open questions

1. (Resolves I-1.) Refit all raw profiles with identical windows and with full-profile models; report D against window and time.
2. (Resolves I-1, I-2.) Replicate profiles on at least three pieces per film and condition, with run identifiers.
3. State the annealing atmosphere and handling; profile an oxidized no-penetration reference.
4. An 18O exposure with ToF-SIMS would separate incorporated from background oxygen.
5. Films of equal thickness, plan-view grain statistics, corrected XRD.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: MOCVD d0 barely changes | established |
| C-01: MOCVD annealing changes near surface | established |
| C-02: sputtered films, more subsurface O | established |
| C-03: consistent with grain-boundary contribution | established |
| D-02: D of 1e-17 to 1e-15 cm²/s | not established |
| D-03: activation energies 0.04–0.11 eV | not established |
| D-04: higher Sc, larger D | not established |
| D-05: Pt template, larger D | not established |
| E-03: growth and microstructure matter | established |
| E-04: capping important for ultrathin films | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | GaN-template (0002) width | 1 | Contradicted | Minor | High |
| A-02 | c-axis texture | 1 | Supported | none | High |
| A-03 | Thickness of the template pair | 1 | Contradicted | Minor | High |
| A-04 | Grain size as transport-path density | 2 | Unsupported | Minor | High |
| A-05 | Surface roughness values | 1 | Partially Supported | Minor | Low |
| B-01 | Depth-scale calibration | 1 | Supported | none | Medium |
| B-02 | Capped film as baseline | 2 | Partially Supported | Minor | Medium |
| B-03 | MOCVD d0 over months | 1 | Supported | none | Medium |
| B-04 | Self-limiting oxide | 1 | Supported | none | Medium |
| B-05 | PVD 31% d0 grows with time | 1 | Supported | none | Medium |
| B-06 | Higher-Sc films reach deeper | 2 | Supported | none | Medium |
| C-01 | MOCVD annealing changes stay shallow | 1 | Supported | none | High |
| C-02 | More deep oxygen in sputtered films | 2 | Supported | none | Medium |
| C-03 | Grain-boundary contribution | 2 | Supported | none | Medium |
| C-04 | Identity of the time-series film | 1 | Contradicted | Minor | High |
| C-05 | Pt vs GaN profiles at 773 K | 2 | Unsupported | Major | High |
| D-01 | Slope falls with anneal time | 2 | Partially Supported | Major | Medium |
| D-02 | Grain-boundary diffusion coefficients | 2 | Unsupported | Critical | Medium |
| D-03 | Activation energies | 2 | Unsupported | Critical | High |
| D-04 | Higher Sc, larger D | 2 | Unsupported | Critical | High |
| D-05 | Pt template, larger D | 2 | Unsupported | Critical | High |
| D-06 | Compensation by pre-factor | 2 | Unsupported | Minor | High |
| D-07 | Stated limit of the Type-C motivation | 1 | Supported | none | High |
| E-01 | Film polarity assignment | 1 | Unsupported | Minor | High |
| E-02 | Cited polarity dependence | 1 | Supported | none | High |
| E-03 | Growth and microstructure matter | 1 | Supported | none | Medium |
| E-04 | Capping for ultrathin devices | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., IEEE IUS 2022, oxidation of sputtered AlScN | abstract | confirmed |
| C-002 | Li et al., Appl. Phys. Lett. 121, 111602 (2022) | abstract | confirmed |
| C-003 | Rehm et al., Phys. Status Solidi RRL 19, 2400307 (2025) | abstract | confirmed |
| C-004 | Sandu et al., Phys. Status Solidi A 216, 1800569 (2019) | abstract | corrected |
| C-005 | More-Chevalier et al., Appl. Surf. Sci. 515, 145968 (2020) | abstract | confirmed |
| C-006 | Yoshikawa et al., Nanomaterials 6, 217 (2016) | full_text | confirmed |
| C-007 | Stolyarchuk et al., Sci. Rep. 8, 14111 (2018) | full_text | corrected |
| C-008 | Navickas et al., ACS Nano 11, 11475 (2017) | full_text | confirmed |
| C-009 | Mishin et al., Int. Mater. Rev. 42, 155 (1997) | abstract | confirmed |
| C-010 | Harrison, Trans. Faraday Soc. 57, 1191 (1961) | metadata | unverified |
| C-011 | Moe et al., Phys. Status Solidi A 220, 2200849 (2023) | abstract | confirmed |
| C-012 | Barton, Physics Bulletin 26, 500 (1975) | abstract | confirmed |
| C-013 | Gallardo-Mödinger et al., J. Appl. Phys. 138, 245701 (2025) | metadata | unverified |
| C-014 | Korbutowicz et al., J. Mater. Sci. Mater. Electron. 28, 13937 (2017) | metadata | unverified |
| C-015 | Pobedinskas et al., Thin Solid Films 522, 180 (2012) | metadata | unverified |
| C-016 | Wolff et al., Adv. Phys. Res. 3, 2300113 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw SIMS data are not available; all refits use curves digitized from embedded figure images, about ±15% in intensity. Differences of a factor of 3 or more are far outside this; differences below about 1.3 are not meaningful.
- Harrison (1961) and references [10], [32], [39] were not read; [1–7, 11–15, 18–26, 28, 29, 34–36, 42, 43, 45–51] were not opened, only their records checked or not.
- The equal-window test of temperature dependence was possible only for the 38% film.
- Depth-profiling practice items are unverified judgement.
