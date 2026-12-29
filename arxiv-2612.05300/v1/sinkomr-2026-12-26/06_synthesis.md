# Review of "Mapping the rich exciton landscape in the layered BiI3: Bright, Dark, and Defect-Bound States"

| | |
|---|---|
| Paper | arXiv:2612.05300v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper separates photoluminescence features of BiI3 into a momentum-dark exciton (A) and two defect-bound excitons (B, C), using two spots, temperature and power series, reflectance, a calculation and one time-resolved trace. The spectra differ clearly between the spots, and the energy of A agrees with the calculation. The assignments are plausible but not unambiguous. Several supporting arguments do not hold: the activation energy of C, the stronger phonon coupling as a sign of a dark state, and the nanosecond lifetime. No finding is Critical. The most consequential ones are that the assignments are stated more firmly than the tests allow, and that "long-lived carrier reservoirs" lacks lifetime evidence, entirely so for point defects.

**In plain language.** Light emitted by this crystal comes in slightly different colours from a smooth patch and from a rough edge. The authors offer a sensible explanation for each colour, but the tests shown do not rule out others. No measurement shows how long energy stays trapped at defects.

## 2. What the paper establishes

- The smooth and edge spots give different emission spectra at 80 K (A-01), with peak positions and widths that agree with the plots (B-01, B-02).
- A reflectance resonance at 2.05 eV broadens and weakens on heating (B-04, B-07), and the fitted X shift parameters reproduce the data (C-07).
- All peaks move to lower energy on heating (C-06).
- Peak C saturates with excitation power, as a limited number of traps would (D-02). Its position does not move with power, which argues against laser heating as the cause.
- The calculated absorption-to-emission separation of about 60 meV matches the X-to-A separation (E-02).

The side-by-side use of reflectance, temperature, power and first-principles emission spectra is a sound design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No lifetime data for point defects (F-08)

The abstract names point-like defects as long-lived carrier reservoirs. Time-resolved data (Fig. 6, p. 8) were taken on flat regions only and are attributed to A; C and B at the defective spot have no lifetime measurement. The saturation of C shows that defect states can be filled, not how long they hold carriers. "Long-lived" should be removed, or time-resolved PL of those peaks added.

#### I-2: The lifetime of the slow emission is not established (F-02, F-07)

In Fig. 6b the signal and the instrument response coincide from the peak to about 1% of it, and separate near 600 ps, as the paper says. Beyond that the signal's apparent e-folding time is about 0.4-0.5 ns (read from the figure, not deconvolved; the response's is about 0.26 ns). No fit supports "few nanoseconds". A weak floor after 2.4 ns cannot be assigned a lifetime in a 3 ns window. The cited crystal study gives components up to 1.3-1.5 ns [C-003, abstract]. A deconvolved fit over a longer window is needed.

#### I-3: The upper limit on the activation energy of C does not follow (C-04, E-04)

Eq. 1 obeys ln[I(T1)/I(T2)] <= (E_Q/k_B)(1/T1 - 1/T2), so the fall of C from 80 to 85 K and from 80 to 100 K requires E_Q of at least about 60 ± 8 and 55 ± 5 meV. The text states an upper limit of 50 ± 10 meV and uses its smallness as evidence for a point defect. The other arguments (Lorentzian line, fast quenching, saturation) and the location at an edge do not separate point defects from edge or stacking defects.

#### I-4: The dark-exciton assignment is supported less than stated (E-03, C-09)

The energy match with the calculation supports the assignment. The added argument, stronger phonon coupling of the PL peaks, does not: from Fig. 3c,d, between 80 and 150 K, C shifts 20.5 ± 1.5 meV and X 21 ± 2 meV. The quoted S values come from different temperature ranges and different treatment of the phonon energy, and C, assigned to a defect, would pass the same test. Phonon replicas would identify a phonon-assisted line.

#### I-5: The B assignment and the overall discrimination are not unambiguous (E-05, F-05, F-06)

B is tied to the edge spot, and its emission lies 61 meV above that of C, which favours a shallower state. No measurement shows the trap depth, and its quenching energy (200 meV) is the largest reported. The data come from one spot of each kind. Heating, edge or stacking states and fit ambiguity are not excluded.

## 4. Minor and cosmetic points

- 60 ± 10 meV for X is called an estimate of the binding energy in agreement with [33, 34]. [34] calculates 140 meV and quotes 180 meV from experiment [C-001]; [33] studies MoSe2/CrSBr [C-002]; the paper's own p. 7 gives 140 meV. The 60 meV should be called a quenching activation energy (C-01).
- The 120 meV for A describes the data above 100 K only; its curve starts near 0.68 where the data are 1.06 (C-02).
- "The only intrinsic dark exciton" conflicts with [34], which finds further dark states [C-001]; "the lowest" would be correct (F-04).
- The text gives a 90 meV red shift for C; the paper's energies give 148 meV, and 87 meV for B (B-05).
- Fig. 4d and its legend say B', the text says B at Spot 2 (D-03).
- On p. 5 the text refers to the rise of B where B' is meant.
- Fig. 3 caption says (f) for (d); "Ag photon energy" should be phonon (p. 6).
- Ref. [23] is volume 6, not 1. Ref. [25] has no location.
- The intensity factor 2.32 cannot be checked from normalized spectra (A-02); iodine vacancies are not identified (A-03).
- A Lorentzian line shape is not supported as a point-defect signature by the cited works that were read (B-03).
- A's linearity is over less than a decade (D-01); the red shift of A alone does not exclude the bright state (B-06, E-06).
- B and B' differ in quenching energy (C-03, C-05, C-08); thermal trapping is untested (C-10); the fast decay is not separable from the response (F-01, F-03).
- The dominant phonon in the calculation rests on unsupplied material (E-01).

