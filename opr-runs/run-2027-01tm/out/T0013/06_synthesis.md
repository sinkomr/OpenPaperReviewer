# Review of "Magnetic-Field-Tuned Critical End Point and High-Field Phases in HoMn6Sn6"

| | |
|---|---|
| Paper | arXiv:2611.08871v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pulsed-field magnetometry and magnetotransport on HoMn6Sn6 to 60 T. The central measurements are valuable and largely hold: a sharp c-axis magnetization jump near 45.5 T at 0.6 K, whose susceptibility peak moves up to about 50 T and fades on warming; large magnetoresistance; and quantum oscillations whose frequency drops about 4 % across the transition. Several interpretations do not follow from the data shown. The Fermi-liquid deviation "near the critical end point" comes from power-law fits over 0.6 to 240 K. The step in Hall resistivity is real, but that it is an anomalous Hall effect is assumed rather than shown, and nothing ties it to critical fluctuations. The oscillation phase is compatible with non-trivial topology only under untested assumptions. The claim that the end-point temperature far exceeds all analogues conflicts with a reported field-induced end point at 165 K. The end point itself is plausible, but its temperature of about 90 K has no stated criterion or uncertainty. Several quoted numbers disagree with the figures or with arithmetic.

**In plain language.** Very strong magnetic fields flip the way the holmium magnets point inside this crystal, and that sharp switch fades out as the crystal warms. That part is convincingly measured. The further statements about unusual electron behaviour and "topology" are not shown by these data. Some numbers in the text need correcting.

## 2. What the paper establishes

