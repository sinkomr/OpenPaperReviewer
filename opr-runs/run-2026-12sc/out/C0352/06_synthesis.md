# Review of "Field-controlled breaking and restoration of parity-time symmetry in Josephson interference"

| | |
|---|---|
| Paper | arXiv:2608.16414v2 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Fraunhofer patterns of NbTi/PtTe2/NbTi junctions against perpendicular field, in-plane field strength and in-plane angle. The main observation holds: an in-plane field along the current makes the pattern asymmetric in Bz, and a field perpendicular to the current leaves it symmetric within about 1 µA up to 70 mT, in a junction where this contrast is two-fold in angle and repeats on two orthogonal junctions. What is weaker is the interpretation. The mechanism (flux-dipole focusing plus disorder) was proposed and measured in InAs junctions in 2017, the angle law does not separate it from spin-orbit coupling with unequal contacts, and the simulation's robustness scans and Zeeman term are run outside the experimental regime. SI Fig. S5, offered to show that longer junctions behave the same, shows as labelled large asymmetry with the field near perpendicular. The single most important reason for caution is that the data establish an on/off angle dependence of the asymmetry, not which mechanism produces it.

**In plain language.** A superconducting junction was measured while a magnetic field along its surface was rotated. When that field points along the current, the measured pattern becomes lopsided; when it points across, it stays even, and this is shown well. The explanation offered is reasonable but not proven, and parts of the computer simulation used to support it do not match the conditions of the experiment. One supporting figure for other devices appears to be labelled with the angles the wrong way round.

## 2. What the paper establishes

- At zero in-plane field the pattern is symmetric (A-03).
- A parallel in-plane field gives a side-lobe asymmetry that mirrors when the field is reversed (B-02, B-03).
- The asymmetry is two-fold in angle, largest parallel, and grows from 30 to 40 mT (B-06, B-07); central-lobe suppression accompanies it, with a SQUID-like pattern by 70 mT (B-09).
- A perpendicular in-plane field leaves the pattern symmetric within about 1 µA up to 70 mT (B-08). Of the works opened here, none shows this.
- The two current signs agree at fixed field to about 1 µA where both are plotted (B-04), and the symmetry map of Fig. 4 matches these measurements, as a schematic (E-02). No difference signal is shown, so a small diode effect is not bounded.
- Reversing current and all fields reproduces the pattern, as time reversal requires; this is a good consistency check on the data (B-05).
- Two orthogonal junctions on one flake show that the contrast follows the current direction and not a crystal axis (C-02).
- PtTe2 is a centrosymmetric type-II Dirac semimetal in bulk (A-01).

Methods done well: a zero-field and a perpendicular-field reference, orthogonal junctions on one flake, a mirrored-disorder test in the simulation (Fig. S14), and a statement that the P and T relations are operational ones.

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: The mechanism is not singled out (D-01, D-05)

The measured angle law (largest with the field along the current, zero across) is what a flux dipole gives, but also what Rashba coupling gives when the potential differs along the current: Rasmussen et al. show this symmetry case and an example with exactly that angle dependence [C-001]. The paper's argument against spin-orbit coupling (the axis rotates by 90°) applies when disorder across the width dominates, as in Bi2Se3 [C-005]. The paper's own phenomenology needs only unequal contact regions (JL ≠ JR), and fB is a free input. Weak spin-orbit coupling in bulk PtTe2 makes the flux dipole plausible, and it may well be right; "unlikely" for spin-orbit coupling rests on that prior, not on a test. A junction with a different electrode thickness or flux-release holes, as used by Suominen et al. for perpendicular focusing [C-002], would test it.

#### I-2: Robustness is not shown in the experimental regime (D-03)

Figs. S8–S13 use simulated in-plane fields of 0.005–0.25 T, which by the paper's own conversion are 0.07–3.5 mT, against 5–70 mT measured. Their asymmetries are 0.001–0.04; the data and Fig. 2(e) are about 0.14–0.3. The linear scaling is tested to nx·fB·B ≈ 0.13 T, while the main figures use B = 3 T for 42 mT, where the SI says the angular profile distorts. fB, nx and g for the main figures are not given. At experimental strength the angle dependence is shown for one disorder realization. What is established is weak-dipole robustness.

#### I-3: Longer junctions: Fig. S5 disagrees with the stated angle convention (C-03)

With θ = 0 defined as the current direction, Fig. S5(f) (1.6 µm) has |Idiff| = 0.73 and 0.78 µA at 90° and 270° and 0.04 µA at 180°: the reverse of Fig. 2(c). Fig. S5(c) (1.2 µm) peaks at 120° and 330° with minima at 30° and 210°. The maps in the same figure do show more asymmetry with the field along the current, so an unstated angle offset is a likely explanation. For the 1.6 µm junction an offset does not remove every mismatch: the parallel-field map peaks near 10.4 µA, where the offset curve gives about 8.4 µA. The figure needs its angle reference stated and its data checked.