## 6. References

[29] supports its use. [34] supports the L dark exciton and not the 60 meV agreement. [33] supports the form of Eq. 2 only. [22] and [23] do not support point-defect Lorentzian lines. [32] and [59] support nanosecond-order components in part (abstracts). [21] was read as an abstract that does not mention iodine vacancies; [24] and [26] could not be read.

## 7. Methods

The two-spot comparison and the combination of probes are sound. Gaps: fit details are in the missing supplement; the Arrhenius treatment of A and C does not support their statements as written; the power range is under a decade; the time-resolved trace is not deconvolved; one spot per condition; no data statement; calculation details not available.

## 8. What would settle the open questions

Smallest set for the main findings: (1) time-resolved PL of B and C at the defective spot; (2) deconvolved fits over a longer window, with temperature stated; (3) phonon replicas of A at low temperature.

Then: (4) Arrhenius parameters with covariance; (5) power series over two decades; (6) several spots and crystals; (7) antibunching or nanoscale mapping for C.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-03: A is the lowest momentum-dark exciton | established in part |
| E-04: C is localized at point-like defects | established in part |
| E-05: B is bound to a shallow defect | established in part |
| F-05: unambiguous discrimination | established in part |
| F-06: general criteria | established in part |
| F-07: dark excitons as long-lived reservoirs | established in part |
| F-08: point defects as long-lived reservoirs | established in part (as carrier traps; "long-lived" is not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | spot dependence of Zone II | 1 | Supported | none | High |
| A-02 | intensity ratio and defect emission | 1 | Partially Supported | Minor | Medium |
| A-03 | iodine-vacancy assignment | 2 | Unsupported | Minor | Medium |
| B-01 | A lineshape values | 1 | Supported | none | High |
| B-02 | B and C lineshape values | 1 | Supported | none | Medium |
| B-03 | Lorentzian line at point defects | 2 | Unsupported | Minor | Medium |
| B-04 | X energy and width | 1 | Supported | none | High |
| B-05 | red-shift values | 1 | Contradicted | Minor | High |
| B-06 | A is not the bright exciton | 2 | Partially Supported | Minor | Medium |
| B-07 | reflectance resonance with temperature | 1 | Supported | none | High |
| C-01 | X Arrhenius activation and literature | 2 | Contradicted | Minor | High |
| C-02 | A binding energy | 2 | Partially Supported | Minor | Medium |
| C-03 | B binding energy | 2 | Partially Supported | Minor | Medium |
| C-04 | C activation upper limit | 2 | Unsupported | Major | High |
| C-05 | B' fit values | 2 | Partially Supported | Minor | Medium |
| C-06 | energy redshift of all peaks | 1 | Supported | none | High |
| C-07 | X Varshni-type parameters | 1 | Supported | none | High |
| C-08 | B and B' are one state | 2 | Partially Supported | Minor | Medium |
| C-09 | stronger coupling supports dark origin | 2 | Unsupported | Major | High |
| C-10 | thermally assisted trapping | 2 | Unsupported | Minor | Medium |
| D-01 | A power law | 1 | Partially Supported | Minor | Medium |
| D-02 | C sublinear and point defects | 2 | Supported | none | Medium |
| D-03 | B nearly linear | 2 | Unsupported | Minor | Medium |
| E-01 | calculated PL peak | 2 | Cannot Evaluate | Minor | Medium |
| E-02 | calculated 60 meV separation | 2 | Supported | none | Medium |
| E-03 | A is the lowest dark exciton | 2 | Partially Supported | Major | Medium |
| E-04 | C is point-defect localized | 2 | Partially Supported | Major | Medium |
| E-05 | B bound to shallow defect | 2 | Partially Supported | Major | Medium |
| E-06 | B and C are not the bright exciton | 2 | Partially Supported | Minor | Medium |
| F-01 | two-component decay | 1 | Partially Supported | Minor | High |
| F-02 | few-nanosecond component | 2 | Unsupported | Major | High |
| F-03 | suppression of defect recombination | 2 | Unsupported | Minor | Medium |
| F-04 | only intrinsic dark exciton | 2 | Contradicted | Minor | High |
| F-05 | unambiguous discrimination | 2 | Partially Supported | Major | Medium |
| F-06 | general criteria | 2 | Partially Supported | Major | Medium |
| F-07 | dark excitons as long-lived reservoirs | 2 | Partially Supported | Major | Medium |
| F-08 | point defects as long-lived reservoirs | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cervantes-Villanueva et al. 2024 | full_text | confirmed |
| C-002 | Huang et al. 2025 | full_text | confirmed |
| C-003 | Brandt et al. 2015 | abstract | confirmed |
| C-004 | Wu et al. 2021 | full_text | confirmed |
| C-005 | Moody et al. 2015 | full_text | confirmed |
| C-006 | Gosetti et al. 2024 | full_text | confirmed |
| C-007 | Agekyan et al. 2022 | abstract | confirmed |
| C-008 | Tiwari et al. 2018 | abstract | confirmed |
| C-009 | Lifshitz and Bykov 1995 | none | unverified |
| C-010 | Schmidt et al. 1992 | abstract | confirmed |
| C-011 | Kaifu 1988 | none | unverified |


## Appendix C: Limits of this review

- The Supplemental Material, including Fig. S1, was not supplied and no location is given.
- [24] and [26] were not reached; [21], [32], [59] and Schmidt et al. were read as abstracts only; repository copies of [32] and [59] were refused by the network policy.
- [33], [34], [23] and [29] were read as arXiv preprints.
- Values were read from figures; no raw data are available. The C peak positions against power were fitted to the plotted points of Fig. 4b.
- The alternative of stacking-fault excitons rests on recollection.
- The other references were checked as records only, or not at all.
