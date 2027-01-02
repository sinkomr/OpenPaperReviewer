# Review of "The observation of bulk superconductivity in Rhombohedral ReO3 under pressure"

| | |
|---|---|
| Paper | arXiv:2609.26628v1 (published version doi:10.1016/j.mtphys.2026.102206, not read) |
| Notices on the paper | none found on the arXiv listing or in the DOI's Crossref record |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies ReO3 powder to about 80 GPa with x-ray diffraction, Raman, resistance, magnetometry and density-functional calculations. The structural sequence to the rhombohedral R-3c phase, a resistive onset near 17.5 K at 28 GPa, and large diamagnetic shielding near 19-33 GPa stand. The most serious problem is the identification of the high-pressure phase: the preferred R32-like cell is larger per formula unit at 55 GPa than the R-3c cell at 25 GPa, which compression cannot do (B-13). Several further statements need narrowing: the calculated Tc matches experiment only near 25 GPa, the low-temperature volume anomaly is not resolved from the scatter, and nothing magnetic was measured above 37 GPa. Plotted rotation and bond angles also need correcting, without changing a conclusion.

**In plain language.** Squeezing this metal oxide very hard makes it superconducting at up to about 17 K, and the magnetic data support that this involves much of the sample. The paper's proposed crystal structure for the highest pressures cannot be right as tabulated. Some of the explanations offered go further than the measurements.

## 2. What the paper establishes

- Two diffraction runs with different pressure media show the sequence cubic to rhombohedral R-3c, and a further transition above about 35-40 GPa (B-01, B-02, B-12).
- Resistance reaches zero from 9.8 GPa to at least 36 GPa, with onset near 17.5 K at 28 GPa and field suppression (C-02, C-03, C-05, C-06).
- Zero-field-cooled magnetization shows large shielding between about 19 and 33 GPa, with a background measurement and a null at 7.8 GPa; with independent published data this supports bulk superconductivity (D-01, D-06).
- Calculations give strong electron-phonon coupling in R-3c from both Re and O modes, and weaker coupling in a predicted P2/c phase (E-02, E-04, E-08, E-09). A P2/c lattice fits the 55 GPa pattern with a sensible volume (B-14).

## 3. Main problems

### 3.1 Critical

#### I-1: The R32-like high-pressure cell is not physically possible (B-13, G-03)

Table S2 gives a = 9.876 Å and c = 26.632 Å at 55 GPa, V = 2249 Å³. With every R-3c axis doubled (Z = 48) this is 46.9 Å³ per formula unit, against 40.2 Å³ at 25.2 GPa (Table S1) and about 37.4 Å³ at 37 GPa (Fig. s2b). The other rhombohedral candidates (40.5 and 38.7 Å³) are also too large; the P2/c candidate (31.5 Å³) is not. A low Rw from a Le Bail fit with a very large cell does not test the model. The zone-folding explanation built on the doubled cell (p. 4) therefore has no basis. A transcription error in a would not remove the problem (a = 8.876 Å still gives 37.9 Å³). Resolution: volume-constrained re-indexing and a corrected table.

### 3.2 Major

#### I-2: The limits of the bulk range are not established (D-07)

Shielding is 0.42-0.58 at 18.7-32.5 GPa and 0.15-0.18 outside it. Nothing magnetic was measured above 37 GPa. Phase limits come from 300 K diffraction in other media: on the neon run, two phases persist to 26 GPa and shielding has already fallen at 37 GPa inside the R-3c range. The narrower statement that stands: large shielding occurs between about 19 and 33 GPa, overlapping the R-3c range. The absolute fraction also depends on ambient-pressure porosity and shape factors (D-02).

#### I-3: The loss of bulk superconductivity is not explained by measurement (E-10)

The new phase's structure is not identified, magnetization stops at 37 GPa (onset still about 12.5 K there), and resistance still reaches zero at 50 GPa with a midpoint near 8 K. The calculation supports only a conditional statement: if the phase is P2/c, a much lower Tc than for R-3c is expected. Resolution: susceptibility above 40 GPa on a phase-identified sample.

#### I-4: Calculated and measured Tc agree only near 25 GPa (E-06)

Fig. s5c gives about 4.7, 15 and 22 K at 20, 25 and 40 GPa; measured midpoints are about 14, 14 and 9.5 K. The text compares at 40 GPa. The value quoted there, 20.1 K, does not follow from λ = 1.22, ωlog = 308.2 K and μ* = 0.16, which give 22.0 K (E-05, minor). Resolution: overlay Tc(P) over 16-35 GPa with a μ* range.

