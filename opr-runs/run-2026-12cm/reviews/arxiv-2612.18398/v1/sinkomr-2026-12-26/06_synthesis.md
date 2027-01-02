# Review of "Impact of Mn doping on the structural, transport, and electronic properties of CoSn Kagome semimetal"

| | |
|---|---|
| Paper | arXiv:2612.18398v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports growth, structure, transport, photoemission, absorption and DFT results for Co1−xMnxSn at x = 0.01, 0.05 and 0.08, and concludes that a 7 mW m⁻¹ K⁻² power factor at x = 0.05 is tied to Co and Mn valence states and makes the material promising for thermoelectrics. The structural results and the measured Seebeck curves largely stand. The power factor does not yet: it rests on a resistivity below that of undoped CoSn at 300 K, with no geometry, uncertainty, repeat or control, possibly combined with a Seebeck coefficient from a different crystal. The thermoelectric promise is not shown either, since the reported Seebeck coefficient limits zT to about 0.014. The valence assignments from resonant photoemission and absorption have no reference or fit behind them, and the Co Coulomb energy quoted for x = 0.08 does not follow from the paper's own figure and formula.

**In plain language.** The authors added a little manganese to a cobalt-tin metal and measured how it conducts electricity and turns heat into voltage. One sample looks unusually good, but the measurement behind that needs checking. Even taken at face value, it would be far too weak at insulating heat flow to make a useful thermoelectric. Several explanations offered for the behaviour are not supported by the data shown.

## 2. What the paper establishes

- Single crystals grew by Sn flux with Mn fractions near nominal (A-01, A-02).
- The lattice is larger at x = 0.08 than at x = 0.01, with no sign of a structural transition from 100 to 300 K (A-03, A-05). Temperature-dependent synchrotron diffraction is a sound method for this.
- The Seebeck coefficient is negative and small, and the x = 0.05 crystal measured has a clearly different temperature dependence (B-02, B-05).
- The Sn 3d splitting is as expected (C-04). The DFT model's out-of-plane Mn orbitals move toward EF with Mn content (E-10).
- In narrower form: there is Co/Mn spectral weight near EF in all samples (D-01), and the Co LVV analysis gives a larger U at x = 0.08 (E-01). The quoted U values for x = 0.01 and 0.05 reproduce from Fig. 6.
- Showing the elemental valence-band references and the fitted components makes several points checkable.

## 3. Main problems

### 3.1 Critical

#### I-1: The resistivity anomaly and the 7 mW m⁻¹ K⁻² power factor are not established (B-01, B-03, B-08, B-09)

Fig. 2(a) gives ρ(300 K) of about 13, 4.8 and 17 µΩ cm for x = 0.01, 0.05, 0.08, and 1.8 µΩ cm at 100 K for x = 0.05. Undoped CoSn measured along the same c axis is about 7 µΩ cm at 300 K and about 2 µΩ cm at 100 K, and 2 % Fe substitution raises it to about 25 µΩ cm [C-001, arXiv version]. So the anomaly is at 300 K; at 100 K x = 0.05 is about level with CoSn. A 7 % Ni crystal in the same study also reads below CoSn at 300 K (about 5 µΩ cm), so a drop on substitution is not impossible. A 5 % Mn alloy with 14-26 % β-Sn present in the powder conducting better than the parent is possible only with strong evidence. The paper gives no crystal dimensions, contact geometry, uncertainty, second crystal or x = 0 control, and states that ρ and S samples were prepared separately (p. 4). A geometry error would pass directly into σ and S²σ. The proposed cause, lattice strain, is not shown: x = 0.01 and 0.05 have the same lattice constants within error (Fig. 1(d)), and no local strain is measured. The large σ is also read as a high carrier density without a Hall measurement.

Strongest reply from the paper: S is geometry-independent and the single crystals were flux-free and polished. That secures S, not σ; nothing in the paper secures the cross-section or contact spacing. Resolution: repeat ρ and S on several crystals, including CoSn, with dimensions and residual resistivity.

#### I-2: The thermoelectric promise is not shown (F-02)

With κ_e = LσT, zT ≤ S²/L. For the largest reported |S|, 18.3 µV/K, and L = 2.44×10⁻⁸ V²/K², zT ≤ 0.014 (0.017 if L is 20 % lower), before any lattice thermal conductivity [C-006]. The paper reports no κ and names no application. High power factor alone can matter for active cooling, but one analysis of on-chip cooling asks for more than 50 mW m⁻¹ K⁻² [C-014, abstract]. Resolution: measure κ, or name the application and its required figure of merit.

