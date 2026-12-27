# Review of "Hybridization-brightened interlayer excitons in multilayer WSe2 controlled by sliding ferroelectricity"

| | |
|---|---|
| Paper | arXiv:2611.13264v1 |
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

The paper reports a high-energy interlayer exciton (h-IX) in few-layer WSe2 that brightens with thickness and responds to a sliding-ferroelectric interface. The field-tunable line is clearly present, is strongest in the 6L flake, and in a 3L/3L device depends on domain and field history. All eight headline claims hold only in narrower forms. The most important reason is that the ferroelectric control of the line is not isolated: the symmetric control device shows domain contrast only under field, not at zero field (so environment asymmetry or doping may contribute to the zero-field splitting), and the two lines followed under field are not unambiguously assigned to the two domains. The hybridization explanation of the thickness trend is plausible but rests on one flake per thickness and a calculation for two thicknesses whose total strength per layer does not rise.

**In plain language.** The authors shine light on stacks a few atoms thick of a semiconductor and see a sharp colour of emitted light that shifts when a voltage is applied. That observation is solid. Why it gets brighter in thicker stacks, and how much the built-in electric polarization of a specially aligned stack controls it, is less certain than the paper states.

## 2. What the paper establishes

- A line that shifts linearly with field appears in 4L, 5L and 6L flakes and not in 3L, and at −0.3 V/nm is strongest in 6L (A-03, A-04).
- Its slope is not ordered by brightness: 4L has the largest slope (A-07). The linear fits for 4L to 6L are shown with data points.
- Within the calculation, interlayer-rich states gain optical strength mainly from intralayer amplitudes and their interference (B-02, B-05); the decomposition is documented and sums correctly.
- In the asymmetric 3L/3L devices the h-IX differs between domains where the A exciton hardly does (C-01, C-04), and it shows an abrupt, history-dependent change under field (D-03, D-06).
- The limits of the time-resolved data are stated plainly by the paper (A-10).
- A symmetric dual-gated control device was built; its response depends on the domain under field (D-11), and its zero-field null result is reported.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The zero-field brightening and "bright" are stated more strongly than the spectra show (A-01, A-11)

At zero field only 6L has a distinct line; 3L to 5L show small bumps at the same energy, including 3L, where the paper finds no h-IX. Brightness is relative (no yield, no ratio to the A exciton, no linewidth), and the line is seen mainly under field or in particular devices. Resolution: background-subtracted, normalized intensities on more than one flake set.

#### I-2: The hybridization mechanism is not established (A-08, B-03, B-04, E-01)

The calculated window strength rises 1.46 times from 4L to 6L, about the ratio of layer numbers, although the share in interlayer-dominated states does rise (their strength 4.60 times). The "4-5-fold" measured ratio it is compared with is undefined: the zero-field spectra give about 4, other choices of field and baseline up to about 20, and it is emission set against absorption strength. No 5L calculation covers the measured step, and graphene quenching, population and interference are not tested. Hybridization brightening is known elsewhere [C-004, C-005], so the mechanism is plausible. Resolution: oscillator-strength measurement against thickness, or a spacer series; calculations for 3L and 5L per layer.

#### I-3: The field model does not follow a particular exciton (B-06)

The model fits the n-th eigenvalue of a spectrum with mean spacing 0.1 to 0.22 meV while the shift is 25 to 30 meV (S4.6, Fig. S5). Its agreement with the measured lengths therefore does not test them. Resolution: dipole-weighted field spectra or overlap-following.

#### I-4: Control by ferroelectric polarization is not isolated from device asymmetry and dipole orientation (C-03, D-05, D-11, E-02)

The 11 meV difference comes from two spots of the asymmetric device. In the symmetric device the domains are indistinguishable at zero field and differ only under field (p. 13, Fig. S8c). In Fig. 4 two lines cross near −0.05 V/nm and both persist over the whole loop; at zero field the line at the Pup energy is at least as strong as the other although the spot was in a Pdown domain. Two dipole orientations of a single exciton also give two branches of opposite slope [C-006]. None of this shows the assignment is wrong; it is not demonstrated. Resolution: field sweeps far from walls in each domain of a symmetric device.

#### I-5: Domain-wall motion is inferred, not tracked (D-04)

One loop shows an abrupt, hysteretic intensity change. Fig. 3b shows a Pup area enlarged after a negative field, which supports wall motion, but the images are not of the state before and after this loop, and charging or leakage is not shown to be absent. Resolution: repeated loops with maps before and after, and leakage current.

