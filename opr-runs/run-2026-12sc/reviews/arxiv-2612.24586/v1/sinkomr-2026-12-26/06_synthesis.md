# Review of "Characterization of superconducting grains with Tc ∼350K sorted by magnetic field separation: X-Rays diffraction, Raman and magnetic field effect."

| | |
|---|---|
| Paper | arXiv:2612.24586v1 |
| Notices on the paper | not checked on the arXiv listing; none printed in the PDF |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that magnetically sorted graphite from a Brazilian natural source shows superconducting transitions near 350 K and 250 K, zero resistance near 150 K, a critical field of about 90 T, and more rhombohedral stacking than the unsorted powder. The structural result holds for the two specimens measured: the rhombohedral share rises from about 27 to 40 %. That is a factor of about 1.5, not the doubling stated in the conclusion. The superconductivity claims are not established. The 350 K mark is a modest slope maximum just below a turnover in resistance, which the zero-field PPMS curve of the same sample does not clearly show. The second sample's field series does not resolvably move its slope maximum. The 370 K magnetic onset is produced by subtracting a curve fitted to the last 20 K of data.

**In plain language.** The authors separated graphite grains with a magnet and report that the collected grains may be superconducting above room temperature. They show that the collected grains have somewhat more of one particular layer arrangement. The measurements offered for superconductivity can also arise from ordinary behaviour of graphite and from the way the data were processed, and the needed comparison measurements are missing.

## 2. What the paper establishes

- Both powders contain hexagonal and rhombohedral stacking (B-02), and the 2D Raman shapes of the two are distinguished (B-07).
- In one virgin and one sorted specimen the rhombohedral share of the diffraction intensity is about 27 % and 40 %; two analyses of the patterns agree and the areas re-estimated from the plotted fits reproduce the numbers (B-04, B-05). The fitting procedure follows the cited one.
- The sorted sample of Fig. 4 has resistance that falls on cooling below about 405 K (C-02), reads zero voltage at low temperature (C-05, in part), and at 220 K shows one V(I) trace with zero voltage up to about 3 mA (C-09, in part).
- Magnetic field raises the resistance of both sorted samples (C-06, in part).
- The raw magnetization of one sorted sample has a broad maximum near 375 K (D-01). The raw curves are shown, so the subtraction can be checked.
- The background statements on rhombohedral flat bands and low-temperature superconductivity in few-layer graphene match their sources (E-05, E-06, E-07, the last resting on a theory preprint).

## 3. Main problems

### 3.1 Critical

#### I-1: The resistance features do not identify superconducting transitions (C-03, C-04)

A turnover in R(T) near 405 K, followed on cooling by a nearly straight fall, necessarily produces a maximum in dR/dT below it. Read from the Fig. 4a inset, the oven curve's slope rises from about 1.4–1.5 Ω/K at 300–335 K to about 1.8 Ω/K at 352 K. Slopes read from the zero-field PPMS curve of the same sample, which reaches about 385 K, rise only gently from about 1.35 to 1.6 Ω/K between 290 and 370 K, with no distinct peak (reading uncertainty about ±0.2 Ω/K). The 250 K maximum stands a few per cent above the slope that continues to 330 K, and the second sample puts it near 210 K. Thermally activated intergrain conduction crossing over to metallic conduction gives the same shape and is not excluded. Field- and current-dependent data from 300 to 450 K, with a non-sorted control on the same electrodes, would decide it.

#### I-2: The critical field rests on a shift that may be ordinary magnetoresistance (C-08, C-06, C-07, E-03)

