# Review of "A Solid-Solid Phase Transition Reverses Carrier Selectivity in the Molecular Crystal Electrolyte (Adpn)2LiI"

| | |
|---|---|
| Paper | arXiv:2611.35418, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that (Adpn)2LiI changes near 75 °C from an orthorhombic to a tetragonal crystal, conducts better above the transition, can be held in that state at room temperature with 5 % (Adpn)2LiPF6, and switches from anion to cation conduction. The transition and the higher-temperature cell are well supported by diffraction, calorimetry and Raman, and the conductivity plots show a clear break. The reversal of carrier selectivity, the headline of the title, is not established: it rests on one polarisation value at 85 °C obtained with an unstated voltage from small differences between large interfacial terms, and the paper's own hopping barriers for Li+ and I- are equal. The two diffusion coefficients in the abstract have no data or temperatures.

**In plain language.** The material does change its crystal structure when heated, and it then carries current better. Whether the current is then carried mostly by lithium has not been shown. That is the result that would matter most for a battery.

## 2. What the paper establishes

- A reversible solid-solid transition near 75 °C on heating, with a rate-dependent return on cooling (A-10, B-06).
- Low- and high-temperature cells consistent with powder diffraction at 100 K and 373 K (A-01, A-02), with a 5.2 Å repeat along the high-temperature channels (A-05), and a Raman doublet that becomes one band (A-07).
- Arrhenius branches with activation energies near 35 and 24 kJ/mol for the 2:1 sample, reproduced on heating and cooling (B-03).
- A change in the 7Li line shape at the transition, with broad and narrow components (C-02, C-06).
- Computed hopping barriers of 0.43 and 0.42 eV in the high-temperature crystal (D-01), and, within a model, much faster diffusion in adiponitrile-rich boundaries than in grains (D-05). The machine-learned potential was tested against held-out density-functional data, and the SI states the main limits of the path and boundary models.
- The 2:1 crystal as mainly an anion conductor below the transition, as reported earlier by the same group (B-16).

## 3. Main problems

### 3.1 Critical

#### I-1: The transference number and the reversal of selectivity are not established (B-10, B-12)

Eq. 3 gives t+ = Is(ΔV - I0 R0) / [I0(ΔV - Is Rs)]. The polarisation voltage ΔV is not stated. Values read from the current traces and impedance insets of Fig. S3 (about ± 5 %; arc readings ± a few kΩ):

| T | I0, µA | Is, µA | R0, kΩ | Rs, kΩ | Is·Rs, mV | t+ at ΔV = 50 mV | at 60 mV | at 100 mV |
|---|---|---|---|---|---|---|---|---|
| 25 °C | 1.13 | 0.33 | 38-41 | 92-95 | 30-31 | 0.05-0.11 | 0.13-0.17 | 0.23-0.24 |
| 65 °C | 1.51 | 0.44 | 27-30 | 80-84 | 35-37 | 0.09-0.21 | 0.17-0.24 | 0.25-0.27 |
| 85 °C | 2.52 | 0.93 | 11-13 | 42-44.5 | 39-41 | 0.58-0.95 | 0.48-0.64 | 0.41-0.46 |

The formula has no physical value for ΔV below about 41 mV at 85 °C. A ΔV of about 53 mV reproduces the reported 0.12, 0.17 and 0.66, and the initial currents at 25 and 65 °C are consistent with a voltage of that size, so the arithmetic can be followed. The weakness is at 85 °C. The current ratio Is/I0 barely moves (0.29, 0.29, 0.37), so most of the rise to 0.66 comes from the resistance correction, where the denominator is then only about 12 mV and small errors in Rs or I0 matter greatly. The initial current (2.5 µA) is also well below what 53 mV across 13 kΩ would drive (about 4 µA). If part of the early decay was missed and 4 µA is used, the same formula gives about 0.15 or less. The group's earlier study of this crystal states 0.1 V [C-001]; the initial currents here suggest a lower voltage was used, but it is not stated. A small ratio of electrolyte to interfacial resistance is a known source of large errors in such measurements [C-005]. No replicate or uncertainty is given.

