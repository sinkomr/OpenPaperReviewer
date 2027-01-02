# Review of "Interfacial Spin-to-Charge Conversion in Sputtered MoTe2 Heterostructures Probed by Spin Pumping and Spin-Torque Ferromagnetic Resonance"

| | |
|---|---|
| Paper | arXiv:2608.30953v1 |
| Notices on the paper | none found (arXiv listing opened) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports spin-pumping (SP-FMR) and spin-torque (ST-FMR) measurements on sputtered MoTe2/Py bilayers and argues that spin–charge conversion is a Rashba–Edelstein effect at the Py/MoTe2 interface. The raw spin-pumping current is clearly larger with MoTe2 than for Py alone, shows no trend from 3 to 20 nm, and mostly returns to the Py value with a 1.5 nm Au spacer. The Rashba mechanism and the torque efficiencies are not established. The most serious problem is the ST-FMR calibration: on the paper's resistivity very little current flows in MoTe2, and the printed voltage amplitudes do not reproduce the thickness-independent efficiencies of Fig. 7a.

**In plain language.** The authors put a thin MoTe2 film next to a magnet and measured how well it turns spin currents into electric currents and back. Adding MoTe2 does change the signal. The measurements do not yet show why, and the quoted efficiency numbers cannot be relied on.

## 2. What the paper establishes

- The SP-FMR signal reverses with the field and vanishes at 90°, and is well fitted (B-01, B-02).
- MoTe2/Py bilayers give about 1.6–2.1 times the peak current of the Py reference (B-03), with no trend from 3 to 20 nm (B-05); the paper's statement that this allows an interface or a short length scale is correct (B-09).
- The Co/Pt/Py control shows opposite-sign peaks, as expected (C-02).
- The symmetric ST-FMR part is prominent in thin films (D-01).
- In one device pair, an Au spacer removes most of the excess spin-pumping current and the fitted asymmetric torque term (F-01, F-03, F-04, each in part). This is the most informative test in the paper.

Sound practice: measurements at both field polarities and over full angle ranges, Pt reference series, current expressed as V/R, MoTe2 and Py deposited without breaking vacuum.

## 3. Main problems

### 3.1 Critical

#### I-1: The torque efficiencies are not calibrated and do not follow from the spectra (E-01, E-02, D-02, E-06, E-07, E-08, E-10)

Eq. 4.1 takes the antisymmetric voltage to be the Oersted torque of the current in MoTe2. With ρ(MoTe2) = 9.69×10⁻⁴ Ω·m (paper, measured on a 3 nm film) and ρ(Py) = 45 µΩ·cm (literature value [C-009]; ref. [61] tabulates 40 µΩ·cm [C-014]), MoTe2 carries about 0.02% of the current at 3 nm and 0.13% at 20 nm. Thicker films may conduct better, but no resistance is given for them, so the text's explanation of the growth of V_A is not established. Applying Eq. 4.1 to the amplitudes of Figs. 5c and 6 at 45° gives ξ = 0.14, 0.21, 0.49, 0.39, 0.37 and 0.22 at 2, 4, 8, 10, 15 and 20 nm: a 3.4-fold rise from 2 to 8 nm, not the flat 0.27–0.46 of Fig. 7a. (At 20 nm the two printed V_S values are evidently exchanged between the 45° and 225° panels; the one matching the drawn 45° curve is used.) The same MoTe2(3)/Py(7) stack is 0.38 in Fig. 7a and about 0.17 in Fig. 7c. The value ξ_DL = 0.39 is stated with no data. Resolution: device resistances, a table of V_S, V_A, H_r and M_eff per point, and an efficiency method that does not rely on the MoTe2 Oersted field.

#### I-2: The interfacial Rashba mechanism is not demonstrated (C-04, G-01, C-01, C-03)

The two-sided pumping test works for one interface approached from either side [C-002]. In Co/MoTe2/Py the two resonances probe two interfaces with opposite surface normals. For alike interfaces the Rashba coefficients would have opposite signs [C-005] and the two signals would be opposite, as for bulk conversion. Co and Py differ, so equal signs of α_R are possible, but nothing fixes or predicts them. A same-sign pair would still argue against bulk conversion; here the Co-side remainder (≈ −7 nA) is comparable to the subtracted self-conversion (≈ −4.5 nA), is shown only as a curve, and at one field polarity. Thickness independence and the Au spacer do not identify a Rashba effect, and no Rashba parameter is estimated. A contact-dependent excess current is suggested; its mechanism is open. Resolution: stack-order reversal or injection into one interface from both sides, with damping-normalized efficiencies.

### 3.2 Major

#### I-3: The Au-spacer results are narrower than stated (F-01, F-02, F-04)

