# Review of "Magneto-ionic control of topological transport in SrRuO3 via band topology engineering"

| | |
|---|---|
| Paper | arXiv:2606.21999v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds hydrogen or oxygen vacancies to SrRuO3 films and reports that the temperature at which the anomalous Hall effect changes sign moves down, and that hump-like features appear in some Hall loops. Both observations stand, with one film per condition and no uncertainties. The two explanations given for them do not: a Fermi-level upshift through band filling is not measured or separated from changes of Tc, disorder or structure, and the humps are not shown to be a topological Hall effect driven by broken inversion symmetry. The main reason is that no measurement here tells a topological Hall effect apart from two anomalous Hall channels, and inversion symmetry is never measured. Separately, the fitted "intrinsic" Hall term in Fig. 3d is far larger than the plotted resistivities allow.

**In plain language.** Treating a magnetic oxide film with hydrogen or by removing oxygen changes how it deflects electric current in a magnetic field. The paper shows those changes. It says they come from a special swirling magnetic pattern, but a simpler cause, a film that is not uniform, would look much the same and was not ruled out. One set of plotted numbers also does not agree with another.

## 2. What the paper establishes

- The films are epitaxial on SrTiO3 (A-01), and hydrogen or vacancies expand the out-of-plane lattice (B-01, B-07).
- Hydrogenation lowers the sign-reversal temperature Trev from about 110 to 83 K, read consistently from Figs. 2b and 2c (C-01); dehydrogenation brings it back in part, to 100 K, as the paper says (C-02).
- Vacuum annealing lowers Trev more than SrTiO3 capping does (C-04).
- Hump anomalies appear in the most hydrogenated film at 50 K and are gone after the third dehydrogenation step (F-01, F-03).
- Small anomalies occur in films with either sign of the AHE (F-05); what causes them is a separate question.

The structural characterisation of the starting film (HRTEM, EDS, reciprocal-space maps) and the tracking of the hydrogenated film through stepwise dehydrogenation are useful parts of the work.

## 3. Main problems

### 3.1 Critical

#### I-1: A topological Hall effect is not separated from a two-channel anomalous Hall effect (F-06, F-10, F-04, F-11)

The case rests on reversibility: after dehydrogenation Trev is still about 100 K, so two phases are said to coexist, yet the humps are gone (pp. 6, 8). At the 50 K of Fig. 2d a film with Trev near 100 K has a negative AHE in either phase, and a two-channel model needs opposite signs at the measuring temperature, so it predicts no hump as well. The authors could reply that Hx3 humps at 50 K, where both the pristine and the hydrogenated film have negative AHE, cannot come from mixing those two; that is right, but a minority region still positive at 50 K would do it, and the paper's heavily deficient films show that strong modification can keep the AHE positive there. Removing hydrogen also removes whatever spread of properties it caused. The observation therefore does not discriminate. The paper's own Fig. 3b shows a depth gradient of hydrogen, and the most hydrogenated film has a stepped, two-stage loop at 100 K (Fig. 2a). Superposed channels produce such humps in SrRuO3 [29], [37], [30] [C-004, C-006, C-005] (read as preprints), and a wide temperature range does not argue against inhomogeneity [C-005]. Reversal is shown once, for hydrogen only; no re-oxidation is shown. Anomalies with either AHE sign are seen (Fig. 4j, unstated temperature), but that does not exclude inhomogeneity. A topological Hall effect remains possible. **Resolving it:** magnetometry and minor loops or FORC against the Hall loops, and magnetic imaging.

#### I-2: Broken inversion symmetry is asserted, not measured (F-07, F-08, F-09)

No probe of inversion symmetry is reported. The text offers tilting or a concentration gradient as possibilities calling for further study (p. 6), and the conclusion states broken symmetry as the cause. Octahedral tilting alone does not remove inversion in orthorhombic SrRuO3 (from crystallographic knowledge, not checked against a source in this run), and a metal screens a built-in electric field. A gradient-driven effect has been proposed in proton-gated films, with a second-harmonic signal measured on those films [46] [C-007], which makes it a reasonable hypothesis but is not a measurement of these. **Resolving it:** second-harmonic generation or atomic-displacement mapping before and after treatment.

#### I-3: The Fermi-level explanation of the Trev shift is not tested (D-01, D-02)

No carrier density, photoemission or band calculation is given; Figs. 4k and 4l are schematics. Electron donation by protons is reasonable [C-007] and chemical potential can change the AHE sign in ultrathin SrRuO3 [C-001], so the mechanism may be right; a density-functional study also links hydrogen to Fermi-level shifts [C-008] (abstract), and two different electron donors lower Trev. But the sign also follows magnetisation [C-002], films have shown a sign change tied to resistivity [C-003] (preprint), and both treatments change Tc, resistivity and lattice. The statement that cooling lowers the Fermi level (D-02) is not shown by the cited source as read: it and Fang et al. point to magnetisation [C-001, C-002], while another account points to resistivity [C-003]. **Resolving it:** M(T), resistivity and carrier density for every film, and a test of what Trev collapses onto.

