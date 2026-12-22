# Review of "Tuning La0.7Sr0.3MnO3 magnetic anisotropy via interfacial coupling in homometallic trilayers"

| | |
|---|---|
| Paper | arXiv:2610.37736v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MOKE and magnetoresistance on SrMnO3/La0.7Sr0.3MnO3/SrMnO3 trilayers on NdGaO3(110) and a 60 u.c. LSMO reference. The data show that at 300 K the trilayers keep the substrate-imposed uniaxial anisotropy, and that on cooling to 77 K they develop much larger coercivity, a weak or absent remanence anisotropy, two-step loops and, after field cooling, a modest loop shift; the 77 K magnetoresistance has the sign pattern of AMR. The mechanism (interfacial exchange dominance, a frustrated spin glass) is not tested by any measurement here, the statement that the magnetoresistance can be tailored by field-cooled exchange bias has no field-cooled magnetoresistance behind it, and several statements disagree with the paper's own figures.

**In plain language.** Sandwiching a thin magnetic oxide between two layers of a related antiferromagnetic oxide clearly changes how it magnetises when cold. Why it does so is not established here. A claimed way to control its electrical response by cooling in a magnetic field was never measured electrically.

## 2. What the paper establishes

- Room-temperature anisotropy: the reference film is uniaxial with easy axis [-110] and the n = 15 and 9 trilayers keep it (B-01, B-03); n = 9 has lower coercivity and residual-resistance ratio (B-04). These rest on dense angle-resolved loops.
- Transport: the reference and n = 7-15 trilayers are metallic (A-08, A-09).
- Low temperature: trilayer coercivity rises strongly (C-01); n = 15 remanence anisotropy drops to about 15 % (C-05); n = 9 remanence shows no angular trend (C-08); the [001] loop changes shape near 125 K (C-06); loops show two-step switching and offsets (C-10).
- Exchange bias: a field-cooled shift appears (D-01), smaller for [001] cooling (D-02). Fig. S1, with reversed cooling field, is a useful control.
- Magnetoresistance: the reference film shows CMR plus AMR (E-01); in the n = 15 trilayer AMR dominates at 77 K (E-06), with about 50-70 % of its 300 K size (E-08). All four current/field geometries and both sweep directions are shown.
- TEM shows epitaxial growth and an LSMO thickness matching the label on the n = 20 sample (A-01, A-05).

## 3. Main problems

### 3.1 Critical

#### I-1: MR tailoring by field-cooled exchange bias was not measured (E-10)

Fig. 10 is zero-field cooled, Fig. 9 is at 300 K and only MOKE was field cooled. The same sentence also mentions gaining AMR over CMR at low temperature; that part is supported for n = 15 (E-06) but is not tailoring by field cooling. Resolving it needs MR of n = 15 after +400 and -400 Oe cooling against ZFC.

#### I-2: The mechanism is asserted, not tested (F-03, F-05)

No anisotropy or exchange energy is estimated, and no measurement probes a spin glass (no susceptibility, memory, training or cooling-field dependence). Spin-glass interfaces are reported in this material pair by others [C-001, C-011], which makes the idea plausible but does not show it in these samples; pinned uncompensated moments can also raise coercivity and shift loops [C-013]. Structural or orbital reconstruction without exchange remains open [C-005, C-006, C-017]. The paper itself says (p. 8) that 77 K remanence and coercivity cannot be attributed to a single mechanism; the Abstract drops that caution.

### 3.2 Major

#### I-3: The "20-fold enhancement" is not derived (C-04)

The text's own factors are 4.4, 15, 14 and 25 (p. 8). The [001] factors divide by the 300 K [-110] coercivity (C-02, C-03). The reference film also rises about 3.7-fold on cooling, and along [-110] at 77 K the trilayers exceed it by only about 1.3 to 1.8 times. No room-temperature exchange bias exists to be enhanced.

#### I-4: Scope of the reorientation and exchange-bias headlines (C-07, D-07)

For n = 15 at 77 K the preference for [001] is about 15 % in remanence; n = 9 shows no preferred axis. The 125 K value comes from one field direction. The field-cooled shift (about 40 Oe against coercivity of 140-240 Oe) is from one sample, at a temperature not stated with the loops (presumably 25 K), without temperature dependence, training or a saturation check.

#### I-5: The 77 K zero-field-cooled shift has the opposite sign to the explanation (D-04, D-05)

The text says residual room-temperature magnetisation locks in a negative shift at 77 K and 25 K. For n = 15 along [-110], Fig. 6c gives a loop centre near +16 ± 5 Oe and Fig. 4b agrees in sign; n = 9 is negative (about -14 Oe). Fig. S1 shows a negative n = 15 shift but states no temperature, and its coercivity (about 160 Oe) indicates one well below 77 K. ZFC loops at labelled temperatures after a recorded preparation would settle it.