The other lines of evidence do not replace it. The CV traces show stripping only in the high-temperature state but give no fraction (B-15). The computed barriers are equal (D-01). The paper's boundary model gives t+ of about 0.55 already at 300 K, where 0.12 is reported.

![Current traces and impedance insets used for the transference numbers](figures/figS3_polarization.png)

*Compare the interfacial arcs (10-95 kΩ, growing 2-3.5 times during polarisation) with the initial and final currents. From Fig. S3 of Paul et al., arXiv:2611.35418v1; cropped and resized, reproduced for comment.*

**What would resolve it.** Polarisation at a stated ΔV of 10 mV or less with fitted spectra on several cells, and an independent method (7Li and 127I diffusion, electrophoretic NMR or a transference cell) on each side of the transition.

#### I-2: The diffusion coefficients in the abstract have no supporting data (C-01)

5.15 × 10^-11 and 8.1 × 10^-11 m^2/s appear without figure, table, uncertainty or temperature. SI 1.3 says the diffusion runs were made at 10 °C, far from the transition. The rise cannot be attributed to the transition. A D(T) plot with attenuation curves would resolve it.

### 3.2 Major

#### I-3: The order-of-magnitude conductivity and the trapped phase rest on a doped, quenched sample (B-02, B-08, B-09)

For undoped 2:1, Fig. 3a gives a step of about 1.6 at 80 °C and an extrapolated factor of about 3 at 25 °C. The abstract's 3.5 × 10^-4 S/cm comes from the 5 % LiPF6 sample after melting and quenching (Fig. 3c), which decays between 90 and 170 minutes. No diffraction shows that the pellet holds the high-temperature crystal, and no undoped quench is shown. A supercooled or disordered fraction would decay in a similar way. The conclusion that this is a route to practical electrolytes goes beyond a state lasting under three hours.

#### I-4: The low-temperature phase does have a Li+ channel (A-03, A-04)

The introduction says the LT structure precludes well-defined Li+ channels, and the abstract says Li+ is blocked by anions. The paper's Sec. 2.1 and Fig. 1g describe a Li+ channel along b with 6.2 Å spacing, and the earlier study calls it a perfect linear Li+ channel [C-001]. The rows interrupted by I- run along a. The change at the transition is better described as a shorter spacing and lower computed barrier than as opening a blocked path.

#### I-5: Where the extra conduction happens is not determined (B-04, C-07, C-04, D-06)

The text attributes the jump to shorter Li-Li distance in the crystal, while Sec. 2.4 and 2.7 place the main effect and 70-90 % of the conductance in grain boundaries. The integrals behind "no increase in boundary Li+" (Fig. S5d) are not in the paper. The boundary share is an extrapolation of a model of the low-temperature grain at 300 K; no high-temperature grain was simulated, although the text applies it to both phases. Grain-size-dependent or single-crystal conductivity across the transition would separate the two.

#### I-6: CV and computation support less than stated (B-15, D-03)

The low-temperature CV trace shows one weak reduction near 1.7 V and no identified iodide couple; the earlier study tentatively assigned a similar feature to adiponitrile reduction [C-001]. CV conditions are not given. The computed barriers support a lower Li+ barrier and, against the earlier low-temperature values, a move from strong anion preference toward parity (t+ about 0.42 with equal prefactors), not a cation majority.

## 4. Minor and cosmetic points