### 3.2 Major

#### I-4: The intrinsic Hall term B does not fit the paper's own resistivities (E-04)

From Figs. 2b and 4i, σxy ≈ ρxy/ρxx² ≈ -7.2e-8/(1.0e-3)² = -0.07 Ω⁻¹cm⁻¹ for the pristine film at 50 K. Fig. 3d gives B = 7 for that film and 44 to 93 for the hydrogenated ones. Either a unit or a value in Figs. 2b, 4i or 3d is wrong, or the extrapolation is ill-conditioned. The cited scaling paper, read as a preprint, has no such relation with a constant term [C-003]. The fitted data are in unsupplied figures. The conclusion that hydrogen enlarges the intrinsic term cannot be taken from this figure.

#### I-5: The two- to threefold coercivity rise is not seen for hydrogen (E-02)

Figs. 2a and 2d give about 1.35 kOe pristine and 1.6 kOe hydrogenated at 50 K (ratio 1.2); lower temperatures are not shown and Fig. S6 was not supplied. Oxygen-deficient films reach 1.3 to 2.2 times after 1 h and about 2.9 times after 6 h.

#### I-6: The novelty is narrower than stated (G-01)

Reversible proton control of SrRuO3 with a proposed topological Hall effect [C-007], hydrogen-spillover tuning [C-008] and gate-switched topological Hall signals from oxygen vacancies [C-009] (abstract) were reported earlier.

## 4. Minor and cosmetic points

- Lattice mismatch is -0.64 %, not -0.46 % (A-02).
- Fig. 4d puts Tc at 126 K and Tkink at 151 K, against the statement that they coincide (A-04); loops stay hysteretic above the quoted Tc of two vacancy films (B-06).
- The (103) and (013) maps do not show the orthorhombic distinction described (A-03).
- SIMS has no untreated reference and no diffusion fit (B-03, B-04); XAS peak A falls only for the two stronger treatments (B-05).
- Hydrogen trapped in deep layers (C-03), vacancy doping (B-08), pinning (E-01) and threefold coercivity (E-03) are asserted more firmly than shown.
- Hx1 shows a small anomaly near its own Trev (F-02).
- A "wide temperature range" of anomalies is shown for two films only, and Fig. 4j gives no temperature (F-12).
- One Mo-doping value cannot show superiority over chemical doping (C-06); no device evidence (G-02).
- References 18 to 20 do not show a topological Hall effect of itinerant electrons (H-01; abstracts). References 33 and 34 are the same work.
- Reciprocal-space axis units appear to be nm⁻¹, not Å⁻¹; Fig. 4k draws the Fermi level in a gap; Ru is 4d, not 3d (methods Topic 4).
- Tc under hydrogenation (B-02) and the thickness route (C-05) rest on supplementary figures that were not supplied.

## 6. References

Supported for their use: [29], [30], [37], [45] (abstract), [46], [58] (abstract), [25] (abstract), [21] (abstract). In part: [36]. Not supporting: [18], [19], [20] (abstracts), and [44] for inversion breaking by tilting (abstract). Could not be judged: [52] for the fit relation (preprint lacks it), [59] (abstract lacks the 8 K value). Fang et al. (2003), not cited, bears directly on the temperature-driven sign change.

## 7. Methods

