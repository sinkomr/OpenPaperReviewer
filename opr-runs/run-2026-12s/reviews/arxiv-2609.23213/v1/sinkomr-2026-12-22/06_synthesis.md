# Review of "Bulk Superconductivity in Rocksalt LaN1−x"

| | |
|---|---|
| Paper | arXiv:2609.23213v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that melting La in 3000 psi N2 gives rocksalt LaN0.94, which superconducts at 5.95 K, and calls it the first bulk superconductor among the rare-earth mononitrides. The rocksalt structure with N deficiency (neutron powder) and a superconducting transition near 6 K with a thermodynamic signature are shown. "Bulk" holds only in a weaker form: no superconducting fraction is established and the pieces measured are not tied to the refined material. The single most important quantitative problem is that the heat-capacity fit is incompatible with entropy balance, so the quoted normal-state coefficients cannot be used to size the anomaly. In addition, Tc differs by about 0.4 K between two zero-field measurements.

**In plain language.** The authors made a lanthanum nitride and saw it lose electrical resistance and repel magnetic fields at about 6 degrees above absolute zero. That much is shown. It is less certain how much of the sample does this, and pure lanthanum metal in one of its forms superconducts at almost the same temperature. Some of the fitted numbers need to be redone.

## 2. What the paper establishes

