# Review of "Reversible Topotactic Transformation in Epitaxially Grown Few-Layer 1T-TaTe2 Films"

| | |
|---|---|
| Paper | arXiv:2612.23495v1 (published: doi:10.1002/advs.79135) |
| Notices on the paper | none found (arXiv abstract page; PubMed Central record) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that vacuum annealing turns few-layer 1T-TaTe2 films on bilayer graphene into a distinct Te-deficient phase, and that re-annealing under Te flux, but not without it, restores the original structure and electronic states. The forward change is well documented by ARPES. The reverse change, which gives the paper its title, is not shown with independent data: the RHEED images and ARPES maps labelled as recovered in Fig. S15b,c have the same image data as Fig. 1d,e and Fig. 2a,b, and the no-Te control (Fig. S15d) has the same image data as its starting state (Fig. S15a). The images do not show how this arose; the raw files would settle what belongs in these panels.

**In plain language.** The authors heat a film only a few atoms thick and its electrons start behaving very differently; that part is convincing. They then say adding tellurium puts it back the way it was. The pictures offered as proof of "back the way it was" match, pixel for pixel, pictures of films from before any tellurium was added back, so that step still needs to be shown.

## 2. What the paper establishes

- Annealing ML films at 470-500 C produces an electronic structure and Fermi surface unlike those at 340-400 C, seen with two polarisations (B-03, B-04, D-05).
- The change is time dependent at 470 C and saturates within an hour at 500 C; the 1 h and 3 h data are distinct acquisitions that agree (C-01, C-02).
- Similar spectra appear in 2 and 3 ML films (C-04).
- The first-order RHEED streaks keep their positions, so the film stays ordered with the same in-plane spacing (A-04).
- The authors' own conclusion that no tested structural model fits is supported (D-02). Lower-temperature phases agree with earlier work (A-06, B-01, B-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Recovery and control panels repeat other data (E-01, E-02, E-03, E-05, F-01)

- **ARPES.** S15b matches Fig. 2a, S15c matches Fig. 2b, and S15d matches S15a, each with an rms difference of 0.6 grey levels in 255 after rescaling (correlation 0.9998-0.9999). Two separate runs on one state (Fig. 3d, 3e) differ by 7.2.
- **RHEED.** S15b matches Fig. 1d, S15c matches Fig. 1e, and S15d matches S15a (rms 0.5-0.8, correlation 0.9999-1.0000). The similar but different states of S15a and Fig. S3a differ by 12. The Fig. 4 insets likewise match Fig. 1d-f.
- **Starting state.** S15a matches Fig. 1f and Fig. 2c, so each RHEED image and ARPES map in Fig. S15 is one already shown in Figs 1 and 2.
- **Consequence.** As published, neither recovery under Te flux nor its absence without Te is demonstrated. The abstract's "fully restores" and the title's "reversible" rest on these panels. The forward transformation is not affected.
- **What would resolve it.** The raw RHEED and ARPES files of the re-annealed films with acquisition times, shown in place of the current panels, or a repeated cycle.

![Recovered and control ARPES panels against the panels they repeat, with differences](figures/arpes_duplicates.png)

*Rows 1-3: the difference panel is flat. Row 4 shows how two separate measurements of one state differ. From Figs 2, 3 and S15 of Im et al., doi:10.1002/advs.79135; CC BY 4.0; cropped, converted to grey, rescaled, difference added.*

![RHEED panels of Fig. S15 against Fig. 1 and the starting state](figures/rheed_duplicates.png)

*Rows 1-4: the difference panel is nearly flat. Row 5 shows two similar but different states. From Figs 1, S3 and S15 of Im et al., doi:10.1002/advs.79135; CC BY 4.0; cropped, converted to grey, rescaled, guide lines, arrows and labels left out, difference added.*

### 3.2 Major

#### I-2: Te deficiency and reversibility-based identity of the phase are inferred (D-04, D-06)

