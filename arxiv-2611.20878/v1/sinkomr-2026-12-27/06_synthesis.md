# Review of "Optical writing of Dzyaloshinskii Néel-type skyrmions"

| | |
|---|---|
| Paper | arXiv:2611.20878, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that trains of circularly polarized 3 ps pulses write reversed domains in a Ta/MgO/[Pt/Co(0.85 nm)]3/Pt/Ta film, that Lorentz TEM shows their walls to be Néel-like, and that asymmetric expansion in an in-plane field fixes the sign and size of the Dzyaloshinskii–Moriya interaction (DMI), which is said to exceed the value needed to make the walls purely Néel. The writing, the lack of wall contrast at zero tilt and the one-sided expansion are shown. The quantitative conclusion is not. The speed data do not resolve the minimum from which the DMI field is read, and the threshold comparison mixes an effective-medium threshold with an interfacial DMI value: on a like-for-like basis, in the effective-medium approach the paper states, its own numbers put D at about 0.36 of the threshold, not above it.

**In plain language.** The authors used laser flashes to draw small magnetic bubbles in a very thin metal film and looked at them with light and electron microscopes. The pictures support that the bubbles are made and that their edges have the expected general structure in the few cases examined. The measurement meant to show why they have that structure does not yet give a reliable number, and the comparison built on it does not hold as written.

## 2. What the paper establishes

