# Review of "Hydrogen-induced modification of the local charge density in MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2611.04649, version v1 (3 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (one version, no withdrawal or correction, no ancillary files) |
| Review | standard; 2026-12-20 to 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares photoemission spectra of as-grown MnSb2Te4 crystals with spectra of crystals immersed in aqueous HCl for 46 or 93 hours: static ARPES, resonant photoemission, time-resolved ARPES and core levels. It concludes that hydrogen binds near specific lattice sites, at acceptor-like defects related to Mn and Te, redistributes charge locally, reshapes the valence band, and changes the conduction band in a way that depends on stoichiometry. What holds is narrower. The spectra shown do differ between as-grown and immersed crystals: the shape of the momentum-averaged valence band, the normalized transient signal near the conduction-band minimum, and the Mn 2p, Te 3d and Sb 3d line shapes at 850 eV. The background statements taken from earlier work are accurate, and the basic band features are shown. What does not hold as written is the step from those differences to hydrogen at particular sites and defects (F-01, F-02). The single most important reason is that the paper contains no measurement showing that hydrogen is present in the measured crystals and no control: each comparison is one as-grown measurement against one immersed measurement, with unstated normalization, with a pump fluence that may have differed between as-grown and hydrogenated runs (the Methods give two fluences, the lower one for hydrogenated samples, and no panel states which was used), and with core-level components whose assignment is quantitatively inconsistent with the paper's own numbers.

**In plain language.** The authors soaked crystals of a magnetic layered material in acid, which earlier work shows can load such crystals with hydrogen, and then measured how electrons leave the surface under light. The soaked and unsoaked crystals give somewhat different spectra. The paper reads those differences as hydrogen attaching to particular atoms and defects. That reading is not yet demonstrated, because nothing in the paper shows hydrogen is actually in the measured crystals, each condition was measured once, and the differences could also come from ordinary variation between crystal surfaces or from how the measurements were set up and scaled.

## 2. What the paper establishes