Field raises the resistance up to 300 K, far above the assigned second transition, and graphite is known to have a large ordinary magnetoresistance [C-007]. In the first sample the slope maximum moves from about 250 to 233 K at 9 T. In the second no shift is resolved: Fig. 6b shows 0 T and 9 T maxima at about the same temperature, and slopes computed from the Fig. 6a curves peak at about 197–209 K at every field, within the width of the broad maximum, so the fall plotted in Fig. 6c is not shown. Even taking Fig. 4b at face value, the total shift (19 K) is about the size of the plotted error bars (±10 K); if the bars are independent standard errors the implied Hc2 could be about 50 T or several hundred. A 90 T value is also hard to read as an intergranular critical field. That field scales as Φ0/(2πξJ²) [C-005]; if the network length ξJ is at least the size of a 1 µm grain (the reviewer's estimate), it is below about 0.0003 T.

![Fig. 6b and 6c of the paper](figures/fig6bc.png)

*Compare the 0 T and 9 T maxima in b with the downward trend plotted in c. From Fig. 6 of Champi et al., arXiv:2612.24586v1; cropped to panels b and c.*

#### I-3: The 370 K diamagnetism is set by the background fit (D-02, D-03, D-06)

The raw moment is positive everywhere. A two-parameter curve is fitted only between 380 and 400 K and extrapolated to 100 K or below, so the difference is forced to about zero above 380 K and departs just under it. The difference and the fitted background both grow in proportion to field, while graphite's ferromagnetic signal saturates above about 0.2 T [C-006]. The onset does not move down with field. No field-cooled curve, hysteresis loop or blank is shown, and the fitted Curie temperature of 570 K is extrapolated far outside the data. The combined statement that transport and magnetization "undoubtely point" to Tc ≈ 370 K therefore joins two features that each lack support. M(H) loops, FC/ZFC curves and data well above 400 K on one specimen would settle it.

#### I-4: Enrichment in superconducting grains, and a reproduced sorting of them, are not shown (B-10, E-09)

No superconducting fraction or signature is measured on sorted, rejected and unsorted powder alike. The one unsorted comparison, the inset of Fig. 6a, differs in resistance by about four orders of magnitude from the sorted agglomerate and has no field, V(I) or magnetization data. The paper does not say whether the transport of Fig. 4 and the magnetization of Fig. 5 used the decantation route. Running the sorting with blind controls and measuring every fraction identically would settle it.

#### I-5: No link between rhombohedral interfaces and superconductivity (E-01)

The evidence is that one sorted specimen has more rhombohedral phase. No interface is located, no property is correlated with 3R content, and superconductivity itself is not established. Several fractions of different 3R content with the same magnetometry, and a local probe, would test it.

### 3.2 Major

#### I-6: Zero resistance is hysteretic, sample-dependent and not checked (C-05, C-10, C-01)

Fig. 4a reads zero below about 70 K on cooling and up to about 140 K on warming; the second sample only below about 57 K; the abstract says about 150 K. The 240 K V(I) trace, described as showing zero resistance at low current, rises to about 0.09 V near 1.2 mA, below the fitted critical current of about 1.7 mA. No count of devices measured is given; the cited methods preprint, which shares the protocol text, reports zero resistance in about 10 % of samples [C-001].

![Fig. 4c of the paper](figures/fig4c.png)

*The green (240 K) points below the fitted critical current. From Fig. 4c of Champi et al., arXiv:2612.24586v1; cropped.*

#### I-7: The Josephson-junction description is not tested (C-12)

A square-root form is overlaid on part of two traces without fit values or alternatives, one of which contradicts it at low current; eq. (1) as printed multiplies by the conductance where it should divide.

#### I-8: A large positive linear moment is read as ferromagnetism (D-04)

The moment at 400 K is proportional to field from 1 to 7 T. That is not a saturated ferromagnet [C-006]. No loop is shown.

#### I-9: The structural result is narrower than stated (B-04)

One pattern per powder, no uncertainty and no blank separation support "27 to 40 % in these specimens", not a general property of the sorting.

## 4. Minor and cosmetic points

- A-01: that sorting yields high-temperature superconducting grains "has been shown" rests on an unreviewed preprint with overlapping authors, which reports limited yields [C-001].
- A-03: the cited preprint reports a zero-field-cooled step at 450 K that is absent on field cooling; this is not a Meissner effect.
- A-04: ref. 6 studied ABC trilayer graphene on boron nitride, not twisted AA graphene.
- A-05: the source reports "possible" transitions.
- B-01: 27 % rhombohedral phase is not shown to be exceptional.
- B-03: uncertainties of 0.39 Å on c and 0.077 Å on a for the 2H cell do not fit the refinement shown.
- B-06: "doubles" (Conclusion) and "almost duplicates" (Discussion) should read as a rise by about half; 40.2/27.5 = 1.46.
- B-08: the Raman maps need a colour bar, a threshold and statistics; green and cyan are assigned differently in text and captions.
- B-09: disorder is indicated by the D band, not by the presence of the 2D band.
- C-09, C-11: single V(I) trace; no cross-section for Jc.
- D-05: the ferromagnetic-particle control is reported without data.
- E-02: a random-mixture percolation threshold does not give a fraction here.
- E-04: the 1000 T figure is hypothetical in its source.
- E-08: neither source shows that stacking inversions explain the microscopy stripes.
- Reference 24 cites a proton Monte Carlo program, not the refinement program TOPAS-Academic [C-009, C-013].
- Fig. 4a's top and bottom temperature axes do not coincide. Fig. 1's caption and panel letters are inconsistent. "40-50nm region of the 2θ" (p. 6) should be degrees.
- Values differ between places: zero-resistance temperature, Hc2 (88 and 90 T), T_Curie uncertainty (±20 and ±10 K).
- Eq. (1) should read V = (Ic/G)[(I/Ic)² − 1]^1/2.

## 6. References

Ref. 12 supports the XRD procedure. Ref. 1 supports the sorting method and reported anomalies, not a Meissner effect. Ref. 10 supports its numbers as possibilities with large uncertainty. Ref. 22 supports that intergranular fields are the smaller ones, not that 90 T is one. Ref. 28 supports interface flat bands in theory, not the microscopy stripes. Ref. 6 does not concern AA graphene. Ref. 24 does not support its use. Refs. 1, 10, 12, 22, 24 and 28 have deep-dive files; others were checked by record and, where the review cites them, by abstract or relevant passage. The textbook (ref. 19) was not opened.

## 7. Methods

- Transport: current reversal and a current monitor are sound; the Tc criterion, the missing controls and undefined error bars are not (Topics 1–3).
- Magnetometry: raw data shown; the background treatment determines the result (Topic 4).
- XRD: sound for the specimens measured; no replicates (Topic 5).
- Raman: qualitative support only (Topic 6).
- Provenance: datasets are not tied to preparations, and no counts of devices are given (Topic 7).
- No data or code statement (Topic 8).

## 8. What would settle the open questions

The smallest set for the Critical findings is the first three.

1. FC and ZFC magnetization and M(H) loops on sorted, rejected and unsorted powder, to well above 400 K, with a blank (D-02, D-06, B-10).
2. R(T,H) and V(I) on several sorted devices and a non-sorted control on the same electrodes, up to 450 K (C-03 to C-08).
3. A table of all devices and samples, their preparation route, anneal and outcome (C-01, E-09).
4. Repeated independent separations with XRD and Raman statistics, including a no-magnet blank (B-04, B-08).
5. Fractions of differing 3R content compared by the same magnetometry, and local probes of interfaces (E-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: 3R phase rises from 27 to 40 % | established in part |
| B-10: sorting increased the amount of superconducting grains | not established |
| C-03: transition at about 350 K | not established |
| C-04: second transition at about 250 K | not established |
| C-05: zero resistance at about 150 K | established in part |
| C-06: clear field effect on Tc | established in part |
| C-08: Hc2 about 90 T | not established |
| D-06: superconducting state at 370 ± 20 K | not established |
| E-01: origin in defect interfaces of rhombohedral graphite | not established |
| E-09: reproducible sorting of room-temperature superconducting grains | not established |

"Established in part" for C-05 and C-06 refers to the zero voltage reading and the field-induced rise in resistance, not to superconductivity.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior demonstration of sorting | 3 | Partially Supported | Minor | Medium |
| A-02 | 600 K reported in resistance | 1 | Supported | — | High |
| A-03 | Meissner effect at 450 K | 3 | Contradicted | Minor | High |
| A-04 | Magic-angle AA graphene | 1 | Partially Supported | Minor | High |
| A-05 | Transitions in deintercalated KC8 | 2 | Partially Supported | Minor | High |
| B-01 | Exceptionally rich in 3R | 1 | Unsupported | Minor | Medium |
| B-02 | Two stacking phases | 1 | Supported | — | High |
| B-03 | Refined unit cells | 1 | Partially Supported | Minor | Medium |
| B-04 | 3R fraction 27 to 40 % | 2 | Partially Supported | Major | Medium |
| B-05 | Two analyses agree | 1 | Partially Supported | Minor | High |
| B-06 | 3R doubles | 2 | Contradicted | Minor | High |
| B-07 | 2D band shapes | 1 | Supported | — | Medium |
| B-08 | Raman shows more 3R | 2 | Partially Supported | Minor | Medium |
| B-09 | Defects and the 2D band | 1 | Partially Supported | Minor | High |
| B-10 | Sorting enriches superconductor | 3 | Unsupported | Critical | High |
| C-01 | Several samples agree | 3 | Unsupported | Major | High |
| C-02 | Shape of R(T) | 1 | Supported | — | High |
| C-03 | Transition near 350 K | 3 | Unsupported | Critical | High |
| C-04 | Second transition near 250 K | 3 | Unsupported | Critical | High |
| C-05 | Zero resistance near 150 K | 3 | Partially Supported | Major | Medium |
| C-06 | Field effect on Tc | 3 | Partially Supported | Major | Medium |
| C-07 | Second sample repeats field behaviour | 3 | Partially Supported | Major | Medium |
| C-08 | Hc2 about 90 T | 3 | Unsupported | Critical | High |
| C-09 | Zero voltage at 220 K | 3 | Partially Supported | Minor | Medium |
| C-10 | Zero resistance at 240 K | 3 | Contradicted | Major | High |
| C-11 | Critical current density | 2 | Cannot Evaluate | Minor | High |
| C-12 | Josephson junction form | 3 | Unsupported | Major | Medium |
| D-01 | Raw ZFC moment | 1 | Supported | — | High |
| D-02 | Diamagnetic transition at 370 K | 3 | Unsupported | Critical | High |
| D-03 | Curie temperature 570 K | 2 | Unsupported | Major | High |
| D-04 | Ferromagnetism in all samples | 2 | Unsupported | Major | High |
| D-05 | Contaminant control | 1 | Unsupported | Minor | Medium |
| D-06 | Combined conclusion 370 K | 3 | Unsupported | Critical | High |
| E-01 | Defect-interface origin | 3 | Unsupported | Critical | High |
| E-02 | Percolation fraction | 2 | Unsupported | Minor | Medium |
| E-03 | Intergranular field is what is measured | 2 | Unsupported | Major | Medium |
| E-04 | Intragranular field about 1000 T | 3 | Partially Supported | Minor | Medium |
| E-05 | Surface flat bands | 1 | Supported | — | Medium |
| E-06 | Flat bands, low observed Tc | 1 | Supported | — | High |
| E-07 | Stacking inversion flat bands | 2 | Supported | — | Medium |
| E-08 | Stripes and 650 K | 3 | Unsupported | Minor | High |
| E-09 | Reproducible sorting of superconductors | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Núñez-Regueiro et al., Magnetic field sorting of superconducting graphite particles with Tc>400K (2024), arXiv:2410.18020 | full_text | confirmed |
| C-002 | Layek et al., Carbon 201, 667 (2023), doi:10.1016/j.carbon.2022.09.041 | full_text (preprint version) | confirmed |
| C-003 | Chen et al., Nature 579, 56 (2020), with correction, doi:10.1038/s41586-020-2049-7 | full_text (preprint version) | confirmed |
| C-004 | Seehra et al., Carbon 95, 818 (2015), doi:10.1016/j.carbon.2015.08.109 | full_text | confirmed |
| C-005 | Clem, Physica C 153-155, 50 (1988), doi:10.1016/0921-4534(88)90491-1 | full_text (conference manuscript) | confirmed |
| C-006 | Esquinazi et al., Ferromagnetism in oriented graphite samples, Phys. Rev. B 66, 024429 (2002), arXiv:cond-mat/0203153 | full_text | confirmed |
| C-007 | Du et al., Metal-insulator-like behavior in semimetallic bismuth and graphite, Phys. Rev. Lett. 94, 166601 (2005), doi:10.1103/PhysRevLett.94.166601 (read as arXiv:cond-mat/0404725) | full_text | confirmed |
| C-008 | Pimenta et al., Phys. Chem. Chem. Phys. 9, 1276 (2007), doi:10.1039/b613962k | abstract | confirmed |
| C-009 | Coelho, TOPAS and TOPAS-Academic, J. Appl. Cryst. 51, 210 (2018), doi:10.1107/S1600576718000183 | abstract | confirmed |
| C-010 | Kopnin, Heikkilä and Volovik, Phys. Rev. B 83, 220503 (2011), doi:10.1103/PhysRevB.83.220503 | abstract | confirmed |
| C-011 | Henck et al., Phys. Rev. B 97, 245421 (2018), doi:10.1103/PhysRevB.97.245421 | abstract | confirmed |
| C-012 | Zhou et al., Superconductivity in rhombohedral trilayer graphene, Nature 598, 434 (2021), doi:10.1038/s41586-021-03926-0 | full_text (preprint version) | confirmed |
| C-013 | Perl et al., Med. Phys. 39, 6818 (2012) (the paper's ref. 24), doi:10.1118/1.4758060 | abstract | confirmed |
| C-014 | Weht, Aligia and Núñez-Regueiro (2026), arXiv:2605.01115 | full_text | confirmed |
| C-015 | Rousset-Zenou et al., Hidden granular superconductivity above 500K in off-the-shelf graphite materials (2022), arXiv:2207.09149 | full_text | confirmed |
| C-019 | Landauer, J. Appl. Phys. 23, 779 (1952), doi:10.1063/1.1702301 | abstract | confirmed |
| C-017 | Cao et al., Nature 556, 43 (2018) (the paper's ref. 7), doi:10.1038/nature26160 | abstract | confirmed |

## Appendix C: Limits of this review

- Values "read from" figures were taken from the embedded figure images by pixel reading; slopes are approximate and depend on the window used. The original data were not available.
- No data or code are provided with the paper.
- The arXiv listing page of the paper was not checked for notices.
- Sources marked full text were read in the sections that bear on the claims, not necessarily cover to cover. Refs. 2, 3, 4, 8, 9, 13–18, 20, 23–27 were checked mainly by record; the textbook ref. 19 was not opened. Ref. 1's registry lookup timed out; its PDF was opened.
- Ref. 10 was read in its preprint version.
- The reading of which samples used which separation route is limited to what the paper states.