No composition is measured, although core levels were recorded (p. 12 says stoichiometry cannot be determined from them without structural information). Te loss remains the likeliest explanation of a change that needs 470-500 C in vacuum, and prior work shows Te loss in other tellurides [C-008, C-009]. With the recovery not shown (I-1), a stoichiometric rearrangement or an irreversible Ta-rich phase is not excluded. The narrower statement that stands: annealing gives an ordered, epitaxially related state that plausibly is Te-poor. Flux-normalised Te 4d/Ta 4f ratios for each state would test it.

#### I-3: Te supply restoring the "thermodynamic hierarchy" (E-06)

This reading of the temperature-dependent recovery rests on the same panels as I-1.

## 4. Minor and cosmetic points

- Te 4d does not shift between 340 and 400 C (A-02), and Ta 4f7/2 moves about 0.07 eV more between 470 and 500 C (A-03).
- 3.70 ± 0.02 A has no described calibration (A-05); it equals the value of ref. 37 [C-001].
- The 340/500 C RHEED difference is 1-2 pixels without fits (A-07); the Ta2Te3 streak agreement is on broad shoulders (D-03).
- Above 550 C, "irreversible" and "Ta islands" are not tested (A-08).
- p-polarised Fermi surfaces are near-circular rings, not evidence of hexagonal symmetry (B-05); the Ta 5d/Te 5p selectivity is asserted (B-06).
- The time dependence shows slow kinetics, not by itself a composition change (C-03); thickness independence covers 1-3 ML on one substrate (C-05).
- The 1T-to-1H argument excludes a 1H 2x2 candidate only (D-01).
- "Prolonged annealing" without Te was 30 minutes according to Fig. S15 (E-04).
- The Ta-Te system is not limited to TaTe2 and TaTe4: Ta1.6Te is a stable Ta-rich phase [C-002, C-003] (F-02); it was made by reduction with Ta, not Te desorption, and its pairing is not shown to be unconventional [C-004] (F-03).
- Cosmetic: Fig. S3 (RHEED) is cited for an electronic-structure change (p. 10); publication dates are unfilled template text in v1.

## 6. References

Ref. 37 supports the low-temperature phase assignments and itself reports that those superstructures do not revert without Te [C-001]. Refs 19 and 24 are reported accurately as far as used [C-009, C-008]; ref. 24 also reports a reversible MoTe2 transformation, which the paper does not mention. Refs 38, 39, 47 and 48 support narrower statements [C-006, C-007, C-004, C-005]. Ref. 42, with 40 and 41, does not state the annealing-duration criterion as far as read [C-010, C-011, C-012]. Ref. 44 could not be opened [C-013].

## 7. Methods

