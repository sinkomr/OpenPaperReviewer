# Review of "Disorder-driven competing magnetic interactions and glassy magnetic behavior in quaternary Heusler alloy FeRuMnGe"

| | |
|---|---|
| Paper | arXiv:2609.02506, version v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a new equiatomic quaternary Heusler compound, FeRuMnGe, with antisite disorder, computed changes in electronic structure and exchange on disordering, a magnetic transition near 161 K, and cluster-glass freezing near 73 K. The sample's XRD extinctions, the computed loss of half-metallicity, the rise in susceptibility below about 160 K and a frequency-dependent χ″ peak near 73 K stand. The quantitative magnetism does not: the plotted magnetisation scales disagree by factors of 50 or more, the Vogel-Fulcher abscissa is inverted so that Ea/kB and T0 are not what is reported, the critical-slowing-down result rests on a Tg different from the one stated, and no comparison shows that disorder turns an antiferromagnetic Si compound into a ferromagnetic Ge one. The most important single reason is that the reported numbers cannot be reconciled with the paper's own figures.

**In plain language.** The material seems to be disordered and to show slow magnetic behaviour at low temperature. Several headline numbers, including how strongly it is magnetised and how its magnetic "freezing" depends on frequency, do not follow from the graphs shown. The explanation that disorder causes these properties is plausible but has not been tested.

## 2. What the paper establishes

