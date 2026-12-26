# Review of "Pulsed Laser Deposition of Ferroelectric SrTiO3 Shells Enables Polarization-Controlled Charge Separation in TiO2 Photoanode"

| | |
|---|---|
| Paper | arXiv:2610.35454v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper deposits SrTiO3 on TiO2 nanorods by pulsed laser deposition and attributes a higher photocurrent to strain-induced ferroelectric polarization in the shell. An Sr-containing shell about 10 nm thick is shown, and the core-shell electrodes give more photocurrent than bare TiO2 at 1.23 V. The ferroelectric explanation is not established. The reported shell spacing is that of unstrained cubic SrTiO3, no polarization is measured, and negative poling raises the current above the unpoled level although the text says it lowers it. The 1.9 mA cm⁻² figure is a value after +10 V poling; unpoled, the 15 min electrode gives 0.74.

**In plain language.** The authors coated tiny titanium dioxide rods with a very thin second oxide to make them better at splitting water with light. The coated rods do produce more current. The paper's explanation, that the coating carries a built-in electric polarization caused by stretching, is not shown by its measurements. Some statements in the text disagree with the paper's own graphs.

## 2. What the paper establishes

- A roughly 10 nm Sr-containing layer can be deposited on the rods without destroying the array morphology (parts of A-01, A-02).
- The absorption edge stays near 3.0 eV (B-01).
- The capacitance data have n-type slope (C-01), and the core-shell electrodes have a much smaller 1/C² slope than bare TiO2.
- At 1.23 V the unpoled core-shell electrodes give 0.62 to 0.84 against 0.35 mA cm⁻² for TiO2 (part of C-04), one electrode each.
- After ±10 V poling the currents are higher, more so for +10 V, and the 15 min electrode is highest (parts of C-05, C-06).
- Dark currents are shown and small, and KPFM histograms are shown and roughly reproduce the quoted photovoltages (0.13 and 0.16 V against 0.12 and 0.16 V) (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Strain and stoichiometry, the stated origin of ferroelectricity, are not shown (A-06, A-07, A-08, A-05, E-01)

Cubic SrTiO3 has a = 3.905 Å [C-004], so d(110) = a/√2 = 2.761 Å. The reported 0.276 nm is that value, not an expansion (A-07). One spacing cannot show a tetragonal distortion, and the marked core and shell (110) fringes in Fig. 1g are not parallel (A-08). The O 1s fit has a second component of about one third of the area (A-05) and cannot by itself count vacancies, while Table 1 gives core-shell donor densities hundreds of times that of TiO2; a 500 °C air-anneal comparison named in the Methods is not reported (A-06). No PFM, hysteresis loop or other polarization measurement is given. Poling response does not exclude vacancy dipoles: an electric field also induces an orientation-dependent, vacancy-related polarization in SrTiO3-x [C-002]. Resolution: cross-section strain mapping, vacancy control by annealing, and PFM.

#### I-2: The poling data do not show control by ferroelectric polarization (C-11, C-09, C-10)

At 1.23 V (unpoled, +p, −p; mA cm⁻²): 7.5 min 0.62, 1.25, 0.86; 15 min 0.74, 1.89, 1.61; 20 min 0.84, 1.34, 1.16. The text states that −p suppresses all samples below their unpoled levels and that +p gives a modest gain; neither matches Fig. 3. Self-polarization is inferred from those two statements. A polarity difference remains (0.18 to 0.39 mA cm⁻²), on single electrodes, without a poled TiO2 control or switching cycles. Resolution: those controls, with PFM.

#### I-3: KPFM does not isolate a polarization field, and no quantitative chain is given (D-03, D-02, E-02, E-08)

KPFM compares two unpoled samples that differ in surface material and doping. The light-induced shifts, 130 and 156 mV, differ by 26 mV (40 mV from the values in the text), on single frames. No polarization state was varied, and band offsets, surface states and doping are not excluded. Strain, polarization and separation efficiency have no measured values, so no quantitative relationship or predictive strategy follows. Resolution: KPFM and PFM on oppositely poled areas, and a sample series with every quantity measured.

### 3.2 Major

#### I-4: The headline photocurrent and volcano are post-poling values (C-05, C-06, C-07)

Unpoled currents at 1.23 V rise monotonically with deposition time and peak at 0.84 mA cm⁻² (20 min). The 1.9 mA cm⁻² value is for the +10 V poled 15 min electrode. It exceeds the hydrothermal 1.43 mA cm⁻² [C-001] only in that state. It also equals, within reading and spectrum error, the 1.86 mA cm⁻² AM 1.5G limit for a 3.0 eV absorber (calculation from [C-009]); no IPCE, mismatch factor, area or replicate is given. A UV-rich lamp is one ordinary explanation. Resolution: state the poling condition in the abstract, and give IPCE-integrated currents with replicates.

#### I-5: Shell coverage, composition and thickness control (A-01, A-02, A-03)

No cation ratio or atomically resolved interface is shown, only one thickness is reported, and the Sr map shows a band on one edge of the rod only, as line-of-sight deposition would give. Resolution: cross-sectional EDX around and along rods, thickness for each deposition time.

#### I-6: Scaling with charge-transfer efficiency (D-04)

Charge-transfer efficiency is never measured and KPFM covers two samples. Only the ordering of two points is shown.

## 4. Minor and cosmetic points

- B-04: the 3.5 eV "shell gap" is a step at 350 nm that bare TiO2 also shows.
- C-02: the 7.5 min donor density (9.068×10¹⁹) disagrees with the Fig. 3a slopes by about tenfold; 9.068×10¹⁸ would fit.
- C-03: Table 1 values give a +0.265 V (anodic) shift, not cathodic.
- C-04, C-08: enhancement and ordering statements do not hold at all potentials or states.
- A-04: Ti 2p and Sr 3d spectra cited but not shown.
- B-02, B-03: absorbance is monotonic only in the UV.
- C-12: transport resistance is not measured.
- D-01: no uncertainty on the photovoltages.
- E-03: the benchmark's pristine current is about 0.78, not 0.7 [C-001].
- E-04: ref [24] is not the authors' own work [C-010].
- E-05: bulk SrTiO3 does not remain cubic on cooling [C-007].
- E-06, E-07, E-09: novelty and extension statements are untested.
- "7 mins" and "7.5 mins" are both used; reference [9] contains part of [10]; Fig. 3b data are cited as Fig. 3a.

## 6. References

Ref [15] matches the best values quoted but implies a slightly different baseline [C-001]. Ref [27] shows strain-induced ferroelectricity in films, not in this geometry [C-005]. Ref [28] supports vacancy-induced polarization and also undercuts the argument that poling excludes it [C-002]. Ref [24] does not support the "previous work" attribution [C-010]. All were read at abstract level only. The 31 records matched on author and year.

## 7. Methods

J-V: dark currents shown; calibration, area and replicates missing. Poling: no control. Structure: TiO2 spacing and morphology sound; shell strain and composition not established. Mott-Schottky: fit parameters absent. KPFM: single frames, no polarization variation. Optics: a discontinuity at 350 nm is read as a gap. No data statement.

## 8. What would settle the open questions

The first three address I-1 and I-2; I-3 also needs item 6 and a sample series with every quantity measured.

1. PFM hysteresis on as-grown and poled shells, with bare TiO2 as control.
2. Strain mapping of the core-shell interface in cross-section.
3. Unpoled, +p, −p, +p cycles on one electrode, plus poled bare TiO2.
4. Air-annealed against as-grown shells, with a vacancy-sensitive probe.
5. IPCE and mismatch-corrected J-V on several electrodes.
6. KPFM on written domains.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: stoichiometric, atomically defined core-shell | established in part |
| A-06: oxygen-stoichiometric shell | not established |
| A-08: tetragonally distorted shell | not established |
| C-05: volcano with 1.9 mA cm⁻² maximum | established in part |
| C-06: 1.9 mA cm⁻² for 15 min | established in part |
| C-07: exceeds hydrothermal benchmark | established in part |
| C-11: governed by ferroelectric polarization | not established |
| D-03: polarization field imaged | not established |
| D-04: field scales with efficiency and current | established in part |
| E-01: strain, not defects | not established |
| E-02: quantitative relationship | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PLD core-shell growth | 2 | Partially Supported | Major | Medium |
| A-02 | Conformal coverage | 2 | Partially Supported | Major | Medium |
| A-03 | Thickness-precise shell | 2 | Unsupported | Major | High |
| A-04 | Ti 2p and Sr 3d energies | 1 | Cannot Evaluate | Minor | High |
| A-05 | O 1s component weights | 2 | Unsupported | Major | Medium |
| A-06 | Oxygen-stoichiometric shell | 2 | Unsupported | Critical | High |
| A-07 | Lattice spacing larger than cubic | 2 | Contradicted | Major | High |
| A-08 | Coherently strained tetragonal shell | 3 | Unsupported | Critical | High |
| B-01 | TiO2 band gap 3.0 eV | 1 | Supported | none | Medium |
| B-04 | SrTiO3 shell band gap 3.5 eV | 1 | Unsupported | Minor | High |
| B-02 | Invariant gap, monotonic absorbance | 1 | Partially Supported | Minor | High |
| B-03 | Origin of enhanced absorption | 2 | Partially Supported | Minor | Medium |
| C-01 | n-type character | 1 | Supported | none | High |
| C-02 | Donor densities | 2 | Partially Supported | Minor | Medium |
| C-03 | Onset shift direction | 2 | Contradicted | Minor | High |
| C-04 | Unpoled enhancement over TiO2 | 1 | Partially Supported | Minor | High |
| C-05 | Volcano in the unpoled state | 2 | Partially Supported | Major | High |
| C-06 | 1.9 mA cm-2 at 1.23 V | 3 | Partially Supported | Major | Medium |
| C-07 | Exceeds hydrothermal benchmark | 2 | Partially Supported | Major | Medium |
| C-08 | Same trend in every poling state | 1 | Contradicted | Minor | High |
| C-09 | Negative poling suppresses below unpoled | 2 | Contradicted | Major | High |
| C-10 | Self-polarization inference | 3 | Unsupported | Major | High |
| C-11 | Photocurrent governed by ferroelectric polarization | 2 | Unsupported | Critical | High |
| C-12 | Turnover from transport resistance | 2 | Unsupported | Minor | High |
| D-01 | SPV values | 2 | Partially Supported | Minor | Medium |
| D-02 | SPV can only be from polarization | 3 | Unsupported | Major | High |
| D-03 | Imaged polarization-induced field | 3 | Unsupported | Critical | High |
| D-04 | Field scales with efficiency and current | 2 | Partially Supported | Major | High |
| E-01 | Strain, not defect dipoles | 3 | Unsupported | Critical | High |
| E-02 | Quantitative relationship | 3 | Unsupported | Critical | High |
| E-03 | Numbers from Wu et al. | 1 | Partially Supported | Minor | Medium |
| E-04 | Growth method as previous work | 1 | Partially Supported | Cosmetic | High |
| E-05 | SrTiO3 incipient ferroelectricity | 1 | Partially Supported | Cosmetic | Medium |
| E-06 | PVD novelty | 2 | Cannot Evaluate | Minor | Low |
| E-07 | First direct visualization | 2 | Unsupported | Minor | High |
| E-08 | Predictive strategy | 3 | Unsupported | Major | High |
| E-09 | Extension to other systems | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., Adv. Mater. 29, 1701432 (2017), doi:10.1002/adma.201701432 | abstract | confirmed |
| C-002 | Assavachin et al., EES Catalysis 3, 1315 (2025), doi:10.1039/d5ey00266d | abstract | corrected |
| C-004 | Du et al., Iso-oriented monolayer α-MoO3(010) films on SrTiO3(001), arXiv:1511.02255 (2015) | abstract | confirmed |
| C-005 | Haeni et al., Nature 430, 758 (2004), doi:10.1038/nature02773 | abstract | confirmed |
| C-006 | Idriss, Surf. Sci. 712, 121894 (2021), doi:10.1016/j.susc.2021.121894 | metadata | unverified |
| C-007 | Pertsev et al., Phys. Rev. B 61, R825 (2000), doi:10.1103/PhysRevB.61.R825 | abstract | confirmed |
| C-008 | Li et al., Phys. Rev. B 73, 184112 (2006), doi:10.1103/PhysRevB.73.184112 | abstract | confirmed |
| C-009 | ASTM G173-03 reference spectra as distributed in pvlib-python 0.16.2, https://pvlib-python.readthedocs.io/en/stable/reference/generated/pvlib.spectrum.get_reference_spectra.html (data and docstring read from the installed package) | full_text | confirmed |
| C-010 | Feng et al., Nano Lett. 8, 3781 (2008), doi:10.1021/nl802096a | abstract | confirmed |
| C-011 | Chen et al. (2019), single-crystal TiO2/SrTiO3 core-shell nanowire arrays, Rare Metals, doi:10.1007/s12598-019-01221-6 | abstract | corrected |
| C-012 | Ho et al., ACS Appl. Mater. Interfaces 15, 44482 (2023), doi:10.1021/acsami.3c07747 | abstract | confirmed |
| C-013 | Vasquez, Surf. Sci. Spectra 1, 129 (1992), doi:10.1116/1.1247683 | abstract | confirmed |
| C-014 | Wilkinson et al., Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 | metadata | corrected |
| C-015 | Wang et al. (ref [12]), Adv. Energy Mater. 9, 1900725 (2019), doi:10.1002/aenm.201900725 | abstract | confirmed |
| C-016 | Wang et al. (ref [14]), Small 18, 2204136 (2022), doi:10.1002/smll.202204136 | abstract | confirmed |
| C-017 | Yu et al. (ref [17]), Nat. Commun. 12, 4594 (2021), doi:10.1038/s41467-021-24882-3 | abstract | confirmed |
| C-018 | Cottier et al. (ref [26]), Appl. Phys. Lett. 107 (2015), doi:10.1063/1.4936608 | abstract | confirmed |
| C-019 | Melitz et al. (ref [29]), Surf. Sci. Rep. 66, 1 (2011), doi:10.1016/j.surfrep.2010.10.001 | metadata | unverified |
| C-020 | Zahmatkeshsaredorahi et al. (ref [30]), Nat. Rev. Methods Primers 5, 53 (2025), doi:10.1038/s43586-025-00424-9 | metadata | unverified |
| C-021 | Xie et al. (ref [31]), Nano Energy 31, 28 (2017), doi:10.1016/j.nanoen.2016.10.048 | metadata | unverified |
| C-022 | Sivula and van de Krol (ref [4]), Nat. Rev. Mater. 1, 15010 (2016), doi:10.1038/natrevmats.2015.10 | metadata | unverified |

## Appendix C: Limits of this review

- Publisher and repository hosts were blocked, so every paper source was read as an abstract (from open bibliographic indexes or arXiv) or only at record level. Wu et al.'s full text, and so the poling state of its 1.43 mA cm⁻², was not read.
- The paper's background references were checked at record level only. Sources left unverified: C-006 (title only; used in A-05 and Methods as a pointer), C-019 to C-022 (records only). No verdict rests on them.
- Curve values were digitized from the PDF figures (about ±0.02 mA cm⁻²); the raw data are not available.
- XPS component fractions are estimates from the figure.
- No supplementary material was available; the text refers once to Supporting Information for PLD parameters.
- The novelty search was limited.