- A metamagnetic transition for H ∥ c near 45.5 T at 0.6 K, seen in magnetization and transport (B-02, B-03), and in-plane steps near 20 T (B-01). A transition near 45 T had, according to the mean-field theory paper, been observed before [C-001].
- The dM/dH peak weakens and is lost by about 90 K (B-06). The jump size and field match the mean-field Ho-moment flip (C-01), and the boundary persists well above the model end point (B-10, B-11, B-12).
- FIB devices on spring-suspended membranes gave pulsed-field transport from 0.64 to 240 K (A-02), with magnetoresistance near 850 % (D-01, D-02).
- A slight Fermi-surface contraction, about 4 %, from two analyses of the oscillations, with effective mass near 2 on both sides (F-03, F-05, F-08).
- A hole-like Hall response (E-01, E-02) and a low-field anomalous Hall term at high temperature (E-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The comparison with other materials is unsupported, and wrong for temperature (C-03, C-04)

No comparison or citation is given for "its temperature and field far exceed those of analogous phenomena". A field-induced first-order metamagnetic transition in Sm0.55Sr0.45MnO3 ends at a critical point near 165 K [C-002], above 90 K. Its field, about 3.75 T, is much lower than here, so a narrower statement about the field may hold, but no survey shows it. Restrict the class of materials compared and tabulate it, or drop the temperature claim.

#### I-2: The Fermi-liquid analysis does not probe the critical end point (D-06, D-08)

The exponent in ρ0 + κT^ξ is fitted to constant-field data from 0.64 to 240 K. Fermi-liquid T² behaviour is a low-temperature limit, and over this window phonons, magnetic scattering, the spin reorientation and a magnetoresistance that changes sign all shape ρ(T). ξ rises smoothly from 1.69 to 1.95 with no feature at 45 to 50 T (Fig. 3c), so the link to Ho fluctuations that switch off at the transition has no support. A local-exponent map around (90 K, 50 T) would test it.

#### I-3: The anomalous and fluctuation reading of the Hall step is not established (E-05, E-06, E-07, E-09)

The "anomalous" part near the transition is the step height in ρxy (Fig. 5), which assumes that the ordinary Hall term is the same on both sides. ρxx steps at the same field (Fig. 3b), so transport changes there. Values digitized from Figs. 3b and 3d for this review:

| T (K) | Δρxx/ρxx | Δρxy/ρxy, paper's ρ^A (Fig. 5b) | Δρxy/ρxy, my step reading | implied Δσxy/σxy |
|---|---|---|---|---|
| 25 | 5.1 % | 14 % | 11 % | +1 to +4 % |
| 30 | 5.4 % | 16 % | 12 % | +1 to +6 % |
| 40 | 5.0 % | 14 % | 10 % | 0 to +4 % |
| 50 | 4.3 % | 8 % | 6 % | −3 to −1 % |

Here Δσxy/σxy ≈ Δρxy/ρxy − 2Δρxx/ρxx. A change of scattering rate alone would not move a single-band ordinary ρxy, so the step is not a mere copy of the ρxx step. But the nearly unchanged σxy (Fig. 8) cannot confirm, as the appendix says it does, that the step is anomalous: changes in the balance between carrier pockets are not excluded. The peak at 30 to 40 K, well below the end point at about 90 K, is no evidence by itself of critical fluctuations, and the two branches of Fig. 5b come from different procedures, so they do not show distinct Ho and Mn effects. What stands: a ρxy step that is not proportional to the magnetization jump.

### 3.2 Major

#### I-4: The oscillation phase does not establish non-trivial topology (F-06)

Integers are assigned to ρxx maxima. With ρxx ≫ ρxy these are σxx minima, where a single-band fan intercept gives the Berry term directly [C-008]. This pocket holds only about 1 to 2 % of the carriers, so its density of states may reach ρxx mainly through scattering of other carriers, which would shift the phase by π (my reasoning, not from a source). The spin factor depends on an unknown g [C-008], and β below 45 T is known only to about ±0.25 (F-04). The paper calls the attribution tentative and asks for band calculations, which keeps this below Critical: the intercepts are compatible with a non-zero Berry phase under the stated assumptions. The listing abstract omits "tentatively" and the introduction states that non-trivial topology "is maintained"; both need the qualification.

#### I-5: The end-point temperature has no criterion or uncertainty (B-04)

The peak height is about 3 % of its low-temperature value at 80 to 85 K and there is no 90 K point in Fig. 1f. No hysteresis, magnetization jump or scaling fixes where the line ends. The tilted crystal's upper boundary is plotted to about 107 K (Fig. 7d). Sample temperature during the pulse is not discussed. What stands: a line whose anomaly is lost somewhere between about 70 and 90 K, consistent with an end point.

#### I-6: The T^-3.5 law holds only over a narrow range (B-07)

A curve of that form matches Fig. 1f from 40 to 55 K, then lies above the data by a factor of up to about 2.5 at 75 to 85 K. It should not carry the comparison with quantum-critical scaling. A fit with a stated range, or in (Tc − T), would settle it.

## 4. Minor and cosmetic points

- The conclusion and introduction give the end point at 45 T; Figs. 1e and 2a put it near 50 T (B-05).
- Fig. 6b peaks are at about 809 and 773 T, not 836 and 801 T (F-01).
- The error on β below 45 T is about ±0.25 on refitting Fig. 6c, not ±0.03 (F-04).
- The Onsager areas are about 20 % low: 836 and 801 T give 7.98 and 7.65 × 10^18 m^-2 (F-02); the carrier ratio is then about 50 to 55, not 70 (F-07).
- MR is still slightly positive at 60 T at 140 K (D-03), and reaches about -10 %, not -15 %, at 240 K (D-04).
- ξ at 50 T reads 1.94, not 1.96 (D-07). The Hall step is visible from about 20 to 50 K, not 10 to 80 K (E-03).
- Fig. 7c magnetization is about half that of Fig. 1b (B-14); its extra steps overlap the H ∥ a curve (B-13).
- Ref. 20 does not contain the 4.2 K, 55 T data attributed to it; ref. 30 is the likely source and is never cited (B-09).
- The negative MR attribution to Mn rather than Ho is not shown (D-05).
- Appendix J1 and J2 are swapped relative to ref. 26 [C-001].
- Both Fig. 1d legend entries read "H ∥ c"; "65 T" in the Fig. 1e legend; "HoMn6Sb6" and "RMn6Sb6"; Fig. 3 panels are cited as 3(a) for 3(b), (c).
- The listing abstract differs from the PDF abstract (no "tentatively"; hole sentence missing).

## 6. References

- Ref. 26 supports the predicted end point; it also says the 45 T transition was already observed [C-001].
- Ref. 20 does not support the 55 T statement [C-006].
- The Discussion cites refs. 23-25 for quantum-critical scaling; none of the three preprints discusses it [C-003, C-004, C-005]. Refs. 33-35, cited in the Results for this, may be what was meant (not opened).
- Refs. 21 and 37, cited for "analogous phenomena": ref. 37 reports a valence-driven boundary, not this scaling [C-010]; ref. 21 was not opened.
- Ref. 23 supports hole-type carriers and the high-temperature anomalous term [C-003].
- Ref. 30 could not be read [C-007].
- The reference list has duplicates ([5]=[9]=[14], [8]=[19], [16]=[24]), three entries not found cited in the text ([30]-[32]), and [12] is a 1951 lattice-statistics paper cited for spin textures.

## 7. Methods

Transition fields agree between bulk magnetometry and FIB transport, and the high-temperature Hall intercept is a conventional analysis. Gaps: no magnetization calibration (and a factor-two mismatch), no control or bound on sample temperature in the pulse, no hysteresis, no device or sample count, fit ranges and uncertainties missing, ordinary and anomalous Hall terms not separated at the transition, and no data availability statement.

## 8. What would settle the open questions

Items 1, 2 and 4 address the Critical findings; item 3 addresses the topology claim.

1. Ordinary and anomalous Hall terms separated on both sides of the transition, with uncertainties, against ΔM(T).
2. A local-exponent map of ρ(T, H) at low T and around the end point.
3. Band-structure calculation with spin splitting, and a multiband analysis of the SdH phase.
4. A defined comparison table of field-induced end points, or removal of the "far exceed" statement.
5. Up and down sweeps, ΔM(T), and a bound on sample temperature in the pulse, to locate the end point with error bars.
6. Corrected Fig. 6b, areas, MR values and Fig. 7c scale.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: metamagnetic transition near 45 T | established |
| B-04: critical end point near 90 K | established in part |
| C-02: only end point observed in RMn6Sn6 | established |
| C-03: temperature far exceeds analogues | contradicted |
| C-04: field far exceeds analogues | established in part |
| D-01: MR of 900 % at 60 T | established |
| D-06: non-Fermi-liquid near the end point | not established |
| E-01: holes dominate | established |
| E-05: anomalous Hall part peaks near 40 K | established in part |
| E-06: fluctuations near the critical point | not established |
| E-09: Ho and Mn affect conductivity distinctly | not established |
| F-03: slight Fermi-surface contraction | established |
| F-06: non-trivial topology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pulsed fields reach the high-field phases | 1 | Supported | none | High |
| A-02 | Strain-relieved devices gave transport data | 2 | Supported | none | Medium |
| A-03 | Composition check | 1 | Supported | none | Medium |
| B-01 | In-plane transition near 20 T | 1 | Supported | none | High |
| B-02 | Metamagnetic transition near 45 T | 2 | Supported | none | High |
| B-03 | First-order character | 2 | Supported | none | Medium |
| B-04 | Critical end point near 90 K | 2 | Partially Supported | Major | Medium |
| B-05 | End-point field stated as 45 T | 2 | Contradicted | Minor | High |
| B-06 | Peak shrinks and vanishes on warming | 2 | Supported | none | Medium |
| B-07 | Peak height as T^-3.5 | 2 | Partially Supported | Major | High |
| B-08 | No saturation to 60 T | 1 | Supported | none | High |
| B-09 | Attribution of the 55 T data to ref. 20 | 1 | Unsupported | Minor | Medium |
| B-10 | End-point temperature exceeds the model | 2 | Supported | none | Medium |
| B-11 | Boundary less steep than model | 1 | Supported | none | High |
| B-12 | End-point field agrees with model | 2 | Supported | none | Medium |
| B-13 | Extra transitions under tilt | 2 | Partially Supported | Minor | Medium |
| B-14 | Magnetization scale of Fig. 7c | 1 | Contradicted | Minor | High |
| C-01 | Canted-to-canted assignment | 2 | Supported | none | Medium |
| C-02 | Only endpoint in the family | 2 | Supported | none | Medium |
| C-03 | Temperature far beyond analogues | 3 | Contradicted | Critical | Medium |
| C-04 | Field far beyond analogues | 3 | Partially Supported | Major | Low |
| C-05 | Predicted endpoint | 1 | Supported | none | High |
| D-01 | Magnetoresistance of 900 % | 2 | Supported | none | Medium |
| D-02 | H^1.5 growth without saturation | 1 | Supported | none | Medium |
| D-03 | MR sign at 140 K | 1 | Contradicted | Minor | Medium |
| D-04 | MR of -15 % at 240 K | 1 | Contradicted | Minor | High |
| D-05 | Negative MR from Mn fluctuations | 2 | Partially Supported | Minor | Medium |
| D-06 | Non-Fermi-liquid near the endpoint | 3 | Unsupported | Critical | High |
| D-07 | Exponent value at 50 T | 1 | Partially Supported | Cosmetic | High |
| D-08 | Ho fluctuations cause the deviation | 3 | Unsupported | Major | High |
| E-01 | Holes dominate | 1 | Supported | none | Medium |
| E-02 | Net hole density | 1 | Supported | none | Medium |
| E-03 | Hall step between 10 and 80 K | 1 | Partially Supported | Minor | Medium |
| E-04 | Little band-structure change at 45 T | 2 | Supported | none | Medium |
| E-05 | Anomalous Hall part peaks near 40 K | 2 | Partially Supported | Major | Medium |
| E-06 | Fluctuation origin of the Hall anomaly | 3 | Unsupported | Critical | Medium |
| E-07 | Jump attributed to anomalous Hall effect, via σxy | 2 | Partially Supported | Major | Medium |
| E-08 | Anomalous Hall effect at high temperature | 1 | Supported | none | High |
| E-09 | Ho and Mn affect conductivity differently | 3 | Unsupported | Critical | Medium |
| F-01 | Quoted SdH frequencies | 2 | Contradicted | Minor | High |
| F-02 | Cross-sections from Onsager | 1 | Contradicted | Minor | High |
| F-03 | Slight Fermi-surface contraction | 2 | Supported | none | Medium |
| F-04 | Intercepts and unchanged phase | 2 | Partially Supported | Minor | Medium |
| F-05 | Effective masses | 2 | Supported | none | Medium |
| F-06 | Non-trivial band topology | 3 | Partially Supported | Major | Medium |
| F-07 | Pocket carrier fraction | 1 | Contradicted | Minor | High |
| F-08 | Transition barely affects bands | 2 | Supported | none | Medium |
| F-09 | High fields as a tuning parameter | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L, T. Victa Trevisan, R. J. McQueeney, High-field magnetic phase diagrams of the RMn6Sn6 (R=Gd-Tm) kagome metals, Phys. Rev. B 111, 054410 (2025) | full_text | confirmed |
| C-002 | L. Demkó, I. Kézsmárki, G. Mihály, N. Takeshita, Y. Tomioka, Y. Tokura, Multicritical End Point of the First-Order Ferromagnetic Transition in Colossal Magnetoresistive Manganites, Phys. Rev. Lett. 101, 037206 (2008) | full_text | confirmed |
| C-003 | L. Gao et al., Anomalous Hall effect in ferrimagnetic metal RMn6Sn6 (R = Tb, Dy, Ho) with clean Mn kagome lattice, Appl. Phys. Lett. 119, 092405 (2021) | full_text | confirmed |
| C-004 | F. Kabir et al., Unusual magnetic and transport properties in HoMn6Sn6 kagome magnet, Phys. Rev. Mater. 6, 064404 (2022) | full_text | confirmed |
| C-005 | N. J. Ghimire et al., Competing magnetic phases and fluctuation-driven scalar spin chirality in the kagome metal YMn6Sn6, Sci. Adv. 6, eabe2680 (2020) | full_text | confirmed |
| C-006 | S. X. M. Riberolles et al., New insight into tuning magnetic phases of RMn6Sn6 kagome metals, npj Quantum Materials 9 (2024) | full_text | confirmed |
| C-007 | S. Kimura, A. Matsuo, S. Yoshii, K. Kindo, High-field magnetization of RMn6Sn6 compounds with R = Gd, Tb, Dy and Ho, J. Alloys Compd. 408-412, 169 (2006) | metadata | unverified |
| C-008 | B. M. Fominykh, V. Yu. Irkhin, V. V. Marchenkov, Is it possible to determine unambiguously the Berry phase solely from quantum oscillations?, arXiv:2601.09560 (2026) | full_text | confirmed |
| C-009 | F.-X. Xiang, X.-L. Wang, M. Veldhorst, S.-X. Dou, M. S. Fuhrer, Observation of topological transition of Fermi surface from a spindle-torus to a torus in large bulk Rashba spin-split BiTeCl, arXiv:1501.03240 (2015) | full_text | corrected |
| C-010 | P. C. Ho et al., Fermi-surface topologies and low-temperature phases of the filled skutterudite compounds CeOs4Sb12 and NdOs4Sb12, Phys. Rev. B 94, 205140 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; raw data were not available.
- Values marked as read or digitized come from the figures in the PDF; the ρxx and ρxy step digitization depends on the choice of fit windows and on traces that share colours.
- Ref. 30 (Kimura et al.) was not read. Statements about it rest on ref. 26 and its record.
- Published versions of all sources read on arXiv were not opened.
- Verification did not re-run the novelty or end-point searches (C-02 to C-04).
- The multiband argument on the Berry phase (I-4) is this review's reasoning, without an opened source.
- Refs. 21, 33-36 and most background references were not opened.
- The novelty search (C-02) and the search for other end points (C-03, C-04) were short and not systematic.
- The ad hoc checklist items on critical-point location, pulsed-field thermometry and exponent fitting rest on unverified judgement.
