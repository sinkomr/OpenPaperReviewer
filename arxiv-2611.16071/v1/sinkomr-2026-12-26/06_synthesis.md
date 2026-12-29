# Review of "Mapping the High-Field Response of Superconducting Nanowire Single-Photon Detectors"

| | |
|---|---|
| Paper | arXiv:2611.16071v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the current at which a NbTiN nanowire detector reaches 200 dark counts per second as a function of field (to 14 T) and field angle, counts photons at 500 nm below about 0.5 T perpendicular, and relates pulse amplitude to that current. The strong anisotropy, the survival of dark counts to 14 T near parallel and the flat photon onset at low perpendicular field are shown directly. The "operating margin to 12 T" and the "practical route for deploying" are not established as detector performance: no photon was counted in high field or tilted geometry, and the margin is a difference between currents from two set-ups. Separately, the 2° curves of the effective-field scaling figure do not follow from the stated formula and angle; this does not affect the conclusion that the perpendicular component dominates.

**In plain language.** The study shows that the detector's wire stays superconducting in very strong magnetic fields if the field runs almost along the chip. It does not show that the device still detects light there. One of its comparison graphs also does not match the numbers in the graph it was made from.

## 2. What the paper establishes

- A large, ordered dependence of the dark-count current on field angle, with a measurable value to 14 T at a nominal 2.0° (C-01, C-02).
- At 5 K and 500 nm, a photon onset current that stays flat to about 0.4 T perpendicular while dark-count thresholds fall by about 5 µA, giving a plateau window that closes near 0.3 T (B-01, B-03, B-05).
- The perpendicular field component accounts for most of the angle dependence at 4 K, with departures near parallel (D-02, D-04, D-05, D-10).
- Pulse amplitude falls with field and temperature in step with the dark-count current over the ranges shown (E-01, E-02, E-05, E-06).
- A T_c(B) curve with a clear shoulder near 0.5 T (D-08), and in-situ rotation as a working way to map the angle dependence.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: High-field "operation" rests on dark counts and a borrowed photon threshold (C-03, F-03)

No photon counts were measured above about 0.5 T or away from perpendicular. Earlier parallel-field photon counting reaches 5–6 T [C-003, C-004], not 12 T. The 12 T margin is I_DCR,200 at 4 K, 2.0° (11.8 µA, Fig. 2a) minus a photon onset from a different cryostat at 5 K and at most 0.35 T perpendicular. With the text's ∼9 µA the margin is 2.8 µA; with the 9.6 µA plotted in Fig. 1c it is 2.2 µA; against the plateau onset (11.0 µA) it is 0.8 µA. The two set-ups disagree by about 3 µA at 5 K (Fig. 4c against Fig. 1b; the set-up of Fig. 4c is not stated). At 12 T and the nominal 2.0°, B⊥ = 0.42 T, above the ∼0.3 T the paper gives as the limit for normal operation (0.27 T if the angle is nearer 1.3°, see D-01). The assumption is stated on p. 2 but not in the abstract or summary. Field effects on the plateau depend on wavelength and width [C-005, C-012], so a 500 nm result does not carry over to the telecom design. **Resolution:** photon count rate against bias at multi-tesla near-parallel fields.

#### I-2: The pulse-amplitude link lacks the bias rule and orientation, and stops at 3 T (E-04)

Fig. 4b gives no angle. Its currents match the 22.6° trace (rms 0.27 µA) and not the perpendicular one (rms 5.5 µA). The sixfold fall in amplitude shows that the bias followed the current scale, as Eq. 1 would then require, but the rule used to set it is not stated, so the proportionality cannot be checked. No amplitude is shown above 3 T, against dark-count data to 14 T. **Resolution:** amplitude against bias current at stated angles and higher fields.

## 4. Minor and cosmetic points

