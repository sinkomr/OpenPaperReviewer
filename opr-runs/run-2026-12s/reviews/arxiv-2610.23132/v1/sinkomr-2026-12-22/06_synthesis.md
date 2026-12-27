# Review of "Light-induced local control of magnetic anisotropy and domain pattern in Co/Pt multilayers"

| | |
|---|---|
| Paper | arXiv:2610.23132v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 400 nm femtosecond pulses write a helicity-dependent domain imbalance in a Co/Pt multilayer at 1.2 mJ/cm2 and harden it permanently at 5 mJ/cm2. The central observations stand: opposite helicities give opposite contrast, the hardened tracks have domains about 2–2.5 times larger and switching fields up to about twice the matrix value, and a uniformly exposed piece has a much harder in-plane loop. The weaker parts are the statement that low fluence leaves intrinsic properties unaltered (no data shown, and one observation in the paper points the other way), the structural mechanism (no structural measurement; the cited source does not address it), and an out-of-plane coercivity quoted as 36 mT where the figure shows about 47 mT. The main reason for caution is that the explanation and the "unchanged" statements go further than what was measured.

**In plain language.** A laser can be used to draw magnetic patterns in a very thin metal film: gentle pulses leave marks that a magnet can erase, and stronger pulses change the film for good. Both effects are shown. Why the strong pulses do this, and whether the gentle ones leave the material completely untouched, has not been established.

## 2. What the paper establishes

