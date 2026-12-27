# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675, version v1 (published as Phys. Rev. B 114(15), 154412, per the Crossref record) |
| Notices on the paper | none found (Crossref record checked; no update notice; the publisher's page did not load, so notices there were not checked directly) |
| Review | standard; started 2026-12-16, finished 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, specific heat, dc transport (resistivity, magnetoresistance, Hall effect, angular magnetoresistance), infrared reflectivity and band-structure calculations for single crystals of the half-Heusler antiferromagnet DyPtSb (T_N = 2.2 K), and concludes that it is a multiband, low-carrier narrow-gap antiferromagnet whose transport reflects a field-induced change of the electronic structure. The experimental observations stand: the antiferromagnetic order, a nonlinear Hall signal that needs more than one carrier type, carrier densities near 10^18 cm^-3, a two-fold and four-fold angular magnetoresistance whose four-fold part changes sign near 4 T at 2 K, a temperature-dependent plasma edge with a Drude response that follows the dc conductivity in trend and order of magnitude, and no linear-in-frequency optical conductivity. The interpretations built on them do not stand at the strength stated. The three-band Hall parameters at 2 K overpredict the measured conductivity by a factor of about 6.6 and a magnetoresistance of +520% against the measured -3%, so the change from two to three bands cannot be read as evidence of Fermi-surface reconstruction; the high-field magnetoresistance and its angular anisotropy are tied to a change of the electronic structure without excluding the ordinary change from spin-disorder to orbital scattering; and the calculated gap of 27 meV is one of several outcomes that depend on the functional and a 1% change of lattice parameter. No finding reaches Critical; nine claims carry Major severity.

**In plain language.** The authors measured how DyPtSb, a magnetic crystal that conducts only weakly, carries electric current and absorbs infrared light. The measurements show that the crystal orders magnetically at a very low temperature, and that its electrical response changes character when a field of 3 to 5 tesla is applied. The authors suggest that the field changes the way electrons are arranged in the material, but their data cannot tell this apart from simpler explanations. Several numbers they derive from the data do not add up when checked against each other.

## 2. What the paper establishes

- Antiferromagnetic order near 2.2 K, seen in susceptibility and heat capacity independently, with a metamagnetic step near 0.8 T and suppression of order above about 3 T (A-03, A-05, A-07, A-08, A-09). The Curie-Weiss moment plotted does not match the quoted value (A-04), which does not affect the order.
- Crystal growth and composition as described (A-01, A-02).
- Low-temperature magnetoresistance with a low-field maximum, a decrease, and a turn upward above about 4 T at 2 K (B-02, B-03); negative magnetoresistance in both transverse and longitudinal geometries, which argues against a chiral-anomaly origin (B-05).
- A nonlinear Hall signal that changes sign with field, which requires more than one carrier type, and Hall densities and mobilities of order 10^18 cm^-3 and 10^3 cm^2 V^-1 s^-1, with a large unquantified uncertainty (B-07, B-08, B-10). On this basis the label "multi-band low-carrier antiferromagnet" is supported (F-03).
- Two-fold and four-fold components of the angular magnetoresistance, with the four-fold component changing sign near 4 T at 2 K and remaining positive at 4 K, and with the same field scale in the magnetoresistance and the angular data (C-01, C-02, C-04, C-06, C-07).
- A temperature-dependent plasma edge and loss-function shift, a Drude component whose dc conductivity shares the transport minimum near 35 K and its overall trend, with the differences the paper states (D-01, D-02), a plasma frequency that falls on warming, and no apparent power-law sigma_1 at low energy (D-04, D-07). The optical dc conductivity computed from Eq. 3 is reproducible from the plotted parameters.
- The calculated band structures as shown in the figures: a trivial MBJGGA gap of 27 meV, an inverted zero-gap GGA structure, closeness to the trivial/inverted boundary, and direction-dependent valence bands in the ferromagnetic calculation (E-02 to E-05).
- Literature statements that hold: the Sb-versus-Bi argument (F-05, checked at abstract level only), the Cd3As2 Drude-weight law (C-003) and the Na3Bi carrier-density relation (C-004).

## 3. Main problems

### 3.1 Critical

None. No headline claim is Unsupported or Contradicted.

### 3.2 Major

**3.2.1 The three-band Hall description at 2 K and the reconstruction argument built on it (B-09, B-11, F-02).** Claims: "at 2 K, sigma_xy is best described by a three band model" (B-09, Unsupported, Major); the temperature evolution of the Hall conductivity "further corroborates the possible Fermi surface reconstruction" (B-11, Unsupported, Major); the field range is one where reconstruction is "likely" important (F-02, Unsupported, Major). Evidence: the parameters listed in Sec. S3 (n_h1 = 1.3 x 10^18, n_h2 = 1.16 x 10^18, n_e = 9.18 x 10^17 cm^-3; mobilities 691, 3873, 4571 cm^2 V^-1 s^-1) give a zero-field conductivity of 1.54 x 10^3 S/cm, against 2.2-2.3 x 10^2 S/cm measured at 2 K (Fig. 2(a)), and the same parameters give a magnetoresistance of +520% at 9 T against -3% measured. They do reproduce sigma_xy and rho_xx at 9 T, so the failure is at low field: they describe the field-polarized state, and cannot be read as the Fermi surface of the antiferromagnetic state, which is how the reconstruction argument uses them. The two-band sets at 4-50 K overpredict the conductivity by 1.6 to 2.5 times. The electron density changes by about a factor of 12 between 4 K and 2 K. A three-band fit always fits at least as well as a two-band fit, so the extra band is a model choice; no uncertainties or joint fits to sigma_xx are given (Topic 4). Refs. [43] and [44] raise reconstruction as a possibility (C-006) or a hedged likelihood (C-007), for other compounds and not from Hall fits. What would resolve it: a joint fit of sigma_xx(B) and sigma_xy(B) with uncertainties at 1.8, 2, 2.5 and 4 K, consideration of an anomalous Hall term, and quantum oscillations across the 3-5 T range.

**3.2.2 The field-induced change of the electronic structure and its link to transport (F-01, F-04, B-06).** Claims: "suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime" (F-01, headline, Partially Supported, Major); transport "closely tied to the evolution of its electronic structure" (F-04, headline, Partially Supported, Major); the high-field upturn is "somewhat unexpected" (B-06, Partially Supported, Major). Evidence: the magnetoresistance upturn, the sign change of C_4 and the suppression of order all fall within 3-5 T, so the coincidence in field is real. But the change from negative magnetoresistance, which is the suppression of spin-disorder scattering, to a positive one is expected when moments are aligned, since a field-increasing orbital magnetoresistance is expected in a two-carrier system with the fitted mobilities (mu B up to about 4 at 9 T for the faster pockets), a term the paper neither estimates nor excludes; the sign change of C_4 can follow from the changing magnetic anisotropy in the polarized state; the electronic structure is not measured at all as a function of field (no quantum oscillations, no field-dependent spectroscopy), and the calculation is for a ferromagnetic state with no field dependence. Only the field scale is established. What would resolve it: quantum oscillations or field-dependent optics across 3-5 T, a calculated Fermi surface tied to a measured quantity, and a quantification of the orbital contribution.

**3.2.3 Absence of triple points inferred from the absence of linear sigma_1 (D-05; D-03, D-06, D-08).** Claim: "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi" (D-05, Unsupported, Major). The source for the comparison (C-001, ref. [46]) states that the linear conductivity is expected when the chemical potential sits at the node and 2 mu lies below the measured window, and its sample has a very small Drude weight. DyPtSb has a Drude plasma frequency of 1452 cm^-1 at 5 K, about 4.8 times the GdPtBi value at 10 K (about 300 cm^-1), at a similar Hall density, which suggests a Fermi level further from any node; the paper gives no estimate of the chemical potential, and wherever 2 mu falls, Pauli blocking removes the linear part below it irrespective of triple points. The paper's own GGA calculations show inverted order with a Dirac point at E_F, and no sigma_1 is calculated. Related statements are Partially Supported: the plasma-frequency magnitudes are described as "slightly larger" though at low temperature they differ by a factor of about 5 to 9 (D-03), and the T^2 scaling attributed to TaAs refers to the scattering rate (C-002; D-06). What would resolve it: a calculated sigma_1 at the measured chemical potential.

**3.2.4 The narrow-gap semiconductor claim and the link from calculation to transport (E-01, E-06; E-07, E-08, F-07).** Claim (headline): the calculations "revealed that the compound is a narrow-gap semiconductor" (E-01, Partially Supported, Major). A gap of 27 meV is obtained for the nonmagnetic MBJGGA calculation, but the gap is about 0.25 eV under a 1% smaller lattice parameter, zero with GGA, about 15 meV (partly inverted) for the ferromagnetic MBJGGA+U and about 0.11 eV with compression; no antiferromagnetic calculation is shown; the equilibrium lattice parameter and the 4f treatment in the nonmagnetic case are not stated; the measured crystals have 10^18 cm^-3 carriers and a Drude response and no experimental gap is extracted (B-01, D-09). The statement that the band anisotropy "can account for the observed transport anisotropy" (E-06, Unsupported, Major) has no Fermi-surface or transport calculation behind it. Related: an unspecified U_eff dependence (E-07), a qualitative comparison of the density of states with the optics (E-08) and a family-wide statement from one compound (F-07), all Unsupported and Minor. What would resolve it: a gap measurement (activation analysis or optical absorption edge), calculations for the antiferromagnetic state at the measured lattice parameter, and Fermi-surface and transport calculations at the experimental chemical potential.

## 4. Minor and cosmetic points

- The Curie-Weiss plot implies an effective moment of about 9.7 mu_B against the quoted 10.41 mu_B (A-04), and the plotted M(7 T) is compared with a crystal-field expectation without a model (A-06).
- The "semiconductor-like" resistivity is stated without an activation analysis (B-01); the HLN attribution of the low-field cusp needs a prefactor of about -3.4 x 10^7 m^-1 at 2 K, not of order 10^6, and a magnetic contribution competes close to T_N (B-04).
- Fig. 2(a) and Fig. 2(b) give different magnetoresistance at 30 K and 50 K (about -15% and -2% against -26% and -14%) (Q-3, Topic 3).
- The abstract says both components "change sign near magnetic field of 4 T at 2 K": the two-fold coefficient C_2 stays negative in Fig. S4(c) (C-05, Contradicted, Minor); several Eq. 2 fits at 5-9 T miss flat or clipped segments of the data (C-03).
- The band near 2.4 eV in Fig. S6 is called an energy gap of about 2.5 eV; it lies beyond the measured range and conflicts with the calculated 27 meV gap and the sigma_1 onset near 0.25 eV (D-09, Contradicted, Minor).
- The optical and dc conductivities in Fig. 5(a) differ by up to 26% of the transport value and in temperature dependence by a factor of about three, as the paper says; the Kramers-Kronig extrapolations and Drude-Lorentz parameters with uncertainties are not given, and the fitted Hall density does not follow the Drude weight (D-02, Supported; Topic 6, B-09).
- Fig. 4 legend lists "200K" twice; the face of the crystal is (100) in one place and (001) in another; the Fig. 3 caption names the (001) plane although the schematic shows the field rotating in the plane perpendicular to the current along [010]; the SI contents list names Sec. S6 "Fermi surfaces" while the section shows band structures; the Fig. S5 caption refers to panels (c), (d) for what are panels (b), (c); a placeholder reference [35] stands for the SI; the Hall fit is said to cover "temperatures ranging from 450 K" where 4-50 K is presumably meant; ref. [11] is printed with the venue "Phys. B" (a record-form issue, Z. Phys. B); ref. [55] resolves to a book review record rather than the textbook. A second geometry in Fig. S5 is not discussed.
- An anomalous Hall contribution is an alternative to the multiband description of the nonlinear Hall signal and is not discussed (B-08).
- The sentence that few earlier works on DyPtSb single crystals exist rests on one index search (F-06); a HoPtSb transport paper exists (C-013, record only) but is not cited.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Seven references were read at depth. Ref. [46] (GdPtBi optics, C-001, full text of the preprint) supports the comparison but not the inference drawn from it; ref. [52] (TaAs, C-002, preprint) reports the T^2 law for the scattering rate, while the plasma frequency changes slowly; ref. [51] (Cd3As2, C-003) and ref. [56] (Na3Bi, C-004) support the statements made; ref. [16] (C-005) was reached at abstract level only and is consistent with the general Sb-versus-Bi statement; refs. [43] (C-006) and [44] (C-007) raise Fermi-surface reconstruction as a possibility and a hedged likelihood, in other compounds, and do not support it for DyPtSb. References [57]-[60], [53] and [54] (Weyl and half-Heusler optical theory) were not opened. The reference list was resolved through Crossref; 61 of 63 entries matched and none carries a retraction or correction notice; the two apparent mismatches are record-form differences ([45], [55]). Benchmark sources for the review's own standards: the abstracts of C-008 and C-012 were opened in Phase 7; C-009, C-010 and C-011 remain at record level, so statements resting on them are marked unverified and no verdict depends on them.

## 7. Methods

Magnetization and heat capacity give two independent signatures of antiferromagnetic order, and the transport, angular and optical measurements are all shown as measured. The weaknesses are in the analysis layer. No quantity carries an uncertainty, the number of crystals is not stated, the geometry is labelled inconsistently, the Hall fits do not reproduce the conductivity, the optical extrapolations are not stated, the calculations differ from the measured state, and no data statement is given (Topics 1-9 in `05_methods.md`). All 30 checklist items were answered; two comply, two cannot be judged from the detail given, and the rest depart.

## 8. What would settle the open questions

1. Joint fits of sigma_xx(B) and sigma_xy(B) with uncertainties, at several temperatures across T_N, with and without an anomalous Hall term (B-09, B-11, F-02).
2. A measurement sensitive to the electronic structure across 3-5 T: Shubnikov-de Haas or de Haas-van Alphen oscillations, or field-dependent optics (F-01, F-04). This and item 1 are the smallest set that would settle the largest open question, the reconstruction interpretation.
3. A calculated sigma_1 and Fermi surface at the measured chemical potential and lattice parameter, including the antiferromagnetic state (D-05, E-01, E-06).
4. The Kramers-Kronig extrapolations, Drude-Lorentz parameters with uncertainties, and a joint analysis of optics and Hall data (D-02).
5. An activation analysis of rho(T) and an optical absorption edge below 2 eV (B-01, D-09, E-01).
6. Coefficients with uncertainties for the angular fits and the data behind Fig. S4, with the number of crystals and a second crystal (C-03, C-05).
7. A data statement with a repository for the raw data and calculation inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: antiferromagnet ordering at 2.2 K | established |
| B-08: the nonlinear Hall signal indicates multiband transport | established |
| C-01: two-fold and four-fold components of the angular magnetoresistance | established |
| C-04: four-fold component changes sign near 4 T at 2 K | established |
| D-02: optics shows a Drude response consistent with transport | established |
| D-04: no linear-in-frequency optical conductivity | established |
| E-01: a narrow-gap semiconductor | established in part |
| E-05: anisotropic valence bands and sensitivity to magnetic polarization | established |
| F-01: field-induced modification of the electronic structure | established in part |
| F-03: multi-band low-carrier antiferromagnet | established |
| F-04: transport closely tied to the evolution of the electronic structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bi-flux growth | 1 | Supported | none | High |
| A-02 | composition close to nominal | 1 | Supported | none | Medium |
| A-03 | antiferromagnet ordering at 2.2 K | 1 | Supported | none | High |
| A-04 | Curie-Weiss parameters | 1 | Partially Supported | Minor | Medium |
| A-05 | metamagnetic transition at 0.8 T | 1 | Supported | none | High |
| A-06 | M(7 T) and the crystal field | 1 | Partially Supported | Minor | Medium |
| A-07 | lambda anomaly confirms bulk ordering | 1 | Supported | none | High |
| A-08 | Schottky anomaly near 8 K | 1 | Supported | none | Medium |
| A-09 | field suppression of order above about 3 T | 1 | Supported | none | Medium |
| B-01 | "semiconductor-like" resistivity | 1 | Partially Supported | Minor | Medium |
| B-02 | low-field MR maximum then decrease | 1 | Supported | none | High |
| B-03 | MR turns up above about 4 T | 2 | Supported | none | Medium |
| B-04 | WAL attribution of the low-field cusp | 2 | Unsupported | Minor | Medium |
| B-05 | chiral anomaly unlikely | 2 | Supported | none | Medium |
| B-06 | the upturn above 4 T is "somewhat unexpected" | 2 | Partially Supported | Major | Medium |
| B-07 | low-temperature nonlinear Hall signal | 1 | Supported | none | High |
| B-08 | nonlinear Hall signal indicates multiband transport | 2 | Supported | none | Medium |
| B-09 | three-band description at 2 K | 2 | Unsupported | Major | Medium |
| B-10 | carrier densities and mobilities of order 10^18 cm^-3 and 10^3 cm^2/Vs | 1 | Supported | none | Medium |
| B-11 | Hall fits corroborate Fermi-surface reconstruction | 3 | Unsupported | Major | Medium |
| C-01 | two-fold and four-fold components | 1 | Supported | none | High |
| C-02 | measurement geometry | 1 | Supported | none | Medium |
| C-03 | Eq. 2 fits reproduce the data | 1 | Partially Supported | Minor | Medium |
| C-04 | four-fold component changes sign near 4 T at 2 K | 2 | Supported | none | Medium |
| C-05 | two-fold component changes sign near 4 T at 2 K | 2 | Contradicted | Minor | High |
| C-06 | the same field in MR and angular MR | 2 | Supported | none | Medium |
| C-07 | four-fold component positive at all fields at 4 K | 1 | Supported | none | High |
| D-01 | plasma edge from 80% to 40% | 1 | Supported | none | High |
| D-02 | optics shows a Drude response consistent with transport | 2 | Supported | none | Medium |
| D-03 | plasma frequencies compared with GdPtBi | 1 | Partially Supported | Minor | Medium |
| D-04 | no linear-in-frequency sigma_1 | 2 | Supported | none | Medium |
| D-05 | the absence suggests no three-fold crossings | 2 | Unsupported | Major | Medium |
| D-06 | Drude weight proportional to T^2 in Dirac and Weyl semimetals | 1 | Partially Supported | Minor | Medium |
| D-07 | omega_p decreases on warming | 2 | Supported | none | Medium |
| D-08 | argues against a massless-Dirac contribution; a low-carrier narrow-gap semimetal description | 2 | Partially Supported | Minor | Medium |
| D-09 | absorption band at 2.4 eV as the energy gap | 2 | Contradicted | Minor | High |
| E-01 | a narrow-gap semiconductor | 2 | Partially Supported | Major | Medium |
| E-02 | nonmagnetic MBJGGA gap of 27 meV and trivial order | 2 | Supported | none | Medium |
| E-03 | GGA zero gap and inversion | 2 | Supported | none | Medium |
| E-04 | near the trivial/nontrivial boundary | 2 | Supported | none | Medium |
| E-05 | anisotropic valence bands and sensitivity to magnetic polarization | 2 | Supported | none | Medium |
| E-06 | the band anisotropy "can account for" the observed transport anisotropy | 2 | Unsupported | Major | Medium |
| E-07 | smaller U_eff does not move the 4f states | 1 | Unsupported | Minor | Medium |
| E-08 | the DOS is consistent with the optical conductivity | 2 | Unsupported | Minor | Medium |
| F-01 | field-induced modification of the electronic structure | 3 | Partially Supported | Major | Medium |
| F-02 | reconstruction of the Fermi surface becomes important in this field range | 3 | Unsupported | Major | Medium |
| F-03 | multi-band low-carrier antiferromagnet | 2 | Supported | none | Medium |
| F-04 | transport closely tied to the evolution of the electronic structure | 3 | Partially Supported | Major | Medium |
| F-05 | Sb versus Bi | 1 | Supported | none | Medium |
| F-06 | DyPtSb single crystals largely unexplored | 1 | Supported | none | Low |
| F-07 | Sb-based half-Heuslers as a regime where small polarization changes affect states near E_F | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hutt et al., Phys. Rev. Lett. 121, 176601 (2018), ref. [46]; arXiv:1803.00840 | full text (preprint v2) | corrected (the review had said the source requires a very small Drude weight; it states a condition on the chemical potential); supports in part for the paper's use |
| C-002 | Xu et al., Phys. Rev. B 93, 121110(R) (2016), ref. [52]; arXiv:1510.00470 | full text (preprint v1) | confirmed; supports in part for the paper's use |
| C-003 | Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020), ref. [51]; arXiv:1907.12105 | full text (preprint) | confirmed; supports |
| C-004 | Liu et al., Phys. Rev. B 96, 235412 (2017), ref. [56]; arXiv:1709.01209 | full text (preprint) | confirmed; supports |
| C-005 | Al-Sawai et al., Phys. Rev. B 82, 125208 (2010), ref. [16] | abstract | confirmed at abstract level; full text not read |
| C-006 | Dhital et al., Phys. Rev. B 107, 224414 (2023), ref. [43]; arXiv:2302.05596 | full text (preprint) | corrected (the review had said it ties reconstruction to a change of magnetic unit cell and has more direct evidence; it does neither); supports in part for the paper's use |
| C-007 | Malick et al., Phys. Rev. B 110, 165149 (2024), ref. [44]; arXiv:2406.18252 | full text (preprint v1) | confirmed; supports in part for the paper's use |
| C-008 | Beck and Anderson, J. Appl. Phys. 62, 541 (1987) | abstract | corrected (the review had attributed a uniqueness statement to it that its abstract does not make); now cited for the mobility-spectrum technique only |
| C-009 | Hikami, Larkin and Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | metadata | unverified (title confirms the two-dimensional setting); not read |
| C-010 | Dressel and Gruner, Electrodynamics of Solids (Cambridge, 2002) | metadata | unverified; standard-practice benchmark, not read |
| C-011 | JCGM 100:2008, Guide to the expression of uncertainty in measurement | metadata | unverified; standard-practice benchmark, not read |
| C-012 | Feng et al., Phys. Rev. B 82, 235121 (2010), ref. [62] | abstract | confirmed at abstract level |
| C-013 | Ciesielski et al., HoPtSb, J. Alloys Compd. 829, 154467 (2020) | metadata | unverified; uncited related work, record only |
| C-014 | Crossref record of the reviewed paper, doi:10.1103/lqnh-7d73 (Phys. Rev. B 114, 154412) | metadata | unverified beyond the record; no update notice listed |

