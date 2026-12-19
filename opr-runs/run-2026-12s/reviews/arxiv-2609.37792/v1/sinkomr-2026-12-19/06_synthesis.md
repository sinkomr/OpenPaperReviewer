# Review of "From Chemical Complexity to Tunable Magnetic Ordering in Highly Disordered High-Entropy Spinel Oxides"

| | |
|---|---|
| Paper | arXiv:2609.37792, v1 (29 Sep 2026) |
| Notices on the paper | none found on the arXiv abstract page (no comment, journal reference, correction or retraction); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary information (XRD of the end members, EDS, Mn and Ti spectra, XPS, magnetization data, experimental methods) was not available and several findings depend on that. Of the outside sources the review uses, six were opened in full text (C-001 to C-006); the others are recorded as unverified (Appendix B).

## 1. Summary

The paper makes (Ni,Mg,Co,Cu,Zn)B2O4 spinels with B-site mixtures of Cr, Mn, Fe, Ga, Al and Ti, and reports that the transition temperature of the mixtures follows the arithmetic mean of end-member transition temperatures, and that long-range collinear ferrimagnetic order is present in the most complex composition, (Cr,Mn,Fe,Ga,Ti), shown by neutron diffraction and XMCD. The neutron result for that sample, the single-phase spinel structure of that sample, and the approximate additivity of TC (recomputed: RMS deviation about 22 K from a slope-1 line with no fitted parameter, over 60–300 K) are established. What is not established is that the match is "close" (four of five points lie 10–38 K from the line, beyond their drawn error bars of about ±5–7 K), that the five-sample trend has been tested against a magnetic-dilution baseline (Fe supplies 84% of every Fe-containing predicted TC, so the points mostly test how TC falls as Fe is diluted), that the samples other than the Ti one have long-range ferrimagnetic order (their evidence is a single FC susceptibility curve), and the mechanism and the claims of causation by disorder and of predictive design "beyond conventional ordered systems", for which no calculation or control is presented. No finding rises to Critical; every headline claim survives in a narrower form.

**In plain language.** The authors mixed several metals on one site of a family of oxide magnets and found that the temperature below which the mixture becomes magnetic is roughly the average of the temperatures of the pure compounds. Neutron scattering on the most complex sample shows that it is ordered magnetically as a ferrimagnet. The averaging rule is useful and is not fitted, but it is not as close as stated and could also come from the simple fact that diluting the strongly magnetic iron lowers the temperature. The explanation offered, and the claims that disorder helps and that this beats ordinary materials, are not tested.

## 2. What the paper establishes