- A high-pressure laser floating-zone route to the nitride (A-01, A-02).
- Rocksalt structure with about 6% N vacancies in the neutron powder sample (A-03); no large FCC La fraction in that powder, since the (111) line it would give is absent (A-05).
- Metallic resistivity and a superconducting transition between about 5.5 and 6 K, seen in transport, susceptibility and heat capacity with consistent onsets (C-01, C-11); type-II behaviour (C-12); an inhomogeneous Tc is a fair reading (C-07).
- The field-cooled signal is paramagnetic (C-06).
- PBE harmonic theory finds stoichiometric rocksalt LaN unstable, as earlier work did (B-02).
- Comparisons with dhcp La, LaO and La anharmonicity data are supported (D-04, D-05, D-07), as is the summary of earlier band-structure results (E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Bulk superconductivity and its phase are not yet quantified (E-04, C-04, C-05, E-05)

The evidence for "bulk" is a ZFC signal of 4πχ ≈ −1.16 without demagnetization correction, a positive FC signal, and a heat-capacity anomaly of about 3.2 mJ mol⁻¹ K⁻². Shielding is not a volume fraction. The anomaly is real and points to a non-trivial fraction, but no fraction is derived, and it was measured on the most air-exposed sample. The measured pieces were cut from the melts (Sec. II.B), but are not shown to be the refined material. The priority claim (E-05) depends on this; no earlier bulk report was found in this run's searches, which is not proof of novelty. A protected piece measured by diffraction, then C(T) at 0 T and above 2 T, would settle it.

#### I-2: The heat-capacity fit cannot describe the normal state below Tc (C-03)

The fitted line C/T = 3.86 + 0.29 T² lies below the data at every temperature under Tc. A second-order superconducting transition needs ∫(Cs − Cn)/T dT = 0. Over 2.8–6 K the excess is already about +10.6 mJ mol⁻¹ K⁻¹ (digitized from Fig. 4b), against a fitted normal entropy of about 43 at Tc. Balancing it would need C/T to fall from 10 to below about 1 mJ mol⁻¹ K⁻² on average under 2.8 K. A second contribution, an upturn or an addenda error are candidate causes. Consequences: γ and β are not established, and the small jump cannot be interpreted (C-14). Data below 1 K and above Hc2 would settle it.

#### I-3: The Tc value and the FCC La alternative (C-02, D-03)

Zero resistance at zero field is at about 5.9 K in the Fig. 4a inset and 5.47 K in Fig. 5a, with normal-state resistivities of 116 and 109 µΩ cm; the text gives 5.95, the Fig. 4 caption 5.9 and the Fig. 5 fit 5.71 K. FCC La, with nearly the same La sublattice and lattice constant, is given as 5.5–5.8 K without a citation; the sources opened give 5.95–6 K (C-001, C-002, C-020; D-02, itself a minor correction). The Hc2 argument against FCC La uses bulk type-I values that do not bound disordered or small inclusions. The neutron (111) absence is the strongest counter-evidence (A-05) and applies to the powder, not necessarily to the measured pieces. State sample identity and Tc criterion, and give a quantitative FCC La limit on the measured material.

#### I-4: Vacancy stabilization rests on one under-documented calculation (B-04)

One La27N26 cell (x = 0.037, against 0.057 measured) shows no resolved imaginary modes. Its settings are not described, and no second configuration is shown. An earlier study finds the cubic phase recovered by temperature without vacancies (C-004), which would also explain the room-temperature diffraction.

## 4. Minor and cosmetic points

- The quoted Hc2 = 1.15 T and Tc = 5.71 K do not follow from the printed formula, which gives 1.51 ± 0.03 T and 5.94 ± 0.04 K on the nine points of Fig. 5b; the plotted curve is H0(1 − t²). The contrast with bulk La survives (C-09).
- The uncited 5.5–5.8 K for FCC La is below the 5.95–6 K in the sources opened (D-02).
- About 1 wt.% hexagonal La in the X-ray sample contradicts "phase-pure" for the pair of methods (A-04).
- χ² is 3.35 in Fig. 2 and 3.27 in Table I (A-06).
- No evidence locates a stability threshold (A-07).
- FCC La is a metal, not a semimetal, in Fig. 3b; LaN's semimetal character depends on the functional (B-01).
- A non-analytic LO–TO correction is applied to a computed semimetal (B-03).
- 2.654 Å is a/2, not the primitive lattice parameter (B-05).
- Data for the exposure comparison, replicate jumps and La control are not shown (C-08, C-13, D-01).
- Two field labels in Fig. 5b (C-10).
- Unconventional gap, La-sublattice pairing and reasons for earlier non-detection are untested hypotheses (C-14, D-06, D-08).
- "Semimetal" is not shown by the measurements (E-03).
- The 1965 report could not be read; other earlier LaN Tc values may exist and are not discussed (E-01).

## 6. References

Refs 38, 40 and 44 support their use (44 omits that the same study finds thermal stabilization); 39 supports LaO superconductivity at about 5 K in films. Ref 36's abstract does not show the 0.11 T value. Refs 21 and 42 could not be read. Record lookups found no notices; one first-author mismatch (ref 5) is a character-encoding difference.

## 7. Methods

Diffraction is sound for the powders examined; detection limits and sample linkage are missing. Magnetometry shows clear ZFC and FC curves but no geometry correction. Specific heat lacks an in-field reference and violates entropy balance. Transport shows sharp transitions but the fit and sample bookkeeping need repair. Phonon convergence is reported for the primitive cell only. The argon-melted control is a good design whose data are not shown. No data or code statement is given.

## 8. What would settle the open questions

1. Smallest set: on one air-protected piece, diffraction with a quoted FCC La limit, then C(T) from below 1 K at 0 T and above 2 T.
2. Demagnetization-corrected magnetization on a regular shape.
3. Sample identifiers and one Tc criterion for all panels; tabulated (H, Tc) and a refit with the stated function.
4. Defect phonons for several configurations and x, with settings.
5. Show control, exposure and replicate data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: rocksalt LaN0.94 | established |
| B-02: stoichiometric LaN unstable (theory) | established |
| B-04: vacancies stabilize the lattice | established in part |
| C-01: metallic | established |
| C-02: transition at Tc = 5.95 K | established in part |
| C-12: type-II | established |
| E-04: bulk superconductivity | established in part |
| E-05: first bulk LnN superconductor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis route | 1 | Supported | — | High |
| A-02 | La melts at far lower power | 1 | Supported | — | Medium |
| A-03 | Rocksalt LaN0.94 | 2 | Supported | — | Medium |
| A-04 | Phase purity of the samples | 1 | Partially Supported | Minor | High |
| A-05 | No FCC La | 2 | Supported | — | Medium |
| A-06 | Fit statistics | 1 | Partially Supported | Cosmetic | High |
| A-07 | Vacancy level at stability threshold | 2 | Unsupported | Minor | High |
| B-01 | LaN electronic structure | 1 | Partially Supported | Minor | High |
| B-02 | Stoichiometric LaN is unstable | 2 | Supported | — | Medium |
| B-03 | Non-analytic correction | 2 | Partially Supported | Minor | Medium |
| B-04 | Vacancies stabilize the lattice | 2 | Partially Supported | Major | Medium |
| B-05 | Lattice parameter | 1 | Partially Supported | Cosmetic | High |
| C-01 | Metallic transport | 1 | Supported | — | High |
| C-02 | Superconducting transition | 2 | Partially Supported | Major | Medium |
| C-03 | Heat-capacity fit | 2 | Unsupported | Major | High |
| C-04 | Anomaly at Tc | 2 | Partially Supported | Major | Medium |
| C-05 | Full volume fraction | 2 | Partially Supported | Major | High |
| C-06 | Paramagnetic FC signal | 1 | Supported | — | Medium |
| C-07 | Tc distribution | 1 | Supported | — | Medium |
| C-08 | Cause of the FC signal | 2 | Cannot Evaluate | Minor | High |
| C-09 | Hc2 from stated model | 2 | Contradicted | Minor | High |
| C-10 | Points of Fig. 5b | 1 | Partially Supported | Minor | Medium |
| C-11 | Consistent diamagnetic onset | 1 | Supported | — | High |
| C-12 | Type-II ground state | 2 | Supported | — | Medium |
| C-13 | Reproducible jumps | 2 | Cannot Evaluate | Minor | High |
| C-14 | Weak anomaly interpretation | 3 | Unsupported | Minor | High |
| D-01 | La control | 1 | Cannot Evaluate | Minor | High |
| D-02 | Tc of FCC La | 1 | Contradicted | Minor | Medium |
| D-03 | Hc2 excludes FCC La | 2 | Partially Supported | Major | Medium |
| D-04 | Distinct from hexagonal La | 1 | Supported | — | High |
| D-05 | La anharmonicity | 1 | Supported | — | Medium |
| D-06 | La-sublattice pairing | 3 | Unsupported | Minor | High |
| D-07 | LaO comparison | 1 | Supported | — | Medium |
| D-08 | Why earlier work missed it | 2 | Unsupported | Minor | High |
| E-01 | Earlier partial superconductivity | 1 | Cannot Evaluate | Minor | Low |
| E-02 | Electronic character in earlier theory | 1 | Supported | — | Medium |
| E-03 | Measurements show a semimetal | 2 | Unsupported | Minor | High |
| E-04 | Bulk superconductivity | 2 | Partially Supported | Major | Medium |
| E-05 | First bulk LnN superconductor | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Buzea and K. Robbie, Assembling the puzzle of superconducting elements: a review, Supercond. Sci. Technol. 18, R1 (2005) | full_text | confirmed |
| C-002 | S. Bağcı, H. M. Tütüncü, S. Duman and G. P. Srivastava, Phonons and superconductivity in fcc and dhcp lanthanum, Phys. Rev. B 81, 144507 (2010) | abstract | confirmed |
| C-003 | D. L. Johnson and D. K. Finnemore, Law of corresponding states for fcc and d-hcp La, Phys. Rev. 158, 376 (1967) | abstract | confirmed |
| C-004 | W.-C. Chen, C.-M. Lin, J. Maciejko and C.-C. Chen, LaN structural and topological transitions driven by temperature and pressure, Comput. Mater. Sci. 200, 110779 (2021) | abstract | confirmed |
| C-005 | Z. Deng and E. Kioupakis, Semiconducting character of LaN: magnitude of the bandgap and origin of the electrical conductivity, AIP Advances 11, 065312 (2021) | abstract | confirmed |
| C-006 | C. Stampfl, W. Mannstadt, R. Asahi and A. J. Freeman, Electronic structure and physical properties of early transition metal mononitrides, Phys. Rev. B 63, 155106 (2001) | abstract | confirmed |
| C-007 | Z. Wang et al., 3D unconventional superconductivity in bulk LaO, J. Am. Chem. Soc. 148, 13309 (2026) | abstract | confirmed |
| C-008 | K. Kaminaga, D. Oka, T. Hasegawa and T. Fukumura, Superconductivity of rock-salt structure LaO epitaxial thin film, J. Am. Chem. Soc. 140, 6754 (2018) | abstract | confirmed |
| C-009 | V. A. Somenkov, V. P. Glazkov and M. S. Blanter, Thermal vibrations and α→β polymorphic transformation in lanthanum, Phys. Met. Metallogr. 101, 159 (2006) | abstract | confirmed |
| C-010 | P. Kostić et al., Paramagnetic Meissner effect in Nb, Phys. Rev. B 53, 791 (1996) | abstract | confirmed |
| C-011 | R. Prozorov and V. G. Kogan, Effective demagnetizing factors of diamagnetic samples of various shapes, Phys. Rev. Applied 10, 014030 (2018) | abstract | confirmed |
| C-012 | J. Bardeen, L. N. Cooper and J. R. Schrieffer, Theory of superconductivity, Phys. Rev. 108, 1175 (1957) | abstract | removed |
| C-013 | B. H. Toby, R factors in Rietveld analysis: how good is good enough?, Powder Diffraction 21, 67 (2006) | abstract | confirmed |
| C-014 | G. Vaitheeswaran, V. Kanchana and M. Rajagopalan, Structural phase stability and superconductivity of LaN, Solid State Commun. 124, 97 (2002) | metadata | unverified |
| C-015 | J. J. Veyssie, D. Brochier, A. Nemoz and J. Blanc, Supraconductivité du nitrure de lanthane, Phys. Lett. 14, 261 (1965) | metadata | unverified |
| C-016 | R. A. Young and W. T. Ziegler, Crystal structure of lanthanum nitride, J. Am. Chem. Soc. 74, 5251 (1952) | metadata | unverified |
| C-017 | R. A. Young, The crystal structure and superconductivity of lanthanum nitride, MS thesis, Georgia Institute of Technology (1950) | none | unverified |
| C-018 | A. Hasegawa, Electronic structure of La monopnictides, J. Phys. C 13, 6147 (1980) | abstract | confirmed |
| C-019 | A. Rowberg, S. Mu, M. W. Swift and C. G. Van de Walle, Structural, electronic, and polarization properties of YN and LaN, Phys. Rev. Materials 5, 094602 (2021) | abstract | confirmed |
| C-020 | G. S. Anderson, S. Legvold and F. H. Spedding, Superconductivity of lanthanum and some lanthanum alloys, Phys. Rev. 109, 243 (1958) | abstract | confirmed |
| C-021 | D. C. Johnston, Elaboration of the α-model derived from the BCS theory of superconductivity, arXiv:1304.2275 (2013) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; plot values were digitized from the arXiv PDF.
- Publisher pages for refs 21, 42 and the Georgia Tech thesis could not be opened; most other sources were read as abstracts only.
- The paper's TeX source was downloaded while checking for ancillary files and deleted unread; only the PDF was reviewed.
- Neutron scattering lengths and the statements on critical fields of small or dirty inclusions and on LO–TO screening are recalled and unverified.