The text says V_S falls from 0.8 to 0.3 µV (63%). The drawn fits of Fig. 8b,d have amplitudes of about 0.75 and 0.50 µV, a third less; 0.3 µV matches one lobe only. The drawn V_A fit with Au has no sin 2φ term, which supports the paper's main point here, but the data scatter by as much as the original asymmetry, V_A grows about eightfold, and nothing is normalized to current. The Fig. 8f caption says the ST-FMR response is "nearly unchanged", against the text. With one pair and no Au/Py reference, the result shows dependence on direct contact, not an origin. Resolution: fitted coefficients with uncertainties, per unit current, and the Au/Py control.

#### I-4: Raw current is not conversion efficiency, and spin absorption by MoTe2 is not shown (B-04, B-06, F-03)

No damping increase is reported; digitized linewidths of several bilayers are no wider than the Py reference. Currents are compared across devices without normalization to injected spin current. Py grown on MoTe2 may differ from Py on SiO2 (resonance field shifts by about 50 Oe), and there is no Au/Py reference. Resolution: broadband damping, Au/Py and Cu-spacer controls.

#### I-5: The Pt comparison does not separate bulk from interface (E-04)

From 2 to 8 nm the Pt spin-pumping current (222–259 nA) is as flat as the MoTe2 series (184–233 nA); the contrast comes from 0 and 1 nm Pt points with no MoTe2 counterpart. In ST-FMR the contrast rests on the MoTe2 points of Fig. 7a (I-1). Resolution: sub-3 nm MoTe2.

#### I-6: The unconventional torque is not established as described (D-04, D-05)

Eqs. 5.1–5.2 assign the out-of-plane damping-like torque to V_S; it belongs in V_A [C-006] [C-007]. An angle-independent out-of-plane torque needs a broken in-plane symmetry [C-006]; none is shown, setup artefacts are not excluded, and the sign of the term differs between devices. Resolution: Pt/Py scan, several current directions, texture and strain measurements.

#### I-7: The MoTe2 phase is not established (A-02)

The one Raman spectrum (20 nm) lacks the strong 1T′ mode near 163 cm⁻¹ [C-011] [C-007] and its peaks at 115 and 134 cm⁻¹ lie near, not at, Te modes. The paper's own reference [46] finds 2H above about 4.5 nm in sputtered MoTe2 on YIG [C-001]. Resolution: Raman and composition per thickness.

## 4. Minor and cosmetic points

- ρ is called compatible with 1T′ with no reference value or geometry (A-03).
- "Resonance field and linewidth essentially unchanged": H_r spans 0.97–1.04 kOe, widths about 54–84 Oe (B-07).
- Pt ξ_FMR rises as expected but saturates near 8 nm against λ = 1.1 nm, and Pt(8)/Py is about 0.12 in Fig. 7a and 0.03 from the reversed-order series of Fig. 7b (E-03).
- ξ_DL = 0.022 for Pt/Py matches ref. [61] (same value and thicknesses [C-014]) but is below the 0.056 of ref. [59] [C-009] (E-05).
- The interface origin of the symmetry breaking is said to be "likely"; the listed causes do not by themselves allow the torque (D-06).
- The low-power outlook has no figure of merit behind it (G-02).
- The drawn Pt curve corresponds to λ ≈ 0.9 nm, not 1.1 nm, and its offset is not stated (B-08).
- The 45°/225° asymmetry is clear mainly in V_A of thin films (D-03).
- The 0.35 benchmark is from a 66 nm single-crystal flake (E-09); ref 33 is about WTe2 (E-11).
- Co-side weakness attributed to unmeasured causes (C-05).
- Labels: Fig. 1c,d legends; Fig. 2 caption thicknesses; Fig. 6 caption equation numbers; "Fig. 4c" for 5c; "as shown in."; Fig. 7 caption "Pt(t_MoTe2)"; Fig. 8e polarity convention; missing Appendix C.

## 6. References

Supports its use: [46] (the YIG null), [24], [29], [53], [55]. In part: [51] (abstract only; its own finding for Ag/Bi is no IREE), [33], [32], [31], [34]. Contradicts: [59] for the Pt/Py agreement ([61], read in Phase 7, gives the same 0.022). Could not access: [52] (abstract only). All 62 records were looked up; no retractions were reported.

## 7. Methods

Film characterization lacks composition and per-thickness phase. SP-FMR acquisition is sound, but there is no damping analysis or normalization. The bidirectional design is reasonable with Pt but its interpretation for MoTe2 has a sign gap. The ST-FMR calibration is the weakest part. Angle scans are thorough; their assignment and controls are not.

## 8. What would settle the open questions

