# Checklist and reference triage

Techniques central to the headline: THz emission spectroscopy of photocurrents (ad hoc items written), CPGE quantization analysis and first-principles calculation (ad hoc items written), soft X-ray ARPES (ad hoc items written).

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | Data availability |
| P-2 | Does each headline quantity carry a stated, propagated uncertainty? | C-UNCERTAINTY | Fig. 3 |
| P-3 | Is the absolute calibration described well enough to repeat? | C-UNCERTAINTY | Methods, SN2 |
| P-4 | Is there a control in which quantization is absent (e.g. undoped RhSi in the same setup)? | C-CONTROLS | Figs. 2, 3 |
| P-5 | Are alternatives to the CPGE interpretation tested by measurement? | C-CONTROLS | ED Fig. 2 |
| P-6 | Are processing and fitting steps (peak extraction, helicity difference, τ) described? | C-PROCESSING | Fig. 3 |
| P-7 | Is the evidence proportionate to a tier-3 claim? | C-EVIDENCE | Abstract |
| P-8 | Do conclusions match results? | C-EVIDENCE | Conclusion |
| P-9 | Does a quoted value depart from an established theoretical value without account? | C-EVIDENCE | C_exp, C = 2 |
| P-10 | Are values consistent across text, figures and captions? | C-CONSISTENCY | Fig. 1e, ED2, ED3, Fig. 3 |
| P-11 | Is the number of crystals and repeats stated? | C-STATISTICS | Methods |
| P-12 | Is the scatter consistent with the error bars? | C-STATISTICS | Fig. 3 |
| P-13 | Is the conversion from E_THz to β, including τ, independent of the theory being tested? (benchmark: Rees et al. report βτ, C-002) | ad hoc, THz photocurrent | Results |
| P-14 | Is the helicity dependence shown as the sin 2φ term of a QWP scan? (benchmark: Ni et al. RhSi, C-003) | ad hoc, THz photocurrent | ED Fig. 2 |
| P-15 | Are absorption, penetration depth and optical boundary factors given per wavelength? (benchmark: C-002) | ad hoc, THz photocurrent | SN2 |
| P-16 | Is the quantized value computed with spin degeneracy or spin-orbit coupling accounted for? (benchmark: C-003, C-004) | ad hoc, CPGE theory | Eq. M2 |
| P-17 | Is the calculation converged, with broadening, temperature and SOC stated? (benchmark: C-007) | ad hoc, CPGE theory | Methods |
| P-18 | Is the node binding energy extracted with an uncertainty from momentum/energy cuts? (benchmark: Cochran et al., C-008) | ad hoc, SX-ARPES | Fig. 1e |

Core-card items dropped: blinding and randomization (not meaningful for this kind of measurement).

Core cards are benchmarks for P-1 to P-12; ad hoc benchmarks are listed by citation id.

## Part B: Reference triage

The reference list gives no DOI or arXiv identifiers, so the batch record check was run on the deep-dived references in Phase 7 rather than on the whole list. No notice was found or looked for on the background references.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Rees 2020 | theoretical and experimental basis; prior RhSi result; τ and βτ | Intro, Methods-like text | matches (checked in Phase 7) | none found | high |
| [31] Ni 2020 | prior RhSi result; competing channels | Intro | matches | none found | high |
| [36] Ni 2021 | prior CoSi result | Intro | matches | none found | high |
| [47] Chang 2017 | Γ node charge +4 | Results | matches | none found | high |
| [18] de Juan 2017 | quantization formula | Intro, Eq. 3 | matches | none found | high |
| [22] Flicker 2018 | multifold quantization | Intro, Results | matches | none found | high |
| [32] Le & Sun 2021 | review | Intro | matches | none found | high |
| [33] Cochran 2023 | ARPES of the Ni-doped crystals; SOC below resolution | Intro, Results | matches | none found | high |
| [10] Avdoshkin 2020 | obstacles to quantization in gapless systems | Intro | matches | none found | medium |
| [35] de Juan 2020 | R-point contributions | Intro | matches | none found | medium |
| [28] Sanchez 2019, [37] Sanchez 2023 | ARPES background, SOC resolution | Intro, Results | not checked | not checked | medium |

Background, low priority, not checked: [1]–[9], [11]–[17], [19]–[21], [23]–[27], [29], [38]–[46], [48]–[52].

**Incomplete citations.** [34] (Wang et al.) has no venue, year or identifier; an arXiv record with the same title exists (arXiv:2603.14640).

**Relevant work not cited.** C. Le, Y. Zhang, C. Felser, Y. Sun, ab initio study of CPGE in chiral multifold semimetals, arXiv:2005.12220 (C-010): reports a plateau near 4β0 for RhSi with E_F at the fourfold point, which is the quantity this paper measures.