- The most complex composition, B = (Cr,Mn,Fe,Ga,Ti), is a single-phase cubic spinel with long-range crystallographic order (A-05, D-01) and k = 0 long-range magnetic order at 3 K, shown by the added (111) intensity on nuclear positions (D-05, Supported). Fe and Mn sit on both sites (C-04), and the octahedral and tetrahedral moments are antiparallel at 100 K and 2 T (C-03, in part).
- The measured TCs of five B-site mixtures follow the equal-weight mean of the end-member TCs with no fitted parameter, to about ±40 K, slope 1.08 and intercept −8 K in my regression (B-02, B-03 in the narrower form; recomputed in Table B-02). The MnCrFe curve and its TC are the same as in an earlier paper of the same group.
- Lattice constants increase with the plotted average B-site radius (A-03), the cubic spinel indexing holds (A-02), and the Raman Eg band is higher for the sample with the largest radius (A-07, in part).
- Methods done well: the rule is a prediction with no free parameter; the NPD, XMCD and structural data on one sample come from independent techniques that agree on a spinel with both sites occupied; the (200) absence argument for long-range canting is applied correctly in its limited sense (D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The averaging rule is closer and more specific than the data allow (B-02, B-03, B-04)

Recomputed from Fig. 5c and the table beside it: measured minus equal-weight mean is +20.5 K (MnCr), +38.3 (MnCrFe), −1.2 (MnCrFeGa), −9.6 (MnCrFeGaAl) and −19.6 (MnCrFeGaTi), RMS 21.8 K; four of five lie beyond the drawn error bars (about ±5–7 K, origin unstated). TC is not defined, end-member values carry no uncertainty, the Cr value is a Néel temperature (C-002), the Mn end member is tetragonal, the Ti end member is missing and assumed zero, and Fe supplies 84% of every Fe-containing predicted TC (650 of 773 K). The paper tests no dilution baseline. A crude one that I tried, a least-squares line in the Fe fraction alone (two fitted parameters), leaves 32 K RMS, worse than the parameter-free rule (22 K), so this review does not show that dilution does better; it shows only that the comparison was not made, with five points on one A site. A near-linear TC decrease with non-magnetic dilution is already reported for a spinel HEO (C-003). The narrower statement that stands: five compositions follow the average to about 22 K with slope near 1. What would resolve it: TC with a stated definition and errors for all end members and mixtures, the Ti end member, and compositions in which Fe is not the main contributor.

#### I-2: Long-range ferrimagnetic order is shown by neutrons for one sample in this paper (B-01)

(The MnCrFe sample also has neutron data, in [16], C-001.) Three of the five mixed samples (MnCr, MnCrFeGa, MnCrFeGaAl) are characterized magnetically by one FC susceptibility curve at an unstated field; there is no ZFC curve, M(H) loop or AC data in the main text, the curves of the Ga-, Al- and Ti-containing samples pass through a maximum near 30–45 K, and the Al curve has a tail extending 50 K or more above its drawn TC (the Ti curve falls sharply near 120–135 K) (Fig. 5a), and the same group reports glassy or frustrated behaviour in related end members. This matters because the TC inputs and outputs of I-1 then include transitions that may be freezing temperatures. What would resolve it: ZFC/FC and M(H) for each sample, or neutron or AC data.

#### I-3: The mechanism and the "microscopic validation" are asserted, not shown (E-01, D-08)

The effective-medium argument TC ∝ Jex J(J+1) has an unmeasured Jex, so it cannot fail; no calculation produces an arithmetic mean; J itself is not tabulated and, in the paper's Fig. 5b, TC is not a function of J (Mn: J ≈ 3.2, TC 88 K; CrMnFe: J ≈ 3.2, TC 296 K). Neutron diffraction of the ordered state yields moments, not an exchange parameter. The supporting citations are a one-composition critical-exponent study [16] (C-001) and a thiophosphate antiferromagnet [41] (C-004) that does not report mean-field behaviour of alloys (E-05). What would resolve it: a calculation with the refined occupancies compared with data and with a dilution baseline, or M(T) and inelastic data.

#### I-4: Causal and "beyond conventional" claims have no control (E-02, F-01, F-02, F-03)

The data show that ferrimagnetic order persists in a disordered spinel, with TCs (135–296 K) well below the Fe end member's 650 K, as dilution predicts. No low-entropy comparison at matched magnetic fraction is made (the low-entropy MnCr member fits the rule worst), nothing identifies a magnetic property inaccessible to ordered materials, and the rule has not been tested on a new A site or with unequal weights. "Arise from, rather than be hindered by", "pathway for predictive tuning beyond conventional ordered systems" and "inaccessible in conventional ordered materials" are therefore not established; the narrower statement is that order persists and TC is approximately additive within this family. What would resolve it: matched low- and high-entropy series, blind predictions, and the same test on conventional ferrite solid solutions.

## 4. Minor and cosmetic points

- D-03 (Contradicted, Minor): the quoted neutron scattering lengths (Ni 1.03, Fe 0.945, Co 0.249, O −0.5803 fm) are a tenth of the tabulated values, and the oxygen value has the wrong sign (O 5.803(4), Fe 9.45(2), Co 2.49(2) fm in C-005; Ni 10.3 fm in C-006); the Mn value (−0.373) is also a tenth of the −3.73 reported in C-003. It is not stated whether the refinement used them. The qualitative statement that the contrast is large stands (it is larger with the correct values).
- D-07 (Unsupported, Minor): the sentence does not say which XMCD value it compares with. The XMCD sum-rule moments (at most 0.80 µB per element) give occupancy-weighted site averages of about 0.5 µB (octahedral) and about 0 µB (tetrahedral), against the NPD site moments of 1.91 and 0.78 µB, so "close" is not established on any normalization I could construct (only a single-element coincidence, Ni 0.802 against M(Td) 0.78 µB, is close); the normalization is not stated.
- C-05: the hole counts for Co (4; Co2+ has 3) and Mn (5; the stated mixture gives 5.45) do not match the paper's own valence assignments; "±10%" is not derived; no spin-correction term is mentioned.
- D-04: Mn site fractions from NPD (43% tetrahedral) and XAS (55% tetrahedral) are nearly reversed, many occupancies appear fixed, and the refinement was constrained by XAS, so agreement is not independent.
- D-06: the A-site moment (0.78 µB) is about 44% of a spin-only sum for the refined occupancies (1.76 µB; my calculation), which [16] (C-001) attributes to local canting; "rules out non-collinear" applies to long-range canted components only.
- D-02: oxygen occupancy has no uncertainty in Table II and appears fixed.
- C-02: the Mn fit is in the missing SI, and the cited references [35]–[37] have Heusler titles (unverified).
- A-01, A-04, A-06, A-07, A-08: the SI XRD, the 50 µm resolution of the XPS maps, the noisy "atomic-scale" EDS maps, the four-point non-monotonic Raman trend, and "unequivocally" overreach their evidence.
- B-05, B-06: the Mn, Fe, Ga, Al end-member values are unverified here; J is not tabulated.
- E-03, E-04, E-05, E-06: "percolative" is untested; [16] covers one composition; neither [16] nor [41] concerns alloys; Fe dominates TC even if no cation dominates the composition.
- F-05, F-04: the opening sentence is untestable rhetoric; the [2], [3] statement agrees with the titles, which were not opened.
- Cosmetic inconsistencies: the Fig. 2 and Fig. 4 captions list compositions that differ from the panels (Mn0.5Fe0.5 appears only in the Fig. 4 caption; the Al sample is in Fig. 2b only); the Fig. 4 caption says five Raman modes where the text finds four bands; the Fig. 5 caption cites [10, 11] and the Fig. 1 caption [10–12]; [38] is listed but not cited in the text; the neutron wavelength, TC definition, FC field and synthesis are not stated.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

- [16] (C-001, full text): supports mean-field critical exponents for one composition (MnCrFe); the same TC (293 K) and sample as the MnCrFe point here; also reports a reduced moment attributed to local canting. Supports in part.
- [11] (C-002, full text): confirms the Cr end-member transition at 35 K, labelled antiferromagnetic (TN). Supports in part (the nature of the value differs from "TC").
- [14] (C-003, full text): reports a near-linear decrease of TC with non-magnetic dilution in a spinel HEO. Cited by the paper only for magnetic properties.
- [41] (C-004, full text of the preprint): a thiophosphate antiferromagnet; does not support the statement about high-entropy alloys.
- C-005, C-006 (full text): tabulated neutron scattering lengths that contradict the values quoted.
- [10], [12] (C-009, C-008): not opened; the end-member Mn, Fe, Ga and Al values rest on them and are unverified. Others ([5], [9], [35]–[37], [39], [2], [3], [25]) were not opened (Appendix B).

## 7. Methods

Sound: the neutron and XMCD evidence for the ordered state and the site-resolved antiparallel polarization of the Ti sample; the use of a parameter-free rule. Gaps: undefined TC and error bars (Topic 1), a five-point comparison with no baseline (Topic 2), a refinement partly fixed by XAS and with incorrect scattering lengths (Topic 4), sum-rule inputs inconsistent with the assigned valences (Topic 5), unstated synthesis and measurement conditions, and no data statement (Topic 7). See `05_methods.md`.

## 8. What would settle the open questions

Smallest set to resolve I-1 and I-2 (marked *):

1. * ZFC/FC curves and M(H) loops at stated fields for every mixed sample, and a stated TC definition with uncertainties for every TC in Fig. 5c, including the end members, in one batch of measurements.
2. * The Ti end member (or a statement that it does not order), and compositions where Fe is not the main contributor, with a fitted dilution baseline.
3. A calculation of TC from the refined occupancies (mean field or Monte Carlo) compared with the data and with the baseline.
4. Matched low-entropy and high-entropy series at fixed magnetic fraction.
5. The refinement's scattering lengths and a table of refined versus fixed parameters, the neutron wavelength, and M(H) at 3 K to compare with the NPD net moment (about 3.0 µB per formula unit from 2 × 1.91 − 0.78).
6. XMCD areas p, q, r, hole counts and spin-correction factors; overlays of measured and simulated spectra.
7. The supplementary information and the raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: measured TC "closely match[es]" the arithmetic mean of end-member TCs | established in part: about 22 K RMS, four of five points off their error bars |
| B-03: "strikingly linear dependence" of TC on the end-member TCs | established in part: slope near 1 across five compositions, not fitted or tested |
| B-04: the trend persists for X = Al and Ti | established in part: −10 K (Al) and −20 K (Ti, with an assumed zero end member) |
| D-05: NPD shows long-range magnetic ordering | established (for the Ti sample) |
| E-02: order "can arise from, rather than be hindered by, extreme configurational disorder" | established in part: order persists; causation by disorder is not tested |
| F-01: "a pathway for predictively tuning" TC "beyond conventional ordered systems" | established in part: approximate estimate within this family; "beyond conventional" not tested |
| F-02: "emergent predictability" | established in part: approximate additivity only |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All diffraction patterns confirm the formation of phase-pure materials… | 1 | Partially Supported | Minor | Medium |
| A-02 | Rietveld refinement of the RT-XRD reveals that all compositions crysta… | 1 | Supported | none | Medium |
| A-03 | A monotonic increase in the lattice constant is observed with increasi… | 1 | Supported | none | Medium |
| A-04 | the XPS mappings confirm a high degree of chemical homogeneity, with n… | 1 | Partially Supported | Minor | Medium |
| A-05 | indicating that the extremely high configurational disorder does not d… | 1 | Supported | none | High |
| A-06 | Atomic-scale elemental mapping of the same sample is shown in Figure 3… | 1 | Partially Supported | Minor | Medium |
| A-07 | modifications in the B-site environment lead to a systematic hardening… | 1 | Partially Supported | Minor | Medium |
| A-08 | A comprehensive combination of XRD, SEM, STEM, XAS, XPS magnetization … | 2 | Partially Supported | Minor | Medium |
| B-01 | all mixed-cation compositions retain robust long-range magnetic orderi… | 2 | Partially Supported | Major | Medium |
| B-02 | the experimentally measured TC values closely match those estimated fr… | 2 | Partially Supported | Major | Medium |
| B-03 | we uncover a strikingly linear dependence of the magnetic transition t… | 2 | Partially Supported | Major | Medium |
| B-04 | Remarkably, this trend persists even in highly complex (Ni0.2Mg0.2Co0.… | 2 | Partially Supported | Major | Medium |
| B-05 | Magnetic transition temperatures for single B-site compositions are ta… | 1 | Partially Supported | Minor | Medium |
| B-06 | the evolution of J mirrors that of TC, exhibiting a nearly arithmetic … | 2 | Partially Supported | Minor | Medium |
| C-01 | Ni2+ and Cr3+ are found to occupy the octahedral site, while Fe3+ spec… | 1 | Partially Supported | Minor | Medium |
| C-02 | the experimental spectrum was best reproduced using a weighted combina… | 1 | Cannot Evaluate | Minor | Low |
| C-03 | The sign change of the XMCD signal confirms the ferrimagnetic ordering… | 1 | Partially Supported | Minor | Medium |
| C-04 | The XMCD signal reverses sign, from positive to negative and vice vers… | 1 | Supported | none | Medium |
| C-05 | In the Table I, the magnetic moment values obtained from the sum-rule … | 2 | Partially Supported | Minor | Medium |
| D-01 | The refinement of the RT and 3 K NPD patterns (Figure 7 (a)) confirm a… | 1 | Supported | none | Medium |
| D-02 | Refinement of the oxygen sublattice indicates full occupancy, confirmi… | 1 | Partially Supported | Minor | Medium |
| D-03 | The large contrast in neutron scattering lengths among the constituent… | 1 | Contradicted | Minor | High |
| D-04 | The refined cation distribution is consistent with the XAS and XMCD st… | 2 | Partially Supported | Minor | Medium |
| D-05 | the 3 K NPD data reveal clear long-range magnetic ordering (Fig. 7 (b)… | 2 | Supported | none | Medium |
| D-06 | The absence of the (200) magnetic Bragg reflection at 2θ = 20.35° rule… | 2 | Partially Supported | Minor | Medium |
| D-07 | The refined magnetic moments at the tetrahedral (MTd) and octahedral (… | 2 | Unsupported | Minor | Medium |
| D-08 | these results provide direct microscopic validation of an effective ex… | 3 | Unsupported | Major | Medium |
| E-01 | This averaging mechanism naturally explains the observed linear scalin… | 3 | Unsupported | Major | Medium |
| E-02 | robust ferrimagnetic order can arise from, rather than be hindered by,… | 3 | Partially Supported | Major | Medium |
| E-03 | the A–B exchange network remains magnetically percolative, thereby sus… | 2 | Unsupported | Minor | Medium |
| E-04 | For the high-entropy spinel oxides, we have already observed that magn… | 1 | Partially Supported | Minor | High |
| E-05 | recent studies indicate that high-entropy alloys, despite their extrem… | 1 | Unsupported | Minor | Medium |
| E-06 | Despite the material's extremely high degree of disorder, absence of a… | 1 | Partially Supported | Minor | Medium |
| F-01 | This establishes a pathway for predictively tuning magnetic transition… | 3 | Partially Supported | Major | Medium |
| F-02 | These results reveal a remarkable emergent predictability in ferrimagn… | 2 | Partially Supported | Major | Medium |
| F-03 | entropy transforms chemical complexity from a destabilizing perturbati… | 3 | Unsupported | Major | Medium |
| F-04 | Studies on conventionally doped systems have shown that disorder can d… | 1 | Supported | none | Low |
| F-05 | High-entropy stabilization chemistry is redefining materials design by… | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [16] N. Sharma et al., Phys. Rev. B 110, 224432 (2024); arXiv:2407.20393 | full text (preprint) | confirmed |
| C-002 | [11] S. Mandal et al., J. Alloys Compd. 1010, 177993 (2025); arXiv:2406.06276 | full text (preprint) | confirmed |
| C-003 | [14] G. H. J. Johnstone et al., J. Am. Chem. Soc. 144, 20590 (2022); arXiv:2211.15798 | full text (preprint) | confirmed |
| C-004 | [41] Y. Shen et al., Nat. Commun. 17, 3558 (2026); arXiv:2603.10412 | full text (preprint) | confirmed |
| C-005 | K. Henry et al., J. Appl. Cryst. 55, 1336 (2022); arXiv:2309.16037 | full text | confirmed |
| C-006 | M. Hase et al., Li2Ni2Mo3O12 negative magnetization; arXiv:1110.0587 | full text | confirmed |
| C-007 | [39] C. T. Chen et al., Phys. Rev. Lett. 75, 152 (1995) | metadata | unverified |
| C-008 | [12] B. Musicó et al., Phys. Rev. Mater. 3, 104416 (2019) | metadata | unverified |
| C-009 | [10] N. Sharma, S. Mandal, S. Marik, Ceram. Int. 50, 48200 (2024) | metadata | unverified |
| C-010 | [2] R. Mathieu et al., Phys. Rev. Lett. 93, 227202 (2004) | metadata | unverified |
| C-011 | [35]–[37] Wurmehl 2006; Winterlik 2008; Graf 2011 | metadata (refs. 35, 37 by record lookup) | unverified |
| C-012 | [5] S. S. Aamlid et al., J. Am. Chem. Soc. 145, 5991 (2023) | metadata | unverified |
| C-013 | [9] A. Sarkar et al., Acta Mater. 226, 117581 (2022) | metadata | unverified |
| C-014 | [3] F. Tian et al., Phys. Rev. B 109, 224405 (2024) | metadata | unverified |
| C-015 | [25] C. M. Rost et al., Nat. Commun. 6, 8485 (2015) | metadata | unverified |
| C-016 | [40] J. Teillet et al., J. Magn. Magn. Mater. 123, 93 (1993) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary information was not available (not on arXiv, no published version): the end-member XRD, EDS maps, Mn and Ti L-edge analysis, XPS, magnetization data and the experimental methods. A-01, A-04, B-01 and C-02 depend on it.
- [10] and [12] could not be opened (paywalled or host not reachable); the Mn, Fe, Ga and Al end-member TCs, including the 650 K Fe value that supplies 84% of each Fe-containing average, are not verified. [5], [9], [35]–[37], [39], [2], [3] and [25] were not opened.
- [11], [14], [16] and [41] were read as arXiv preprints, not the journal versions.
- The Mn neutron scattering length was checked only in C-003 (Johnstone et al., which gives −3.73, labelled "barns" there, evidently fm), not in a scattering-length table; the Ni, Fe, Co and O values rest on C-005 and C-006.
- Values read off plots carry the reading uncertainty stated where used (about ±3 K on TC, ±0.05 on J).
- Statements about the Néel mean-field form for a ferrimagnet, spin-correction terms in sum rules, and the site preferences of Cu in spinels are recalled and unverified.
- Phase 7 was done in a separate sub-agent (fresh context). It ran on claude-sonnet-5-5; no named effort level was shown to it (it saw a numeric setting only), so run.json records the session's reported effort (high) for all phases. Web access was limited to arXiv, the Crossref and arXiv record APIs and the search tool.
