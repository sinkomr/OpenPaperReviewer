# Review of "Giant-exchange-driven Vectorial Control of a Minimal Topological Magnet in Eu3In2As4"

| | |
|---|---|
| Paper | arXiv:2608.06737, v1 (listing gives Advanced Materials (2026) e74504; the published version was not read) |
| Notices on the paper | none found (arXiv listing; Crossref record of the published article) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetometry, magneto-reflectivity, magnetotransport and DFT on flux-grown Eu3In2As4, and argues that a giant Eu-4f exchange coupling lets an applied field tune the material between topological phases. The measurements show soft Eu2+ magnetism, optical features that move by about 300 meV in step with the magnetization, and one quantum-oscillation frequency. They do not show a change of topological phase: the topology is calculated, the Fermi level lies about 0.15 eV from the calculated Weyl nodes, and the experiments offered as consistent evidence across the transitions were not all taken across them. Several quantitative statements conflict with the paper's own data, chiefly the Hall density against the oscillation frequency (a factor of 2.7 to 5.4) and an anomalous Hall conductivity said to saturate that does not. The material and its single-Weyl-pair proposal were reported in 2024 in a preprint the paper cites only for crystal growth.

**In plain language.** The crystal is a soft magnet, and magnetizing it changes how it reflects infrared light by a surprisingly large amount. Computer calculations say magnetizing it should also turn it into an unusual "topological" metal. The experiments do not observe that change directly, and some of the numbers used to support it do not agree with each other.

## 2. What the paper establishes

