# Review of "Square Net TaSiAs Nanowires with Topological Surface Conduction and Linear Magnetoresistance"

| | |
|---|---|
| Paper | arXiv:2607.24244v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports vapour-transport growth of TaSiAs nanowires and belts with a silica shell, their structure, four-probe resistivity, magnetoresistance to 14 T and band calculations. The growth and structural results are well supported, and linear magnetoresistance up to 14 T is seen in two wires. The two statements in the title about mechanism are not established: no measurement isolates a surface channel or tests coherence or topology, the resistivity does not vary monotonically with size, and the argument that excludes other origins of the linear magnetoresistance uses crossover fields (0.14 and 0.34 T) that the paper's own log-log plot contradicts (about 1.75 T).

**In plain language.** The authors made very thin crystals of a new form of the compound TaSiAs, and the pictures of their atomic structure are convincing. The wires conduct electricity and their resistance rises steadily with magnetic field. The paper says this happens because current flows on the surface in a special protected way, but the experiments shown cannot tell that apart from more ordinary causes.

## 2. What the paper establishes

- Single-crystal TaSiAs nanowires with an amorphous SiO2 shell, growth axis in the silicon square-net plane, sharp interface (A-01, A-02, A-03, A-04). Polycrystalline belts (A-05). A silicon-powder source gives mostly TaSi2 (A-09).
- Metallic resistivity with the reported values (C-01), a belt less resistive than most wires at 2 K (C-05), no superconducting transition down to about 2 K (C-12).
- Linear, non-saturating transverse magnetoresistance above a few tesla in the thin wires, replicated on a second wire and in a two-terminal geometry (D-01); faster-than-linear field dependence at 300 K (D-04).
- Abrikosov's quantum-limit mechanism is reasonably excluded (D-06).
- Calculated spin-orbit gaps, crossings at X and R, a Γ-Z crossing that survives spin-orbit coupling on a four-fold axis, and (001) surface bands at the Fermi level (B-02, B-03, B-04, B-06).

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence isolates topological or coherent surface transport (C-08, C-04, C-07, C-09, C-10)

The title, abstract and conclusions infer a protected surface channel from three things. First, low resistivity relative to other compounds. Second, a size trend: at 2 K the 75-90 nm wires have 49-54 µΩ cm, the 125 nm wire 10, the 620 nm wire 74, and the 255 nm belt 25 (Fig. 4d,e), so conductivity does not follow surface-to-volume ratio. Third, linear magnetoresistance (I-2). There is one device per size, no uncertainty on resistivity or geometry, and no length dependence, quantum oscillation, Aharonov-Bohm, weak antilocalization, angle-dependent or gating measurement. Surface-dominant transport in NbAs wires was argued with a size series, quantum oscillations and calculations [C-009].

"Quasi-ballistic" is also not shown. Reviewer estimate, assuming one isotropic band: l = ħk_F/(n e² ρ); with n = 1e27 m^-3 (order of the analogue compounds) and ρ = 49 µΩ cm, l ≈ 26 nm. With the paper's own n = 1.7e24 m^-3, l would be about 1.8 µm, but that density rests on the disputed crossover field (I-2).

The (001) slab bands (Fig. 3e) show states at the Fermi level, not that they are topological or carry the current. Grain-boundary enhancement rests on a single belt, while the other belt is the most resistive sample.

**What would resolve it.** Conductance against perimeter/area on many wires with measured cross-sections and lengths; angle-dependent magnetoresistance and quantum oscillations; bulk TaSiAs as a control.

#### I-2: The linear magnetoresistance is not shown to come from surface states (D-08, D-07, D-03)

![Fig. 5c and 5d](figures/fig5cd.png)

*What to look at. Left: the data are quadratic (slope 2) from 0.3 to about 1.6 T and the arrow marking B_c is near 1.75 T. Right: the crossover fields plotted as 0.14 to 0.34 T. From Fig. 5c,d of Roy et al., arXiv:2607.24244v1; CC BY 4.0; cropped and placed side by side.*

The paper takes the mean mobility as 1/B_c, gets 7.1 and 2.9 m²/Vs and carrier densities 1.7e24 and 3.8e24 m^-3, calls a more than two-fold rise implausible for a metal, and so rejects a disorder origin. With B_c of 1.4 and 2.2 T (the plotted numbers read as log10 of tesla, which matches Fig. 5c; the axis says tesla) the same relations give 1.8e25 and 2.4e25 m^-3, a factor of about 1.3 (calculation: n = 1/(ρeμ), ρ = 49 and 58 µΩ cm). The conversion also assumes one band, although several cross the Fermi level, and takes 1/B_c as the mean mobility, which holds only for weak disorder [C-006]. The two other criteria do not discriminate: surface-state linear magnetoresistance persists to room temperature in Bi2Se3 ribbons [C-007], and the polycrystalline belt shows a larger magnetoresistance (about 50 %) than the wire (23 %), though not linear.