- Helicity-dependent writing at 1.2 mJ/cm2, with contrast that reverses with helicity (B-01, B-04), similar domain shapes (B-02) and a symmetric demagnetized reference (B-03). The observation is compatible with reported wall-motion mechanisms (B-07).
- Larger domains in 5 mJ/cm2 tracks, 0.9 to about 2.2 µm (C-01, C-02, C-03).
- Local switching field from about 18 mT to about 32–38 mT along tracks (D-01, D-02, D-04), persistent after field cycling (D-05).
- A clear rise in effective perpendicular anisotropy of a rastered piece: the in-plane loop saturates at about twice the field with unchanged moment (E-02, E-04, E-06, E-10, F-03).
- Two qualitatively different regimes in one film (G-03). Using several techniques that agree on the direction of the change is a strength of the work. Stable low-moment MFM imaging was achieved in exposed areas (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Intrinsic properties unaltered" at low fluence is not shown (B-09, B-10, B-11)

No loop from a 1.2 mJ/cm2 track appears in the paper and no sensitivity is given; anisotropy and magnetization were not measured at this fluence. Sec. 2 reports that walls in exposed areas resist the MFM tip more than in pristine ones and infers a slight coercivity increase. The conclusion's argument, that erasing the written state by a field shows the properties are unaffected, does not follow: the hardened 5 mJ/cm2 regions saturate too (Fig. 3b). What would resolve it: before and after loops with uncertainties, and VSM on a piece rastered at 1.2 mJ/cm2.

#### I-2: The annealing and interface mechanism has no structural support (F-01, F-02)

The data show an irreversible magnetic change. "Thermal annealing", "structural relaxation" and preserved interfaces are not measured. Reference [31] is cited for preserved interfacial integrity, but its abstract [C-004], and a preprint of related content, report switching dynamics only; its published full text was not read. An uncited study reports that single pulses mix Co/Pt interfaces and lower anisotropy and coercivity [C-002, abstract], under different conditions and with the opposite sign. The paper itself lists interface changes and interdiffusion as possible origins (p. 5), but the abstract and Conclusions assert annealing and p. 9 asserts preserved interfaces. Intermixing into a higher-anisotropy alloy, seed or cap diffusion, or strain change remain open. What would resolve it: XRR, XRD or TEM with element mapping.

## 4. Minor and cosmetic points

- Global out-of-plane Hc after exposure is quoted as 36 mT, "similar to the local observations", but the Fig. 4 inset crosses zero near ±47 mT (±2 mT). The anisotropy rise and the local (Fig. 3) coercivity are unaffected, but the rastered VSM piece need not be equivalent to the tracks. A corrected value and both sets of exposure parameters are needed (E-07).
- α_eff = 0.040 combines a local Hc with a global Hk; from one piece it is about 0.052–0.055 against 0.049 pristine, so it does not fall (E-09).
- Keff: the plotted tangent gives 0.85 T, not 0.9 T (230 against 244 kJ/m3); Js = 0.68 T is assumed without a thickness or uncertainty (E-05).
- The coercivity map is not purely local: matrix between tracks reads 28–29 mT (D-06).
- Unsupported or overstated: spin-torque mechanism (B-08), grayscale control (D-07), pinning change "confidently ruled out" (D-08), A, Tc and electronic structure unchanged (E-03), "perfectly identical" moment (E-01), sharp collective reversal for the global loop (E-08), lithography-free structuring (G-04), "high-resolution imaging" of the 5 mJ/cm2 widths (C-04).
- Raster parameters are not given (A-03); the data statement is not met (A-04).
- Fig. 1 caption and frames disagree on panels (c) and (d) (B-05); the "right MFM histogram peak (negative phase shift)" is on the left (B-06); Fig. 3 caption says blue, plot shows black Before/After (D-03).
- Two citations print as "[?]"; several reference URLs are bare domains.
- Histograms in Fig. 1f compare 100 nm and 80 nm lift heights.
- The 50 % softening attributed to [23] could not be checked (G-01).
- Not contradicted by anything opened: the novelty statement (G-02, low confidence), and the lift-height inference as hedged (A-02).

## 5. Concerns raised at intake

None; standard review.

## 6. References

[20] supports its use. [22] supports laser modification of anisotropy; its abstract does not show it describes this film. [24] supports. [7] does not support the sentence on collective reversal. [31] does not support the sentence on interfacial integrity (abstract and preprint; published full text not read). [23] could not be accessed. A reader would expect Schuppler et al. 2006 to be discussed. Two reference-list errors: the volume and page given for [16] belong to a paper by the same authors on FePt films, "Chemical order induced by ion irradiation in FePt (001) films" [C-010], not to the printed title; [19] is in Science Advances 7, eabf3096 (2021), not Nature Communications 12, 5780 [C-011].

## 7. Methods

Sound: agreement of image, map and loop on the track/matrix contrast; hard-axis loops that show the anisotropy rise without model assumptions; a helicity reversal as an internal control. Gaps: exposure parameters, structural characterization, uncertainties and replication counts, comparable MFM conditions, consistent samples for derived ratios, and deposited data.

## 8. What would settle the open questions

1. XRR, XRD or cross-section TEM on pristine and exposed pieces.
2. Loops and VSM at 1.2 mJ/cm2.
3. The Fig. 4 data, a corrected coercivity and full exposure parameters.
4. A fluence series with Hc, Keff and domain size.
5. Uncertainties, repeat locations and data deposit.

There are no Critical findings. Items 1 and 2 resolve the two Major issues.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-03: dual-regime local control | established |
| B-04: reversible helicity-dependent accumulation | established |
| B-10: intrinsic quasistatic properties unaltered | established in part |
| F-01: localized thermal annealing / structural relaxation | established in part (irreversible hardening, not the mechanism) |
| E-04: enhanced effective PMA | established |
| D-02: twofold local coercive field | established |
| C-02: domain width 0.9 to 2.2 µm | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | stable MFM imaging at 80 nm | 1 | Supported | none | Medium |
| A-02 | lift height suggests raised coercivity | 2 | Supported | none | Low |
| A-03 | uniform raster scan of VSM piece | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | all data included | 1 | Contradicted | Minor | High |
| B-01 | helicity-dependent track contrast | 1 | Supported | none | High |
| B-02 | domain morphology unchanged | 1 | Supported | none | Medium |
| B-03 | equal up/down areas after AC demagnetization | 1 | Supported | none | Medium |
| B-04 | reversible helicity-dependent accumulation | 1 | Supported | none | Medium |
| B-05 | caption panel assignment | 1 | Contradicted | Cosmetic | High |
| B-06 | which histogram peak dominates for σ+ | 1 | Contradicted | Cosmetic | High |
| B-07 | consistent with helicity-dependent wall motion | 1 | Supported | none | Medium |
| B-08 | driven by spin torques assisted by heating | 2 | Unsupported | Minor | Medium |
| B-09 | no change in local loops at low fluence | 1 | Cannot Evaluate | Major | High |
| B-10 | intrinsic quasistatic properties unaltered | 2 | Partially Supported | Major | Medium |
| B-11 | erasability shows properties unaffected | 2 | Unsupported | Major | High |
| C-01 | larger domains in the track | 1 | Supported | none | High |
| C-02 | domain width from 0.9 to 2.2 µm | 2 | Supported | none | Medium |
| C-03 | Gaussian profile tracks local dose | 1 | Supported | none | Medium |
| C-04 | confirmed by high-resolution imaging | 1 | Unsupported | Minor | High |
| D-01 | pristine Hc about 18 mT | 1 | Supported | none | High |
| D-02 | twofold local coercivity increase | 2 | Supported | none | Medium |
| D-03 | Fig. 3b caption against legend | 1 | Contradicted | Cosmetic | High |
| D-04 | local Hc peaks follow cumulative dose | 1 | Supported | none | Medium |
| D-05 | irreversible modification | 1 | Supported | none | Medium |
| D-06 | map reconstructs local coercivity | 2 | Partially Supported | Minor | Medium |
| D-07 | precise grayscale control | 2 | Unsupported | Minor | High |
| D-08 | pinning decrease ruled out | 2 | Partially Supported | Minor | Medium |
| E-01 | identical saturation moment | 1 | Partially Supported | Minor | High |
| E-02 | Ms change ruled out as cause | 1 | Supported | none | Medium |
| E-03 | Tc, electronic structure and A unchanged | 2 | Unsupported | Minor | High |
| E-04 | effective PMA enhanced | 2 | Supported | none | High |
| E-05 | Keff values 103 and 244 kJ/m3 | 2 | Partially Supported | Minor | Medium |
| E-06 | in-plane saturation field doubled | 1 | Supported | none | High |
| E-07 | out-of-plane Hc 18 to 36 mT in VSM | 1 | Contradicted | Minor | High |
| E-08 | high squareness and collective reversal | 1 | Partially Supported | Minor | Medium |
| E-09 | alpha_eff 0.048 to 0.040 | 2 | Contradicted | Minor | High |
| E-10 | coercivity rise attributed to anisotropy | 2 | Supported | none | Medium |
| F-01 | localized thermal annealing and structural relaxation | 2 | Partially Supported | Major | Medium |
| F-02 | interfacial integrity preserved, cited to [31] | 2 | Unsupported | Major | Medium |
| F-03 | tailoring via intrinsic anisotropy | 2 | Supported | none | Medium |
| G-01 | 50 % softening reported by Talapatra | 1 | Cannot Evaluate | Minor | Low |
| G-02 | effect remains unexplored | 2 | Supported | none | Low |
| G-03 | dual-regime local control demonstrated | 2 | Supported | none | Medium |
| G-04 | paves way to lithography-free structuring | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Quessab et al. 2018 [7] | abstract | confirmed |
| C-002 | Schuppler et al. 2006 | abstract | confirmed |
| C-003 | Riddiford et al. 2025 [20] | abstract | confirmed |
| C-004 | Medapalli et al. 2017 [31] | abstract | confirmed |
| C-005 | Kisielewski et al. 2014 [22] | abstract | confirmed |
| C-006 | Talapatra and Mohanty 2016 [23] | metadata | unverified |
| C-007 | Novakovic-Marinkovic et al. 2020 [24] | abstract | confirmed |
| C-008 | JCGM 100:2008 | metadata | unverified |
| C-009 | Wilkinson et al. 2016 | abstract | confirmed |
| C-010 | Ravelosona et al. 2000 (FePt; located at the volume and page of [16]) | abstract | confirmed |
| C-011 | Afanasiev et al. 2021 [19] | abstract | confirmed |

## Appendix C: Limits of this review

- Citation verification is partial: [23] and the uncertainty guide JCGM 100:2008 were not read (hosts not reachable), so G-01 is not judged and the standard-practice statements citing JCGM rest on an unverified source; sources marked "abstract" were not read in their published full text.
- Publisher and repository hosts were blocked or refused from the review environment.
- Books [28]–[30] and method references [25]–[27] were not opened.
- Values read from figures and colour scales carry the stated reading uncertainties.
- No raw data were available. No supplementary material exists.
- The novelty search was not exhaustive.