- Reversed domains are written optically, with the final state depending on fluence and initial magnetization (A-01, A-02, A-04). The initial-state comparison is a useful control for helicity dependence.
- The walls of the imaged domains show no visible contrast at zero tilt and reversing contrast on tilting, the signature of walls with no detectable Bloch component (B-02). The paper correctly notes that this does not give chirality (B-08).
- Domain expansion under a perpendicular field pulse is strongly one-sided when an in-plane field is applied (C-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The DMI does not exceed the threshold as claimed (D-02, D-03, D-05, E-03)

*Calculation from the paper's inputs.* The threshold quoted, 0.2 mJ/m², is reproduced by Eq. (1), Dthr = 2µ0Ms²/(π²/(t ln 2) + π/Δ), with the effective-medium values fMs (f = 0.298), t = 8.55 nm and Δ = 8.6 nm (0.19 mJ/m²). The DMI it is compared with, D = Δ·Ms·B_DMI = 0.22 ± 0.11 mJ/m², uses the Co-layer Ms = 1310 kA/m. Converted to the same basis, D_eff = 0.067 ± 0.034 against 0.19; or, in interfacial units, 0.22 ± 0.11 against 0.63. The reading most favourable to the paper, a single isolated 0.85 nm layer, gives a threshold of 0.25: the central D is still below it, but within the uncertainty the two cannot be told apart. That reading ignores interlayer coupling and is not the approach the paper states; it would not show that D exceeds the threshold.

| Δ (nm), assumed | D_eff (mJ/m²) | Effective threshold (mJ/m²) |
|---|---|---|
| 5.5 | 0.043 | 0.17 |
| 8.6 | 0.067 | 0.19 |
| 15 | 0.117 | 0.20 |

The result depends most on B_DMI (D is proportional to it): B_DMI would need to be about 56 mT, not 20 mT, to reach the threshold at Δ = 8.6 nm. Eq. (1) is a one-dimensional wall estimate in an effective medium; it does not capture layer-dependent walls [C-010].

The Conclusion also calls 0.22 ± 0.11 mJ/m² the *threshold* and says it is sufficient, whereas page 6 gives it as the measured value (D-03). The defect-free homochirality argument (D-05) and "stabilized solely by the Dzyaloshinskii–Moriya interaction" (E-03) rest on D > Dthr. No measurement tests stability without DMI, and the micromagnetic runs use D = ±1.2 mJ/m² and a 100 mT field.

This does not show that the walls are not Néel: the images suggest they largely are, and Ms, Δ and D of this film are not measured independently. **Would resolve it:** measured Ms and anisotropy of this stack, an independent D (e.g. Brillouin light scattering), and three-layer micromagnetics at those values.

#### I-2: The DMI field, sign and speeds are not determined by the data shown (C-02, C-03, C-04, C-05)

![Wall speed against in-plane field](figures/figS3b_speed_vs_Hx.png)

*Blue (left edge): the four points and their error bars are compatible with a flat line, so the minimum near 20 mT comes from the drawn curve. From Fig. S3b of Khusyainov et al., arXiv:2611.20878v1; licence not checked; cropped and rescaled.*

- The left-edge speed is about 1×10⁻⁴ m/s at all four fields, with error bars spanning a factor of 2 to more than 10. No minimum is resolved, and only one sign of Hx is measured. The cited method uses both signs and finds a symmetry axis [C-002]; Pt/Co/Pt data can also depart from the simple model [C-008].
- The speeds cannot be reconciled with the images: 0.025 m/s over a 0.1 s pulse is 2.5 mm, while the frames are about 370 µm wide. Fig. 4c (about 50 mT) shows an advance of about 52 µm, near 5×10⁻⁴ m/s, roughly six times below the plotted curve. In Fig. S3a no left-edge step visibly exceeds about 3 µm, against the 10 µm that the plotted 1×10⁻⁴ m/s implies. Other pulse lengths may have been used; none is stated.
- The asymmetry is consistent with one preferred wall sense. Fig. 4 draws Hz upward and marks D > 0 by an inward wall moment, but the core polarity relative to the film normal is not stated in words and no reversal of Hx or Hz is shown.
- Uniformity of D over hundreds of microns is inferred from one expansion site.

**Would resolve it:** v(Hx) for both signs, both domain polarities, several Hz, with displacements, pulse lengths and repeats.

### 3.2 Major

#### I-3: LTEM sensitivity to a Bloch component or wall defects is not established (B-03, B-04, B-05, B-06, B-07, E-04)

The simulations use −100 µm defocus, called typical experimental conditions, while the images needed −15 mm; size, Ms and thickness also differ. *Order-of-magnitude estimate of this review* (1D straight wall, Fresnel propagation, 300 kV, 2.55 nm Co): the ratio of zero-tilt Bloch contrast to tilted Néel contrast is about 1–2 at −100 µm (no blur) but 0.4–0.7 at −15 mm, and 0.17–0.30 with 100 nm blur at either defocus (15–25° tilt). It depends strongly on the assumed blur and ignores partial coherence. So a partial Bloch component could hide in the noise more easily than Fig. 2d suggests. The defect test (Fig. 3c) is simulated for a ~200 nm object with long Bloch segments, not for the ~10 µm domain measured. The induction-map match is by eye on one noisy map. **Would resolve it:** simulations at experimental conditions with noise, giving a bound on the Bloch angle and the shortest detectable segment. Falsifier for the Néel assignment: a reproducible zero-tilt wall contrast after averaging.

#### I-4: Two domains stand for all (B-01)

One deterministic and one stochastic domain are tilted; the number examined is not stated. A count of domains tested and how many passed would settle it.

#### I-5: The novelty statement conflicts with cited work (E-02)

Refs 4 and 7 of the paper report laser writing of DMI-chiral Néel skyrmion bubbles in an ultrathin film [C-004] and of Néel skyrmions in Fe3−xGaTe2 [C-005]. A narrower advance (helicity-dependent writing in Pt/Co with LTEM on the same film) may be new; that was not searched.

## 4. Minor and cosmetic points

- "Reliably" deterministic rests on one exposure per condition (A-03); 200 nm domains are not shown (A-06).
- Fig. 1 caption fluences (1.76, 1.88, 1.96) differ from the panel and text (1.73, 1.83, 2.00) (A-05).
- D = ±1.2 mJ/m² is attributed to Metaxas et al., which reports no DMI; its A is 22 pJ/m against 14 used (C-06). The simulations are illustrative (C-07).
- The effective-medium threshold is presented as an interfacial minimum (D-01). Eq. (1) saturates at large thickness and is not almost linear for tens of repeats (D-04).
- Dipolar degeneracy holds for Bloch walls; multilayer stray fields can select layer-dependent senses (E-01).
- Chirality control is set by the film and not demonstrated (E-05). No speed is measured; the write shown takes about 0.4 s (E-06).
- Editorial: the anisotropy value is missing from the micromagnetics Methods; "pJ/m³" for exchange; in-plane field printed as Bz; 40 versus 50 mT for the symmetric-expansion pulse; two figures numbered S3; refs 4 and 26 are duplicates.

## 6. References

Read in full (preprint versions): [4], [7], [19], [33], [35], [44], [46], [47], [48], [50], [51]. [50] supports Ms and Δ, not D. [48] supports the method, not the one-sided four-point form used. [4] and [7] bear against the novelty statement. [35] supports the tilt-contrast reading. [49] could not be opened. The other references were checked for bibliographic record only.

## 7. Methods

The writing experiments with two initial states and the untilted-plus-tilted LTEM design are sound. The gaps are unmatched image simulations, a creep analysis that departs from the cited method, material parameters borrowed from another film, and no domain counts, error analysis or data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.
1. v(Hx) at both signs and both polarities, with raw displacements and pulse lengths.
2. Ms, anisotropy and an independent D of this stack, with a like-for-like threshold and three-layer micromagnetics.
3. LTEM simulations at −15 mm and real domain size, with noise.
4. Tilt and azimuth series on several domains, with counts.
5. Repeated writing statistics and beam size.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: nucleation tunable between deterministic and stochastic | established |
| B-02: no contrast at zero tilt, reversal on tilting | established |
| C-01: asymmetric expansion | established |
| B-05: induction map matches Néel, Bloch absent or too faint | established in part |
| B-07: same topology as a Néel skyrmion | established in part |
| C-04: positive DMI and written chirality | established in part |
| E-03: fixed-chirality skyrmions stabilized solely by DMI | established in part |
| E-04: comprehensive multiscale reconstruction | established in part |
| C-03: B_DMI = 20 ± 10 mT | not established |
| D-02: D exceeds the threshold | contradicted |
| D-03: threshold 0.22 ± 0.11 mJ/m², sufficient | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Four magnetic states | 1 | Supported | none | High |
| A-02 | Threshold shift between initial states | 1 | Supported | none | High |
| A-03 | Reliable deterministic switching at 1.83 mJ/cm² | 1 | Partially Supported | Minor | Medium |
| A-04 | Tuning between deterministic and stochastic | 1 | Supported | none | High |
| A-05 | Fluences in the Fig. 1 caption | 1 | Contradicted | Cosmetic | High |
| A-06 | Domain sizes 200 nm to 20 µm | 1 | Partially Supported | Minor | Medium |
| B-01 | All laser-induced domains are the same | 2 | Unsupported | Major | High |
| B-02 | Null at zero tilt and reversal with tilt | 1 | Supported | none | High |
| B-03 | Simulation imaging conditions | 1 | Contradicted | Major | High |
| B-04 | Bloch contrast is stronger than Néel | 2 | Partially Supported | Major | Medium |
| B-05 | Induction map matches Néel; Bloch absent or too faint | 2 | Partially Supported | Major | Medium |
| B-06 | Wall defects would be seen | 2 | Partially Supported | Major | Medium |
| B-07 | Same topology as a Néel skyrmion, defect-free | 2 | Partially Supported | Major | Medium |
| B-08 | LTEM does not give chirality here | 1 | Supported | none | High |
| C-01 | Expansion is asymmetric under in-plane field | 1 | Supported | none | High |
| C-02 | Extracted wall speeds | 2 | Unsupported | Major | Medium |
| C-03 | B_DMI = 20 ± 10 mT | 2 | Unsupported | Critical | High |
| C-04 | Positive DMI and written chirality | 2 | Partially Supported | Major | Medium |
| C-05 | DMI uniform over hundreds of microns | 2 | Unsupported | Major | High |
| C-06 | D = ±1.2 mJ/m² from reference 50 | 1 | Contradicted | Minor | High |
| C-07 | Micromagnetics explains the asymmetry | 2 | Partially Supported | Minor | Medium |
| D-01 | Threshold DMI of 0.2 mJ/m² | 2 | Partially Supported | Minor | Medium |
| D-02 | D exceeds the threshold | 2 | Contradicted | Critical | Medium |
| D-03 | Conclusion: threshold 0.22 ± 0.11 and sufficient | 2 | Contradicted | Critical | High |
| D-04 | Threshold grows linearly with thickness | 1 | Partially Supported | Minor | High |
| D-05 | Degeneracy strictly broken; defect-free homochirality | 2 | Unsupported | Major | High |
| E-01 | Dipolar fields preserve chiral degeneracy | 1 | Partially Supported | Minor | Medium |
| E-02 | Novelty: unexplored | 2 | Contradicted | Major | High |
| E-03 | Fixed-chirality skyrmions stabilized solely by DMI | 3 | Partially Supported | Major | Medium |
| E-04 | Comprehensive reconstruction from nm to µm | 2 | Partially Supported | Major | Medium |
| E-05 | Chirality control for devices | 2 | Partially Supported | Minor | Medium |
| E-06 | Faster racetrack and reservoir devices | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Metaxas et al. 2007 | full_text | confirmed |
| C-002 | Je et al. 2013 | full_text | confirmed |
| C-003 | Thiaville et al. 2012 | full_text | confirmed |
| C-004 | Je et al. 2018 | full_text | confirmed |
| C-005 | Li et al. 2024 | full_text | confirmed |
| C-006 | Benitez et al. 2015 | full_text | confirmed |
| C-007 | Pöllath et al. 2020 | full_text | confirmed |
| C-008 | Lavrijsen et al. 2015 | full_text | confirmed |
| C-009 | Hrabec et al. 2014 | full_text | confirmed |
| C-010 | Legrand et al. 2018 | full_text | confirmed |
| C-011 | Khusyainov et al. 2026 | full_text | confirmed |
| C-012 | Lemesh et al. 2017 | metadata | unverified |

## Appendix C: Limits of this review

- All sources that were read were read as arXiv preprints; published versions were not opened. The record of [44] (C-007) carries an erratum (doi:10.1016/j.ultramic.2021.113224) that was not opened. [49] was not read (publisher PDF not served; repository hosts refused by the session network settings).
- No raw data or code is available. Values read from figures carry reading errors of about 10–20 %.
- The Bloch-contrast and threshold calculations are this review's estimates, with the assumptions stated. The threshold input combination behind the paper's 0.2 mJ/m² is inferred, since the paper does not list it.
- Core-checklist benchmark sources were not opened; no verdict rests on them.
- No search for uncited prior work was made.