Sound: identical ARPES geometry across temperatures, two polarisations, a time series and three thicknesses; in-situ transfer. Gaps: independence of the recovery data; no composition; RHEED positions without fits; no processing statement; no computational methods at all; no thermometry, repeats or cycle count; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Raw, time-stamped RHEED and ARPES files for the Te-flux and no-Te re-anneals, replacing Fig. 4 insets and Fig. S15b-d.
2. One sample taken through at least two transform and recover cycles, with EDCs overlaid on the as-grown film.
3. Te 4d/Ta 4f area ratios and coverage at each step.
4. Fitted RHEED positions on two azimuths, or LEED/STM of the 500 C phase.
5. Computational settings and structure files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Epitaxial registry retained | established |
| B-03: Distinct electronic state | established |
| D-04: Te-deficiency driven | established in part |
| D-06: Topotactic, not decomposition | established in part |
| E-01: RHEED recovery | not established |
| E-02: ARPES recovery | not established |
| E-03: Control without Te | not established |
| E-05: Full restoration | not established |
| F-01: Reversible transformation by Te redox | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ML growth | 1 | Supported | none | High |
| A-02 | Core-level shifts | 1 | Partially Supported | Minor | High |
| A-03 | Saturation above 470 C | 1 | Partially Supported | Minor | Medium |
| A-04 | Epitaxial registry retained | 1 | Supported | none | Medium |
| A-05 | Lattice constant | 1 | Partially Supported | Minor | Medium |
| A-06 | 340 and 400 C phases | 1 | Supported | none | Medium |
| A-07 | New superstructure at 500 C | 2 | Partially Supported | Minor | Medium |
| A-08 | Decomposition above 550 C | 1 | Partially Supported | Minor | Medium |
| B-01 | 340 to 400 C bands | 1 | Supported | none | Medium |
| B-02 | Agreement with earlier ARPES | 1 | Supported | none | Medium |
| B-03 | Distinct electronic state | 2 | Supported | none | High |
| B-04 | Fermi-surface change | 1 | Supported | none | Medium |
| B-05 | p-pol hexagonal symmetry | 1 | Partially Supported | Minor | Medium |
| B-06 | Orbital selectivity | 1 | Unsupported | Minor | Low |
| C-01 | Onset at 470 C | 1 | Supported | none | Medium |
| C-02 | Time dependence and saturation | 1 | Supported | none | Medium |
| C-03 | Not a simple equilibrium transition | 1 | Partially Supported | Minor | Medium |
| C-04 | 2 and 3 ML | 1 | Supported | none | Medium |
| C-05 | Intrinsic response | 2 | Partially Supported | Minor | Medium |
| D-01 | Not a complete 1T to 1H conversion | 2 | Partially Supported | Minor | Medium |
| D-02 | No model fits | 1 | Supported | none | Medium |
| D-03 | Ta2Te3 streak positions | 2 | Partially Supported | Minor | Medium |
| D-04 | Te-deficiency driven | 2 | Partially Supported | Major | Medium |
| D-05 | Not a rigid-band shift | 1 | Supported | none | High |
| D-06 | Topotactic, not decomposition | 2 | Partially Supported | Major | Medium |
| E-01 | RHEED recovery | 2 | Unsupported | Critical | High |
| E-02 | ARPES recovery | 2 | Unsupported | Critical | High |
| E-03 | Control without Te | 2 | Unsupported | Critical | High |
| E-04 | Prolonged annealing | 1 | Unsupported | Minor | High |
| E-05 | Full restoration | 2 | Unsupported | Critical | High |
| E-06 | Thermodynamic hierarchy | 2 | Unsupported | Major | High |
| F-01 | Reversible transformation by Te redox | 2 | Unsupported | Critical | High |
| F-02 | Ta-Te phase diagram | 1 | Contradicted | Minor | Medium |
| F-03 | Ta1.6Te as the same process | 1 | Partially Supported | Minor | Medium |
| F-04 | Recovery remains challenging | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hwang et al. 2022 (ref. 37) | full_text | confirmed |
| C-002 | Conrad et al. 1998 (ref. 45) | abstract | confirmed |
| C-003 | Cain et al. 2020 (ref. 46) | full_text | confirmed |
| C-004 | Tokumoto et al. 2024 (ref. 47) | full_text | confirmed |
| C-005 | Terashima et al. 2024 (ref. 48) | abstract | confirmed |
| C-006 | Feng et al. 2024 (ref. 38) | abstract | confirmed |
| C-007 | Di Bernardo et al. 2023 (ref. 39) | full_text | confirmed |
| C-008 | Pan et al. 2024 (ref. 24) | full_text | confirmed |
| C-009 | Lasek et al. 2022 (ref. 19) | abstract | confirmed |
| C-010 | Song et al. 2023 (ref. 42) | full_text | confirmed |
| C-011 | Sobota et al. 2021 (ref. 40) | full_text | confirmed |
| C-012 | Ryu et al. 2018 (ref. 41) | abstract | confirmed |
| C-013 | Garg and Krishnamurthy 1992 (ref. 44) | metadata | unverified |

## Appendix C: Limits of this review

- Image comparisons were made on the figures as published (arXiv PDF and SI document), not on raw data. They show that pixels agree, not why.
- Exact rms values depend on the cropping and alignment method; the gap between repeated and separate panels does not.
- Panels other than those named were not systematically screened for repetition.
- Refs 38, 41, 45 and 48 and ref. 19 were read as abstracts; refs 24, 37, 39, 40, 46, 47 as preprints. Ref. 44 was not read, so verification is partial. Refs 18, 26 and 49 were not record-checked.
- The DFT results could not be checked, since no settings are given. Core-level and RHEED values were read from figures.