#### I-3: Valence fluctuation and its link to the power factor are not established (E-04, E-05, F-01, E-06, E-07, E-08)

The 2+ and 3+ labels rest on maxima picked from 3p-3d CIS curves. The energies given one label differ between samples by up to 3.7 eV (Mn2+ 44.8, 46.5, 48.5 eV; Co2+ 58.5, 59, 62 eV). The paper reads this as a shift with x, but Co3+ does not follow it, and no rule, fit, flux normalization or reference is given. The criterion that resonance above the 3p threshold means conduction has no source or derivation. The L-edge spectra look alike at all x, have no reference or multiplet analysis, their surface preparation is not stated, and total electron yield is surface-sensitive. Difference-spectrum intensities are not ion populations. The correlation of these with three power-factor curves therefore has neither end secured. Resolution: reference compounds and multiplet fits, or an independent probe of local moments; then a transport calculation.

### 3.2 Major

#### I-4: Core-level broadening does not identify hybridization, and the valence-band widths differ from the text (C-03, D-04)

No widths are reported. The text describes a non-monotonic trend. Disorder, β-Sn and sputter damage broaden lines too. Of the three fitted valence features said to be narrowest at x = 0.01, only C is in Fig. 5(a); B is narrowest at x = 0.08.

#### I-5: Band assignments from angle-integrated data (D-01, D-08)

A component near EF is present in all samples, but flatness and topology need momentum resolution. Fig. 5(a) draws it near -0.19 eV, not the stated -0.14 eV. The Mn 3d shift is a DFT result; the experimental difference spectra are too noisy to show it.

#### I-6: Coulomb energy values and trend (E-01, E-02)

Applying the paper's formula to the ticks of Fig. 6 gives 3.45, 3.52 and 4.16 eV against the printed 3.47, 3.55 and 3.86 eV. All six x = 0.08 spectra give more than 3.86 eV. The scatter within a sample (0.15-0.36 eV) does not resolve x = 0.01 from 0.05. The absolute value also depends on the choice of ε3d. The wrong x = 0.08 number (E-02) is a Minor correction, since the increase survives it; the unresolved trend between 0.01 and 0.05 (E-01) is the Major point.

#### I-7: Sn flux, surface states and a bulk gap (A-07, D-09, E-09)

β-Sn is 14-26 % of the powder, and its location relative to the measured surfaces and crystals is not shown. Surface-state and bulk-gap readings rest on noisy difference spectra.

## 4. Minor and cosmetic points

- a and c do not both increase from x = 0.01 to 0.05 (A-04); "single hexagonal phase" should mention β-Sn (A-06).
- Rod growth is not tied to strain (A-08); Mn hole doping is nominal (A-09).
- The x = 0.01 power factor sits up to 12 % below S²σ from Fig. 2(a), (c) (B-04). The x = 0.05 range starts at 2.4, not 2.2.
- Hole-carrier, d-d hybridization and flat-DOS readings of S are not shown (B-06, B-11, B-12). The Cu-in-Ag analogy is a much smaller effect in a pure metal (B-07).
- p. 3 says ρ at 100 K increases with x; Fig. 2(a) shows 4.4, 1.8, 9.8 µΩ cm (B-10).
- Cross-study XPS comparisons and the Dirac-point assignment need a same-run CoSn control or ARPES (C-01, C-02, D-02, D-03).
- Figures or spectra needed for C-05, D-06 and B-13 are not available. Peak ratios are heights (D-05). The DFT cell orders Mn in one layer (D-07). Mn pinning and orbital narrowing are not shown (E-03, E-11).
- Reference [12] does not report the Fe-doped series it is cited for; [7] is about van Hove singularities in CsTi3Bi5 (F-03, F-04). Reference [9] is not cited in the text.
- Fig. 11: the arrow said to mark Mn3+ is below the Mn2+ line. p. 9 places satellites in Fig. 3(d); the caption says (c).

## 6. References

- Supports: [6] (for doping; it is also the benchmark against I-1), [4], [30].
- Supports in part: [27], [38], [7], and [12] (FeSn only, for the sentence on Co1−xFexSn).
- Could not access: [1], [2] (abstract only), [28], [29].