## Appendix C: Limits of this review

- The publisher's landing page for the paper (APS) did not load; publication details and the absence of notices come from the Crossref record only.
- Ref. [16] was reached at abstract level; its LuPtSb result and the Bi-to-Sb argument could not be checked in full text. Refs. [46], [52], [51], [56], [43] and [44] were read as arXiv preprints, not the published versions; ref. [52] is the v1 preprint, whose title differs from the published one.
- References [57]-[60], [53], [54] and the remaining entries were not opened; they support general statements and no Major verdict rests on them.
- The standard-practice benchmarks C-009, C-010 and C-011 were checked at record level and not read; C-008 and C-012 were read at abstract level. Statements that rest on the unread ones are the reviewer's own judgement and no verdict depends on them.
- The supplementary material is bound into the PDF and was read in full; no raw data, fit files, structure files or calculation inputs were available, so no fit or calculation was reproduced. Recomputations (Curie-Weiss moment, Hall-parameter conductivity, magnetoresistance model, HLN prefactor, Eq. 3) were done from values read off the figures at about 5% reading accuracy; the discrepancies that carry Major verdicts are factors of 1.6 to 12, well outside that accuracy, while the smaller ones (the Curie-Weiss moment, the Fig. 2 magnetoresistance differences) are marked Minor.
- The figure readings of Figs. 2(a) and 2(b), S4 and S6 are by eye from page renders.
- No image-integrity analysis was performed; P-18 was answered from the page renders only.
- Phases 0-6 ran in a single agent; Phase 7 was done separately by a fresh agent with the same files and the paper (see `07_verification.md`). That agent re-opened the sources behind the verdicts and corrected the errors it found, but could not reach the publisher pages for C-009 to C-011.
