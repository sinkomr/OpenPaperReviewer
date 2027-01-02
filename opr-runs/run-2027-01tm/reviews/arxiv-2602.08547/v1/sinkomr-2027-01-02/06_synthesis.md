# Review of "Pressure induced electronic band evolution and observation of superconductivity in the Dirac semimetal ZrTe5"

| | |
|---|---|
| Paper | arXiv:2602.08547v1 |
| Notices on the paper | none found. A journal version is listed: Phys. Rev. B 113, 195113 (2026), https://doi.org/10.1103/9td2-1lry ; it was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures resistivity, magnetoresistance (MR) and Hall resistivity of ZrTe5 crystals from 1 to 8 GPa, fits the Hall data with a two-carrier model and compares with density-functional calculations. The main trends with pressure stand: the resistivity peak rises, falls and vanishes by 6 GPa, the MR reaches about 1340% at 6 GPa, and the Hall resistivity turns positive there. The quantitative carrier analysis does not stand as presented: the fitted densities and mobilities do not reproduce the zero-field resistivity or, at 1-5 GPa, the MR of the same samples. Superconductivity at 8 GPa rests on one resistance drop without zero resistance, and the field sweeps at 8 GPa and 1.5 K show none of the response such a transition should give.

**In plain language.** The paper describes squeezing a crystal and watching how electricity flows through it. The broad changes with pressure are clearly seen. The numbers extracted for how many charges carry the current do not fit the paper's own measurements. The claim that the crystal becomes a superconductor needs more tests.

## 2. What the paper establishes

- The pressure dependence of the resistivity peak and its disappearance by 6 GPa (A-01), metallic behaviour above it (A-05) and the roughly ninefold drop of low-temperature resistivity at 6 GPa (A-04). The peak behaviour agrees with an independent study [C-001].
- A sharp MR maximum of about 1340% at 8 T at 6 GPa (B-03), near-power-law MR at low pressure (B-01) and strong suppression against ambient pressure (B-06).
- A positive Hall resistivity at 6 and 7 GPa (C-03).
- In the calculated ambient-type structure, a gap at 1-3 GPa, a rising density of states at the Fermi level and hole bands crossing it from 4 GPa (E-04, E-05, E-06).
- Method points done well: a low-temperature pressure gauge, a pressure medium whose use in this range has independent support (F-04), symmetrisation shown with raw data at one pressure, and reused data marked.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Superconductivity at 8 GPa is not demonstrated (A-07)

The Fig. 2 inset shows a drop starting near 1.95 K that does not reach zero (about 3% of the normal value remains at the lowest point plotted). No field, current or magnetic test is shown. Fig. 3h shows MR at 8 GPa and 1.5 K equal to zero within about ±1% up to 8 T. A sample whose resistance at 1.5 K was a few per cent of normal because of superconductivity should show an MR of order +1000% or more once several tesla destroy it; Zhou et al. report an upper critical field of about 1.5 T at 14.6 GPa [C-001]. The two data sets therefore do not describe the same state, for a reason the paper does not give (temperature, current, loading, contacts, or a drop that is not a bulk superconducting transition). Superconductivity in ZrTe5 under pressure is reported by others, so the drop is probably related to it, but this paper does not show it. R(T, H) and I-V on the same contacts, down to zero resistance, would resolve it.

#### I-2: The two-carrier analysis does not describe the data it is used to explain (D-01, D-05, D-07, D-10)

Only σxy is fitted. The Fig. 9 parameters give zero-field resistivities 10-14 times Fig. 2 at 1-3 GPa and about 90-400 times at 4-6 GPa. A factor of about 10 is probably an axis-unit error in Fig. 2 (methods Topic 1), but that leaves about 40, 16 and 9 times at 4, 5 and 6 GPa. At 1-3 GPa two electron bands can give at most about 5% MR against 37-115% measured; at 4 and 5 GPa the model gives 18% and 39% against 107% and 215%. The fit curves at 2 and 5 GPa (Fig. 12b, e) do not follow from the plotted parameters, and Fig. 12e has the opposite sign to Fig. 4e above about 1.5 T; the parameters agree better with Figs. 2-4 there, so the panels may be at fault. The paper calls the model a simplified, effective one, but then treats its densities as quantitative. The work cited for it states that such open-parameter analyses are extremely unreliable [C-004]. The rise of the hole density (D-05) therefore survives only as a qualitative statement, and the balance of electrons and holes at 6 GPa (D-07) is a plausible idea, not a result. A joint fit of σxx and σxy with uncertainties would settle it.