- D-01: the statement that α = 0.00312 T⁻² improves the collapse is not shown (no comparison with α = 0), and the 2.01° curves of Fig. 3 do not follow from the formula. At 6 K the curve extends to 2.09 T, while 14 T gives at most 1.26 T. Fig. 3a is reproduced for 4.95°, 14.2°, 22.6° and 44.2°, but not for 2.01°. Whether α improves the 4 K collapse depends on the nearest-parallel angle (the maps of Fig. 2b, c start near 1.3°, not 2.0°) and on the normalisation. B⊥ dominance does not need α (D-02). **Resolution:** the numerical traces, angles and analysis behind Fig. 3.
- C-05: Figs. 2b and 2c are filled to a straight line from (2.7 T, 90°) to (14 T, 2°); about 43 % of the coloured area in the 4 K plot lies beyond the trace ends. The filled region concerns currents below about 5–6 µA, under the photon onset, so the guidance on usable angles stands; it should be left blank or marked.
- D-03: the summary's "common dependence on B⊥" does not hold near parallel; the 2.0° trace never reaches B⊥ = 0.55 T.
- D-06: the 6 K feature is a shoulder, not a non-monotonic dependence.
- D-07, D-09: the vortex-row precedents are theory or another width-to-ξ regime; the explanation of the T_c shoulder is untested.
- E-07: the "measured 250 mV" contour has no data shown (lowest plotted amplitude 0.29 V), and I_DCR along the 4 K contour runs from 5.3 to 6.8 µA.
- C-08, C-09, E-03: depend on a supplement that was not available.
- The onset current at 5 K is 9.05 µA in the inset of Fig. 1c and 9.6 µA in the main panel.
- Why the 4 K traces stop near 4.5–5 µA is not stated; the 100 mV threshold is a possible reason (hypothesis of this review).

![Recomputed and plotted 2 degree curves](figures/fig3a_two_degree_check.png)

*Compare the red curve (Fig. 2a data through the stated formula) with the orange one (what Fig. 3a plots). Redrawn from values digitised from Figs. 2a and 3a of Agarwal et al., arXiv:2611.16071v1; the straight part of the red curve bridges a digitisation gap.*

![Measured span of each trace against the coloured region](figures/fig2b_data_extent.png)

*Everything between the blue line and the red line is coloured in Fig. 2b but has no trace in Fig. 2a. Drawn from trace end points read from Fig. 2a of Agarwal et al., arXiv:2611.16071v1.*

## 6. References

Refs. 13 and 14 support the earlier 5–6 T operation; ref. 23 supports Eq. 1; ref. 24 supports the outlook. Refs. 11, 15, 17 (with 16 and 18) and 20 support narrower statements or other regimes. Ref. 12 was read as an abstract only and ref. 19 by title only; neither carries a finding.

## 7. Methods

In-situ rotation gives a dense angle series, and definitions of the threshold currents are explicit. Gaps: no photon counting at high field; no cross-check between cryostats; angle calibration, in-plane direction, bias rule of the pulse data and fit procedure unstated; unmarked interpolation; one device without error bars on the currents; data not yet accessible (an OSTI record lists a dataset DOI that did not resolve on 2026-12-26).

## 8. What would settle the open questions

1. Photon count rate and dark count rate against bias at 6, 12 and 14 T near parallel, in one cryostat. This settles I-1.
2. Amplitude against bias current with the angle stated, to higher fields. This settles I-2.
3. Release of the Fig. 2a traces, angles and the Fig. 3 analysis (D-01, C-05).
4. A parallel-alignment scan with uncertainty, and a zero-field comparison of the two cryostats.
5. The supplement (S1, S3, Figs. S1–S3).

