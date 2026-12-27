# Review of "Ferroelectric Switching in x-cut MgO-doped Thin-Film Lithium Niobate: Implications for Periodic Poling and Domain-Wall Electronics"

| | |
|---|---|
| Paper | arXiv:2611.02233v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports PUND switching-current loops and second-harmonic images of 600 nm x-cut MgO-doped lithium niobate films with coplanar electrodes. At its standard ramp rate (4×10^4 kV/(mm s)) the data are clear: switching current is separated from a larger capacitive background, the polarization is bulk-like, the forward coercive field is about 32 kV/mm and reverse switching is incomplete. The interpretation that fast ramps account for most of the high field is well motivated and survives in a narrower form. The quantitative claims around it are weaker than stated: both ends of the quoted 24–40 kV/mm range come from loops at the limits of the setup (the fastest one is read at the pulse's peak voltage), the geometry effects rest on one loop per layout, with a single planar device, and the third named contribution was not measured.

**In plain language.** The authors measured how strong a voltage is needed to flip the polarization in a thin crystal film used in optical chips. They show that it is high when the voltage is ramped very quickly, which largely explains why it looked unusual. Some of the finer conclusions, such as the effect of electrode shape, need more samples before they can be relied on.

## 2. What the paper establishes

- A working PUND measurement on sub-nanocoulomb switching charge at kilovolt drive, with raw traces shown (A-03, B-01).
- A switchable polarization of about 0.72 C/m^2, consistent with bulk values, using nominal dimensions (B-02).
- A forward coercive field of about 32 kV/mm at 4×10^4 kV/(mm s) in finger devices (C-01), and about 36 kV/mm at 1×10^5 (from C-02).
- About 85 % of the charge switches back in the device shown (E-01).
- In narrower forms: most of the gap to slow-ramp bulk fields can be explained by ramp rate (C-07); SHM is consistent with a residual unswitched layer at depth (E-03).
- No earlier systematic study of this kind was found (A-02, low confidence).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The extreme ramp-rate points are not reliable (C-02, C-03)

At 4×10^5 kV/(mm s) the pulse peaks near 42.5 kV/mm and the loop crosses zero at +41 and −40 kV/mm, with polarization still changing at the peak and saturating only on the falling flank (Fig. 9a, b). The statement that the peak voltage does not influence switching is asserted without an amplitude series and cannot be assumed for this loop (C-03, Unsupported). At 4×10^3 the polarization reaches 1.6–1.8 times P_S from drift. The text notes both rates are at the setup's limits, but the abstract quotes 24–40 kV/mm without that caveat. Resolution: an amplitude series at the fastest rate and a drift-free slow measurement.

#### I-2: A single power law and the split between dynamics and film properties are under-constrained (C-04, C-07)

The joint exponent reproduces (0.112 from digitised points; 0.115 without the fastest point), and TFLN-only extrapolations (8.8–12.5 kV/mm at 1.8 kV/(mm s)) bracket the measured bulk 10.7 kV/mm. That is the paper's strongest argument. The paper states that bulk and film data do not overlap in rate (p.18), but the abstract and conclusion do not carry this: only two film points are unaffected by setup limits, and bulk alone (α = 0.132) predicts fields 13–21 % above the film values. A common trend is supported to roughly 20 % in field, not a single law over five decades. Resolution: film data between 10^2 and 10^4 kV/(mm s), or a bulk crystal at film rates.

#### I-3: Geometry effects are not separated from device scatter, and the coplanar contribution was not measured (D-04, D-05, D-06, D-07, F-02)

The finger/planar difference in E_C,f is 1.1 kV/mm at 1 kV/mm field resolution, against a single planar device. Three finger devices of different length agree at 32 kV/mm, which speaks for small forward scatter, but their E_C,b differ by up to 4 kV/mm, non-monotonically, and the device count is not stated. The internal field also depends on how E_C is defined on a loop that does not close (about 3 and 4 kV/mm if half the reverse swing is used, instead of 2.0 and 3.4). The coplanar-electrode contribution to the forward field is an expectation (the paper puts it at about 1 kV/mm or less and says it cannot quantify it), yet the abstract lists it as identified. Conclusions on the origin of imprint and on retention therefore do not follow; retention was not measured. Resolution: replicate devices per geometry, sidewall-versus-surface electrodes, and time-dependent imprint data.

#### I-4: Buried, electrically isolated domains are inferred, not observed (E-03)

The open loop and reduced SHM intensity support incomplete reversal. A given SHM reduction corresponds to two possible depths [C-002] (the paper's choice agrees with the loop charge), the cited simulations use other optical settings, the analysis is not documented, and isolation and nucleation order were not observed. Resolution: a cross-section with PFM or etching.

#### I-5: Guidance for poling and devices goes beyond what was tested (F-01)

No grating duty cycle or uniformity, pulse shape, wall conduction, cycling or retention was measured. The results are useful starting points (ramp rate matters; length up to 3 mm does not change E_C). Resolution: periodic poling at several rates with duty-cycle statistics.

## 4. Minor and cosmetic points

- A-01: the abstract says poling consistently needs more than 30 kV/mm; Table I has recipes at 25–30 kV/mm.
- A-04: the values attributed to Nagy and Reano could not be checked.
- B-03: P_S is insensitive to stoichiometry [C-007], so it cannot test for Li out-diffusion.
- B-04: unchanged SHM intensity alone cannot show inversion.
- C-05: the works cited for a congruent-LN exponent range concern a doped tantalate, a theory and triglycine sulphate [C-003, C-004, C-005].
- C-06: the paper's ref. 93 reports an exponent for a thin LN film [C-006].
- C-08: two recipes succeed about 30 % below the 'lower bound' curve; most others lie on or above it.
- C-09: Table I gives a raised temperature only for the recipe above the curve, not for the one below it (ref. 75 not opened).
- C-10: ref. 107 reports 11–21 kV/mm for MgO:LN, not 4.5–10 [C-001].
- D-01: E_C is unchanged with length, but poling quality was not compared.
- D-02 (cosmetic): capacitive current does not scale with area (2.7 for a factor of 6).
- D-03 (cosmetic): the electrode voltage drop can reach about 10 mV, not below 1 mV; still negligible.
- E-02: the 100 kV/mm tests are not shown.
- Wording errors ('the the', 'homogenenous', 'Yamen') do not affect conclusions.

## 6. References

The SHM reference supports depth sensitivity, with a two-valued contrast (ref. 67). The bulk ramp-rate reference supports the rate dependence but not the 4.5–10 kV/mm range it is also cited for (ref. 107, abstract). Refs. 115, 117 and 118 do not support the congruent-LN exponent range. Refs. 70, 80, 19 and 54 could not be judged from abstracts.

## 7. Methods

Sound: PUND with raw traces at the standard rate, imaging before and after each switching step, a bulk reference crystal. Gaps: no device counts or scatter; extreme ramp rates outside the usable window; E = U/d; undocumented SHM quantification; no data statement.

## 8. What would settle the open questions

1. Amplitude series at 4×10^5 and a drift-free measurement at 4×10^3 kV/(mm s).
2. Film data in the 10^2–10^4 kV/(mm s) gap.
3. Three or more devices per geometry, with E_C defined at half the switched charge.
4. Cross-section imaging of a reverse-switched device.
5. Sidewall versus surface electrodes on one film.
6. Release of raw traces and fit inputs.

There are no Critical findings; items 1–3 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: First comprehensive study | established |
| B-02: P_S = 0.72 C/m^2 | established |
| C-02: E_C 24–40 kV/mm with ramp rate | established in part |
| C-04: One power law, five decades | established in part |
| C-07: Dynamics dominate high fields | established in part |
| D-04: Fingers raise E_C | established in part |
| D-05: Coplanar geometry raises E_C | established in part |
| D-06: E_int depends on geometry | established in part |
| E-03: Buried isolated domains | established in part |
| F-01: Guidelines for poling and DW devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Poling needs >30 kV/mm | 1 | Contradicted | Minor | High |
| A-02 | First comprehensive study | 2 | Supported | none | Low |
| A-03 | PUND setup separates switching | 1 | Supported | none | High |
| A-04 | Nagy–Reano loop values | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Leakage negligible | 1 | Supported | none | High |
| B-02 | P_S = 0.72 C/m^2 | 1 | Supported | none | Medium |
| B-03 | P_S rules against Li out-diffusion | 2 | Unsupported | Minor | Medium |
| B-04 | SHM: full-depth inversion | 2 | Partially Supported | Minor | Medium |
| C-01 | E_C,f = 32.0 kV/mm | 1 | Supported | none | High |
| C-02 | E_C 24–40 kV/mm with ramp rate | 2 | Partially Supported | Major | High |
| C-03 | Peak voltage irrelevant | 2 | Unsupported | Major | Medium |
| C-04 | One power law, five decades | 2 | Partially Supported | Major | Medium |
| C-05 | α within congruent-LN range | 1 | Unsupported | Minor | Medium |
| C-06 | No prior α for MgO LN or TFLN | 1 | Partially Supported | Minor | Medium |
| C-07 | Dynamics dominate high fields | 2 | Partially Supported | Major | Medium |
| C-08 | Curve is a lower bound | 2 | Partially Supported | Minor | Medium |
| C-09 | Heating explains low point | 1 | Unsupported | Minor | Medium |
| C-10 | Bulk 4.5–10 kV/mm | 1 | Partially Supported | Minor | Medium |
| D-01 | Recipes transfer to long electrodes | 2 | Partially Supported | Minor | Medium |
| D-02 | Currents scale with area | 1 | Partially Supported | Cosmetic | High |
| D-03 | Electrode drop below 1 mV | 1 | Contradicted | Cosmetic | High |
| D-04 | Fingers raise E_C | 2 | Partially Supported | Major | Medium |
| D-05 | Coplanar geometry raises E_C | 2 | Partially Supported | Major | Medium |
| D-06 | E_int depends on geometry | 2 | Partially Supported | Major | Medium |
| D-07 | Asymmetry is extrinsic | 2 | Unsupported | Major | Medium |
| E-01 | 85 % switches back | 1 | Supported | none | High |
| E-02 | No closure to 100 kV/mm | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Buried isolated domains | 2 | Partially Supported | Major | Medium |
| F-01 | Guidelines for poling and DW devices | 2 | Partially Supported | Major | Medium |
| F-02 | Electrodes control imprint and retention | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Boris Koppitz, Steffen Ganschow, Michael Rüsing, Lukas M. Eng, Ferroelectric Hysteresis Measurement in the Lithium Niobate-Lithium Tantalate Single-Crystalline Family: Prospects for Lithium Niobate-Tantalate, Phys. Status Solidi A 222, 2300967 (2025) | abstract | confirmed |
| C-002 | M. Rüsing, J. Zhao, S. Mookherjea, Second harmonic microscopy of poled x-cut thin film lithium niobate: Understanding the contrast mechanism, J. Appl. Phys. 126, 114105 (2019) | full_text | confirmed |
| C-003 | V. Ya. Shur et al., Polarization reversal and domain kinetics in magnesium doped stoichiometric lithium tantalate, Appl. Phys. Lett. 105, 152905 (2014) | abstract | confirmed |
| C-004 | H. Orihara, S. Hashimoto, Y. Ishibashi, A Theory of D-E Hysteresis Loop Based on the Avrami Model, J. Phys. Soc. Jpn. 63, 1031 (1994) | abstract | confirmed |
| C-005 | S. Hashimoto, H. Orihara, Y. Ishibashi, Study on D-E Hysteresis Loop of TGS Based on the Avrami-Type Model, J. Phys. Soc. Jpn. 63, 1601 (1994) | abstract | confirmed |
| C-006 | L. Hurtado, G. Piazza, Characterization of ferroelectric switching in 43 nm Y-36 lithium niobate films, Appl. Phys. Lett. 127, 082904 (2025) | abstract | confirmed |
| C-007 | Ming-Li Hu, Long-Jang Hu, Jenq-Yang Chang, Polarization Switching of Pure and MgO-doped Lithium Niobate Crystals, Jpn. J. Appl. Phys. 42, 7414 (2003) | abstract | confirmed |
| C-008 | V. Marchesano et al., Effects of Lithium Niobate Polarization on Cell Adhesion and Morphology, ACS Appl. Mater. Interfaces 7, 18113 (2015) | abstract | confirmed |
| C-009 | J. T. Nagy, R. M. Reano, Submicrometer periodic poling of lithium niobate thin films with bipolar preconditioning pulses, Opt. Mater. Express 10, 1911 (2020) | abstract | confirmed |
| C-010 | Mengwen Chen et al., Wafer-Scale Periodic Poling of Thin-Film Lithium Niobate, Materials 17, 1720 (2024) | abstract | confirmed |
| C-011 | Jie Zhao, Michael Rüsing, Shayan Mookherjea, Optical diagnostic methods for monitoring the poling of thin-film lithium niobate waveguides, Opt. Express 27, 12025 (2019) | abstract | confirmed |
| C-012 | J. F. Scott, Ferroelectrics go bananas, J. Phys.: Condens. Matter 20, 021001 (2008) | abstract | confirmed |
| C-013 | H. Ishizuki, T. Taira, S. Kurimura, J. H. Ro, M. Cha, Periodic Poling in 3-mm-Thick MgO:LiNbO3 Crystals, Jpn. J. Appl. Phys. 42, L108 (2003) | abstract | confirmed |
| C-014 | Dataset record on Zenodo (records/23868415), seen only in a search result | none | unverified |
| C-015 | Correction notice to the paper's ref. 8, doi:10.1038/s42254-025-00858-w | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages for refs. 107, 70 and 80 were not reachable from this environment; those and most other sources were read as abstracts only. Only ref. 67 was read in full.
- A dataset record for this manuscript appeared in a search (zenodo.org/records/23868415). The paper does not cite it, the host was not reachable, and it was not opened; raw data were not checked.
- Values from Fig. 9 were digitised from the rendered figure; the fits are unweighted log-log fits on those points.
- Refs. 45, 61, 62, 63, 75 were not opened in a way that confirms the paper's use of them.
- The novelty search was brief.
- No statement rests on the two unverified sources (C-014, C-015).
- No person has checked this review.