#### I-6: Interface and thickness attribution (F-01, F-02)

The reference differs from the trilayers in thickness as well as interfaces, each trilayer is a single sample, and no structural or orbital probe is reported here. Ordinary sample-to-sample variation has not been bounded.

#### I-7: Device candidacy (F-09)

"Prove" is not supported (low-field AMR makes the trilayers possible candidates only): no sensitivity, noise or repeatability is measured, the trilayer's saturated AMR at 300 K is below the reference's (E-04), and the 77 K response is hysteretic.

## 4. Minor and cosmetic points

- A-02: no before-anneal RMS; AFM does not show termination.
- A-03, A-11, A-12, F-04, F-06: evidence is in unreadable earlier work or not shown (XRD strain; n = 4 curve; confinement; models; SrMnO3 spin axis).
- A-04, A-06: atomic flatness and "defect scavenging" go beyond the one TEM image.
- A-07: TEM labels the SrMnO3 layers ~12 and ~6 u.c. against nominal 15 and 10.
- A-10: no 10 K point for n = 15 in Fig. 2.
- B-02: reference coercivity ratio is about 3.5-4, not 4-5.
- B-05, B-06, B-07: anisotropy-field and "comparable" statements hold for n = 15 more than n = 9; no unbuffered control.
- C-02, C-03: state the denominator of each factor.
- C-09: seven temperatures cannot show abrupt onset.
- D-03, D-06: ZFC/FC equality and direction selectivity need uncertainties.
- E-02 (cosmetic): panel letters 8c/8d are swapped in the text.
- E-03: the reference film's AMR is not "about the same" at 300 and 77 K. From Fig. 8a,b it is about 0.54 against 0.20-0.28 % at the plotted anisotropy field and about 0.63 against 0.48 % at 600 Oe. No later conclusion rests on it.
- E-04, E-05: trilayer matches the reference in shape, not in saturated amplitude; the gain is only at low field.
- E-07: MR extrema do not track MOKE coercive fields; "Fig. 4(a)/(b)" should read 4(b)/(c).
- E-09: loop squareness does not measure domain-wall mobility.
- F-07: the cobaltite precedents do not test the SrMnO3 case.
- Ref. [37] (F-08 is supported): authors and article number identify the right work [C-017], but the printed title and DOI belong to a NiCo2O4 paper [C-002]; correct the entry.
- Text: "[100]" for [001] (pp. 8, 11); a duplicated paragraph on p. 4; "15 ≤ n ≤ 7" reversed; no data availability statement.

## 6. References

Supporting their use: [10], [22], [25], [28], [7], [37] (abstract; entry has the wrong title and DOI). Supporting in part: [27] (temperatures not checked), [23], [29] (a single film, not an SrMnO3/LSMO bilayer). Not supporting: [38] (an exchange-bias model, not spin reorientation), [33] (for the blocking temperature). Could not be judged: [14], [26], [30] (title concerns gadolinium-doped ceria), [6]. Record problems: [6] (volume and pages), [13] (author order), [24] (no authors), [37] (title and DOI).

## 7. Methods

Angle-resolved MOKE and the four-geometry MR design are sound. A same-process LSMO film is a useful substrate control but is not thickness matched. Low-temperature loops lack a saturation and background statement. Exchange bias lacks temperature, training and uncertainty. Structure is shown for a sample (n = 20) that carries no property data. No data are deposited.

## 8. What would settle the open questions