- Structure: a cubic pattern with no unindexed peaks and no (111) line, consistent with heavy mixing (A-01, A-03); simulations of the superlattice lines against mixing level are a useful demonstration.
- Calculations: the ordered arrangement is lowest in energy among those tried (B-01); the computed disordered cells are metallic in both spin channels and the change grows with exchange fraction (B-03, B-05); the computed moment rises with the chosen disorder (B-14).
- Magnetometry: the susceptibility rises steeply below about 160 K, the inflection moving up with field (C-03, C-08); the 0.1 T Curie-Weiss numbers match the plotted fit (C-05); M(H) does not saturate at 5 T (E-02); Arrott slopes are positive (E-08); no heat-capacity peak is visible (C-09).
- Dynamics: a χ″ peak that moves up with frequency (D-02), a small frequency-shift parameter between common canonical and cluster values (D-04, D-05), and unphysical Arrhenius parameters (D-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The magnetisation values are mutually incompatible (E-01, E-04, E-05, E-06, D-12)

With 284.48 g/mol, the quoted 1.64 µB/f.u. is 32 emu/g. Fig. 7(b,d) reaches ±0.61 emu/g (0.031 µB/f.u.) at 5 T. Fig. 4(b) implies 1.79 µB/f.u. at 1 T, already above the 5 T value. Fig. 6 reads about 3 to 12 emu/g at an applied 10 Oe, above the 5 T loop and above the demagnetisation limit H/(4πN) for any factor N of 0.03 or more. The comparison with the Ga and Si compounds (E-04), the "close agreement" with theory (1.64 against 2.96 ordered and 5.77 disordered; E-05), the inference of 50% disorder (E-06) and the relaxation fit (D-12, whose stated protocol also predicts a rising, not falling, signal) all depend on these values. A mislabelled Fig. 7 axis (raw emu from about 19 mg) would recover 1.64 µB/f.u. but not remove the conflict: Fig. 4(b) would still give more at 1 T than at 5 T. Resolution: raw moment, mass and unit conversion for every data set, replotted consistently.

#### I-2: The Vogel-Fulcher analysis uses an inverted variable (D-09, D-10, D-11, F-07)

Fig. 5(d) is labelled 1/log(ν0/ν), but the plotted values are log10(ν0/ν) itself (5.78 at 97 Hz to 3.93 at 6771 Hz). The reported Ea/kB = 0.49 and T0 = 75 K are the slope and intercept of Tf against log ν, and T0 lies above every measured Tf, where the law is undefined [C-002]. Refitting the same points gives Ea/kB of about 18 to 41 K and T0 of 71 to 70 K for ν0 = 10^7 to 10^9 s^−1 (25.8 K and 70.57 K at the implied ν0 = 5.8 × 10^7, which matches 1/(2πτ0) from the paper's power-law fit). The ratio "150" becomes about 1.7 to 3.9, the Tholence value becomes about 0.03 (the paper's own numbers give −0.033, not +0.002; D-11 is Minor), "strong interactions" survives only as T0 exceeding Ea/kB by a factor of a few (D-10, Major), and the comparison of cluster sizes across the series loses its basis. Resolution: refit with 1/ln(ν0/ν) and report ν0.

#### I-3: zν and τ0 are not determined, and the stated Tg does not match the plot (D-06, D-07)

The abscissae of Fig. 5(c) reproduce with Tg = 72.40 K, not the stated 71.7 K. Refitting with 71.7 K gives zν = 5.7 and τ0 = 10^−14 s; with 72.4 K, the quoted 2.17 and about 10^−9 s; a free fit gives Tg = 72.26 K, zν ≈ 3, τ0 ≈ 10^−10 s. At about 95% confidence the same six points allow Tg of 71.8 to 72.4 K and τ0 of 10^−13.4 to 10^−8.4 s. Six points over 1.8 decades do not fix these, so τ0 cannot identify interacting clusters. Resolution: wider frequency range, independently fixed Tg, errors that include it.

#### I-4: The disorder-driven series trend is not demonstrated (F-08, F-01, F-04, F-09)

No calculation or measurement on FeRuMnSi is made here, and the source for it could not be opened [C-005]. No occupancies or common disorder measure rank the three compounds; neutron data on the Ga compound show disorder over several sites [C-001]. Going from Si to Ge also expands the lattice (5.76 to 5.89 Å), an untested alternative. In the ordered FeRuMnGe cell the Fe-Fe couplings are about 1 meV, so Fe-Fe control of the series is not shown (F-04). With one sample at one disorder level, the paper shows co-occurrence, not a correlation (F-09). Resolution: the same calculations and measurements on Si and Ge compounds at matched disorder and volume, and a set of anneals with measured disorder.

### 3.2 Major

#### I-5: Cluster-glass assignment is not yet secured (D-13, C-10)

A frequency-dependent χ″ peak and small shift parameter are consistent with a glass, but χ′ has no cusp, the numerical tests fail (I-2, I-3), and domain-wall dynamics in a material that orders at higher temperature is not excluded [C-002]. The featureless heat capacity cannot support short-range order, because it is equally featureless at TC. Resolution: dc-field dependence, memory and aging, magnetic heat capacity.

#### I-6: Long-range order is asserted but not shown (C-04)

The main text calls long-range order evident from dc data alone; the Supplement says the opposite (C-13, Minor). The Arrott construction gives no stated TC, and its lines put it near 180 K, not 161 K (E-07, Minor). FeRuMnGa, whose susceptibility also shows a transition-like anomaly (near 41 K), had no long-range order by neutrons [C-001]. Resolution: neutron diffraction and a consistent Arrott or scaling analysis.

#### I-7: XRD does not fix which atoms are disordered (A-02)

The pattern agrees with B2-type mixing of Fe-Ru and Mn-Ge, but no occupancies are refined, and a sister compound with the same XRD signature proved neither B2 nor A2 by neutrons [C-001]. Resolution: neutron refinement.

#### I-8: The exchange-coupling narrative overstates what Fig. 3 shows (B-09, B-10, B-11)

Competing signs already exist in the ordered cell. In the disordered cell one Fe-Fe pair near +95 meV and larger Mn-Mn values appear, while most total couplings are smaller than before. No summed couplings or ordering temperature support "enhanced magnitude" or "stronger ferromagnetic ordering". Resolution: J0 sums and Monte Carlo TC on random-alloy cells [C-004].

## 4. Minor and cosmetic points

- A-04: XRD does bound the mixing (Fe-Ru contrast is large). A-05: the EDX error definition is missing.
- B-02: ordered spin-down bands cross E_F. B-04: Ru states are not projected. B-06: no spin dynamics is shown. B-07, B-08: FM dominance not quantified; Fe-Fe values are small. B-12: large AFM Mn-Mn values also occur at 4.5 Å. B-13: Table S2 has the ordered Fe moment positive.
- C-01: ZFC and FC part near 60 K, not 75 K. C-02, C-06: ferromagnetic alternatives. C-07: the 1 T curve is offset by about 5 units. C-13: the Supplement sentence denying long-range order should be corrected. C-11: the plotted Debye fit exceeds 3nR = 99.8 J/(mol K). C-12: γ has no plot.
- D-01, D-03: peak temperature and the domain-wall alternative. D-11: the Tholence value is wrong.
- E-03: coercivity reads about 510 Oe. E-06: magnetisation gives no support for 50% disorder. E-07: no Arrott TC is stated and the lines suggest about 180 K. E-09: curvature above TC has ordinary causes.
- F-02: the cited review gives no atomic radii [C-003]. F-05: FeRuMnGa has no long-range order, so its "TC" is a glass-like temperature [C-001]. F-06: coercivity is not a frustration measure. F-03: cannot be judged [C-006].
- Presentation: Fig. 4 caption and axis labels do not match the panels; the Supplement swaps the YI and YII labels relative to Table S1; lattice parameters are quoted as 5.89 and 5.898.

## 6. References

[12] (Gupta et al.) supports the FeRuMnGa numbers quoted but reports no long-range order, disorder that is neither A2 nor B2, and a major role for Mn-Mn exchange. [45] (Topping and Blundell) supports the fitting forms and also names domain walls as a source of ac signals. The preprint of [5] does not contain the atomic radii it is cited for. [9], [20] and [47] could only be checked as records; the FeRuMnSi values in Table I are therefore unverified.

## 7. Methods

Sound: simulated superlattice intensities against mixing; comparison of ordered site arrangements by energy; several independent ac analyses with the Arrhenius law rejected. Gaps: no refined occupancies; one disorder arrangement per concentration; inconsistent magnetisation units; unstated Tf and Tg choices; a relaxation protocol that does not match its data; a heat-capacity fit above its bound; no data availability statement.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 to 3.

1. Raw magnetisation data with masses, replotted consistently, and the relaxation sequence.
2. A refit of the ac data with correct Vogel-Fulcher and critical forms over a wider frequency range.
3. The same calculations and measurements for FeRuMnSi and FeRuMnGe at matched disorder.
4. Neutron diffraction for site occupancies and long-range order.
5. Memory, aging and dc-field tests of the 73 K feature; magnetic heat capacity.
6. Shell-resolved Jij sums and Monte Carlo TC on random-alloy cells.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: B2-type Fe-Ru and Mn-Ge disorder | established in part |
| B-03: disorder destroys half-metallicity | established |
| B-11: disorder leads to competing couplings | established in part |
| C-04: long-range order below TC | established in part |
| C-08: enhanced response below 161 K | established |
| C-10: Cp absence indicates short-range order | established in part |
| D-06: zν and τ0 | not established |
| D-09: Ea/kB and T0 | contradicted |
| D-10: strong interaction regime | established in part |
| D-13: cluster glass | established in part |
| E-01: 1.64 µB/f.u. | contradicted |
| F-08: AFM (Si) to FM (Ge) by disorder | not established |
| F-09: disorder, competition, glassiness correlated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single phase | 1 | Supported | none | Medium |
| A-02 | B2-type Fe-Ru and Mn-Ge intermixing | 1 | Partially Supported | Major | Medium |
| A-03 | simulated 50% B2 pattern | 1 | Supported | none | High |
| A-04 | disorder fraction cannot be determined by XRD | 1 | Partially Supported | Minor | Medium |
| A-05 | nearly stoichiometric, Mn excess within error | 1 | Partially Supported | Minor | Medium |
| B-01 | YI is the ordered ground state | 1 | Supported | none | High |
| B-02 | ordered phase nearly half-metallic with a semiconducting spin-down channel | 2 | Partially Supported | Minor | High |
| B-03 | disorder destroys half-metallicity | 2 | Supported | none | Medium |
| B-04 | Mn-d and Fe-d dominate at E_F | 1 | Unsupported | Minor | High |
| B-05 | gradual transition with disorder | 2 | Supported | none | Medium |
| B-06 | couplings used for spin dynamics | 1 | Unsupported | Minor | High |
| B-07 | FM contributions dominate in the ordered cell | 2 | Unsupported | Minor | Medium |
| B-08 | Fe-Fe couplings FM and strong | 2 | Partially Supported | Minor | High |
| B-09 | disorder enhances the overall coupling magnitude | 2 | Partially Supported | Major | High |
| B-10 | stronger ferromagnetic ordering in the disordered cell | 2 | Unsupported | Major | Medium |
| B-11 | disorder leads to competing FM and AFM couplings | 2 | Partially Supported | Major | High |
| B-12 | disordered Mn-Mn couplings, AFM near and FM far | 1 | Partially Supported | Minor | Medium |
| B-13 | Fe moment turns from antiparallel to ferromagnetic | 2 | Contradicted | Minor | High |
| B-14 | disorder raises the total moment | 2 | Supported | none | Medium |
| C-01 | ZFC and FC separate below 75 K | 1 | Contradicted | Minor | High |
| C-02 | irreversibility as a signature of frustration | 1 | Partially Supported | Minor | Medium |
| C-03 | TC moves up with field | 1 | Supported | none | Medium |
| C-04 | long-range magnetic order below TC | 2 | Partially Supported | Major | Medium |
| C-05 | Curie-Weiss parameters at 0.1 T | 1 | Supported | none | Medium |
| C-06 | deviation at 225 K indicates short-range correlations | 1 | Partially Supported | Minor | Medium |
| C-07 | Curie-Weiss parameters at 1 T | 1 | Partially Supported | Minor | Medium |
| C-08 | enhanced response below 161 K | 1 | Supported | none | High |
| C-09 | no λ anomaly in Cp | 1 | Supported | none | Medium |
| C-10 | absence of a Cp signature at Tf supports short-range order | 2 | Partially Supported | Major | High |
| C-11 | Debye fit describes Cp | 1 | Contradicted | Minor | High |
| C-12 | Sommerfeld coefficient | 1 | Unsupported | Minor | High |
| C-13 | the Supplement says there is no long-range order | 2 | Unsupported | Minor | High |
| D-01 | χ″ peak near 72.5 K | 1 | Partially Supported | Minor | Medium |
| D-02 | peak moves up with frequency | 1 | Supported | none | Medium |
| D-03 | frequency shift as a hallmark of spin glass | 1 | Partially Supported | Minor | Medium |
| D-04 | Mydosh parameter | 1 | Supported | none | High |
| D-05 | between canonical and cluster glass | 2 | Supported | none | Medium |
| D-06 | critical slowing down, zν and τ0 | 2 | Unsupported | Critical | High |
| D-07 | τ0 signifies interacting clusters | 2 | Unsupported | Major | High |
| D-08 | Arrhenius law inapplicable | 1 | Supported | none | High |
| D-09 | Vogel-Fulcher activation energy and T0 | 2 | Contradicted | Critical | High |
| D-10 | strong interaction regime | 2 | Partially Supported | Major | Medium |
| D-11 | Tholence criterion | 2 | Contradicted | Minor | High |
| D-12 | stretched-exponential relaxation | 2 | Unsupported | Major | High |
| D-13 | cluster-glass classification | 2 | Partially Supported | Major | Medium |
| E-01 | 1.64 µB/f.u. at 5 T | 1 | Contradicted | Critical | High |
| E-02 | no saturation up to 5 T | 1 | Supported | none | Medium |
| E-03 | coercivity about 400 Oe | 1 | Partially Supported | Minor | Medium |
| E-04 | moment higher than in Ga and Si compounds | 2 | Unsupported | Major | High |
| E-05 | close agreement between experiment and theory | 2 | Contradicted | Major | High |
| E-06 | system approaches the 50% disordered state | 2 | Unsupported | Minor | High |
| E-07 | TC from Arrott plots | 1 | Unsupported | Minor | Medium |
| E-08 | second-order transition from positive slopes | 1 | Supported | none | Medium |
| E-09 | correlations above TC | 1 | Partially Supported | Minor | Medium |
| F-01 | Ge compound the most disordered | 2 | Unsupported | Major | High |
| F-02 | disorder attributed to Mn and Ge radii | 2 | Unsupported | Minor | Medium |
| F-03 | Ga for Ge increases ordering | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Fe-Fe interaction controls the magnetism | 2 | Partially Supported | Major | Medium |
| F-05 | Ga compound most frustrated, hence low TC | 2 | Partially Supported | Minor | High |
| F-06 | coercivity trend and frustration | 2 | Partially Supported | Minor | Medium |
| F-07 | smaller clusters in Si and Ge compounds | 2 | Unsupported | Major | High |
| F-08 | AFM-dominated Si to FM-dominated Ge through disorder | 2 | Unsupported | Critical | High |
| F-09 | direct correlation between disorder, competition and glassiness | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gupta et al., Phys. Rev. B 107, 184408 (2023) | full_text | corrected |
| C-002 | Topping and Blundell, J. Phys.: Condens. Matter (2018) | full_text | confirmed |
| C-003 | Bainsla and Suresh, Appl. Phys. Rev. (2016) | full_text | confirmed |
| C-004 | Zunger et al., Phys. Rev. Lett. 65, 353 (1990) | abstract | confirmed |
| C-005 | Panda et al., J. Alloys Compd. (2026) | metadata | unverified |
| C-006 | Varaprasad et al., Appl. Phys. Express (2010) | metadata | unverified |
| C-007 | Mydosh, Spin Glasses (1993) | metadata | unverified |
| C-008 | Souletie and Tholence, Phys. Rev. B 32, 516 (1985) | metadata | unverified |
| C-009 | Tholence, Physica B+C 126, 157 (1984) | metadata | unverified |
| C-010 | Banerjee, Phys. Lett. 12, 16 (1964) | metadata | unverified |

## Appendix C: Limits of this review

- Values read from figures are estimates from the rendered PDF; no raw data were available.
- [9], [20] and [47] were not read; [56] and most other references in the paper were checked only as records.
- The arXiv preprints of C-001, C-002 and C-003 were read, not the journal versions.
- No DFT calculation was repeated. XRD intensity ratios are estimates using recalled form factors.
- One AI review; no person has checked it.