#### I-3: The link to DFT and to a structural change is weaker than stated (E-07, E-08)

The calculation is not compared quantitatively with the fits, keeps one structure although a C2/m phase is reported near 6 GPa [C-001], and stops at 6 GPa, below the pressure of the resistance drop. No structural measurement is made. Calculations in the high-pressure phase and diffraction on these crystals would address it.

## 4. Minor and cosmetic points

- ρ(Tp) falls about sevenfold from 4 to 5 GPa, not tenfold (A-02); the gap explanation is not isolated (A-03); 7 and 6 GPa differ by 2.5 times at 1.5 K (A-06).
- Flux-crystal Tc is 3.4 K in the text and 3.6 K in Fig. 10, with 20% of the resistance remaining (A-08); a role of sample quality is not shown (A-09).
- The MR exponent is near 0.9 at 6 GPa only; it is about 0.4 and 0.6 at 4 and 5 GPa (B-02); quoted MR values at 2-4 GPa differ from Fig. 3 (B-04); MR near Tp is largest at 5 GPa (B-05).
- The cusp explanation is untested (B-07); the similarity of 1.5 K and 5 K data at 8 GPa does not rule out a structural cause (B-08).
- The low-field Hall slope below Tp is already positive at 5 GPa (C-01, C-02).
- Electron densities at 1-3 GPa reach ten times the quoted range (D-02); the hole-to-electron ratio above Tp and the band transition from 4 GPa are model dependent (D-03, D-04).
- The electron density is said to fall from 4 to 6 GPa, but Fig. 9 shows it rising from about 8×10^22 to 1.5×10^24 m^-3; only its ratio to the hole density falls (D-06).
- A linear ρxy does not show single-carrier transport at 35 K and 6 GPa, where MR is 200% (D-08); adding a carrier channel does not raise resistivity (D-09).
- The b and c lattice constants quoted as experimental (14.87163 and 13.6695 Å) are identical to the calculated ones; the cited source, read as a preprint, reports b = 14.493 and c = 13.700 Å [C-002] (E-01). The calculations optimize the cell, so their results do not depend on the quoted values.
- The interlayer spacing is reduced by about 9%, not "to about 7 %" (E-02); the pseudopotentials used for spin-orbit coupling are not named (E-03).
- [29] does not report the transition it is cited for (F-01); [11] and [12] do not report superconductivity in LaBi or MoP (F-02); [37] says p-type semimetal (F-03).
- The explanation of the 2 GPa offset runs the wrong way: if pressure falls on cooling, the true pressure in Zhou's cell is lower still (F-05). Zhou et al. measured transport without a pressure medium; they used Daphne 7373 only for Raman spectra (F-06).
- The Fig. 2 main axis is probably Ω cm, not Ω mm (methods Topic 1). Section IV points to "Fig. 13 & 14" for MR and Hall data (they are Figs. 3 and 4) and to "Fig. 5(g)" (Fig. 4g). The text says 7 GPa carrier data are not shown, but Fig. 9 shows them.
- The record for [31] gives another title and journal name than the reference list.

## 6. References

[25] supports the superconductivity and structure it is cited for, but not Daphne 7373 as the medium of its transport runs. [32], read as preprint, gives different b and c lattice constants. [26] supports its use. [41] shows that two-band models are common, but not that an unconstrained fit is reliable. [29], [11] and [12] do not support their use; [37] supports it in part. [33] was not read; an independent study supports the statement. [13], [23] and [28] were not opened; what is said of them rests on their titles and stays unverified. Other references were checked for their records only.

## 7. Methods

Six topics: resistivity units (gap); superconductivity tests (gap); carrier analysis (gap, though fit curves and one raw data set are shown); pressure calibration (largely sound); DFT set-up and validation (gap); samples, replication and availability (gap; reuse is marked).

