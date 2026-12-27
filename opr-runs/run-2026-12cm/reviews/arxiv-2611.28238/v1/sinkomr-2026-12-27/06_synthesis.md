# Review of "Metal to Semiconductor Transition in Niobium Sulfoselenide Alloy Films by Compositional Control"

| | |
|---|---|
| Paper | arXiv:2611.28238, v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows NbSxSe2-x films by MBE and reports that adding sulfur turns metallic NbSe2 semiconducting, which it attributes to Nb-rich, self-intercalated 3R-NbS2. The measurements show that S-containing as-grown films are more resistive than NbSe2 (about 3 times on replicate means), that their resistance falls by a few percent between 25 and 100 °C while the NbSe2 film's rises, and that annealing under chalcogen lowers resistivity several-fold. The main limit is that a few-percent negative slope in films near 1000 µΩ-cm does not identify a semiconductor. Several numbers are also overstated (the NbS2/NbSe2 ratio, the NbSSe annealing gain), and the annealed film's own XRD scan shows a larger interlayer spacing, against the text's statement that the pattern is unchanged.

**In plain language.** The authors made very thin films of a niobium compound with different amounts of sulfur and selenium. Films with sulfur conduct less well. That does not yet show they have become semiconductors: a messy metal can behave the same way. Some ratios in the text are larger than the paper's own tables give.

## 2. What the paper establishes

- Chalcogen content was changed between films, seen by in-vacuo XPS (A-01).
- Replicate films give separated resistivity ranges for NbSe2 and NbS2 (B-03). Listing every growth with thickness and sheet resistance makes the values checkable, and all recompute.
- The NbSe2 film has a small positive and two S-containing films a small negative temperature slope between 25 and 100 °C (C-01, C-02).
- NbSe2 spectra are compatible with some self-intercalation (D-04).
- Sulfur annealing lowers NbS2 resistivity 5- to 12-fold (F-01); no NbS3 peaks or elemental sulfur are seen (F-04, F-05).
- STEM shows layered films, straighter in the annealed example imaged (F-08).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Semiconducting behaviour is not demonstrated (C-03, C-04, F-07)

The S-containing films change by -2.6 % and -4.9 % between 25 and 100 °C (Fig. 4, one film each). A two-point activation estimate gives 3 to 6 meV, well under kT (26 to 32 meV). In disordered transition-metal conductors the temperature coefficient falls as resistivity rises (Mooij; abstract read) [C-007] and can turn negative with no gap [C-012], although the correlation is not universal [C-008]. No carrier density, gap or low-temperature data are given, so the statement that carrier number rises with temperature has no measurement behind it. No annealed film was measured against temperature, so the reported semiconductor-to-metal transition on annealing is not shown. Resolution: R(T) down to a few kelvin with Hall data on as-grown and annealed films. What stands: a sign change of the slope and higher resistivity.

#### I-2: The sulfur trend rests on a narrow cluster of compositions (B-01)

Replicate means are 454 µΩ-cm for NbSe2, 1330 for NbSSe and 1425 for NbS2 (Tables S1-S3), so S-containing films are clearly more resistive. Among films with x from 1.44 to 1.67 there is no monotonic trend, and no film has 0 < x < 1.44, so a trend that increases with sulfur content is not shown. Resolution: add compositions below x = 1.4 at matched thickness and plot all replicates. What stands: a higher resistivity with sulfur than without.

#### I-3: The annealed XRD scan shows a shifted peak, and the intercalation explanation of annealing is untested (F-02, F-03)

![XRD of the post-annealed NbS2 film](figures/fig9a_annealed_xrd.png)

*The first film peak sits near 13.6°, against 14.59° quoted for the as-grown film (Fig. 7b). From Fig. 9a of Alem et al., arXiv:2611.28238v1; cropped and rescaled.*