- Conductivities on p. 8 (4.2 and 9.6 × 10^-3 S/cm) are ten times the Fig. 3a values (B-01).
- The 75 °C heating peak is endothermic, not exothermic; the cooling peak is exothermic (A-09).
- Fig. 2d shows high-temperature reflections at 333 K but not 313 K, against "down to approximately 40 °C" (A-12); the 298-313 K patterns differ in intensities from the low-temperature simulation (A-06).
- A lower Raman frequency does not show better geometric regularity (A-08).
- Transition enthalpy per composition is not given (A-11).
- Excess-Adpn selectivity above the transition was not measured (B-05); "no change" in the LT tLi+ has no error bar (B-11); the resistance arcs in S3d are interfacial (B-14).
- The LiBH4 comparisons (B-07, E-03) and the SN:LiPF6 comparison (B-13) could not be checked.
- T2 rises about 50 % below the transition, so it is not nearly constant (C-05); T1 temperatures differ from the methods (C-03).
- Barriers for LT and HT come from different set-ups (D-02); bulk MD without vacancies cannot assign NMR diffusion (D-04).
- Endpoint atom mapping is not stated for the transformation path (D-07); the rod path is unconverged (D-08) and does not probe growth along c (D-09).
- Li7Zn0.5SiS6 goes from tetragonal to cubic, not monoclinic to tetragonal (E-02) [C-003]. Novelty in E-01 was not established either way.
- Abstract 0.10/0.65 against Fig. 3b 0.12/0.66; Fig. S5a is labelled 2:1 but described as 3:1; the SI refers to "Figure 5a-f" where S7-S9 seem meant.

## 6. References

The group's earlier study [C-001] supports the anion conduction and LT barrier statements and contradicts the no-channel sentence. The grain-boundary letter [C-002] supports the picture for the LiPF6 analogue only. Leube et al. [C-003] report different symmetries from those quoted. The LiBH4 papers and the SN:LiPF6 paper were not read.

## 7. Methods

Structure and thermal analysis use independent techniques that agree on a reversible transition; refinement data are absent. Conductivity sweeps are consistent but lack spectra, geometry and repeats. The transference measurement is the weakest link. NMR data behind two statements are missing. The computation is documented in the SI with held-out tests of the potential and stated limits, but compares barriers across set-ups and has no high-temperature grain.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Stated-ΔV, replicated transference measurements plus an independent ion-specific method above and below the transition.
2. PFG D(T) for 7Li (and 127I) with attenuation curves.