1. **(Resolves Critical)** Device resistances against MoTe2 thickness and a Py-only film; amplitude table behind Fig. 7a; torques measured without relying on the MoTe2 Oersted field.
2. **(Resolves Critical)** Reversed-order stacks or one-interface two-sided injection.
3. Fitted angular coefficients, per unit current, with and without Au.
4. Damping-normalized SP efficiency from 0.5 to 20 nm, with Au/Py and Cu controls and replicates.
5. Raman and composition at each thickness.
6. Pt/Py angle scan as a setup control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: large, thickness-independent conversion and torque efficiencies | established in part (raw current only) |
| C-04: bidirectional pumping shows Rashba states | not established |
| E-02: ξ_FMR independent of thickness | contradicted |
| E-04: contrast with Pt | established in part |
| F-01: Au removes the angular asymmetry | established in part |
| F-03: Au removes the extra pumping current | established in part |
| F-04: both effects originate at the interface | established in part |
| G-01: Rashba–Edelstein effect at Py/MoTe2 dominates | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | polycrystalline growth | 1 | Supported | none | Medium |
| A-02 | 1T′ phase and high crystallinity | 2 | Unsupported | Major | Medium |
| A-03 | resistivity compatible with 1T′ | 2 | Unsupported | Minor | Medium |
| B-01 | polarity reversal | 1 | Supported | none | High |
| B-02 | fit quality | 1 | Supported | none | High |
| B-03 | bilayer currents about twice the Py reference | 2 | Supported | none | High |
| B-04 | the excess is a MoTe2 spin-to-charge contribution | 2 | Partially Supported | Major | Medium |
| B-05 | amplitude independent of thickness | 2 | Supported | none | High |
| B-06 | large, thickness-independent conversion and torque efficiencies (abstract) | 2 | Partially Supported | Major | High |
| B-07 | resonance field and linewidth unchanged | 1 | Partially Supported | Minor | Medium |
| B-08 | Pt spin diffusion length 1.1 nm | 1 | Partially Supported | Minor | Medium |
| B-09 | interface or short length scale | 1 | Supported | none | High |
| C-01 | IREE signal independent of injection direction | 2 | Partially Supported | Major | Medium |
| C-02 | Co/Pt/Py peaks of opposite sign | 1 | Supported | none | High |
| C-03 | Co/MoTe2/Py peaks of the same sign | 2 | Partially Supported | Major | Medium |
| C-04 | direct evidence for interfacial Rashba states | 3 | Unsupported | Critical | Medium |
| C-05 | weaker Co-side signal from mixing conductance and roughness | 2 | Unsupported | Minor | High |
| D-01 | symmetric part prominent in thin films | 1 | Supported | none | High |
| D-02 | V_A grows because more current flows in MoTe2 | 2 | Unsupported | Major | Medium |
| D-03 | response not symmetric under 180° rotation | 2 | Partially Supported | Minor | High |
| D-04 | an out-of-plane torque component | 3 | Partially Supported | Major | Medium |
| D-05 | lineshape assignment of torques (Eqs. 5.1, 5.2) | 2 | Contradicted | Major | High |
| D-06 | origin at the FM/MoTe2 interface | 3 | Partially Supported | Minor | Medium |
| E-01 | ξ_FMR from Eq. 4.1 | 2 | Unsupported | Critical | Medium |
| E-02 | ξ_FMR independent of MoTe2 thickness | 2 | Contradicted | Critical | Medium |
| E-03 | Pt rises and saturates at the spin diffusion length | 1 | Partially Supported | Minor | High |
| E-04 | MoTe2 behaviour contrasts with Pt | 2 | Partially Supported | Major | High |
| E-05 | Pt/Py ξ_DL = 0.022 agrees with literature | 1 | Partially Supported | Minor | High |
| E-06 | ξ_DL = 0.13 for MoTe2 at 45° | 2 | Unsupported | Major | High |
| E-07 | ξ_DL = 0.39 at 225° | 3 | Unsupported | Major | High |
| E-08 | angular dependence of ξ_DL from extra damping-like torques | 3 | Unsupported | Major | Medium |
| E-09 | 0.39 close to 0.35 from switching | 2 | Partially Supported | Minor | High |
| E-10 | comparable to or exceeding heavy metals and crystalline TMDs | 3 | Unsupported | Major | Medium |
| E-11 | agreement with single-crystal and polycrystalline MoTe2 | 2 | Unsupported | Minor | High |
| F-01 | the angular asymmetry disappears with Au | 2 | Partially Supported | Major | Medium |
| F-02 | V_S falls by 63% | 2 | Contradicted | Major | Medium |
| F-03 | Au removes the MoTe2/Py spin-pumping contribution | 2 | Partially Supported | Major | Medium |
| F-04 | both effects originate at the interface | 3 | Partially Supported | Major | Medium |
| G-01 | Rashba-Edelstein effect at Py/MoTe2 dominates | 3 | Unsupported | Critical | Medium |
| G-02 | low-power potential | 2 | Unsupported | Minor | Medium |
| G-03 | bulk or interface remains open | 1 | Supported | none | High |
| G-04 | YIG/MoTe2 gave no consistent signal, as reported before | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. L. Costa, E. Santos, G. R. Gallo, G. Rodrigues-Junior et al., Phase-selective orbital-charge conversion in MoTe2, arXiv (2026) | full_text | confirmed |
| C-002 | J. Shen, Z. Feng, P. Xu, D. Hou, Y. Gao, X. Jin, Spin-to-Charge Conversion in Ag/Bi Bilayer Revisited, Phys. Rev. Lett. 126, 197201 (2021) | abstract | confirmed |
| C-003 | J. Cheng, B. F. Miao, Z. Liu et al., Coherent Picture on the Pure Spin Transport between Ag/Bi and Ferromagnets, Phys. Rev. Lett. 129, 097203 (2022) | abstract | confirmed |
| C-004 | E. Gomes da Silva, J. E. Abrão, E. Santos et al., Surface-state mediated spin-to-charge conversion in Sb films via bilateral spin current injection, Appl. Phys. Lett. 123, 202402 (2023) | full_text | confirmed |
| C-005 | A. Manchon, H. C. Koo, J. Nitta, S. M. Frolov, R. A. Duine, New perspectives for Rashba spin–orbit coupling, Nature Materials 14, 871 (2015) | full_text | confirmed |
| C-006 | D. MacNeill, G. M. Stiehl, M. H. D. Guimaraes, R. A. Buhrman, J. Park, D. C. Ralph, Control of spin-orbit torques through crystal symmetry in WTe2/ferromagnet bilayers, Nature Physics 13, 300 (2017) | full_text | confirmed |
| C-007 | S. Li, J. Gibbons, S. Chyczewski et al., Unconventional spin-orbit torques from sputtered MoTe2 films, Phys. Rev. B 110, 024426 (2024) | full_text | confirmed |
| C-008 | S. Liang, S. Shi, C.-H. Hsu et al., Spin-orbit torque magnetization switching in MoTe2/permalloy heterostructures, Advanced Materials 32, 2002799 (2020) | full_text | confirmed |
| C-009 | L. Liu, T. Moriyama, D. C. Ralph, R. A. Buhrman, Spin-Torque Ferromagnetic Resonance Induced by the Spin Hall Effect, Phys. Rev. Lett. 106, 036601 (2011) | full_text | confirmed |
| C-010 | O. Mosendz, J. E. Pearson, F. Y. Fradin, G. E. W. Bauer, S. D. Bader, A. Hoffmann, Quantifying Spin Hall Angles from Spin Pumping: Experiments and Theory, Phys. Rev. Lett. 104, 046601 (2010) | full_text | confirmed |
| C-011 | S. T. Chyczewski, H. Lee, S. Li et al., Strong Damping-Like Torques in Wafer-Scale MoTe2 Grown by MOCVD, ACS Applied Materials & Interfaces 17, 21996 (2025) | full_text | confirmed |
| C-012 | G. M. Stiehl, R. Li, V. Gupta et al., Layer-dependent spin-orbit torques generated by the centrosymmetric transition metal dichalcogenide β-MoTe2, Phys. Rev. B 100, 184402 (2019) | full_text | confirmed |
| C-013 | J. E. Abrão, E. G. da Silva, G. Rodrigues-Junior, J. B. S. Mendes, A. Azevedo, Probing the spin-momentum locking on Rashba surfaces via spin current, ACS Applied Materials & Interfaces 17, 13162 (2025) | full_text | confirmed |
| C-014 | J. L. Costa, E. Santos, A. Y. M. Tani, J. B. S. Mendes, A. Azevedo, Investigating spin and orbital effects via spin-torque ferromagnetic resonance, J. Appl. Phys. 139, 243904 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Appendix C and Fig. A.3 of the paper (Pt spin-pumping spectra) are not in the PDF or arXiv files; no published version is listed.
- Plot values were read or digitized from 200 ppi embedded images; uncertainties are as stated.
- The reading of the 20 nm V_S labels as exchanged rests on a fit to the drawn curves; no raw spectra are available.
- The current-split estimate uses a literature Py resistivity and the paper's MoTe2 resistivity, whose geometry is unstated.
- [51] and [52] were read as abstracts only; most other sources as arXiv preprints, not the published versions.
- The Raman comparison uses two preprints; the reviewer's recollection of 1T′ resistivities was not checked and supports no verdict beyond A-03's missing benchmark.
- No raw data were available.