A directly relevant work not cited is Huang et al. 2022 on the strong resistivity anisotropy of CoSn [C-004, abstract].

## 7. Methods

Diffraction is solid. Transport lacks geometry, uncertainty, repeats, a control and κ. Photoemission fits lack parameter tables, and angle-integrated data are asked to identify bands. Valence decomposition lacks references and normalization. XAS surface preparation is unstated. DFT settings are reported, but not the magnetic configuration used. No data statement.

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) ρ and S on several crystals of x = 0, 0.01, 0.05, 0.08, same specimens, with dimensions and uncertainties.
2. (Smallest set) κ on the x = 0.05 composition, or a stated application metric.
3. (Smallest set) Reference spectra and multiplet analysis for Co and Mn valence, on clean surfaces.
4. Composition maps of the measured crystals and surfaces.
5. Tabulated Auger positions and fit parameters with uncertainties.
6. ARPES on cleaved crystals; DFT-based transport calculation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: lattice expands with x | established |
| A-05: no structural transition | established |
| B-01: anomalous ρ at x = 0.05 | not established |
| B-02: anomalous S at x = 0.05 | established |
| B-03: power factor 7 mW m⁻¹ K⁻² | not established |
| C-03: broadening shows hybridization | established in part |
| D-01: flat band at −0.14 eV | established in part |
| D-08: Mn 3d states grow and shift | established in part |
| E-01: Co U increases | established in part |
| E-04: valence fluctuation from RPES | not established |
| E-05: XAS confirms 2+/3+ | not established |
| F-01: power factor tracks valence density | not established |
| F-02: promising thermoelectric | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Self-flux growth | 1 | Supported | none | High |
| A-02 | EDS compositions | 1 | Supported | none | Medium |
| A-03 | Lattice expands with x | 1 | Supported | none | High |
| A-04 | Both a and c increase | 1 | Partially Supported | Minor | High |
| A-05 | No structural transition | 1 | Supported | none | Medium |
| A-06 | Single hexagonal phase | 1 | Partially Supported | Minor | High |
| A-07 | Sn flux not inside the crystals | 2 | Unsupported | Major | Medium |
| A-08 | Strain explains rod growth | 2 | Unsupported | Minor | Medium |
| A-09 | Mn hole-dopes the Co site | 2 | Partially Supported | Minor | Medium |
| B-01 | Resistivity anomaly at x = 0.05 | 3 | Unsupported | Critical | Medium |
| B-02 | Seebeck anomaly at x = 0.05 | 2 | Supported | none | Medium |
| B-03 | Power factor of 7 mW/mK2 | 3 | Unsupported | Critical | Medium |
| B-04 | Power-factor ranges | 1 | Partially Supported | Minor | High |
| B-05 | Seebeck values | 1 | Supported | none | High |
| B-06 | Hole-like carriers increase | 2 | Unsupported | Minor | Medium |
| B-07 | Analogy to Cu in Ag | 2 | Partially Supported | Minor | High |
| B-08 | Anomaly due to lattice strain | 2 | Unsupported | Major | Medium |
| B-09 | Large σ means many carriers | 2 | Unsupported | Major | High |
| B-10 | ρ and S at 100 K rise with x | 1 | Contradicted | Minor | High |
| B-11 | Negative S from d-d hybridization | 2 | Unsupported | Minor | High |
| B-12 | DOS nearly flat at EF | 2 | Unsupported | Minor | High |
| B-13 | Comparison with other kagome metals | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Co 2p splitting reduced | 2 | Unsupported | Minor | Medium |
| C-02 | Core levels shift to higher binding energy | 2 | Unsupported | Minor | Medium |
| C-03 | Broadening shows hybridization | 2 | Partially Supported | Major | High |
| C-04 | Sn 3d splitting matches elemental Sn | 1 | Supported | none | Medium |
| C-05 | No native oxide | 1 | Cannot Evaluate | Minor | High |
| D-01 | Flat band persists at -0.14 eV | 2 | Partially Supported | Major | High |
| D-02 | Flat band shifted from parent | 2 | Unsupported | Minor | High |
| D-03 | Dirac point at -0.8 eV | 2 | Unsupported | Minor | High |
| D-04 | Narrower A, B, C at x = 0.01 | 2 | Contradicted | Major | High |
| D-05 | IA/IB shows rising localization | 2 | Partially Supported | Minor | High |
| D-06 | Intensities of B-G increase | 1 | Cannot Evaluate | Minor | High |
| D-07 | DFT supercell represents the doping series | 2 | Partially Supported | Minor | Medium |
| D-08 | Mn 3d states grow and move toward EF | 2 | Partially Supported | Major | Medium |
| D-09 | X/Y ratio shows surface states at x = 0.05 | 3 | Unsupported | Major | High |
| E-01 | Co U increases with x | 2 | Partially Supported | Major | Medium |
| E-02 | U values | 2 | Contradicted | Minor | High |
| E-03 | Mn states pinned at EF | 2 | Unsupported | Minor | Medium |
| E-04 | Valence fluctuation from RPES | 3 | Unsupported | Critical | Medium |
| E-05 | XAS confirms 2+ and 3+ | 3 | Unsupported | Critical | Medium |
| E-06 | Resonance energy decides localization | 3 | Unsupported | Major | High |
| E-07 | Mn2+/Mn3+ balance per composition | 3 | Unsupported | Major | Medium |
| E-08 | Co3+ exceeds Co2+, most at x = 0.05 | 3 | Unsupported | Minor | Medium |
| E-09 | Bulk gap from U controls S | 3 | Unsupported | Major | High |
| E-10 | Out-of-plane Mn orbitals shift in DFT | 1 | Supported | none | Medium |
| E-11 | Orbital DOS narrows: localization | 2 | Unsupported | Minor | Medium |
| F-01 | Power factor tracks valence-state density | 3 | Unsupported | Critical | High |
| F-02 | Promising thermoelectric material | 3 | Unsupported | Critical | High |
| F-03 | Fe-doped CoSn antiferromagnetism citation | 1 | Partially Supported | Cosmetic | Medium |
| F-04 | Pressure tuning citation | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sales et al. 2021, Phys. Rev. Materials 5, 044202 | full_text (arXiv) | confirmed |
| C-002 | Kang et al. 2020, Nat. Commun. 11, 4004 | full_text (arXiv) | confirmed |
| C-003 | Meier et al. 2020, Phys. Rev. B 102, 075148 | full_text (arXiv) | confirmed |
| C-004 | Huang et al. 2022, Phys. Rev. Lett. 128, 096601 | abstract | confirmed |
| C-005 | Sawatzky 1977, Phys. Rev. Lett. 39, 504 | abstract | confirmed |
| C-006 | Snyder and Toberer 2008, Nat. Mater. 7, 105 | full_text (repository copy) | confirmed |
| C-007 | Kim et al. 2014, Sci. Rep. 4, 5450 | full_text | confirmed |
| C-008 | Mehnert-Birk et al. 2026, J. Mater. Chem. A 14, 45040 | full_text | confirmed |
| C-009 | Xie et al. 2021, Commun. Phys. 4, 240 | full_text (arXiv) | confirmed |
| C-011 | Vijay et al. 2023, Appl. Phys. Lett. 122, 233103 | abstract | confirmed |
| C-012 | Xu et al. 2025, J. Phys. Condens. Matter 37, 205501 | abstract | confirmed |
| C-013 | Corps et al. 2015, Chem. Mater. 27, 3946 | abstract | confirmed |
| C-014 | Nimmagadda and Sinha 2020, IEEE Trans. Electron Devices 67, 3716 | abstract | confirmed |
| C-015 | Garmroudi et al. 2025, Phys. Rev. X 15, 021054 | full_text (arXiv) | confirmed |
| C-016 | Borup et al. 2015, Energy Environ. Sci. 8, 423 | abstract | confirmed |
| C-018 | Vijay et al. 2025, J. Phys. Condens. Matter 37, 095502 | none | unverified |
| C-019 | Mangelis et al. 2017, J. Solid State Chem. 251, 204 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S3 were not supplied.
- [1] was not reached and [29] only as a record; [2], [28] read as abstracts. Huang, Sawatzky, Borup and Nimmagadda were read as abstracts.
- Sales et al., Kang et al. and Meier et al. were read as arXiv versions. The CoSn resistivity used in I-1 is stated in the text of the Sales preprint; the 100 K and Fe-doped values are read from its Fig. 10.
- Values from figures were read from rendered images; raw data are not available.
- Cini's paper [37] was not opened.
- Records of references with no DOI tried, and [11], [35], were not confirmed.