There are no Critical findings; items 1 and 2 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: photon onset varies weakly, dark counts shift | established |
| C-01: strong anisotropy | established |
| C-02: dark counts to 14 T | established |
| C-03: operating margin to 12 T | established in part |
| D-02: perpendicular component dominates | established |
| E-04: same current scale sets pulse amplitude | established in part |
| F-03: practical route to deployment | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device geometry | 1 | Supported | none | Medium |
| A-02 | Transition onset | 1 | Supported | none | High |
| A-03 | High-field apparatus | 1 | Supported | none | High |
| B-01 | Weak field dependence of photon onset | 1 | Supported | none | High |
| B-02 | Consistent with distinct origins | 1 | Supported | none | Medium |
| B-03 | Dark-count thresholds shift together | 1 | Supported | none | High |
| B-04 | Onset nearly constant with temperature | 1 | Supported | none | High |
| B-05 | Perpendicular limit of about 0.3 T | 1 | Supported | none | Medium |
| C-01 | Strong anisotropy | 1 | Supported | none | High |
| C-02 | Dark counts to 14 T | 2 | Supported | none | High |
| C-03 | Operating margin to 12 T | 2 | Partially Supported | Major | High |
| C-04 | Higher temperature lowers the scale | 1 | Supported | none | Medium |
| C-05 | Maps as a guide to usable angles | 2 | Partially Supported | Minor | Medium |
| C-06 | Slope changes | 1 | Supported | none | High |
| C-07 | Consistent with vortex entry or reorganisation | 2 | Supported | none | Medium |
| C-08 | Critical current versus field | 1 | Cannot Evaluate | Minor | High |
| C-09 | Hairpin explanation of the symmetry | 1 | Cannot Evaluate | Minor | High |
| D-01 | α improves the collapse | 2 | Unsupported | Minor | Medium |
| D-02 | Perpendicular component dominates | 2 | Supported | none | Medium |
| D-03 | Common dependence on B⊥ at 4 K | 2 | Partially Supported | Minor | High |
| D-04 | Consistent with vortex-mediated suppression | 2 | Supported | none | Medium |
| D-05 | Vortex spacing estimate | 1 | Supported | none | High |
| D-06 | Feature at 6 K | 1 | Partially Supported | Minor | High |
| D-07 | Cited vortex-row precedents | 1 | Partially Supported | Minor | Medium |
| D-08 | T_c shoulder | 1 | Supported | none | Medium |
| D-09 | Cause of the shoulder and its weakness at 4 K | 2 | Unsupported | Minor | Medium |
| D-10 | Angular sensitivity | 1 | Supported | none | High |
| E-01 | Amplitude falls with field | 1 | Supported | none | High |
| E-02 | Fall time shortens | 1 | Supported | none | Medium |
| E-03 | Rise time lengthens | 1 | Cannot Evaluate | Minor | High |
| E-04 | Current scale determines amplitude | 2 | Partially Supported | Major | Medium |
| E-05 | Little consequence for normal operation | 1 | Supported | none | Medium |
| E-06 | Temperature series | 1 | Supported | none | High |
| E-07 | Contours as amplitude boundaries | 2 | Partially Supported | Minor | Medium |
| F-01 | Earlier operation at 5–6 T | 1 | Supported | none | High |
| F-02 | Higher fields not yet established | 1 | Supported | none | Medium |
| F-03 | A practical route for deployment | 2 | Partially Supported | Major | High |
| F-04 | Outlook on pinning and design | 1 | Supported | none | Medium |
| F-05 | Growing use in high-field platforms | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | Engel et al. 2012 (ref. 11) | full_text | confirmed |
| C-003 | Polakovic et al. 2020 (ref. 13) | full_text | confirmed |
| C-004 | Lawrie et al. 2021 (ref. 14) | full_text | confirmed |
| C-005 | Vodolazov et al. 2015 (ref. 15) | full_text | confirmed |
| C-006 | Vodolazov 2013 (ref. 17) | full_text | confirmed |
| C-007 | Morgan-Wall et al. 2015 (ref. 18) | full_text | confirmed |
| C-008 | McNaughton et al. 2022 (ref. 16) | full_text | confirmed |
| C-009 | Chibotaru et al. 2000 (ref. 19) | metadata | unverified |
| C-010 | Engel et al. 2008 (ref. 20) | full_text | confirmed |
| C-011 | Lusche et al. 2014 (ref. 12) | abstract | confirmed |
| C-012 | van der Maas et al. 2026 (ref. 24) | full_text | confirmed |
| C-013 | Kerman et al. 2006 (ref. 23) | full_text | confirmed |
| C-014 | JCGM 100:2008, uncertainty guide | metadata | unverified |
| C-015 | Wilkinson et al. 2016, FAIR principles | metadata | unverified |
| C-016 | Sarkar et al. 2026 (ref. 26) | full_text | confirmed |
| C-017 | OSTI dataset record 17432336 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement was not available.
- No numerical data were obtained; D-01, C-05, E-04 and the margin figures use values digitised from the embedded figure images (about ±0.2 µA, ±0.1–0.2 T).
- The unscaled 6 K traces are not shown, so the 6 K collapse was checked only for its range.
- Refs. 11, 13, 14, 15, 17, 18, 16, 23 were read as arXiv versions. Ref. 12: abstract only. Ref. 19: title only. Refs. 1–10, 21, 22, 25: records only.
- The methods benchmarks C-014 and C-015 were not opened.