1. MR of n = 15 after ±400 Oe field cooling (smallest set for I-1).
2. A glass-sensitive measurement (memory or ac susceptibility) and a control with a non-magnetic neighbour of matched strain, plus XMCD versus temperature (smallest set for I-2), with the reference [37] entry corrected.
3. ZFC and FC loops at labelled temperatures with saturating fields, training runs and recorded history (I-4, I-5).
4. Angle-resolved remanence or torque at several temperatures between 77 and 300 K (I-4).
5. A thickness-matched LSMO film without SrMnO3 and repeat growths (I-6).
6. AMR ratios at saturation with uncertainties (E-03, I-7), and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: interfaces cause the complex behaviour | established in part |
| F-02: tuning by LSMO thickness | established in part |
| C-07: easy-axis reorientation below 125 K | established in part |
| F-03: due to interfacial exchange dominance | not established |
| F-05: frustrated interfacial spin glass | not established |
| C-04: 20-fold enhancement | established in part |
| D-07: prominent exchange bias | established in part |
| E-06: AMR dominates at low temperature | established |
| E-10: MR tailoring by field-cooled exchange bias | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth method and substrate termination | 1 | Supported | none | Medium |
| A-02 | Substrate surface after annealing | 1 | Partially Supported | Minor | Medium |
| A-03 | Full epitaxial strain | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Sharp atomically flat interfaces | 1 | Partially Supported | Minor | Medium |
| A-05 | LSMO thickness from TEM | 1 | Supported | none | Medium |
| A-06 | SMO as defect barrier | 2 | Unsupported | Minor | Medium |
| A-07 | SrMnO3 layer thicknesses | 1 | Partially Supported | Minor | Medium |
| A-08 | Reference film is metallic | 1 | Supported | none | High |
| A-09 | Trilayers n = 7 to 15 are metallic | 1 | Supported | none | High |
| A-10 | Residual resistivity ratio trend | 1 | Partially Supported | Minor | High |
| A-11 | n = 4 insulating | 1 | Cannot Evaluate | Minor | High |
| A-12 | Confinement origin of thickness dependence | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Reference film uniaxial anisotropy | 1 | Supported | none | High |
| B-02 | Reference Hc ratio 77 K / 300 K | 1 | Partially Supported | Minor | Medium |
| B-03 | Trilayers uniaxial at 300 K | 1 | Supported | none | High |
| B-04 | n = 9 lower RRR and Hc | 1 | Supported | none | High |
| B-05 | Anisotropy field smaller in trilayers | 1 | Partially Supported | Minor | Medium |
| B-06 | Ultrathin layers comparable to 60 u.c. | 2 | Partially Supported | Minor | High |
| B-07 | Buffer suppresses substrate effects | 2 | Unsupported | Minor | Medium |
| C-01 | Trilayer coercivity rises on cooling | 1 | Supported | none | High |
| C-02 | n = 15 enhancement factors | 1 | Partially Supported | Minor | Medium |
| C-03 | n = 9 enhancement factors | 1 | Partially Supported | Minor | Medium |
| C-04 | The 20-fold enhancement | 2 | Partially Supported | Major | High |
| C-05 | Weak remanence modulation at 77 K | 1 | Supported | none | High |
| C-06 | Change of [001] loop shape near 125 K | 2 | Supported | none | Medium |
| C-07 | Easy-axis reorientation below 125 K | 2 | Partially Supported | Major | Medium |
| C-08 | n = 9 isotropic remanence | 1 | Supported | none | Medium |
| C-09 | Abrupt activation at 125 K | 2 | Unsupported | Minor | High |
| C-10 | Two-step switching and ZFC asymmetry | 1 | Supported | none | High |
| D-01 | Loop shift after field cooling | 2 | Supported | none | Medium |
| D-02 | Smaller shift after [001] cooling | 2 | Supported | none | Medium |
| D-03 | ZFC and FC shifts equal | 2 | Partially Supported | Minor | Medium |
| D-04 | Sign of ZFC shift at 77 K | 2 | Contradicted | Major | High |
| D-05 | Remanence alone sets the bias | 2 | Partially Supported | Major | Medium |
| D-06 | Bias only for [-110] setting field | 2 | Partially Supported | Minor | Medium |
| D-07 | Prominent exchange bias | 2 | Partially Supported | Major | Medium |
| E-01 | Reference film MR: CMR plus AMR | 1 | Supported | none | High |
| E-02 | Current geometry in Fig. 8c,d | 1 | Contradicted | Cosmetic | High |
| E-03 | Reference AMR at 300 and 77 K | 2 | Contradicted | Minor | Medium |
| E-04 | Trilayer MR equals reference at 300 K | 2 | Partially Supported | Minor | High |
| E-05 | Trilayer enhances AMR at 300 K | 2 | Partially Supported | Minor | Medium |
| E-06 | AMR dominates the 77 K magnetoresistance | 2 | Supported | none | Medium |
| E-07 | MR hysteresis tracks coercivity | 2 | Partially Supported | Minor | Medium |
| E-08 | Trilayer AMR at 77 K | 2 | Supported | none | Medium |
| E-09 | Domain-wall mobility explains AMR | 2 | Unsupported | Minor | Medium |
| E-10 | MR tailoring by field-cooled exchange bias | 2 | Unsupported | Critical | High |
| F-01 | Interfaces cause the low-temperature behaviour | 2 | Partially Supported | Major | Medium |
| F-02 | Tuning by LSMO thickness | 2 | Partially Supported | Major | Medium |
| F-03 | Exchange dominance causes the reorientation | 2 | Unsupported | Critical | Medium |
| F-04 | Agreement with established models | 2 | Cannot Evaluate | Minor | Low |
| F-05 | Interfacial spin glass | 2 | Unsupported | Critical | Medium |
| F-06 | SrMnO3 spin axis from earlier work | 2 | Cannot Evaluate | Minor | Low |
| F-07 | Non-magnetic neighbours can reorient | 2 | Partially Supported | Minor | Medium |
| F-08 | Orbital reordering citation | 2 | Supported | none | Medium |
| F-09 | Device candidacy | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ding et al., Interfacial spin glass state and exchange bias in manganite bilayers with competing magnetic orders, Phys. Rev. B 87, 054428 (2013) | abstract | confirmed |
| C-002 | Wang et al., Spin reorientation transition in (110)-oriented NiCo2O4 epitaxial thin films, Appl. Phys. Lett. (2024) | abstract | corrected |
| C-003 | Stiles and McMichael, Temperature dependence of exchange bias in polycrystalline ferromagnet-antiferromagnet bilayers, Phys. Rev. B 60, 12950 (1999) | abstract | confirmed |
| C-004 | Liao et al., Thickness dependent properties in oxide heterostructures driven by structurally induced metal-oxygen hybridization variations, Adv. Funct. Mater. 27, 1606717 (2017) | abstract | confirmed |
| C-005 | Zhang et al., In-plane reversal of the magnetic anisotropy in (110)-oriented LaCoO3/La0.67Sr0.33MnO3 heterostructures, AIP Advances (2018) | abstract | confirmed |
| C-006 | Zhang et al., Perpendicular magnetic anisotropy in La1-xSrxCoO2.5+d/La2/3Sr1/3MnO3 trilayers, Phys. Rev. B 100, 094432 (2019) | abstract | confirmed |
| C-007 | Liao et al., Uniaxial magnetic anisotropy induced low field anomalous anisotropic magnetoresistance in manganite thin films, APL Mater. 2 (2014) | abstract | confirmed |
| C-008 | Perna et al., Engineering large anisotropic magnetoresistance in La0.7Sr0.3MnO3 films at room temperature, Adv. Funct. Mater. 27, 1700664 (2017) | full_text | confirmed |
| C-009 | Cui et al., Strain engineering induced interfacial self-assembly and intrinsic exchange bias in a manganite perovskite film, Sci. Rep. 3, 2542 (2013) | full_text | confirmed |
| C-010 | Galdi et al., Ferromagnetism in ultrathin surface-free La0.7Sr0.3MnO3 layers in electrostatically defined heterostructures, Phys. Rev. Materials 5, 084409 (2021) | abstract | confirmed |
| C-011 | Maurel et al., Nature of antiferromagnetic order in epitaxially strained multiferroic SrMnO3 thin films, Phys. Rev. B 92, 024419 (2015) | abstract | confirmed |
| C-012 | Boschker et al., Strong uniaxial in-plane magnetic anisotropy of (001)- and (011)-oriented La0.67Sr0.33MnO3 thin films on NdGaO3 substrates, Phys. Rev. B 79, 214425 (2009) | abstract | confirmed |
| C-013 | Radu and Zabel, Exchange bias effect of ferro-/antiferromagnetic heterostructures, arXiv:0705.2055 (2007) | full_text | confirmed |
| C-014 | Ahn et al., Lattice-strain effect on oxygen vacancy formation in gadolinium-doped ceria, J. Electroceram. 32, 72 (2014) | metadata | unverified |
| C-015 | Zhou et al., Interfacial engineering manipulation of magnetic anisotropy evolution via orbital reconstruction in low-dimensional manganite superlattices, Sci. China Mater. 65, 1902 (2022) | metadata | unverified |
| C-016 | Coey, Viret, Ranno and Ounadjela, Electron localization in mixed-valence manganites, Phys. Rev. Lett. 75, 3910 (1995) | abstract | confirmed |
| C-017 | Han, Chen, Zhang et al., Spin reorientation at (110)-La2/3Sr1/3MnO3/LaCoO3 interfaces by orbital/charge reconstruction, APL Materials 8, 021113 (2020) | abstract | confirmed |
| C-018 | Chromik et al., LSMO thin films with high metal-insulator transition temperature on buffered SOI substrates for uncooled microbolometers, Appl. Surf. Sci. (2014) | metadata | unverified |
| C-019 | Hu et al., The role of strain in low-field magnetotransport properties of manganite thin films, MRS Proceedings 602 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- Only abstracts were reachable for [14], [27], [28] and most other references; several publisher and repository hosts are blocked by the session's network policy. [26] and [30] were not read beyond their records.
- Ref. [39]'s record lookup failed (rate limit). The publisher PDF of the work behind ref. [37] was refused; its abstract was read. Background references without a role in a claim were not read.
- Values were read from figures; no raw data are available.
- No person has checked this review.