13.6 ± 0.1° corresponds to 6.51 Å against 6.07 Å as grown; higher orders near 27.5°, 41.6° and 56.2° agree, and the substrate line at 33.0° is where it should be. The two scans are from films not shown to be the same; the broad as-grown peak is centred nearer 14.4° than 14.59°, which still leaves a shift of about 0.8°. The text says annealing produces no obvious structural change. The paper reads an expanded spacing as the signature of intercalated Nb, so by that reasoning this scan does not support removal of intercalated Nb. A larger spacing could have another cause (for example extra sulfur, given S/Nb of 2.7 to 2.8); none is tested. STEM layer spacings read from Fig. 10 (0.68 and 0.67 ± 0.03 nm) show no contraction either. The resistivity drop itself stands (F-01). Resolution: scans and atomic-resolution images of one film before and after annealing.

#### I-4: The stoichiometry, phase and mechanism conclusions reach beyond the data (D-01, D-03, D-06)

S/Nb = 1.67 carries the paper's stated 20 % uncertainty (1.34 to 2.00), so the size of the sulfur deficiency is not fixed. Only 00l reflections were measured; they coincide for 2H and 3R [C-003], as the paper also says on p. 10, yet 3R is stated as identified. No measurement separates phase from composition, thickness or crystallinity. What stands: the films are probably Nb-rich, and growth and annealing chemistry strongly affect resistivity. Resolution: absolute composition, polytype-sensitive diffraction or imaging, and controlled comparisons.

#### I-5: Cited works do not say what the premise needs (E-01, E-02)

The Introduction says self-intercalated 3R-NbS2 is semiconducting and becomes metallic when intercalation is suppressed, citing refs. 20 and 21. Both, read as arXiv preprints, treat self-intercalated 3R-Nb1+xS2 as a conductor with metallic-like R(T) or a Fermi surface [C-001, C-002]. In ref. 20 the 300 K resistivity of the 3R pellet is 1.6 times that of the 2H pellet, not ten times. A large drop with semiconducting behaviour is reported for exfoliated 3R flakes against 3R bulk by Huang et al. (ref. 23; abstract read) [C-004]; the Discussion's "Huang et al." points to ref. 22.

## 4. Minor and cosmetic points

- A-02: "continuous tuning" is not shown; three intermediate compositions lie between x = 1.44 and 1.65.
- B-02: "over an order of magnitude" is not what the tables give: 1340/198 = 6.8, and replicate means give 1425/454 = 3.1.
- B-04: the plotted NbSe2 film (198 µΩ-cm) is the lowest of six (median 451), so it is not representative.
- F-06: annealed NbSSe improves 3.7- to 3.8-fold (1270/346, 1270/332), not about tenfold.
- D-05: the role of interstitials and d-electron localization is a hedged hypothesis that no measurement tests.
- A-03: the third composition is 1.54 in the text and 1.65 in Fig. 2; the x axis is measured S/Nb, and annealed points at x = 2.71 and 2.82 imply negative Se in NbSxSe2-x.
- A-04: residual Se in NbS2 is called negligible without a value.
- C-05: flat TCR by composition is a reasonable hypothesis, not tested.
- D-02: c = 18.20 Å comes from one broad peak without uncertainty; the dashed line is drawn near 14.45°, not 14.59°.
- E-03: ref. 21 gives a lower density of states and added scattering, not a mobility loss due to the former.
- E-04: the literature value 1.1e-4 Ω-cm could not be checked.
- F-09: the 0.89 eV EELS shift has no stated energy calibration.
- Growth time "~5 hours" against 1.75 to 5 h in the tables; growth 11 is much thinner than the stated rate implies.
- Fig. 2 legend box swaps the S 2p3/2 and 2p1/2 energies; Table S3 cites Fig. 9 for the TEM thickness (it is Fig. 10); there is no Figure S4; ref. 8 is incomplete; the 0.7 nm layer thickness is taken from MoS2 papers, which do report it for MoS2 [C-009, C-010].

## 6. References