## 4. Minor and cosmetic points

- A-02: the Si Raman reference is about a third lower for 3L (Fig. 1a).
- A-05, A-06: the cited source [26] gives about 3.3 to 3.8 (h-BN) and 7.8 (WSe2), not 3 and 7; with 3.76 and 7.8 the lengths fall by about 11 per cent.
- C-06: the 2L/2L comparison shows only zero-gate spectra in another device, so it does not isolate thickness.
- C-02, C-05, D-10: map comparisons are by eye, between different states, and without contrast values.
- D-01, D-02: the 3L/3L slope reads nearer 0.19 than 0.209 e·nm; no fit shown.
- D-07: the Fig. 4c branch reads 0.10 to 0.11 e·nm, not 0.141 (colour-map reading).
- D-08: at zero field the two lines are of similar strength at the end of Fig. 4d.
- D-09: symmetric-device slopes lack tracked points.
- The quoted 0.214 V/nm does not equal 4 V over 20.44 nm of h-BN (0.196 V/nm) (p. 11).
- The S8 integration window differs between caption and text; no data-availability statement.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[5], [17], [18] and [31] (preprint read) support their use. [6] and [22] support it in part (other material or regime; abstracts read). [26] does not give the constants attributed to it and carries an author correction. The other references were checked by record only; [40] and [43] could not be checked.

## 7. Methods

Sound: fits shown for 4L to 6L; a symmetric control device; a fully specified GW-BSE set-up with a transparent optical decomposition. Gaps: intensity normalization and background (Topic 1); unshown 3L/3L fits and constants (Topic 2); domain identification and repeats (Topic 3); convergence and state following (Topic 4); sample numbers (Topic 5); no data statement (Topic 6).

## 8. What would settle the open questions

Most decisive first; items 1 and 2 address the findings on the ferroelectric claims and 3 and 4 those on thickness.