Starting-film characterisation is sound. Gaps: Hall processing and loop scales not given; no discriminating magnetometry; no anneal-only or Pt-only control; no sample counts or uncertainties; no data statement; supplementary figures not supplied.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. M-H, minor loops or FORC, and MFM on the films with humps at the same temperature as the Hall loops.
2. Second-harmonic generation or STEM displacement mapping on pristine, doped and recovered films.
3. M(T), ρxx and carrier density for every state, with Trev plotted against each.
4. The data, fit ranges and units behind Fig. 3d.
5. Anneals without H2 and without Pt; replicate films; re-oxidation of the deficient films.
6. The supplementary figures, with uncertainties and Rxy scales.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Hydrogenation lowers Trev from 110 to 83 K | established |
| C-02: Dehydrogenation partly restores Trev | established |
| D-01: Shift comes from a band-filling E_F upshift | not established |
| F-01: Hump anomalies appear in heavily hydrogenated film | established |
| F-03: Humps vanish on sequential oxidative annealing | established |
| F-04: Humps reversibly switched by ionic doping | established in part |
| F-05: Humps occur irrespective of AHE polarity | established |
| F-06: Humps are a THE, not a two-channel AHE | not established |
| F-07: Broken inversion symmetry drives them | not established |
| G-01: Magneto-ionic control as a new paradigm | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | epitaxy | 1 | Supported |  | High |
| A-02 | lattice mismatch | 1 | Contradicted | Minor | High |
| A-03 | orthorhombicity | 1 | Unsupported | Minor | Medium |
| A-04 | Tkink equals Tc | 1 | Contradicted | Minor | High |
| B-01 | c-axis expansion with H | 1 | Supported |  | Medium |
| B-02 | Tc falls with H | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | H detected in film | 1 | Partially Supported | Minor | Medium |
| B-04 | Fick profile | 1 | Unsupported | Minor | Medium |
| B-05 | sXAS hybridisation | 2 | Partially Supported | Minor | Medium |
| B-06 | Tc falls with O vacancies | 1 | Partially Supported | Minor | Medium |
| B-07 | expansion with O vacancies | 1 | Supported |  | Medium |
| B-08 | two electrons per vacancy | 1 | Partially Supported | Minor | Medium |
| C-01 | Trev 110 to 83 K | 2 | Supported |  | Medium |
| C-02 | recovery on dehydrogenation | 2 | Supported |  | Medium |
| C-03 | trapped hydrogen | 1 | Unsupported | Minor | High |
| C-04 | vacuum vs capping | 2 | Supported |  | Medium |
| C-05 | thickness route | 2 | Cannot Evaluate | Minor | High |
| C-06 | better than chemical doping | 2 | Unsupported | Minor | Medium |
| D-01 | Fermi-level upshift | 2 | Unsupported | Critical | Medium |
| D-02 | T lowers E_F | 1 | Unsupported | Minor | Medium |
| E-01 | H raises Hc by pinning | 1 | Partially Supported | Minor | Medium |
| E-02 | Hc up 2 to 3 times | 2 | Partially Supported | Major | Medium |
| E-03 | threefold Hc with vacancies | 2 | Partially Supported | Minor | High |
| E-04 | intrinsic AHE term grows | 2 | Unsupported | Major | Medium |
| F-01 | humps in Hx3 | 1 | Supported |  | High |
| F-02 | only Hx3 | 1 | Partially Supported | Minor | Medium |
| F-03 | humps vanish | 1 | Supported |  | High |
| F-04 | reversible switching by ionic doping | 2 | Partially Supported | Major | High |
| F-05 | irrespective of AHE polarity | 2 | Supported |  | Medium |
| F-06 | THE, not two-channel AHE | 3 | Unsupported | Critical | High |
| F-07 | broken inversion symmetry drives it | 3 | Unsupported | Critical | High |
| F-08 | tilts break inversion | 2 | Unsupported | Minor | Medium |
| F-09 | gradient polarisation | 2 | Unsupported | Minor | Medium |
| F-10 | THE signal with O vacancies | 2 | Partially Supported | Major | High |
| F-11 | contrast with inhomogeneity picture | 2 | Unsupported | Major | Medium |
| F-12 | wide temperature range | 1 | Partially Supported | Minor | Medium |
| G-01 | new paradigm | 2 | Partially Supported | Major | High |
| G-02 | devices | 2 | Unsupported | Minor | High |
| H-01 | real-space THE citation | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sohn et al., Nat. Mater. 2021 | full_text | confirmed |
| C-002 | Fang et al., Science 2003 | full_text | confirmed |
| C-003 | Haham et al., Phys. Rev. B 2011 | full_text | confirmed |
| C-004 | Kimbell et al., Phys. Rev. Materials 2020 | full_text | confirmed |
| C-005 | Kim et al., Phys. Rev. Materials 2020 | full_text | confirmed |
| C-006 | Wang et al., Nano Lett. 2020 | full_text | confirmed |
| C-007 | Li et al., Nat. Commun. 2020 | full_text | confirmed |
| C-008 | Han et al., Adv. Mater. 2023 | abstract | confirmed |
| C-009 | Lu et al., Adv. Mater. 2021 | abstract | confirmed |
| C-010 | Prasetiyawati et al., ACS Appl. Mater. Interfaces 2025 | abstract | confirmed |
| C-011 | Gao et al., Nature 2020 | abstract | confirmed |
| C-012 | Han et al., Nature 2022 | abstract | confirmed |
| C-013 | Das et al., Nature 2019 | abstract | confirmed |
| C-014 | Ko et al., Adv. Funct. Mater. 2020 | abstract | confirmed |
| C-015 | Qin et al., Adv. Mater. 2019 | abstract | confirmed |
| C-016 | Yoon et al., Nat. Mater. 2016 | abstract | confirmed |
| C-017 | Cui et al., Sci. Adv. 2020 | abstract | confirmed |
| C-018 | Lu et al., Nature 2017 | abstract | confirmed |
| C-019 | Wang et al., Adv. Mater. 2019 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figures S1 to S19 were not supplied and not found; no published version was found.
- Several sources were read only as arXiv preprints ([29], [30], [36], [37], [52], Fang et al.); the published versions were not opened.
- [45], [58], [59], [25], [21], [18], [19], [20], [44], [48], [53], [54] were read as abstracts; hal.science was refused by the session's network policy.
- Records of background references without identifiers were not checked.
- Raw data are not available; values read from figures carry the reading errors stated in the extraction.