- **Magnetism.** Antiferromagnetic order near 4.5 K with easy a axis (A-01), two field-induced anomalies for H//a (A-03), about 7 uB per Eu (A-06), and saturation near 0.7-1 T on all axes (A-07, A-04 for the cited precedent).
- **Optics.** Features shift by about 300 meV, far beyond Zeeman, following M(H) in two geometries (C-02, C-03), which supports a giant exchange coupling (C-04). Raw ratio spectra are shown for both.
- **Transport.** Magnetoresistance features at the magnetization changes (D-01), a low-field AMR that disappears with magnetic anisotropy (D-04), one SdH frequency near 124 T, nearly constant under ab-plane rotation (E-01), a cosine angular dependence of the extra Hall signal (E-08), and a mobility near 1000 cm^2/Vs as a one-band average (E-10).
- **Calculation.** DFT+U predicts a single Weyl pair for M in the ab-plane and a nodal ring for M//c, with node positions that move as M rotates (B-03, B-04), in agreement with independent calculations [C-001, C-002, C-004].
- **Ionic physics.** Eu2+ with L = 0 accounts for the soft, weakly anisotropic magnetism (F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Hall density and oscillation frequency do not match (E-03)

The paper states that n = 2.1e19 cm^-3 confirms transport by a single electron pocket. Calculation: S_F = 1.18 nm^-2 gives kF = 6.13e8 m^-1 for a sphere; a spin-polarized pocket then holds kF^3/6pi^2 = 3.9e18 cm^-3, 5.4 times too few (2.7 times even with two spins). The calculated bands in Fig. 1h show two conduction branches at +0.155 eV, which also makes the single-sheet placement of the Fermi level (E-04, Minor) uncertain. Possible resolutions: an unseen second pocket, one strongly flattened along c (contrary to Fig. 4d), or a Hall analysis affected by multiple carriers. Oscillations along c and to higher field, and a multiband Hall fit, would decide.

#### I-2: The anomalous Hall conductivity does not saturate, and its agreement with theory is weak (E-07, E-09)

In Fig. 4g the 0 deg curve is about 40 Ohm^-1 cm^-1 at 1.2 T, 28 at 5 T and 48 at 12 T (+-5), while M is saturated. This points to a nonlinear ordinary Hall background or a field-dependent term, and makes the 7 T value (-28.62) depend on the field chosen. The paper's narrower inference, that Berry curvature contributes (E-09, Minor), compares about -10 calculated at an E_F that I-1 leaves uncertain with an inversion using only the c-axis resistivity; sign and order of magnitude do not identify the origin. A multiband fit, the a-axis resistivity and the fit window would settle it.

![Anomalous Hall conductivity against field for rotating field direction](figures/fig4g.png)

*Compare the curves at 5 T and 12 T: they do not saturate. From Fig. 4g of Chen et al., arXiv:2608.06737v1; cropped.*

#### I-3: Exchange-driven reconstruction is not shown across the transitions (F-01, D-05)

The abstract says oscillations, anomalous Hall transport and magneto-infrared data consistently reveal reconstruction across the transitions. The optics were taken at about 6 K, above TN; oscillations appear only above about 8 T, within one phase; the Hall signal measures no band energy. The AMR correlation with Ma - Mb is also what spin-disorder scattering with rigid bands would give. The one transport observation aimed at band energies, F(T) following Msat(T) (E-06, Minor), is reported with supplementary data not available here. Magneto-infrared below TN through the metamagnetic fields, and Fig. S26 with uncertainties, would close this.

#### I-4: From optical features to band shifts and gap closure (C-05, C-06, C-09)

"Band shifts of up to 300 meV" are shifts of ratio-spectrum features assigned to interband energies; in the paper's own scheme the single-band shifts are about 230 and 110 meV. The ~500 meV splitting rests on assigning T_beta to an LB-up to MB-down transition, a spin flip that electric-dipole light cannot drive without spin-orbit mixing, which the schematic neglects. The three bands are not identified with calculated ones, and the features lie at 0.5-1.2 eV while the calculated inversion is on a 10-100 meV scale. Reflectivity modelling and optical conductivity computed from the bands would test all three.

#### I-5: Topological phases are predicted, not observed (F-03, B-02)

The abstract and title state that field tunes topological phases. What is tuned experimentally is the magnetization. No measurement changes in the way the calculated node motion or nodal ring would require, and the crystals are metals far from the nodes. The antiferromagnetic topological insulator is likewise a DFT+U result: two studies with shared authors agree [C-002, C-003], while another finds the unstrained state trivial for the spin directions and (different) magnetic order it computed [C-004]. Doping or gating to the nodes, spectroscopy of the crossing, and a U and functional sweep would decide.

#### I-6: The 2/3-ferrimagnetic phase is not supported by M(H) (A-05)

Tracing Fig. 1d, M for H//a is 4.2 uB at 0.32 T and 5.7 uB at 0.53 T (+-0.15), the ends of the window labelled FiM: there is no plateau at 4.7 uB, and dM/dH has only a shallow minimum, near 0.76 Msat. An intermediate region between two anomalies stands; its 2/3 character does not. The paper calls it proposed and says neutron diffraction is needed, but the Conclusions list it without that qualifier.

#### I-7: Earlier work on the same compound (F-02)

The introduction says the paper introduces Eu3In2As4 as a model material. Ref. [94], cited for the growth recipe, already reports single crystals, a single-Weyl-pair and nodal-ring prediction, SdH to 54.7 T, a pi Berry phase and Hall data [C-001]; its frequencies (131-147 T), density (1.2e19) and mobility (up to 3900 cm^2/Vs) differ from those here and are not compared. New here are the magneto-infrared study, the angle-resolved low-field transport, the H-T diagram and canted-spin calculations.

## 4. Minor and cosmetic points

- A-02: positive Weiss temperatures follow ordinarily from mixed-sign exchange; polarons are untested.
- A-08: the FM-PM line in a field is a crossover, not a phase boundary.
- B-01, B-05: the ground-state energies and altermagnetic splitting are in supplementary material not supplied.
- C-01: "distinctly non-monotonic" energies are monotonic in Fig. 2e, f.
- C-07: intercepts of 644, 644 and 1178 meV are not near-identical.
- C-08: Eq. 2 is the one-branch shift; Eq. 1 gives a splitting twice as large.
- C-10: Faraday and Voigt runs change field axis and geometry together; Fig. 2a is labelled "H // E".
- C-11: a 600-800 cm^-1 feature does not fit an InSb detector (cut-off recalled, not checked).
- D-02: a ~10 meV gap far below E_F is not a likely source of the negative magnetoresistance.
- D-03: orbital MR fits the high-field part only and says nothing about topology.
- E-02: isotropy is shown for ab-plane rotation; bc data were not available.
- E-04: E_F lies above the Lifshitz energy, but the value 0.155 eV is not checked against the carrier density.
- E-05: a pi phase offset does not by itself show topological bands [C-007]; it may well be what the model gives, and the Conclusions rest topology on calculation.
- E-06: the F(T)-Msat(T) scaling is in supplementary figures not available here.
- E-09: sign and order of magnitude are compatible with a Berry-curvature contribution but do not identify it.
- F-05: the screening argument is asserted without evidence.
- F-06: the Fig. 5a slope (162 meV/T) implies an unstated saturation field near 1.5 T; 300 meV in 3 T is 100 meV/T.

## 6. References

Records of the 108 DOIs were checked: one year differs ([42]) and two identifiers did not resolve because of line wrapping in the text extraction. The eight cited works read in depth ([7], [31], [45], [46], [53]-[55], [94]) support what they are cited for. [94] holds much more than the paper uses (I-7). Two works the paper does not cite bear on it: another DFT study of the compound [C-004] and the theory of the oscillation phase [C-007]. The other references were not read for content.

## 7. Methods

- **Magnetometry:** three axes and many temperatures; no demagnetization statement; structure not probed.
- **Magneto-reflectivity:** clear field dependence in two geometries; no optical model or polarization analysis.
- **Transport and SdH:** clean oscillations with an angle series; densities unreconciled, a-axis resistivity and Hall fit window missing.
- **DFT+U:** parameters stated; no U or functional test in the main text.
- **Samples and data:** number of crystals unstated; few uncertainties; data on request only.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Multiband Hall analysis plus SdH along c and to higher field (I-1, I-2).
2. Magneto-infrared below TN, with reflectivity modelling and computed optical conductivity (I-3, I-4).
3. The supplementary data: F(T), Msat(T) and phase intercepts with errors (I-3; E-05, E-06).
4. Fermi level brought to the nodes, or spectroscopy of the crossing (I-5).
5. Magnetic diffraction in the intermediate field window (I-6).
6. A stated comparison with ref. [94] (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Intermediate 2/3-ferrimagnetic phase | established in part |
| A-07: Soft magnetism, ~1 T saturation | established |
| B-02: AFM topological insulator ground state | established in part |
| B-03: Minimal Weyl and nodal-ring predictions | established (as a calculated prediction) |
| B-04: Rotation tunes the Weyl nodes (calculation) | established (as a calculated prediction) |
| C-04: Giant exchange coupling identified | established |
| C-05: Band shifts of up to 300 meV | established in part |
| F-01: Consistent reconstruction across the transitions | established in part |
| F-02: Introduced as a new model material | established in part |
| F-03: Tuning topological phases by field | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | AFM order and easy axis | 1 | Supported | none | High |
| A-02 | Positive Weiss temperatures and magnetic polarons | 2 | Unsupported | Minor | Medium |
| A-03 | Two successive anomalies for H//a | 1 | Supported | none | Medium |
| A-04 | Cited precedent in Eu5In2As6 | 1 | Supported | none | High |
| A-05 | Intermediate 2/3-ferrimagnetic phase | 2 | Partially Supported | Major | Medium |
| A-06 | Saturated moment | 1 | Supported | none | High |
| A-07 | Soft magnetism, ~1 T saturation | 1 | Supported | none | High |
| A-08 | FM-PM phase boundary | 1 | Partially Supported | Minor | High |
| B-01 | AFMa ground state from energies | 2 | Cannot Evaluate | Minor | Medium |
| B-02 | AFM topological insulator ground state | 2 | Partially Supported | Major | Medium |
| B-03 | Minimal Weyl and nodal-ring predictions | 2 | Supported | none | Medium |
| B-04 | Rotation tunes the Weyl nodes (calculation) | 2 | Supported | none | Medium |
| B-05 | Altermagnetism | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | 'Non-monotonic' transition energies | 1 | Contradicted | Cosmetic | High |
| C-02 | Energies scale with magnetization | 2 | Supported | none | Medium |
| C-03 | Shifts beyond 300 meV rule out Zeeman | 1 | Supported | none | High |
| C-04 | Giant exchange coupling identified | 2 | Supported | none | High |
| C-05 | Band shifts of up to 300 meV | 2 | Partially Supported | Major | Medium |
| C-06 | Level scheme and ~500 meV splitting | 2 | Unsupported | Major | Medium |
| C-07 | Common band origin | 1 | Unsupported | Minor | High |
| C-08 | Splitting formula | 1 | Contradicted | Minor | High |
| C-09 | Energy scale drives gap closure | 3 | Unsupported | Major | Medium |
| C-10 | Faraday-Voigt exchange anisotropy | 2 | Unsupported | Minor | High |
| C-11 | Plasma-frequency redshift | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | MR features follow magnetization | 1 | Supported | none | High |
| D-02 | Origin of negative MR | 2 | Unsupported | Minor | Medium |
| D-03 | Orbital origin of high-field MR | 1 | Partially Supported | Minor | Medium |
| D-04 | AMR field and temperature dependence | 1 | Supported | none | High |
| D-05 | AMR as evidence of reconstruction | 2 | Unsupported | Major | Medium |
| E-01 | Single SdH frequency, weak angle dependence | 1 | Supported | none | High |
| E-02 | Nearly isotropic 3D Fermi surface | 2 | Partially Supported | Minor | Medium |
| E-03 | Hall density confirms a single pocket | 2 | Contradicted | Major | High |
| E-04 | Fermi level position | 2 | Partially Supported | Minor | Medium |
| E-05 | Pi Berry phase | 3 | Unsupported | Minor | Medium |
| E-06 | SdH frequency shift follows Msat(T) | 2 | Cannot Evaluate | Minor | Medium |
| E-07 | AHE saturates | 2 | Contradicted | Major | High |
| E-08 | Cosine angular dependence | 1 | Supported | none | High |
| E-09 | Calculated AHC supports Berry-curvature origin | 2 | Unsupported | Minor | Medium |
| E-10 | Mobility | 1 | Supported | none | Medium |
| F-01 | Consistent reconstruction across the transitions | 2 | Partially Supported | Major | High |
| F-02 | Introduced as a new model material | 2 | Partially Supported | Major | High |
| F-03 | Tuning topological phases by field | 3 | Partially Supported | Major | Medium |
| F-04 | L = 0 gives soft, nearly isotropic magnetism | 1 | Supported | none | Medium |
| F-05 | Low screening enlarges exchange shifts | 2 | Unsupported | Minor | Medium |
| F-06 | Superiority in the Fig. 5a comparison | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Jia, J. Yao, X. He, et al., Discovery of a Magnetic Topological Semimetal Eu3In2As4 with a Single Pair of Weyl Points, arXiv (2024) | full_text | confirmed |
| C-002 | Y. Zhao, Y. Jiang, H. Bae, et al., Hybrid-order topology in unconventional magnets of Eu-based Zintl compounds with surface-dependent quantum geometry, Physical Review B 110, 205111 (2024) | full_text | confirmed |
| C-003 | M. S. Song, L. Houben, Y. Zhao, et al., Topotaxial mutual-exchange growth of magnetic Zintl Eu3In2As4 nanowires with axion insulator classification, Nature Nanotechnology 19, 1796 (2024) | full_text | confirmed |
| C-004 | J. Yao, R. Zhang, S. Zhang, et al., Axion insulator, Weyl points, quantum anomalous Hall effect and magnetic topological phase transition in Eu3In2As4, arXiv (2024) | full_text | confirmed |
| C-005 | S. Balguri, M. B. Mahendru, E. O. G. Delgado, et al., Two types of colossal magnetoresistance with distinct mechanisms in Eu5In2As6, Physical Review B 111, 115114 (2025) | full_text | confirmed |
| C-006 | A. A. Burkov, Anomalous Hall Effect in Weyl Metals, Physical Review Letters 113, 187202 (2014) | full_text | corrected |
| C-007 | A. Alexandradinata, C. Wang, W. Duan, L. Glazman, Revealing the topology of Fermi-surface wave functions from magnetic quantum oscillations, Physical Review X 8, 011027 (2018) | full_text | confirmed |
| C-008 | D. Santos-Cottin, I. Mohelsky, J. Wyzula, et al., EuCd2As2: A Magnetic Semiconductor, Physical Review Letters 131, 186704 (2023) | full_text | corrected |
| C-009 | S. Nasrallah, D. Santos-Cottin, F. Le Mardelé, et al., Magneto-optical response of the magnetic semiconductors EuCd2X2 (X=P, As, Sb), Physical Review B 110, L201201 (2024) | full_text | confirmed |
| C-010 | W. Wu, Z. Shi, M. Ozerov, et al., The discovery of three-dimensional Van Hove singularity, Nature Communications 15, 2313 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material: arXiv has no ancillary files and the publisher's page returned HTTP 403. Claims B-01, B-05, C-11 and E-06 are Cannot Evaluate; others that cite the supplement may be answered there.
- The published Advanced Materials version was not read and may differ from arXiv v1.
- Cited works other than the preprint [94] and the uncited preprint [C-004] were read as arXiv versions; published versions were not opened. In each, the passages bearing on the paper's use were read.
- Values read from figures carry the reading uncertainties given.
- No raw data were available. The InSb cut-off and the dipole selection rule are textbook knowledge that was not looked up.
- The authors' DFT was not rerun.
- The Berry-phase expectation stated under E-05 is the review's own textbook reasoning and was not checked against a source.