#### I-5: Phonon instability is asserted, not shown (E-03)

No imaginary mode is displayed, and coupling results for R-3c are reported up to 80 GPa, above the calculated 43 GPa transition, without saying whether it is stable there. Resolution: show the phonon dispersion at 45-60 GPa.

#### I-6: Low-temperature lattice behaviour is not established (F-01, F-02, F-03)

Fig. 8a has no uncertainties. Negative thermal expansion is clear only at 1 GPa (at 20 GPa it appears in one extraction method between 5 and 150 K); at 25 GPa the volume increases with temperature. The downturn below 35 K is 0.05-0.12 Å³ at 25 GPa, smaller than the roughly 0.2 Å³ offset between extraction methods, and at 30 GPa starts from one high point at 35 K, in a run whose pressure drifts by 3.8 GPa above that temperature. The link to superconductivity therefore lacks an established anomaly to rest on. Resolution: isobaric, finely sampled data with errors.

## 4. Minor and cosmetic points

- Rotation and bond angles use the wrong relation for this tilt system (B-05, E-11). Table S1 gives Re-O-Re = 128.9° and a rotation of 31.9° at 25.2 GPa; Fig. 2 plots 25.5° = (180° - 128.9°)/2. Fig. s5d applies 180° - 2θ to the lattice-derived angle, plotting 119° where the value is 131°, so theory and experiment appear to differ by 16° instead of 4-5°. The corrected values agree with the text's "about 30°". Replot with the rhombohedral relation.
- Tc does rise with the lattice-derived angle up to about 30°, but largely in the two-phase range, and pressure changes many things at once (G-01).
- The published form of ref. [11] (Natl Sci Rev, July 2026) already reports magnetization evidence for bulk superconductivity; it should be cited and compared (A-04).
- The 20 mK and λ ≈ 0.3 values could not be traced to ref. [4]; ref. [5] is listed and never cited (A-01).
- References [7]-[10] are attached to the wrong compounds; none covers Re3Ge7 (A-02).
- R-3c is No. 167, not 161 (B-03). P2/c has inversion symmetry (B-11). Im-3 has no A1g or A2g modes (B-10).
- The "not consistent with radiation damage" argument does not include a dose test (B-04). "θref" as plotted is not near 30° (B-06).
- The softer-R-3c and enhanced-γ statements do not follow from Fig. s2: at equal pressure R-3c is as stiff or stiffer (B-08, B-09).
- The 5.5 GPa resistance drop is not shown to be superconductivity (C-01).
- A two-band reading of Hc2 is one possibility among several (C-07). Eqs. 2-3 are misprinted (C-08). Diffusivity units and one value are wrong (C-09). "14 kOe" in Fig. 6g should be 14 T (C-05).
- Onset Tc hardly changes at 37 GPa (D-03); trapped-flux amplitude does not scale with shielding (D-04); trapped flux does not exclude networks or filaments (D-05); causes on either side of the dome are untested (D-08).
- Calculated transition pressures differ from experiment, especially for Im-3 (E-01); the calculated Tc maximum lies outside the R-3c range (E-07).
- The closing "delicate balance" statement is supported at the level of calculation only (G-02).
- "Fig. 5(a)", "Fig. 5(b)" and "Fig. 2(a,b)" point to the wrong figures on pp. 21, 23 and 32 (methods topic 8).
- Data are promised, not yet deposited (methods topic 8).

## 6. References

[11] supports the uses made of it; its published version adds magnetization results the paper does not mention (C-001, C-002). [4] supports the structural statement at abstract level (C-003); the superconductivity and λ values attributed to it could not be checked (full text not reached; [5] read as abstract, C-004). [23] does not support the trapped-flux argument: its abstract reads the effect as a superconductive glass state (C-005). [24] supports trapped flux as evidence of superconductivity, not of bulk volume (C-008). [22] supports the two-band model but not the printed form (C-006). [30] supports the demagnetization formula (C-007). [2] supports the ambient-pressure negative thermal expansion (C-009).

## 7. Methods