- The statements taken from earlier work are accurate: hydrogen lowers the hole density of MnSb2Te4 and converts it from ferromagnetic to antiferromagnetic (A-02); antisite occupancies reach about 15 % and 40 % (A-03); Mn-rich crystals have more antisites and favour ferromagnetism (A-04). A limited search found no earlier ARPES study of a hydrogenated magnetic topological material (A-07, low confidence).
- The valence band of as-grown ferromagnetic MnSb2Te4 reaches the Fermi level (B-01), and a non-dispersive Mn 3d band lies at about 3.2 eV (B-02). Resonant photoemission at the Mn L3 edge identifies Mn-derived weight at about 0.6 eV, 3.3 eV and 5 to 10 eV (B-08). This is a clean and useful characterization of the as-grown compound.
- The transient population near the conduction-band minimum of both as-grown crystals decays with a constant of about 2.4 ps, with fit uncertainties given (C-04). The conduction-band minimum lies 0.55 eV (FM) and 0.49 eV (AFM) above the Fermi level (C-01, in its narrower form).
- The Mn 2p main line of the hydrogenated measurement lies about 0.8 eV lower than that of the as-grown one, while the Te and Sb lines do not move (E-02).
- The paper states the limits of its own mechanism: the proposed passivation picture does not explain the opposite responses of the two compositions (F-05), the antisite assignment of the second Sb component is marked tentative, and the resemblance of that component to oxidized Sb is raised by the paper itself.
- Methods done well: two beamlines and a laser setup with stated resolutions, the trARPES energy resolution measured on Au, cleaving in ultra-high vacuum, core levels recorded at two photon energies, and fit uncertainties on the decay constants.
- In narrower form, the comparative observations stand as observations on the samples measured: the valence-band shape differs between as-grown and immersed crystals (B-03, B-11); the normalized transient signal near 0.55 to 0.6 eV is about 0.6 times (FM) and 2.5 to 3 times (AFM) its as-grown value (D-01, D-02); three core-level line shapes differ at 850 eV (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: No measurement shows hydrogen in the crystals, its binding site or its interaction with defects (F-01, F-02, F-03, A-05)

The abstract says the work reveals "that hydrogen binds near specific lattice sites, locally redistributing charge density", and the conclusions say "we showed that hydrogen interacts with the acceptor-like defects in MST, compensating for their excess negative charge". Neither is demonstrated.

- Hydrogen is not detected. The crystals were immersed in HCl for 46 and 93 hours and then cleaved (Sec. II, p. 2). The protocol papers verified uptake on their own samples, mostly thin flakes immersed for minutes to hours and in ref. [26] up to a day or more, by transport, magnetization and mass spectrometry [C-001, C-002]. The present paper reports none of these for bulk crystals probed at an interior cleave plane (A-05).
- There is no control. No figure shows two as-grown cleaves against each other, and no sample is measured after hydrogen release. Each of the three lines of evidence the conclusions name (valence band, conduction band, core levels) is a comparison of one as-grown measurement with one immersed measurement, so the lines share their weakness and are not independent (F-01).
- The defect mechanism is reached by argument. Its premise, that bond formation "is possible only at negatively-charged sites, i.e. at acceptor-like defects", is asserted, and the protocol paper reports hydrogen bound at regular Te sites in the van der Waals gap of Bi2Te3 [C-002] (F-03). Its only spectral support is the Sb 3d component assigned to SbMn antisites, which I-4 finds unestablished and which is not among the acceptor-like defects the paper lists (VMn, VSb, MnSb).
- The mechanism conflicts with another statement in the paper. Compensating acceptors removes holes and must move the chemical potential, yet the paper reports no band shift and argues that the potential is pinned (B-06, B-07). The 20 to 30 meV decrease of E2 − E1 (C-06) may be that shift.

The site picture is plausible, since ref. [18] proposes it from its own XPS and DFT [C-001], but the present data do not test it. What would resolve it: hydrogen detected and quantified in the measured crystals; repeated cleaves of as-grown, hydrogenated and hydrogen-released pieces of one crystal; fitted core levels with contamination checks; Hall data on the same crystals.

### 3.2 Major

#### I-2: Valence-band intensity comparisons rest on unstated normalization and single spectra (B-03, B-04, B-05, B-09, B-11)

Fig. 1g and Fig. 4a, b compare momentum-averaged EDCs of two samples. The normalization is not stated. In Fig. 1g the curves appear matched at about −6 eV and −12 eV, the difference trace is drawn about three times enlarged without a note, and the zero sum A1 + A2 + A3 = 0, offered as conservation of spectral weight, has no numbers behind it and would follow automatically from an equal-area normalization (B-04). In Fig. 4b the sign of the change at a given energy depends on where the curves are matched (B-11). Photoemission intensity is "modulated by the dipole matrix element" and weighted to the surface layers [C-005], so a change between two cleaves is not by itself a transfer of states. A momentum-averaged spectrum cannot place a change at particular lattice sites (B-05). The assignment of the changed weight to Mn 3d states rests on resonant data from the as-grown sample only, while the strongest Mn 3d feature is the one said to be unaffected (B-09). What stands is a change of spectral shape between the measurements shown. What would resolve it: the normalization procedure, repeats over cleaves, and resonant photoemission on the hydrogenated crystal.

#### I-3: The conduction-band response is confounded with excitation, normalization and dose (D-01, D-02, D-03, D-04)

The "striking stoichiometry-dependent response" is the opposite change of ΔI/I0 near the conduction-band minimum in the two compositions (Fig. 4c, d). Four things stand in the way. (1) The Methods state that two pump fluences were used, 20 and 400 µJ/cm², and that "For the case of hydrogenated samples, the lowest fluence was used"; no panel states its fluence. (2) In the FM pair the signal at the Fermi level halves together with the signal at E2 (65 to 33 % and 40 to 21 % in Fig. 3c, d; window ratio 0.62 before, 0.64 after), which is what a weaker excitation gives and is not specific to the conduction band (D-01). (3) I0 is the equilibrium intensity at the same energy, which is near zero above EF, so ΔI/I0 there is a ratio to a residual background. (4) The two compositions were immersed for different times, 46 and 93 hours, so dose and stoichiometry are not separated (D-04). The reading of the signal as a change in the number of conduction-band states is not supported: the transient intensity "maps the population dynamics" [C-006] (D-03). The AFM increase is real within the two maps shown, also relative to the signal at EF (D-02), and deserves a repeat. What would resolve it: all four conditions at one stated fluence, equal immersion times, several cleaves, and ΔI normalized to probe flux.

#### I-4: Core-level differences are not tied to hydrogen, and the component assignments do not hold (E-01, E-03, E-05, E-06, E-08, E-09)

The core levels are presented as "direct evidence that hydrogen modifies the chemical and electronic environment around specific lattice sites". The 850 eV spectra of the two FM measurements do differ, always in the same sense: the as-grown spectrum has extra intensity on the high-binding-energy side of the Mn 2p, Te 3d and Sb 3d lines. No fit, survey spectrum, O 1s, C 1s or Cl 2p region, normalization or energy reference is given, and there is one spectrum per condition.

- Sb 3d (E-08). The second component is 0.61 ± 0.04 of the main 3d3/2 line, that is 38 % of the Sb signal. The paper's own upper limit for Sb on Mn sites, 40 % of the Mn sites [C-003], is 0.40/2.07 = 19 % of the Sb atoms. The component is about twice too strong for antisites. Its relative strength also differs between the two spin-orbit partners (0.79 against 0.61), which one Sb species cannot produce and which points to extra intensity near 530 eV (E-07). In the Sb 4d spectrum it is at most about 0.1, where an antisite species would give about 0.49; and the 1.2 eV separation equals the Sb 4d spin-orbit splitting, so the 4d spectrum cannot show it as a separate peak (E-10). Its near-absence after hydrogenation therefore says nothing yet about passivation of antisites (E-09).
- Te 3d (E-05, E-06). The decomposition into Te(1) and Te(2) is not shown. The Te 4d line, which sees both sites, has nearly the same shape in both samples. The Te–H signature reported in the protocol paper is an upshift of 1 eV in Te 3d binding energy after hydrogenation [C-002]; Fig. 5b shows less weight on the high-binding-energy side after hydrogenation.
- Mn 2p (E-03). The main line loses intensity on its high-energy side and gains a little on the low side. Without a fit, added electron density at Mn is not separated from a change in the proportions of the two components the paper itself names.

A different chemical state of the surface region sampled in the as-grown 850 eV measurement would account for all three differences, and nothing shown excludes it. What would resolve it: survey and O 1s spectra, constrained fits of all lines, 3d and 4d spectra in sequence on one spot, and repeats including a hydrogen-released sample.

## 4. Minor and cosmetic points

- A-01, F-07: ref. [18] reports that hydrogen release gives a ferromagnetic state different from the original, so "reversible" overstates it, and reversibility is not tested here.
- A-06: ref. [18] already reports XPS of hydrogenated MST; the priority holds for ARPES and trARPES.
- B-06, B-07: no shift is visible at the 0.1 to 0.2 eV level, but a shift of 14 to 42 meV, the size a 10 to 30 % change in hole density would give, is not excluded; the argument that bulk hydrogen pins the chemical potential does not follow and is at odds with refs. [18] and [26].
- B-10: the flat band is said to be both "not affected" and "slightly broader".
- C-01, C-06: E1 lies at the Fermi level, so E2 − E1 is the conduction-band minimum above EF and not the band gap (ref. [10] measured about 0.4 eV with the valence-band maximum 0.2 eV above EF [C-003]); values to 1 meV and changes of 20 to 30 meV carry no uncertainty at 100 meV resolution.
- C-02: ref. [35] could not be read; the comparison could not be evaluated.
- C-03: 0.554 − 0.487 = 0.067 eV, not 100 meV; ref. [10] measured the same gap for FM and AFM crystals.
- C-05: the printed decay constants change by +0.25 ± 0.12 ps (FM) and +0.70 ± 0.21 ps (AFM), not 0 and 1 ps; the constant at EF in the FM pair changes from 0.57 to 0.97 ps.
- C-07: saturation is assumed, and the paper's premise that the FM crystal has more antisites would predict the larger healing effect there.
- E-04: the satellite-to-main ratio rises because the main line is lower.
- E-07, E-10: oxidation is argued away, not measured; the 4d comparison does not confirm a bulk origin.
- F-04: the role of vacancies as primary acceptors could not be checked against ref. [9].
- F-06: no magnetic property is measured; the samples are bulk crystals.
- Cosmetic: the Fig. 5 caption lists the panels in an order that does not match the figure; the legends of Fig. 3c, d, g, h interchange E1 and E2; the text cites "Fig. 1c" for Fig. 1g and "Fig. 4" for the transients of Fig. 3; the conduction-band minimum is called a "binding energy"; temperatures in the Fig. 1 caption (16 K, 77 K) differ from the Methods (15 to 20 K, 75 K); refs. [2] and [4] give "Physical Review X 91", ref. [22] gives "New Series", refs. [10] and [15] drop a leading zero.

## 5. Concerns raised at intake

Not applicable: this is a standard review, and the intake question was not asked because the run was automated.

## 6. References

All 36 records in the reference list match their Crossref records, and none carries a notice. Five references were examined in depth.

- [18] Tamanna et al. (full text, C-001): supports in part. It supports the carrier-density and magnetic effects of hydrogen and proposes the binding site; it reports a modified state after release, a different hydrogenation regime, and its own XPS.
- [26] Deng et al. (full text, C-002): supports in part. It supports the protocol and hydrogen near Te in related compounds; its Te 3d signature, its Fermi-level shift and its binding at regular lattice sites differ from what the paper reports or argues.
- [10] Liu et al. (full text of the arXiv version, C-003): supports in part. The antisite numbers and the link to ferromagnetism are as cited; its measured gap is the same for FM and AFM crystals.
- [9] Xiong et al. (abstract only, C-004): could not access for the statements about vacancies, charge states and orbital character.
- [35] Xi et al. (record only, C-009): could not access.

Ref. [11] (C-010) was confirmed as a record only. Refs. [8], [36], [19] to [21] and [32] were not opened.

## 7. Methods

- Hydrogenation (Topic 1): gap. A protocol characterized mainly on thin flakes is applied to bulk crystals at longer times, with no verification of uptake and with different doses for the two compositions.
- Samples, replication and controls (Topic 2): gap. One measurement per condition, no as-grown repeat, no hydrogen-released control.
- Static ARPES (Topic 3): sound for band mapping; gap for intensity comparisons, whose normalization is unstated.
- Resonant photoemission (Topic 4): sound for its qualitative use; not applied to the hydrogenated sample.
- Time-resolved ARPES (Topic 5): resolution and fit uncertainties are stated; fluence per panel, the normalization above EF and the meaning of E2 − E1 are gaps.
- Core levels (Topic 6): two photon energies and an openly raised oxidation question; no fits, no contamination checks, and three quantitative inconsistencies in the Sb assignment.
- Internal consistency (Topic 7): several numbers and figure references do not agree between text, panels and captions.
- Availability (Topic 8): no data statement.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the Critical findings.

1. Show that the measured crystals contain hydrogen at the probed depth, and how much: a ToF-SIMS depth profile or thermal desorption, or magnetization and Hall data on the same crystals before and after immersion.
2. Measure as-grown, hydrogenated and hydrogen-released pieces of one crystal, on several cleaves and positions each, so that the hydrogen difference can be set against the cleave-to-cleave spread.
3. For the core levels: survey, O 1s, C 1s and Cl 2p spectra; constrained fits of Mn 2p, Te 3d and Sb 3d for every sample; 3d and 4d spectra in sequence on one spot.
4. For the conduction band: all four conditions at one stated fluence with a fluence series, equal immersion times for the two compositions, and ΔI normalized to probe flux instead of I0.
5. For the valence band: the normalization procedure, raw EDCs, and resonant photoemission on the hydrogenated crystal.
6. For the Fermi level: high-resolution spectra near EF for both samples with a stated detection limit for a shift, and fitted E1 and E2 positions with uncertainties.
7. Correct the numerical and labelling inconsistencies listed in section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: hydrogen transfers valence-band spectral weight from 8.5 eV towards EF | established in part |
| D-04: the conduction band shows a striking stoichiometry-dependent response | established in part |
| E-01: XPS gives direct evidence that hydrogen modifies specific lattice sites | established in part |
| F-01: hydrogen binds near specific lattice sites and redistributes charge locally | not established |
| F-02: hydrogen interacts with acceptor-like defects and compensates their charge | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | What ref. [18] showed about hydrogen intake and release | 1 | Partially Supported | Minor | High |
| A-02 | Hydrogen lowers hole density and switches FM to AFM | 1 | Supported | none | High |
| A-03 | Antisite concentrations in MST | 1 | Supported | none | High |
| A-04 | Mn-rich samples have more antisites and favour FM | 1 | Supported | none | High |
| A-05 | Hydrogenation implemented by the protocol of refs. [18] and [26] | 2 | Partially Supported | Major | Medium |
| A-06 | First spectroscopic study of hydrogen intake in MST | 1 | Partially Supported | Minor | High |
| A-07 | Effect of hydrogenation on band structure never directly observed | 2 | Supported | none | Low |
| B-01 | Valence band crosses the Fermi level | 1 | Supported | none | High |
| B-02 | Mn 3d flat band at 3.2 eV | 1 | Supported | none | High |
| B-03 | Transfer of spectral weight from 8.5 eV towards EF (headline) | 2 | Partially Supported | Major | Medium |
| B-04 | A1 + A2 + A3 = 0 as conservation of spectral weight | 2 | Unsupported | Major | High |
| B-05 | Local modification of charge density around specific sites | 2 | Unsupported | Major | Medium |
| B-06 | No shift of the valence band with respect to EF | 2 | Partially Supported | Minor | Medium |
| B-07 | Bulk hydrogen leaves the chemical potential pinned | 2 | Unsupported | Minor | Medium |
| B-08 | Mn 3d partial density of states from resonant photoemission | 1 | Supported | none | Medium |
| B-09 | The hydrogen-affected bands are the Mn 3d ones | 2 | Unsupported | Major | Medium |
| B-10 | The flat band at 3.2 eV is not affected by hydrogen | 1 | Partially Supported | Minor | Medium |
| B-11 | Increased spectral weight at V1 and V2 in both samples | 2 | Partially Supported | Major | Medium |
| C-01 | Band gap of 0.554 eV (FM) and 0.487 eV (AFM) | 2 | Partially Supported | Minor | Medium |
| C-02 | Consistency with the gap of Xi et al. [35] | 1 | Cannot Evaluate | Minor | Low |
| C-03 | A 100 meV gap difference reflecting Mn content | 2 | Unsupported | Minor | High |
| C-04 | Phonon-assisted recombination in about 2.4 ps | 1 | Supported | none | Medium |
| C-05 | Dynamics unchanged in FM and slower by 1 ps in AFM | 2 | Partially Supported | Minor | High |
| C-06 | Gap reduced by about 30 meV on hydrogenation | 2 | Partially Supported | Minor | Medium |
| C-07 | Larger effect expected and observed in the AFM sample | 2 | Unsupported | Minor | Medium |
| D-01 | Spectral weight at E2 halves in the FM sample | 2 | Partially Supported | Major | High |
| D-02 | Threefold gain at E2 in the AFM sample | 2 | Partially Supported | Major | Medium |
| D-03 | A change in the number of states at the conduction-band minimum | 2 | Unsupported | Major | High |
| D-04 | A striking stoichiometry-dependent response of the conduction band (headline) | 2 | Partially Supported | Major | Medium |
| E-01 | XPS as direct evidence that hydrogen modifies specific lattice sites (headline) | 2 | Partially Supported | Major | Medium |
| E-02 | Mn 2p main components shift to lower binding energy | 1 | Supported | none | Medium |
| E-03 | The Mn 2p shift indicates increased electron density at Mn sites | 2 | Unsupported | Major | Medium |
| E-04 | Mn 2p satellites more pronounced, without shift | 1 | Partially Supported | Minor | Medium |
| E-05 | Te 3d decomposes into Te(1) and Te(2) components | 2 | Unsupported | Major | Medium |
| E-06 | Site-dependent modification of the two Te sites by hydrogen | 2 | Unsupported | Major | Medium |
| E-07 | Oxidized Sb ruled out by UHV cleaving | 2 | Unsupported | Minor | Medium |
| E-08 | The second Sb 3d component is due to SbMn antisites | 2 | Unsupported | Major | Medium |
| E-09 | Hydrogen passivates the environment of the antisites | 2 | Partially Supported | Major | Medium |
| E-10 | The 4d comparison confirms a bulk origin of the double features | 2 | Partially Supported | Minor | Medium |
| F-01 | Hydrogen binds near specific lattice sites and redistributes charge locally (headline) | 2 | Unsupported | Critical | Medium |
| F-02 | Hydrogen interacts with acceptor-like defects and compensates their charge (headline) | 2 | Unsupported | Critical | Medium |
| F-03 | Bond formation only at negatively charged acceptor-like defects | 2 | Unsupported | Major | Medium |
| F-04 | Acceptor-like defects in MST are vacancies and MnSb antisites | 1 | Partially Supported | Minor | Low |
| F-05 | The dangling-bond mechanism does not explain the opposite trends | 1 | Supported | none | High |
| F-06 | A spectroscopic basis for hydrogen control of electronic and magnetic properties | 2 | Partially Supported | Minor | Medium |
| F-07 | Hydrogen as a reversible tool | 2 | Unsupported | Minor | High |

Counts: 10 Supported, 19 Partially Supported, 16 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tamanna et al., Nature Communications 15 (2024), doi:10.1038/s41467-024-53319-w (paper's ref. [18]) | full_text | confirmed |
| C-002 | Deng et al., Nature Communications 13 (2022), doi:10.1038/s41467-022-29957-3 (paper's ref. [26]) | full_text | corrected |
| C-003 | Liu et al., Physical Review X 11, 021033 (2021), read as arXiv:2007.12217v2 (paper's ref. [10]) | full_text | confirmed |
| C-004 | Xiong et al., Materials 16, 5496 (2023), doi:10.3390/ma16155496 (paper's ref. [9]) | abstract | confirmed |
| C-005 | Sobota, He, Shen, arXiv:2008.02378; Rev. Mod. Phys. 93, 025006 (2021) | full_text | confirmed |
| C-006 | Boschini, Zonno, Damascelli, arXiv:2309.03935; Rev. Mod. Phys. 96, 015003 (2024) | full_text | corrected |
| C-007 | Major et al., J. Vac. Sci. Technol. A 38, 061203 (2020), doi:10.1116/6.0000377 | abstract | confirmed |
| C-008 | Baer et al., J. Vac. Sci. Technol. A 37, 031401 (2019), doi:10.1116/1.5065501 | abstract | confirmed |
| C-009 | Xi et al., J. Phys. Chem. Lett. 13, 10897 (2022), doi:10.1021/acs.jpclett.2c02775 (paper's ref. [35]) | metadata | unverified |
| C-010 | Hu et al., ACS Nano 18, 738 (2024), doi:10.1021/acsnano.3c09064 (paper's ref. [11]) | metadata | unverified |

## Appendix C: Limits of this review

- Two sources remain unverified: ref. [35] (C-009), on which C-02 depends and which is therefore Cannot Evaluate, and ref. [11] (C-010), on which no verdict depends. Ref. [9] (C-004) and the two XPS guides (C-007, C-008) were read as abstracts only.
- The Supplementary Information of refs. [18] and [26], which holds their XPS and carrier-density data, was not opened. The XPS in ref. [18] may bear on the site assignment more directly than its main text does.
- Refs. [8] and [36], cited for the Mn 2p components, and refs. [19] to [21] and [32] were not opened.
- The Te 3d figure of ref. [26] was not viewed; its Te–H signature is given in the words of its main text (an upshift of 1 eV in binding energy), which do not say whether a separate component appears.
- The statement that the O 1s line lies in the Sb 3d5/2 window is the reviewer's recollection and was not verified against a source in this run. The finding that rests on the paper alone is the unequal ratio of the second Sb component in the two spin-orbit partners.
- All values described as read were taken from the published figures rendered at 300 or 600 dpi; peak heights carry reading uncertainties of a few per cent, and peak-height ratios stand in for area ratios. The plane spacing used for depth weighting (about 3.6 Å between the Sb and Mn planes) is the reviewer's estimate. Mean free paths come from the universal-curve fit and are approximate for this compound.
- The Fermi-level shift estimates assume one parabolic valence band and the 0.2 eV offset measured on other crystals in ref. [10].
- The novelty search was limited to arXiv titles and abstracts.
- No data or supplementary material accompany the paper, so normalization and fitting could not be re-done.