**What would resolve it.** Corrected crossover fits at each temperature, Hall measurements, and rotation of the field, which is how two-dimensional origin was shown in [C-007].

### 3.2 Major

#### I-3: "4 to 11 times lower" is the best wire against other compounds (C-03)

The five thin wires give about 3.1-4.1 against NbSiAs, 3.5-4.6 against NbSiSb and 8.3-10.9 against NbGeSb. The NbSiSb preprint reads about 500 µΩ cm, not 460, and about 60 µΩ cm at low temperature, close to four of the thin wires [C-001]. The NbSiAs value could not be checked. State the range per compound and measure bulk TaSiAs.

#### I-4: Fermi-liquid attribution (C-06)

An exponent near 2 over 10-100 K also results from electron-phonon scattering: a Bloch-Grüneisen curve fitted the same way gives n = 1.9-2.2 for Θ = 250-300 K (reviewer calculation; Θ unknown). The cited source for the interband mechanism [45] studies a single-pocket metal and says interband scattering is absent there [C-003].

#### I-5: Ambient stability is not measured (A-07)

The abstract and conclusions report "remarkable ambient stability". The SiO2 shell is shown, but no ageing series, exposure time or repeat measurement on TaSiAs is.

#### I-6: Reach of the wide linear band (B-01)

A single band linear over 4 eV cannot be followed in Fig. 3c once spin-orbit coupling is included; without it (Fig. 3b) a nearly straight branch can. Mark the band and give its deviation from linearity.

## 4. Minor and cosmetic points

- B-07: no transport calculation stands behind "predicting transport features"; say the bands are compatible with the results.
- E-01: no device property is tested for the named applications, and thin-wire resistivity of 100-130 µΩ cm is about 10-13 times that reported for NbAs wires [C-009].
- C-09: the electron-phonon argument rests on slopes of single samples.
- B-04: give the irreducible representations of the Γ-Z bands.
- D-02: the flat derivative down to B = 0 (Figs. 5a inset, S23b) conflicts with quadratic low-field data; the ordinate has no numbers.
- C-02: "seven times" at 2 K is due to one wire.
- D-05, D-09: MR curves for the 125 and 620 nm wires are not shown; the room-temperature mechanism change is untested.
- A-06, A-08, E-03: growth statements are hypotheses; an ordered compound has essentially no mixing entropy.
- B-05: density of states does not fix the transport channel.
- C-11: p. 13 cites a documented bulk analogue; p. 14 says bulk data are unavailable.
- Cosmetic: source temperature about 600 °C (Fig. 1c) against 550 °C (Methods); product fractions 80/20 (p. 10) against 77/23 (Fig. S15); p. 13 writes ρ2K = 311 µΩ cm where 300 K is meant; Fig. 4h axis reads "Squae-net"; no nanowire Raman spectrum although the text describes single-wire Raman for phase checks.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[45] does not support the interband attribution. [65] and [66] give 1/μ as the crossover only for weak disorder. [10] supports the NbGeSb number, and the NbSiSb number only approximately. [60] supports surface linear magnetoresistance but also undercuts the room-temperature criterion. [43] (resistivity value) and [33] could not be read. [10], [45], [58], [60], [65], [26], [42], [49], [52], [3], [28], [69] were read as preprints.

## 7. Methods

Structural work is sound: diffraction, lattice imaging and layer-resolved EDS agree. Transport lacks geometry uncertainties and replicates across sizes. Magnetotransport lacks Hall and angle data. The calculations omit their settings and cover only the (001) surface. Data are available on request only.

## 8. What would settle the open questions

The first three would resolve the Critical findings.