![SI Fig. S5, maps and angle plots for the two longer junctions](figures/fig_s5.png)

*Compare the red |Idiff| curve in (f) with the paper's convention: it is largest at 90° and 270°. From SI Fig. S5 of Tsai et al., arXiv:2608.16414v2; CC BY 4.0; cropped.*

#### I-4: Novelty and framing (E-01, E-03)

Asymmetry against in-plane angle, its mirroring on field reversal, a Fraunhofer-to-SQUID change and a flux-dipole model were reported for Al/InAs junctions [C-002], with the symmetry analysis in [C-001]; the paper cites both but not for the measurement. The new element is that here the perpendicular field leaves the pattern symmetric. The field angle selects whether I(Bz) is symmetric; it does not select which operation is probed, since P and T comparisons are possible at every angle, and T holds by reciprocity everywhere.

## 4. Minor and cosmetic points

- The inference that g is small (D-04) does not follow: Eq. (S14) takes the field of Eq. (S4), which holds the simulated in-plane field, about 71 times the experimental one (Eq. S28). At g = 2 and 3 T the splitting is 2 × 57.9 µeV/T × 3 T = 0.35 meV, what g ≈ 140 would give at 42 mT. The quoted g of 10–100 is also a rough low-field estimate in a 17.5 nm flake, not a high-field bulk measurement [C-003].
- Current-reversal symmetry is shown without a difference signal. The Fig. 4(c) traces are offset by about 0.25 mT in Bz (in the T-related pair too, so an alignment fault), and |Idiff| is 1.3 µA at 0° against 1.7 µA at 180°. A diode effect reported in PtTe2 junctions [C-003] is not discussed.
- "Semiconducting behavior" is asserted with no transport data (A-02).
- The asymmetry "already below 10 mT" is not shown: the 5 mT trace is symmetric (B-01).
- Current-reversed data stop at 70 mT, not 100 mT (B-10).
- Fig. S2 does not test Eq. (3) in the orthogonal junctions (C-01).
- NiTe2: one junction, one field, one current sign (C-04).
- Calculated central-lobe modulation (about 4× at 42 mT) exceeds the measured (1.7× at 40 mT); the polar axes of Fig. 2(d) and 2(f) start at different values (D-02).
- The per-angle recentring sets any intrinsic peak shift to zero (A-04).
- Table S2 Wdis/t values do not follow from Eq. (S18) for three of five rows (D-06).
- Device area is 2.2 µm² in one place, 2.61 µm² in another; the field labels match neither (D-07).
- Data: the Zenodo record was restricted on 2026-12-26 (A-05).
- "Nonreciprocal transport" is suggested although reciprocal currents are reported (E-04).
- Labels: flux axis of Fig. 3(c,d) in ħ/2e (should be h/2e); SI 2.2 announces both current signs at 90° but Fig. S3(b) shows one; "Bz was swept downward from 500 mT" in SI 2.3 is presumably Bin; Eq. (S24) sign differs from the main-text A_n.
- Citations: Ref. [1] (a superconductor, by its title) is cited for time-reversal breaking in ferromagnets (not opened); Ref. [4], a classical exclusion-process model, does not speak to quantum states.

## 6. References

Ref. [24] contains the model ingredients and also the measurement the paper does not mention. Ref. [11] supports its use as background and bears against the spin-orbit exclusion. Refs. [29] and [30] support the exclusion only in part. Ref. [36] does not support the description of g as a high-field bulk measurement, and its diode result is not discussed by the paper. Refs. [19], [22], [23] support their use; [31] and [4] in part. Ref. [1] could not be read. Other references were not deep-dived.

## 7. Methods

Measurements: good angle and reference coverage; no scatter, repeats, sweep direction or readout description. Calibration: the tilt offset is convincing but applied per angle. Alternatives: crystal anisotropy is excluded; spin-orbit with contact asymmetry, unequal contacts and hysteresis are not tested. Simulation: reproduces the angle contrast; scaled Zeeman term, weak-field robustness scans, unstated parameters. Availability: files restricted, no code.

## 8. What would settle the open questions

Marked (*) is the smallest set for the Major findings; there is no Critical finding.