## 8. What would settle the open questions

1. R(T, H) and I-V at 8 GPa on the same contacts as the MR runs, to zero resistance; ac susceptibility. (Resolves I-1.)
2. Joint fits of σxx and σxy at every pressure with uncertainties, after checking the resistivity unit against sample dimensions. (Resolves I-2.)
3. Corrected lattice constants, named pseudopotentials, calculations in the C2/m phase and computed carrier densities.
4. Diffraction under pressure on these crystals.
5. A table of crystals and loadings, and deposited data.

No finding is Critical; items 1 and 2 address the most consequential ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Resistivity peak against pressure | established |
| A-05: Metallic above 6 GPa | established |
| A-07: Superconductivity at 8 GPa | established in part |
| B-03: MR of 1400% at 6 GPa | established |
| C-03: Hall sign reversal at 6–7 GPa | established |
| D-05: Hole density rises from 4 to 6 GPa | established in part |
| D-07: Compensation explains the large MR | established in part |
| E-05: DOS at EF changes strongly | established |
| E-06: Hole pockets from 4 GPa | established |
| E-07: DFT substantiates the experiment | established in part |
| E-08: Superconductivity follows an electronic and structural change | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Resistivity peak against pressure | 1 | Supported | none | High |
| A-02 | Size of ρ(Tp) changes | 1 | Partially Supported | Minor | High |
| A-03 | ρ(Tp) attributed to gap opening and closure | 2 | Partially Supported | Minor | Medium |
| A-04 | Residual resistivity at 6 GPa | 1 | Supported | none | High |
| A-05 | Metallic above 6 GPa | 1 | Supported | none | High |
| A-06 | 7 GPa against 6 GPa | 1 | Partially Supported | Minor | High |
| A-07 | Superconductivity at 8 GPa | 2 | Partially Supported | Major | Medium |
| A-08 | Transition in flux-grown crystals | 2 | Partially Supported | Minor | Medium |
| A-09 | Role of sample quality | 2 | Unsupported | Minor | High |
| B-01 | Low-pressure MR field dependence | 1 | Supported | none | Medium |
| B-02 | Exponent above 3 GPa | 1 | Partially Supported | Minor | High |
| B-03 | MR of 1400% at 6 GPa | 2 | Supported | none | High |
| B-04 | Non-monotonic MR with pressure | 1 | Partially Supported | Minor | High |
| B-05 | MR near Tp | 1 | Contradicted | Minor | High |
| B-06 | Suppression relative to ambient pressure | 1 | Supported | none | Medium |
| B-07 | Cusp-shaped MR and spin scattering | 2 | Unsupported | Minor | Medium |
| B-08 | Cause of the noisy data at 7–8 GPa | 1 | Unsupported | Minor | High |
| C-01 | Hall sign against Tp | 1 | Partially Supported | Minor | High |
| C-02 | Initial slope changes sign between 5 and 6 GPa | 1 | Contradicted | Minor | High |
| C-03 | Hall sign reversal at 6–7 GPa | 2 | Supported | none | High |
| D-01 | Two-band fit gives carrier densities and mobilities | 2 | Unsupported | Major | High |
| D-02 | Low-pressure electron densities | 1 | Partially Supported | Minor | High |
| D-03 | Hole density above Tp | 1 | Partially Supported | Minor | Medium |
| D-04 | Band character changes from 4 GPa | 2 | Partially Supported | Minor | Medium |
| D-05 | Hole density rises from 4 to 6 GPa | 2 | Partially Supported | Major | Medium |
| D-06 | Electron density falls from 4 to 6 GPa | 2 | Contradicted | Minor | High |
| D-07 | Compensation explains the large MR | 2 | Partially Supported | Major | Medium |
| D-08 | Single hole band at 6 GPa, high temperature | 1 | Unsupported | Minor | High |
| D-09 | Bipolar conduction raises ρ(1.5 K) at 4–5 GPa | 2 | Unsupported | Minor | High |
| D-10 | Two-band model captures Hall and MR | 2 | Contradicted | Major | High |
| E-01 | Agreement of calculated and experimental lattice constants | 1 | Contradicted | Minor | Medium |
| E-02 | Interlayer compression | 1 | Contradicted | Minor | High |
| E-03 | Spin-orbit coupling included | 1 | Partially Supported | Minor | Medium |
| E-04 | Gap at 1–3 GPa | 1 | Supported | none | Medium |
| E-05 | DOS at EF changes strongly | 1 | Supported | none | Medium |
| E-06 | Hole pockets from 4 GPa | 1 | Supported | none | Medium |
| E-07 | DFT substantiates the experiment | 2 | Partially Supported | Major | Medium |
| E-08 | Superconductivity follows an electronic and structural change | 2 | Partially Supported | Major | Medium |
| F-01 | Earlier reports of a transition near 6 GPa | 1 | Partially Supported | Cosmetic | Medium |
| F-02 | Superconductivity in LaBi and MoP | 1 | Partially Supported | Minor | High |
| F-03 | ARPES account of the resistivity peak | 1 | Partially Supported | Cosmetic | High |
| F-04 | Glycerol against Daphne 7373 | 1 | Supported | none | Medium |
| F-05 | Room-temperature calibration explains the 2 GPa offset | 1 | Contradicted | Minor | High |
| F-06 | Pressure media of the two studies | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., Pressure-induced superconductivity in a three-dimensional topological material ZrTe5, PNAS 113, 2904 (2016) | full_text | confirmed |
| C-002 | Shahi et al., Bipolar conduction as the possible origin of the electronic transition in pentatellurides, Phys. Rev. X 8, 021055 (2018) | full_text | confirmed |
| C-003 | Mishra et al., Effect of pressure on the transport properties and thermoelectric performance of Dirac semimetal ZrTe5, Phys. Rev. B 112, 165140 (2025) | full_text | confirmed |
| C-004 | Eguchi and Paschen, Robust scheme for magnetotransport analysis in topological insulators, Phys. Rev. B 99, 165128 (2019) | full_text | confirmed |
| C-005 | Giannozzi et al., Advanced capabilities for materials modelling with Quantum ESPRESSO, J. Phys.: Condens. Matter 29, 465901 (2017) | full_text | confirmed |
| C-006 | Santos-Cottin et al., Probing intraband excitations in ZrTe5: a high-pressure infrared and transport study, Phys. Rev. B 101, 125205 (2020) | full_text | confirmed |
| C-007 | Nayak et al., Multiple Dirac cones at the surface of the topological metal LaBi, Nat. Commun. 8, 13942 (2017) | full_text | confirmed |
| C-008 | Lv et al., Observation of three-component fermions in the topological semimetal molybdenum phosphide, Nature 546, 627 (2017) | full_text | confirmed |
| C-009 | Zhang et al., Electronic evidence of temperature-induced Lifshitz transition and topological nature in ZrTe5, Nat. Commun. 8, 15512 (2017) | full_text | confirmed |
| C-010 | Tateiwa and Haga, Evaluations of pressure-transmitting media for cryogenic experiments with diamond anvil cell, Rev. Sci. Instrum. 80, 123901 (2009) | full_text | confirmed |
| C-011 | Chi et al., Pressure-induced superconductivity in MoP, npj Quantum Materials 3, 28 (2018) | metadata | unverified |
| C-012 | Liu et al., Superconductivity in HfTe5 across weak to strong topological insulator transition induced via pressures, Scientific Reports 7, 44367 (2017) | metadata | unverified |
| C-013 | Qi et al., Pressure-driven superconductivity in the transition-metal pentatelluride HfTe5, Phys. Rev. B 94, 054517 (2016) | metadata | unverified |
| C-014 | Osakabe and Kakurai, Feasibility tests on pressure transmitting media for single-crystal magnetic neutron diffraction under high pressure, Japanese Journal of Applied Physics 47, 6544 (2008) | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version of the paper was not read.
- [25], [26], [32], [37], [41] and other sources were read as arXiv preprints; the finding on the lattice constants (E-01) rests on the preprint of [32].
- [33] could not be opened (no open copy found); [13], [23], [28], [39] and the background references were not opened.
- Values were read from figures; no numerical data are available. The supporting computation is in methods Topic 3.
- No figure image is included.