1. Refit the crossover at all temperatures and publish the raw magnetoresistance.
2. Rotate the field; look for quantum oscillations; measure Hall resistance.
3. Size series with several devices each, measured cross-sections and lengths.
4. Bulk TaSiAs transport as control.
5. Ageing test; (101) slab.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single-crystal core-shell nanowires | established |
| A-03: square net along the wire axis | established |
| B-01: linear band over at least 4 eV | established in part |
| B-04: C4-protected Dirac cone | established |
| C-03: 4 to 11 times lower resistivity | established in part |
| C-08: topological coherent surface transport | not established |
| D-01: non-saturating linear magnetoresistance | established |
| D-08: linear MR from surface states | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-crystal core-shell nanowires | 2 | Supported | none | High |
| A-02 | Amorphous silica shell | 1 | Supported | none | High |
| A-03 | Square net along the wire axis | 2 | Supported | none | High |
| A-04 | Sharp interface and crystalline surface | 1 | Supported | none | Medium |
| A-05 | Nanobelts are polycrystalline | 1 | Supported | none | High |
| A-06 | Conversion growth route | 2 | Partially Supported | Minor | Medium |
| A-07 | Ambient stability | 2 | Unsupported | Major | High |
| A-08 | Catalyst-free vapour-solid growth | 1 | Partially Supported | Minor | Medium |
| A-09 | Role of the Si source | 1 | Supported | none | Medium |
| B-01 | Wide linear band | 2 | Partially Supported | Major | Medium |
| B-02 | SOC gaps | 1 | Supported | none | Medium |
| B-03 | Nonsymmorphic crossings | 1 | Supported | none | Medium |
| B-04 | C4-protected Dirac cone | 2 | Supported | none | Medium |
| B-05 | Orbital character and transport channel | 2 | Unsupported | Minor | Medium |
| B-06 | Surface states on (001) | 2 | Supported | none | Medium |
| B-07 | Calculations predict the transport | 2 | Unsupported | Minor | High |
| C-01 | Metallic resistivity values | 1 | Supported | none | Medium |
| C-02 | Thin wires versus the thick wire | 1 | Partially Supported | Minor | High |
| C-03 | 4 to 11 times below bulk analogues | 2 | Partially Supported | Major | Medium |
| C-04 | Resistivity against cross-section | 2 | Partially Supported | Major | High |
| C-05 | Belt at low temperature | 1 | Supported | none | High |
| C-06 | Fermi-liquid behaviour | 2 | Unsupported | Major | High |
| C-07 | Gapless surface states in the devices | 3 | Partially Supported | Major | Medium |
| C-08 | Topological coherent surface transport | 3 | Unsupported | Critical | High |
| C-09 | Low phonon scattering from surface transport | 3 | Unsupported | Minor | Medium |
| C-10 | Grain boundaries harmless or helpful | 3 | Unsupported | Major | Medium |
| C-11 | Agreement with bulk TaSiAs behaviour | 1 | Cannot Evaluate | Minor | Low |
| C-12 | No superconductivity | 1 | Supported | none | Medium |
| D-01 | Non-saturating linear MR | 2 | Supported | none | High |
| D-02 | Constant derivative | 1 | Contradicted | Minor | High |
| D-03 | Crossover field values | 2 | Contradicted | Major | High |
| D-04 | Super-linear MR at room temperature | 1 | Supported | none | Medium |
| D-05 | Exponent rises with diameter | 2 | Partially Supported | Minor | Medium |
| D-06 | Not Abrikosov quantum linear MR | 2 | Supported | none | Medium |
| D-07 | Not disorder-induced MR | 3 | Unsupported | Major | High |
| D-08 | Linear MR from surface states | 3 | Unsupported | Critical | High |
| D-09 | Room-temperature change of mechanism | 2 | Unsupported | Minor | Medium |
| E-01 | Application potential | 2 | Unsupported | Minor | High |
| E-02 | First square-net nanowires | 2 | Supported | none | Low |
| E-03 | Entropy-favoured conversion | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Guo et al. (arXiv:2007.15437) | full_text | confirmed |
| C-002 | G. Ryu et al. (doi:10.1209/0295-5075/99/27002) | abstract | unverified |
| C-003 | J. Wang et al. (doi:10.1038/s41467-020-17692-6) | full_text | confirmed |
| C-004 | L. M. Schoop et al. (doi:10.1038/ncomms11696) | full_text | confirmed |
| C-005 | A. Narayanan et al. (doi:10.1103/PhysRevLett.114.117201) | full_text | corrected |
| C-006 | M. M. Parish and P. B. Littlewood (doi:10.1038/nature02073) | full_text | confirmed |
| C-007 | H. Tang et al. (doi:10.1021/nn2024607) | full_text | confirmed |
| C-008 | N. V. Kozlova et al. (doi:10.1038/ncomms2106) | full_text | confirmed |
| C-009 | Y. Cheon et al. (arXiv:2503.04621) | full_text | confirmed |
| C-010 | N. A. Lanzillo et al. (doi:10.1103/PhysRevApplied.18.034053) | full_text | confirmed |
| C-011 | M. Z. Hasan and C. L. Kane (doi:10.1103/RevModPhys.82.3045) | full_text | confirmed |
| C-012 | M. Neupane et al. (doi:10.1038/ncomms4786) | full_text | confirmed |
| C-013 | B. Bhattacharyya et al. (doi:10.1088/1361-648X/29/7/07LT01) | full_text | confirmed |
| C-014 | A. Roy et al. (doi:10.1002/adma.202418279) | full_text | confirmed |
| C-015 | F. Hulliger (doi:10.1016/0022-5088(73)90150-1) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values read from figures carry reading uncertainties of a few percent.
- Ref. 43 read as abstract only (its resistivity value is taken from the paper, unchecked), ref. 33 not opened; most other sources read as preprints and by targeted passages, not cover to cover.
- The temperature of Fig. 5c is not stated; the comparison with B_c assumes it is one of the temperatures of Fig. 5d.
- Background references without identifiers were not checked.
- The novelty statement (E-02) rests on one web search.
- The mean-free-path, quantum-limit and Bloch-Grüneisen numbers are reviewer estimates with the stated assumptions.