1. Zero-field and field-dependent spectra far from domain walls in both domain types of a symmetric device, with fitted branches.
2. Repeated switching loops with PL maps before and after and leakage current.
3. A second thickness series, normalized and background-subtracted, ideally with an h-BN spacer against graphene quenching.
4. Absorption or reflectance oscillator strength against thickness.
5. Field calculation following the bright state for 4L, 5L and 6L, with convergence tests.
6. Tracked peak positions for Figs. 4 and S8, and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Zero-field brightening with layer number | established in part |
| A-11: Bright, narrow high-energy IX | established in part |
| B-04: Redistribution explains the 6L brightening | established in part |
| C-03: Domain-dependent h-IX energies | established in part |
| D-04: Domain-wall motion gives hysteretic optical tracking | established in part |
| D-05: Stark responses distinguish the domains | established in part |
| E-01: Hybridization as a route to bright h-IX | established in part |
| E-02: Sliding ferroelectricity controls energy, dipole, emission | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zero-field brightening with layer number | 2 | Partially Supported | Major | Medium |
| A-02 | Si Raman reference independent of thickness | 1 | Contradicted | Minor | High |
| A-03 | Brightening at -0.3 V/nm | 2 | Supported | none | High |
| A-04 | No field response in 3L | 1 | Supported | none | High |
| A-05 | Stark slopes and separations, 4L to 6L | 2 | Partially Supported | Minor | High |
| A-06 | Dielectric constants attributed to ref. 26 | 1 | Contradicted | Minor | High |
| A-07 | Brightness and separation evolve differently | 2 | Supported | none | Medium |
| A-08 | Attribution to intra-interlayer hybridization | 2 | Partially Supported | Major | Medium |
| A-09 | Higher-energy emission 100 to 1000 times weaker | 1 | Supported | none | High |
| A-10 | Delayed PL component in 4L | 1 | Supported | none | High |
| A-11 | Bright, narrow high-energy IX | 2 | Partially Supported | Major | Medium |
| B-01 | Bright manifold near 2.34 eV | 1 | Supported | none | Medium |
| B-02 | Window dipole sum up 1.46 times | 1 | Supported | none | High |
| B-03 | 4.60-fold rise compared with observed PL | 2 | Partially Supported | Major | Medium |
| B-04 | Redistribution explains the 6L brightening | 2 | Partially Supported | Major | Medium |
| B-05 | Strength comes from intralayer amplitudes | 2 | Supported | none | High |
| B-06 | Field model captures the measured lengths | 2 | Unsupported | Major | Medium |
| C-01 | Parallel interface is polar | 1 | Supported | none | Medium |
| C-02 | KPFM and PL maps correlate | 2 | Partially Supported | Minor | High |
| C-03 | Domain-dependent h-IX energies | 2 | Partially Supported | Major | Medium |
| C-04 | Better fingerprint than the A exciton | 2 | Supported | none | Medium |
| C-05 | Spatial contrast down to sub-micron cavities | 2 | Partially Supported | Minor | Medium |
| C-06 | 2L/2L lacks the h-IX contrast | 2 | Partially Supported | Minor | Medium |
| D-01 | h-IX− slope and 4.88 Å | 2 | Partially Supported | Minor | Medium |
| D-02 | Dipole enhanced over 2H | 2 | Partially Supported | Minor | Medium |
| D-03 | Spectral weight transfer near −0.12 V/nm | 2 | Supported | none | High |
| D-04 | Domain-wall motion gives hysteretic optical tracking | 2 | Partially Supported | Major | Medium |
| D-05 | Stark responses distinguish the domains | 2 | Partially Supported | Major | Medium |
| D-06 | Positive-field switching near 0.18 V/nm | 2 | Supported | none | Medium |
| D-07 | h-IX+ slope of 0.141 e·nm | 2 | Contradicted | Minor | Medium |
| D-08 | Remanent state on the return sweep | 2 | Partially Supported | Minor | Medium |
| D-09 | Symmetric-device slopes agree | 2 | Unsupported | Minor | Medium |
| D-10 | Domains resolved at 0.066 V/nm | 2 | Partially Supported | Minor | Medium |
| D-11 | Symmetric device confirms ferroelectric origin | 2 | Partially Supported | Major | Medium |
| E-01 | Hybridization as a route to bright h-IX | 2 | Partially Supported | Major | Medium |
| E-02 | Sliding ferroelectricity controls energy, dipole, emission | 2 | Partially Supported | Major | Medium |
| E-03 | Ross oscillator-strength figure | 1 | Supported | none | High |
| E-04 | High-lying IX in bilayer WSe2 | 1 | Supported | none | Medium |
| E-05 | Field-revealed IX under molecular gating | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao, W. et al., Evolution of electronic structure in atomically thin sheets of WS2 and WSe2, ACS Nano 7, 791-797 (2013) | full_text | corrected |
| C-002 | Laturia, A., Van de Put, M. L. & Vandenberghe, W. G., Dielectric properties of hexagonal boron nitride and transition metal dichalcogenides: from monolayer to bulk, npj 2D Mater. Appl. 2, 6 (2018) | full_text | confirmed |
| C-003 | Laturia, A., Van de Put, M. L. & Vandenberghe, W. G., Author Correction: Dielectric properties of hexagonal boron nitride and transition metal dichalcogenides, npj 2D Mater. Appl. 4, 28 (2020) | full_text | confirmed |
| C-004 | Kovalchuk, S. et al., Revealing hidden interlayer excitons in 2D bilayers via hybrid molecular gating, Nat. Commun. 16, 9893 (2025) | abstract | confirmed |
| C-005 | Feng, S. et al., Highly tunable ground and excited state excitonic dipoles in multilayer 2H-MoSe2, Nat. Commun. 15, 4377 (2024) | abstract | confirmed |
| C-006 | Lin, K. Q. et al., Ultraviolet interlayer excitons in bilayer WSe2, Nat. Nanotechnol. 19, 196-201 (2024) | abstract | confirmed |
| C-007 | Vizner Stern, M. et al., Interfacial ferroelectricity by van der Waals sliding, Science 372, 1462-1466 (2021) | abstract | corrected |
| C-008 | Ross, J. S. et al., Interlayer exciton optoelectronics in a 2D heterostructure p-n junction, Nano Lett. 17, 638-643 (2017) | full_text | confirmed |

## Appendix C: Limits of this review

- Values from figures were read from 300 dpi crops of rasterized colour maps without colour bars; raw data were not available.
- Sources C-004 to C-007 were read at abstract level. Journal versions of [5], [31] were not compared with the preprints.
- References outside the reading list were checked by record only; [40] and [43] not at all.
- The GW-BSE calculations were not rerun or compared with independent calculations.
- No person has checked this review.