Sound: two diffraction media with a refinement for R-3c; clear resistive transitions with field tests; magnetization with background subtraction, a null pressure and two protocols; atom-resolved coupling calculations for two phases; low-temperature volumes extracted two ways with pressure monitored. Gaps: no uncertainties on volumes, Tc, shielding or fits; three different media and room-temperature pressures without a combined uncertainty; shape and porosity corrections taken at ambient pressure; no convergence data or unstable-mode display for the calculations; data not yet available.

## 8. What would settle the open questions

1. Re-index the 55 GPa pattern with a volume constraint and correct Table S2 (resolves I-1; the smallest set for the Critical finding).
2. Replot angles from refined coordinates with the rhombohedral relation.
3. Susceptibility above 40 GPa, ideally with field-cooled data, in the same medium as diffraction.
4. Calculated Tc(P) against measurement with a μ* range; phonon dispersion above 43 GPa.
5. Isobaric low-temperature diffraction with fine steps and errors.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: transition sequence to R-3c | established |
| B-12: transition above 35-40 GPa | established |
| B-13: R32-like description | contradicted |
| C-02: onset 17.5 K at 28 GPa | established |
| D-06: bulk superconductivity | established |
| D-07: confined to the R-3c range | established in part |
| E-02: mP16-P2/c predicted | established |
| E-04: strong coupling, Re and O | established |
| E-06: calculated Tc comparable | established in part |
| E-09: weaker coupling in mP16 | established |
| E-10: explains loss of bulk superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient-pressure null result and λ | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Comparison compounds and their references | 1 | Contradicted | Cosmetic | High |
| A-03 | Prior report by Shan et al. | 1 | Supported |  | High |
| A-04 | Open question: range of bulk superconductivity | 2 | Partially Supported | Minor | High |
| A-05 | Recent work on the low-pressure cubic phase | 1 | Supported |  | Medium |
| B-01 | Sequence of structural transitions | 2 | Supported |  | High |
| B-02 | Phase ranges in run 1 | 2 | Supported |  | Medium |
| B-03 | Space-group number | 1 | Contradicted | Cosmetic | High |
| B-04 | Rejection of the radiation-damage explanation | 2 | Partially Supported | Minor | Medium |
| B-05 | Refined rotation angle plotted in Fig. 2 | 2 | Contradicted | Minor | High |
| B-06 | θref against θlat and saturation near 30° | 2 | Partially Supported | Minor | High |
| B-07 | Fitted bulk moduli | 1 | Supported |  | Medium |
| B-08 | Enhanced compressibility of R-3c | 2 | Contradicted | Minor | High |
| B-09 | Enhanced mode Grüneisen parameters | 2 | Contradicted | Minor | High |
| B-10 | Raman agrees with XRD | 2 | Supported |  | Medium |
| B-11 | Inversion symmetry of the candidate high-pressure groups | 1 | Contradicted | Minor | High |
| B-12 | Structural transition above 35-40 GPa | 2 | Supported |  | High |
| B-13 | R32-like description of the high-pressure phase | 2 | Contradicted | Critical | High |
| B-14 | P2/c fit of the 55 GPa pattern | 2 | Supported |  | Medium |
| C-01 | Onset at 5.5 GPa | 2 | Partially Supported | Minor | High |
| C-02 | Maximum onset Tc | 2 | Supported |  | High |
| C-03 | Maximum midpoint Tc | 1 | Supported |  | High |
| C-04 | Broadening at high pressure | 1 | Supported |  | High |
| C-05 | Field suppression | 1 | Supported |  | High |
| C-06 | Width under field | 1 | Supported |  | Medium |
| C-07 | Two-band description of Hc2 | 2 | Partially Supported | Minor | Medium |
| C-08 | Printed Hc2 equations | 1 | Contradicted | Minor | High |
| C-09 | Pressure dependence of band diffusivities | 2 | Partially Supported | Minor | High |
| D-01 | First diamagnetic transition | 2 | Supported |  | High |
| D-02 | Growth of shielding fraction to 60% | 2 | Partially Supported | Minor | Medium |
| D-03 | Fall at 37 GPa | 1 | Partially Supported | Minor | High |
| D-04 | Trapped flux follows the susceptibility | 2 | Partially Supported | Minor | Medium |
| D-05 | Trapped flux excludes filaments | 2 | Unsupported | Minor | High |
| D-06 | Bulk superconductivity in ReO3 | 2 | Supported |  | Medium |
| D-07 | Bulk superconductivity confined to the R-3c range | 2 | Partially Supported | Major | High |
| D-08 | Causes of the loss of bulk superconductivity on each side | 2 | Unsupported | Minor | Medium |
| E-01 | Calculated transition pressures | 1 | Partially Supported | Minor | Medium |
| E-02 | Predicted mP16 structure | 2 | Supported |  | Medium |
| E-03 | Phonon instability of R-3c | 2 | Unsupported | Major | Medium |
| E-04 | Strong coupling with Re and O contributions | 2 | Supported |  | Medium |
| E-05 | Calculated Tc at 40 GPa | 2 | Contradicted | Minor | High |
| E-06 | Calculated Tc comparable with experiment | 2 | Partially Supported | Major | High |
| E-07 | Calculated dome | 2 | Partially Supported | Minor | Medium |
| E-08 | λ rises as the bond angle falls | 2 | Supported |  | Medium |
| E-09 | Weaker coupling and lower Tc in mP16 | 2 | Supported |  | Medium |
| E-10 | Explanation of the loss of bulk superconductivity | 2 | Partially Supported | Major | Medium |
| E-11 | Experimental bond angles compared with theory | 2 | Contradicted | Minor | High |
| F-01 | Negative thermal expansion across phases | 2 | Partially Supported | Major | Medium |
| F-02 | Volume downturn below 35 K | 3 | Unsupported | Major | High |
| F-03 | Link of the anomaly to superconductivity | 3 | Unsupported | Major | High |
| F-04 | Pressure steady at low temperature | 1 | Supported |  | High |
| G-01 | Tc rises with rotation angle and peaks near 30° | 2 | Partially Supported | Minor | Medium |
| G-02 | Balance of geometry, electrons and phonons | 2 | Partially Supported | Minor | Medium |
| G-03 | Cell doubling and zone folding suppress superconductivity | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shan, P. et al., Discovery of record-breaking high-Tc superconductivity among 5d transition-metal-oxides up to 17.8 K in ReO3, National Science Review 13(16), nwag425 (2026) | full_text | corrected |
| C-002 | Shan, P. et al., Superconductivity up to 17 K in the high-pressure rhombohedral-I phase of ReO3, arXiv:2304.09011 (2023) | full_text | confirmed |
| C-003 | Efthimiopoulos, I. et al., Crystal structures of ReO3 under hydrostatic pressure, Phys. Rev. B 111, 134103 (2025) | abstract | corrected |
| C-004 | Allen, P. B. and Schulz, W. W., Bloch-Boltzmann analysis of electrical transport in intermetallic compounds: ReO3, BaPbO3, CoSi2, and Pd2Si, Phys. Rev. B 47, 14434 (1993) | abstract | confirmed |
| C-005 | Müller, K. A., Takashige, M. and Bednorz, J. G., Flux trapping and superconductive glass state in La2CuO4-y:Ba, Phys. Rev. Lett. 58, 1143 (1987) | abstract | confirmed |
| C-006 | Gurevich, A., Enhancement of the upper critical field by nonmagnetic impurities in dirty two-gap superconductors, Phys. Rev. B 67, 184515 (2003) | full_text | confirmed |
| C-007 | Prozorov, R. and Kogan, V. G., Effective demagnetizing factors of diamagnetic samples of various shapes, Phys. Rev. Applied 10, 014030 (2018) | full_text | confirmed |
| C-008 | Bud'ko, S. L., Huyan, S., Xu, M. and Canfield, P. C., Trapped flux in a small crystal of CaKFe4As4 at ambient pressure and in a diamond anvil pressure cell, Supercond. Sci. Technol. 37, 065010 (2024) | full_text | confirmed |
| C-009 | Chatterji, T. et al., Negative thermal expansion of ReO3: Neutron diffraction experiments and dynamical lattice calculations, Phys. Rev. B 78, 134105 (2008) | abstract | confirmed |

## Appendix C: Limits of this review

- The published journal version (Materials Today Physics 67, 102206) was not reached; findings apply to arXiv v1 and may have been corrected there.
- A Crossref search for notices pointing at that DOI was rate-limited and not completed.
- [4], [5], [23] and [2] were read as abstracts only. The supporting information of the published form of [11] was not opened.
- Most references were not opened. Trial identifiers for [10], [13], [19] and [24] did not resolve.
- Raw diffraction, transport and magnetization data were not available. Values from plots carry the reading uncertainties given.
- Field-standard items marked "unverified judgement" in the checklist have no opened benchmark source.
- The McMillan-Allen-Dynes formula was checked against the paper's own other values, not against its source.