1. (*) A junction with different electrode thickness or flux-release holes (I-1).
2. (*) Simulations at the experimental dipole strength with a physical Zeeman energy (also settles D-04), several disorder realizations, and Rashba coupling with contact asymmetry and fB = 0; state fB, nx, g (I-1, I-2).
3. (*) The angle reference of Fig. S5 (I-3).
4. Ic+(Bz) − |Ic−(Bz)| and Ic(Bz, θ) − Ic(−Bz, θ+180°) with repeat scatter and one common field calibration (B-04, A-04).
5. (*) A stated comparison with Refs. [24] and [11] (I-4).
6. Normal-state transport, public data files and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: parallel field gives side-lobe asymmetry | established |
| B-05: generalized T relation | established (required by reciprocity) |
| B-06: two-fold angle dependence | established |
| B-08: perpendicular field restores symmetry | established |
| D-01: flux dipole plus disorder is the origin | established in part |
| E-01: no prior systematic means | established in part |
| E-02: symmetry map of P, T, PT | established (as a schematic summary) |
| E-03: geometry selects the operation probed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PtTe2 is a centrosymmetric type-II Dirac semimetal | 1 | Supported |  | High |
| A-02 | Semiconducting, highly doped channel | 2 | Unsupported | Minor | High |
| A-03 | Symmetric Fraunhofer pattern at zero in-plane field | 1 | Supported |  | High |
| A-04 | Field-offset calibration | 2 | Partially Supported | Minor | Medium |
| A-05 | Data are openly available | 1 | Contradicted | Minor | High |
| B-01 | Asymmetry already below 10 mT | 2 | Unsupported | Minor | High |
| B-02 | Parallel in-plane field gives a side-lobe asymmetry | 2 | Supported |  | High |
| B-03 | Reversing the in-plane field mirrors the asymmetry | 2 | Supported |  | High |
| B-04 | Current-reversal (P) relation remains fulfilled | 2 | Supported |  | Medium |
| B-05 | Generalized time-reversal relation | 1 | Supported |  | High |
| B-06 | Two-fold angular dependence, strongest parallel | 2 | Supported |  | High |
| B-07 | Effect grows from 30 to 40 mT | 1 | Supported |  | High |
| B-08 | Perpendicular field restores a symmetric pattern | 2 | Supported |  | High |
| B-09 | Parallel field: growth of asymmetry and SQUID-like pattern | 2 | Supported |  | Medium |
| B-10 | Response persists to about 100 mT | 2 | Partially Supported | Minor | Medium |
| C-01 | Generalized T correspondence in orthogonal junctions | 2 | Unsupported | Minor | High |
| C-02 | Asymmetry follows the field-current angle, not the crystal | 2 | Supported |  | High |
| C-03 | Longer junctions show the same angular dependence | 2 | Contradicted | Major | Medium |
| C-04 | NiTe2 junctions show similar responses | 2 | Partially Supported | Minor | Medium |
| D-01 | Mechanism: flux-dipole focusing plus disorder | 2 | Partially Supported | Major | Medium |
| D-02 | Calculations reproduce the angular dependences | 2 | Partially Supported | Minor | High |
| D-03 | Sufficient without fine tuning | 2 | Partially Supported | Major | Medium |
| D-04 | Zeeman coupling must be weak | 2 | Unsupported | Minor | High |
| D-05 | Spin-orbit plus disorder is unlikely | 2 | Partially Supported | Major | Medium |
| D-06 | Disorder strength estimate | 1 | Contradicted | Minor | High |
| D-07 | Effective field range | 1 | Contradicted | Minor | High |
| E-01 | No prior systematic means of breaking and restoring P and T | 2 | Partially Supported | Major | Medium |
| E-02 | Field-current symmetry map | 2 | Supported |  | Medium |
| E-03 | Reconfigurable symmetry-selective interferometer | 2 | Partially Supported | Major | Medium |
| E-04 | Application prospects | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rasmussen et al. 2016, arXiv:1510.05251 | full_text | confirmed |
| C-002 | Suominen et al. 2017, arXiv:1611.00190 | full_text | corrected |
| C-003 | Sivakumar et al. 2024, arXiv:2403.19445 | full_text | confirmed |
| C-004 | Zenodo record 23252653 | full_text | confirmed |
| C-005 | Assouline et al. 2019, arXiv:1806.01406 | full_text | confirmed |
| C-006 | Beach et al. 2021, OSTI copy | full_text | confirmed |
| C-007 | Paajaste et al. 2015, arXiv:1411.0990 | full_text | confirmed |
| C-008 | Chen et al. 2018, arXiv:1802.10389 | full_text | confirmed |
| C-009 | Yan et al. 2017, arXiv:1607.03643 | full_text | confirmed |
| C-010 | Chirolli et al. 2025, arXiv:2411.19338 | full_text | confirmed |
| C-011 | Wang et al. 2026, Nat. Commun. 17, 1310 | metadata | unverified |
| C-012 | Sakai and Akimoto 2026, arXiv:2512.03316 | abstract | confirmed |
| C-013 | Kashiwaya et al. 2019, arXiv:1907.03939 | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data were not available (Zenodo record restricted); all values were read from figures, with the reading uncertainties given.
- All deep-dived sources were read as arXiv or repository copies, not the published versions.
- Ref. [1] was not reached beyond its record. Refs. [3], [6]–[10], [12]–[16], [18], [20], [21], [25]–[27], [32]–[35] were not checked; [2], [5], [28] by record only.
- No search for later literature beyond the cited works was made, so the novelty statement is relative to those.
- The simulation was not rerun.
