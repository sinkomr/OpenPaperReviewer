# Review of "Disorder-driven emergence of spin glass states in ZnFe2O4 particles"

| | |
|---|---|
| Paper | arXiv:2612.39641v1 (journal reference Phys. Rev. B 114, 314426; published version not opened) |
| Notices on the paper | none found (Crossref and arXiv, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares ZnFe2O4 calcined at 200, 500 and 1300 °C by dc and ac magnetometry, relaxation and in-field Mössbauer spectroscopy. The contrast between the samples holds: the two low-temperature samples have large moments, broad freezing maxima, frequency-dependent ac response and non-collinear spins, while the 1300 °C sample orders near 11 K. The narrower points are the interpretation. The data show collective freezing but do not separate a spin glass from interacting cluster or superspin freezing, and they do not show that cation disorder rather than size governs the behaviour: the two glassy samples have the same reported inversion (0.59 and 0.60) yet differ in size, freezing temperature and magnetisation.

**In plain language.** Tiny particles of zinc ferrite behave magnetically very differently from coarse ones, and the paper shows this clearly. It says the tiny particles are "spin glasses", with magnetic moments frozen in random directions, and that the placement of zinc and iron atoms is the cause. The measurements fit that picture but also fit related ones, and they cannot yet tell which of size or atom placement matters.

## 2. What the paper establishes

- The 200 and 500 °C samples have 5 T magnetisations of 2.2 and 1.7 µB per formula unit against 0.85 for the 1300 °C sample (B-03, B-05, E-06), and broad maxima near 50 and 33 K (B-02).
- There is a clear change from near-bulk antiferromagnetism to glass-like behaviour with lower calcination temperature (E-05).
- The ac freezing temperature shifts with frequency (C-02). The recomputed shift parameters, 0.022 and 0.045, are far too small for independent superparamagnetic particles (C-03).
- The 200–300 K magnetisation curves do not collapse against H/T (B-07), and single-temperature Langevin fits describe the 300 K data (B-09).
- Freezing temperature and fitted moment do not rise with crystallite volume, against one macrospin per particle (B-06, B-11).
- Glass-like slow dynamics dominate the magnetic response of the two low-temperature samples (E-04).
- In-field Mössbauer spectra show directly that moments do not align with 5 T (D-03).
- The routine synthesis is described (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Spin glass" is not separated from interacting superparamagnetism (E-01)

Frequency shift and a power-law relaxation with n ≈ 1.16 show slow collective dynamics. Interacting particle assemblies give the same: the cited simulation finds power laws at all particle densities (abstract only) [C-003]. There is no out-of-phase susceptibility, aging, memory or nonlinear susceptibility, and aging alone would not prove a transition [C-001]. Field-cooled and zero-field-cooled curves split only below about 33 K (ZF200) and 20 K (ZF500), well under the quoted freezing temperatures of 48.6 and 34.5 K; the 100 Oe field may lower the onset, so this is a tension, not a disproof. What is supported: interaction-dominated glassy freezing, with non-interacting blocking excluded. Resolution: the tests above and scaling over more decades.

#### I-2: The link to cation disorder, and "disorder rather than size", are not isolated (B-04, D-08, E-02, E-03)

The inversion values are 0.59 and 0.60, which the paper itself calls less reliable. A collinear estimate, 10(1−x) µB, then differs by 2% between ZF200 and ZF500, while the measured magnetisations differ by 29%. Sec. III nevertheless says the difference can be explained only by varying inversion. The inversion of the 1300 °C sample is not measured; its size is not reported. Size, inversion and possibly composition change together, so none is isolated. What is supported: high inversion accompanies glassy freezing, and freezing temperature does not scale with crystallite volume.

#### I-3: The H/T test does not discriminate against superparamagnetism (B-08)

The test assumes a fixed moment, but M(5 T) falls by about half from 200 to 300 K, and these temperatures are far above the freezing range. A temperature-dependent particle moment would break H/T scaling in a superparamagnet too, so this argument adds nothing to the abstract's "rather than a superparamagnetic origin". The size trends of freezing temperature and moment do argue against one macrospin per crystallite (B-06, B-11), not against superparamagnetic clusters, which a cited study describes in this compound [C-004]. Resolution: scaling with temperature-dependent Ms and a moment distribution.

#### I-4: The critical-scaling parameters are poorly determined (C-04)

Three parameters are fitted to six frequencies spanning 1.8 decades, with no uncertainties. Using the points plotted in the Fig. 4a inset, the best ZF200 fit is TSG ≈ 45 K and zν ≈ 11 with a residual about ten times smaller than at the quoted 48.6 K, and τ0 then moves from about 1e-8 to below 1e-12 s. With ±0.05 K noise TSG ranges over about 40–47 K (central 68%); with ±0.1 K it has no useful lower bound. ZF500 is better constrained (about 33–36 K). The plotted points are not the raw data. Raw values with fit errors, or more decades, would settle it.

#### I-5: Canting "regardless of core or surface" is not tested (D-05)

No measurement separates core from surface spins. The smaller particles have the larger canting angle (50.7° against 46.4°), which is what a surface contribution would give.

## 4. Minor and cosmetic points

- **A-02** (Partially Supported, Minor): These are single-peak Scherrer crystallite sizes without uncertainty or broadening correction, not measured particle diameters.
- **A-03** (Partially Supported, Minor): No extra lines are evident, but the fits miss the (111) intensity and cannot exclude isostructural iron oxides or off-stoichiometry.
- **B-01** (Partially Supported, Minor): The 11 K cusp is clear and matches bulk, but FC and ZFC stay split to near 300 K, so ZF1300 is not a clean antiferromagnet.
- **B-10** (Partially Supported, Minor): The moments are far below the whole-particle value for ZF500, but for ZF200 they are the same order.
- **B-12** (Partially Supported, Minor): At a single temperature the Langevin fits are good; the disagreement is only across temperatures.
- **B-13** (Partially Supported, Minor): The two readable sources concern the Curie temperature of MnFe2O4, not freezing in ZnFe2O4.
- **C-01** (Partially Supported, Minor): The power law shows slow collective relaxation, as Sec. III's own framing allows; it does not "clearly" single out a spin glass.
- **C-05** (Cannot Evaluate, Minor): The abstracts of the three sources do not state τ0, and full texts were not available.
- **C-06** (Cannot Evaluate, Minor): The ZF1300 ac data are not shown.
- **D-01** (Partially Supported, Minor): The values are stated as less reliable and carry no uncertainty.
- **D-02** (Partially Supported, Minor): The first part rests on spectra; the second is inferred from magnetism because ZF1300 sites are not resolved.
- **D-04** (Unsupported, Minor): A small single-ion anisotropy of Fe3+ is an argument, not a demonstration that anisotropy plays no role.
- **D-06** (Partially Supported, Minor): Ref. [50] is an experimental NMR study, and the preceding NMR statement has no citation.
- **D-07** (Unsupported, Minor): Two samples give two points per trend, which cannot show a relationship.
- **D-09** (Partially Supported, Minor): A broadened doublet shows fast relaxation; it does not by itself show a blocked fraction.
- **E-07** (Cannot Evaluate, Minor): Fig. 1 shows no broad maximum for ZF1300, but its ac data are not shown and its grain size is not reported.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Records of 48 of 49 references with a DOI match; the other differs only in the form of a surname. [13] supports its use and also offers an alternative the paper does not test. [50] is an experimental NMR study cited as a theoretical prediction, and the NMR sentence before it has no citation. [43] supports a narrower statement (abstract only). [5] concerns MnFe2O4 (abstract only). [41] could not be read; [37] could not be judged from its abstract. [11] supports its use (abstract). [44] and the other books were not read.

## 7. Methods

In-field Mössbauer spectroscopy and the combination of dc, ac and time-domain magnetometry are good choices and show the contrast between samples clearly. Gaps: no composition analysis or microscopy; Le Bail fits that miss the (111) intensity; a narrow frequency window without χ''; no uncertainties on fitted parameters or inversion; size and disorder varied together; no data availability statement.

## 8. What would settle the open questions

1. Samples in which size and measured inversion vary independently (I-2).
2. χ'' over four or more decades of time scale, with aging, memory and nonlinear susceptibility (I-1, I-4).
3. Composition analysis, TEM and inversion with uncertainties for all three samples.
4. Temperature-dependent superparamagnetic modelling of M(H,T) (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-06: enhanced moment and shifted transition | established |
| E-05: transition from AFM to glass-like behaviour | established |
| D-03: spin canting | established |
| E-01: spin glass, not superparamagnetism | established in part |
| E-02: cation distribution linked to glassiness | established in part |
| E-03: disorder rather than size governs | established in part |
| E-04: spin-glass characteristics dominate | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | synthesis route | 1 | Supported | none | High |
| A-02 | crystallite sizes | 1 | Partially Supported | Minor | High |
| A-03 | phase purity | 1 | Partially Supported | Minor | Medium |
| B-01 | ZF1300 antiferromagnet | 1 | Partially Supported | Minor | High |
| B-02 | broad maxima in ZF200 and ZF500 | 1 | Supported | none | High |
| B-03 | magnetisation and coercivity | 1 | Supported | none | High |
| B-04 | magnetisation attributed to disorder | 2 | Partially Supported | Major | Medium |
| B-05 | ZF1300 better ordered | 1 | Supported | none | High |
| B-06 | blocking temperature and volume | 2 | Supported | none | Medium |
| B-07 | no H/T collapse | 1 | Supported | none | High |
| B-08 | non-collapse against superparamagnetism | 2 | Partially Supported | Major | High |
| B-09 | Langevin moments | 1 | Supported | none | Medium |
| B-10 | moments too small for superparamagnets | 2 | Partially Supported | Minor | High |
| B-11 | moment decreases with size | 2 | Supported | none | Medium |
| B-12 | departure from Langevin behaviour | 1 | Partially Supported | Minor | High |
| B-13 | trend previously assigned to disorder | 1 | Partially Supported | Minor | Medium |
| C-01 | relaxation exponent | 2 | Partially Supported | Minor | Medium |
| C-02 | frequency dependence | 1 | Supported | none | High |
| C-03 | frequency-shift parameter | 2 | Supported | none | Medium |
| C-04 | critical-scaling parameters | 2 | Partially Supported | Major | Medium |
| C-05 | precedent for long flipping times | 1 | Cannot Evaluate | Minor | Low |
| C-06 | no frequency shift in ZF1300 | 1 | Cannot Evaluate | Minor | High |
| D-01 | inversion parameters | 2 | Partially Supported | Minor | Medium |
| D-02 | occupancy against calcination | 2 | Partially Supported | Minor | Medium |
| D-03 | spin canting | 1 | Supported | none | Medium |
| D-04 | anisotropy excluded | 2 | Unsupported | Minor | Medium |
| D-05 | core and surface canting | 2 | Unsupported | Major | High |
| D-06 | theory of canting | 1 | Partially Supported | Minor | Medium |
| D-07 | commensurate relationship | 2 | Unsupported | Minor | High |
| D-08 | inversion explains magnetisation | 2 | Unsupported | Major | High |
| D-09 | partial blocking at 80 K | 2 | Partially Supported | Minor | Medium |
| E-01 | spin glass rather than superparamagnetism | 2 | Partially Supported | Major | Medium |
| E-02 | cation distribution linked to glassiness | 2 | Partially Supported | Major | Medium |
| E-03 | disorder rather than size | 2 | Partially Supported | Major | High |
| E-04 | spin glass dominates | 2 | Supported | none | Medium |
| E-05 | transition with calcination | 1 | Supported | none | High |
| E-06 | enhanced moment and shifted transition | 1 | Supported | none | High |
| E-07 | glassiness absent in microcrystalline form | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. E. Jönsson, Superparamagnetism and spin glass dynamics of interacting magnetic nanoparticle systems, arXiv (2003) | full_text | confirmed |
| C-002 | C. V. Topping and S. J. Blundell, A.C. susceptibility as a probe of low-frequency magnetic dynamics, J. Phys.: Condens. Matter 31, 013001 (2019) | full_text | confirmed |
| C-003 | M. Ulrich, J. García-Otero, J. Rivas and A. Bunde, Slow relaxation in ferromagnetic nanoparticles: Indication of spin-glass behavior, Phys. Rev. B 67, 024416 (2003) | abstract | confirmed |
| C-004 | A. Hernando et al., Ferrimagnetic Clusters as the Origin of Anomalous Curie–Weiss Behavior in ZnFe2O4 Antiferromagnetic Susceptibility, Materials 15, 4789 (2022) | full_text | confirmed |
| C-005 | J. H. Shim et al., Coexistence of ferrimagnetic and antiferromagnetic ordering in Fe-inverted zinc ferrite investigated by NMR, Phys. Rev. B 73, 064404 (2006) | abstract | confirmed |
| C-006 | W. Schiessl et al., Magnetic properties of the ZnFe2O4 spinel, Phys. Rev. B 53, 9143 (1996) | abstract | confirmed |
| C-007 | S. Mørup and E. Tronc, Superparamagnetic relaxation of weakly interacting particles, Phys. Rev. Lett. 72, 3278 (1994) | abstract | confirmed |
| C-008 | E. C. Devi and S. D. Singh, Manifestation of Magnetic Characteristics of Zinc Ferrite Nanoparticles Using the Langevin Function, J. Supercond. Nov. Magn. 34, 617 (2021) | metadata | unverified |
| C-009 | P. J. van der Zaag et al., Comment on "Size-dependent Curie temperature in nanoscale MnFe2O4 particles", Phys. Rev. Lett. 68, 3112 (1992) | abstract | unverified |
| C-010 | P. J. van der Zaag et al., Comment on "Particle-size effects on the value of TC of MnFe2O4", Phys. Rev. B 51, 12009 (1995) | abstract | confirmed |
| C-011 | N. Hanasaki et al., Nature of the transition between a ferromagnetic metal and a spin-glass insulator in pyrochlore molybdates, Phys. Rev. Lett. 99, 086401 (2007) | abstract | confirmed |
| C-012 | M. K. Singh et al., Spin-glass transition in single-crystal BiFeO3, Phys. Rev. B 77, 144403 (2008) | abstract | confirmed |
| C-013 | M. Viswanathan and P. S. Anil Kumar, Observation of reentrant spin glass behavior in LaCo0.5Ni0.5O3, Phys. Rev. B 80, 012410 (2009) | abstract | confirmed |
| C-014 | R. H. Kodama, A. E. Berkowitz, E. J. McNiff and S. Foner, Surface spin disorder in NiFe2O4 nanoparticles, Phys. Rev. Lett. 77, 394 (1996) | abstract | confirmed |

## Appendix C: Limits of this review

- Published version and publisher supplement not opened (access refused); the arXiv version was reviewed.
- Raw data are not available; values such as Tf(f) were read from figures.
- The moments of 530–739 µB attributed to [41] are as the paper states them; [41] was not read.
- ZF1300 ac data are not shown (C-06).
- Several sources were read as abstracts only, and [41] not at all; open copies of [43], [50], [37] and [5] exist or may exist on hosts this session's network policy refused. Books [44], [51], [53] and [6] were not read.
- The ad hoc Mössbauer and XRD checklist items rest on unverified judgement.