Then: PXRD with EIS on the quenched doped pellet and an undoped control; conductivity against grain size; Fig. S5d and T1 curves; CIF and refinement statistics; matched LT and HT NEB.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: HT tetragonal P4/n cell | established |
| A-04: LT orthorhombic with blocked Li+ | established in part |
| A-05: Shorter HT Li+ spacing in unblocked channels | established |
| B-02: Order-of-magnitude higher conductivity | established in part |
| B-08: HT phase trapped with 5 % LiPF6 | established in part |
| B-10: tLi+ 0.10 to 0.65 | not established |
| B-12: Anion to cation reversal | not established |
| C-01: Li+ diffusion coefficient rise | not established |
| D-03: Computation and NMR confirm lower barrier, higher cation transference | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LT unit cell | 1 | Supported |  | High |
| A-02 | HT tetragonal cell | 2 | Supported |  | Medium |
| A-03 | No Li+ channels in LT | 1 | Contradicted | Major | High |
| A-04 | LT blocked channels | 1 | Partially Supported | Major | High |
| A-05 | Shorter HT spacing | 1 | Supported |  | High |
| A-06 | PXRD confirms identity | 1 | Partially Supported | Minor | Medium |
| A-07 | Raman uniformity | 1 | Supported |  | Medium |
| A-08 | Red shift meaning | 2 | Unsupported | Minor | Medium |
| A-09 | Sign of the DSC peak | 1 | Contradicted | Minor | High |
| A-10 | Rate-dependent reverse transition | 1 | Supported |  | High |
| A-11 | Enthalpy independent of ratio | 1 | Cannot Evaluate | Minor | High |
| A-12 | HT persistence in PXRD | 1 | Contradicted | Minor | Medium |
| B-01 | Conductivity values in the text | 1 | Contradicted | Minor | High |
| B-02 | Order-of-magnitude higher conductivity | 2 | Partially Supported | Major | Medium |
| B-03 | Activation energy drop | 1 | Supported |  | Medium |
| B-04 | Cause of the jump | 2 | Partially Supported | Major | Medium |
| B-05 | Excess Adpn lowers Ea | 2 | Unsupported | Minor | Medium |
| B-06 | Supercooling on cooling | 1 | Supported |  | High |
| B-07 | HT conductivity equals LiBH4 | 1 | Cannot Evaluate | Minor | Low |
| B-08 | Kinetic trapping by LiPF6 | 2 | Partially Supported | Major | Medium |
| B-09 | Practical pathway | 2 | Unsupported | Major | High |
| B-10 | tLi+ 0.10 to 0.65 | 3 | Unsupported | Critical | Medium |
| B-11 | LT values unchanged | 1 | Partially Supported | Minor | Medium |
| B-12 | Carrier selectivity reverses | 3 | Unsupported | Critical | Medium |
| B-13 | Higher than SN:LiPF6 | 2 | Cannot Evaluate | Minor | Low |
| B-14 | Interfacial resistance | 2 | Unsupported | Minor | Medium |
| B-15 | CV redox change | 2 | Partially Supported | Major | Medium |
| B-16 | Earlier anion conduction | 1 | Supported |  | High |
| C-01 | PFG diffusion coefficients | 2 | Unsupported | Critical | High |
| C-02 | Static line shape change | 2 | Supported |  | Medium |
| C-03 | T1 shortening | 1 | Cannot Evaluate | Minor | High |
| C-04 | Grain-boundary population and jump rate | 2 | Cannot Evaluate | Major | High |
| C-05 | T2 behaviour | 1 | Partially Supported | Minor | High |
| C-06 | Static and mobile environments | 1 | Supported |  | Medium |
| C-07 | NMR places the effect in boundaries | 2 | Partially Supported | Major | Medium |
| D-01 | HT hopping barriers | 2 | Supported |  | Medium |
| D-02 | Why the HT Li+ barrier is lower | 2 | Partially Supported | Minor | Medium |
| D-03 | Computation and NMR confirm cation selectivity | 2 | Partially Supported | Major | Medium |
| D-04 | Bulk MD and NMR diffusion | 2 | Unsupported | Minor | Medium |
| D-05 | Boundary ions diffuse faster | 2 | Supported |  | Medium |
| D-06 | Boundaries carry most conductance | 2 | Partially Supported | Major | Medium |
| D-07 | NEB reproduces the glide | 2 | Partially Supported | Minor | Medium |
| D-08 | Rod-by-rod favoured | 2 | Partially Supported | Minor | Medium |
| D-09 | Growth along c | 2 | Unsupported | Minor | High |
| E-01 | Unexplored in this class | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Argyrodite example | 1 | Contradicted | Minor | High |
| E-03 | LiBH4 example | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Paul et al., doi:10.1039/D5MH00900F | full_text | confirmed |
| C-002 | Paul et al., doi:10.1021/acsmaterialslett.5c01267 | full_text | confirmed |
| C-003 | Leube et al., doi:10.1021/acs.chemmater.2c00320 | full_text | confirmed |
| C-004 | Evans et al., doi:10.1016/0032-3861(87)90394-6 | metadata | unverified |
| C-005 | Lehnert et al., arXiv:2401.09173 | full_text | confirmed |
| C-006 | Matsuo et al., doi:10.1063/1.2817934 | metadata | unverified |
| C-007 | Paul et al., doi:10.1002/aenm.202503433 | metadata | unverified |
| C-008 | Stejskal et al., doi:10.1063/1.1695690 | metadata | unverified |
| C-009 | Henkelman et al., doi:10.1063/1.1329672 | metadata | unverified |

## Appendix C: Limits of this review

- Not reached: LiBH4 papers, the SN:LiPF6 paper, the original polarisation-method paper; publisher and some repository hosts refused access.
- Read only as repository or preprint copies: the earlier (Adpn)2LiI study (accepted manuscript) and the grain-boundary letter (arXiv).
- Missing from the paper: Fig. S5d, supplementary movie 2 and the CIF.
- Values read from plots carry reading error; the Fig. S3 insets are low resolution. ΔV is unknown, so the t+ recalculation is a sweep and not a correction.
- No raw data or code were available. Calculations were not rerun. No person has checked this review.