Ref. 20 contradicts the semiconducting premise and supports non-stoichiometry. Ref. 21 supports donor interstitials in a metallic bulk phase. Ref. 22 supports the structural points, not the conductivity statement. Ref. 23 (abstract) supports semiconducting 3R flakes. Ref. 28 (abstract) supports intercalation in MBE Nb1+xSe2. Refs. 15 and 19 could not be read well enough to judge.

## 7. Methods

Sound: in-vacuo XPS, tabulated replicates, direct STEM layer counts, a stated XPS uncertainty. Gaps: no error bars on transport; a narrow temperature range; 00l-only diffraction; no per-film flux or composition table; EELS calibration not described; no raw data.

## 8. What would settle the open questions

The first two items are the smallest set for the main findings.

1. R(T) from a few kelvin to above 300 K with Hall carrier density, several films per composition, as grown and annealed.
2. XRD and STEM on the same film before and after annealing, with polytype-sensitive reflections.
3. Films at 0 < x < 1.4 at matched thickness, all replicates plotted.
4. Absolute composition (for example RBS with NRA) for Nb, S and Se.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: chalcogen content controlled | established |
| B-01: resistivity rises with sulfur | established in part |
| C-01: NbSe2 metallic | established |
| C-03: metal-to-semiconductor transition | established in part |
| D-01: Nb-rich, self-intercalated NbS2 | established in part |
| D-06: stoichiometry and phase control transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Chalcogen content was changed between films | 1 | Supported | none | Medium |
| A-02 | Continuous tuning of S:Se | 2 | Unsupported | Minor | High |
| A-03 | Composition labels and resistivities of intermediates | 1 | Partially Supported | Minor | High |
| A-04 | Residual Se in NbS2 is negligible | 1 | Unsupported | Minor | Medium |
| B-01 | Resistivity rises with sulfur content | 2 | Partially Supported | Major | High |
| B-02 | NbS2 is over ten times more resistive than NbSe2 | 1 | Contradicted | Minor | High |
| B-03 | Replicate resistivity ranges | 1 | Supported | none | High |
| B-04 | Fig. 3 shows representative films | 1 | Contradicted | Minor | High |
| C-01 | NbSe2 film has a positive temperature slope | 1 | Supported | none | Medium |
| C-02 | S-containing films have negative temperature slopes | 1 | Supported | none | Medium |
| C-03 | Sulfur induces a metal-to-semiconductor transition | 2 | Partially Supported | Major | High |
| C-04 | Negative slope is due to thermally excited carriers | 2 | Unsupported | Major | High |
| C-05 | Composition tuning could give flat TCR | 2 | Partially Supported | Minor | Medium |
| D-01 | NbS2 films are Nb-rich with self-intercalated Nb | 2 | Partially Supported | Major | Medium |
| D-02 | As-grown c axis is expanded | 2 | Partially Supported | Minor | Medium |
| D-03 | The phase is 3R | 2 | Unsupported | Major | High |
| D-04 | NbSe2 spectra are consistent with self-intercalation | 1 | Supported | none | Medium |
| D-05 | Interstitials and d-electron localization drive the behaviour | 2 | Unsupported | Minor | Medium |
| D-06 | Stoichiometry and phase control transport | 2 | Partially Supported | Major | Medium |
| E-01 | Prior reports of tenfold lower conductivity from Nb | 2 | Partially Supported | Major | Medium |
| E-02 | Self-intercalated 3R-NbS2 is semiconducting | 2 | Contradicted | Major | High |
| E-03 | Interstitials lower DOS and mobility | 2 | Partially Supported | Minor | High |
| E-04 | Literature room-temperature resistivity of NbSe2 | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | Sulfur annealing lowers NbS2 resistivity | 2 | Supported | none | Medium |
| F-02 | Annealing works by removing intercalated Nb | 2 | Unsupported | Major | Medium |
| F-03 | Annealing leaves the XRD pattern unchanged | 2 | Contradicted | Major | High |
| F-04 | No NbS3 formed | 1 | Supported | none | Medium |
| F-05 | No elemental sulfur after annealing | 1 | Supported | none | Medium |
| F-06 | Tenfold improvement in annealed NbSSe | 1 | Contradicted | Minor | High |
| F-07 | Annealing drives a semiconductor-to-metal transition | 2 | Unsupported | Major | High |
| F-08 | Annealed layers are more uniform than as-grown | 1 | Supported | none | Medium |
| F-09 | Nb L3 edge shifts by 0.89 eV | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Niazi, A.; Rastogi, A. K., Low-temperature resistance minimum in non-superconducting 3R-Nb1+xS2 and 3R-GaxNbS2, J. Phys.: Condens. Matter 13, 6787 (2001) | full_text | confirmed |
| C-002 | El Youbi, Z. et al., Fermiology and electron-phonon coupling in the 2H and 3R polytypes of NbS2, Phys. Rev. B 103, 155105 (2021) | full_text | confirmed |
| C-003 | Witteveen, C. et al., Polytypism and superconductivity in the NbS2 system, Dalton Trans. (2021) | full_text | confirmed |
| C-004 | Huang, Y. H. et al., Transport properties in semiconducting NbS2 nanoflakes, Appl. Phys. Lett. 105, 093106 (2014) | abstract | confirmed |
| C-005 | Naito, M.; Tanaka, S., Electrical transport properties in 2H-NbS2, -NbSe2, -TaS2 and -TaSe2, J. Phys. Soc. Jpn. 51, 219 (1982) | abstract | confirmed |
| C-006 | Litwin, P. M. et al., The growth of self-intercalated Nb1+xSe2 by molecular beam epitaxy, J. Vac. Sci. Technol. A 41, 042707 (2023) | abstract | confirmed |
| C-007 | Mooij, J. H., Electrical conduction in concentrated disordered transition metal alloys, Phys. Status Solidi A 17, 521 (1973) | abstract | confirmed |
| C-008 | Tsuei, C. C., Nonuniversality of the Mooij correlation, Phys. Rev. Lett. 57, 1943 (1986) | abstract | confirmed |
| C-009 | Tosun, M. et al., MoS2 heterojunctions by thickness modulation, Sci. Rep. 5, 10990 (2015) | full_text | confirmed |
| C-010 | Martínez, B. A. M. et al., Effect of thickness and thermal treatment on the electrical performance of 2D MoS2 field-effect transistors, J. Electron. Mater. 53, 2124 (2024) | abstract | confirmed |
| C-011 | Ugeda, M. M. et al., Characterization of collective ground states in single-layer NbSe2, Nat. Phys. 12, 92 (2016) | full_text | confirmed |
| C-012 | Ciuchi, S. et al., The origin of Mooij correlations in disordered metals, npj Quantum Materials 3, 44 (2018) | full_text | confirmed |
| C-013 | Fisher, W. G.; Sienko, M. J., Stoichiometry, structure, and physical properties of niobium disulfide, Inorg. Chem. 19, 39 (1980) | metadata | unverified |

## Appendix C: Limits of this review

- Naito and Tanaka (ref. 15): abstract only. Fisher and Sienko (ref. 19): not reached (publisher refused; no open copy found).
- Huang et al., Litwin et al., Mooij, Tsuei, Martínez: abstracts only. One source remains unverified, Fisher and Sienko, which is why citation verification is partial; no verdict rests on it.
- Niazi and Rastogi, El Youbi et al., Witteveen et al., Ugeda et al. and Ciuchi et al. were read as arXiv preprints; findings E-02, I-4 and I-5 rest partly on them.
- The PDF 00-038-1367 reference card was not accessed.
- No raw data; values from figures are read by eye or from rendered pixels, with the uncertainties quoted.
- Only core and ad hoc checklist items were used; RHEED and XRR fitting were not examined in depth.
