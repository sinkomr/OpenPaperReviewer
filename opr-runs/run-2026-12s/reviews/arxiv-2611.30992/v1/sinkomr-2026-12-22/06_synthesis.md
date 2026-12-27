# Review of "Terahertz detection of magnon chirality in polycrystalline CsCuCl3"

| | |
|---|---|
| Paper | arXiv:2611.30992v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz magneto-transmission of a pressed CsCuCl3 powder pellet and finds that the field-dependent resonance absorbs one circular polarization strongly and the other not measurably. That result holds: the resonant dichroism follows the mode, the data exclude uniform precession about each grain's c axis, and an independent calculation made for this review agrees that precession should be circular about the field. Two statements go further than the evidence. The factor "more than 20" is not secured by the paper's own stated systematic uncertainty on the weak channel. The general statement that antiferromagnetic magnon chirality is accessible without a single crystal holds only where the Zeeman frequency exceeds the gap, and then it is handedness relative to the field, the same selection rule an ordinary paramagnet powder obeys.

**In plain language.** The authors shone two kinds of circularly polarized terahertz light on a pressed powder of a magnetic crystal in a strong field. One kind was absorbed and the other essentially not, which shows the magnetic wave in every grain turns around the field direction. The data do not firmly show a contrast as high as twenty to one. The finding applies to materials in a strong enough field, not to antiferromagnets in general.

## 2. What the paper establishes

- A single field-dependent magnetic resonance below TN, followed up to 60 K as paramagnetic resonance (B-01, B-02, B-03, E-01, E-03).
- A resonant circular dichroism that disperses with field, from 4.5 to 7 T (C-01).
- Uniform precession about each grain's own c axis is inconsistent with the data (C-03, C-05, C-06).
- In the classical spin-wave model, the upper mode is circular about the field for every grain orientation (D-01, D-02). This review reproduced that for a gap of 101 and 160 GHz at 5.5 and 7 T with the full helix: dark/active at most 0.005. This check is classical and was made here; it is not a published result.
- Methods done well: the processing is described step by step, the fit bias of the time window is quantified and applied to calculated spectra alike, powder phase identity is shown, and the limits on the gap are stated (A-02, A-03, A-05, D-03, D-07).
- The pellet very likely holds both handednesses, on the strength of published growth work (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The factor of 20 is not secured (C-04)

The line-center ratios give |dark/active| up to 0.04, but the supplement's line-shape fits give −0.17 to +0.13 at single fields and ±0.06 averaged over 5.5-7 T (−0.09 to +0.01 over 5-7 T), and the text adopts this spread as the systematic uncertainty (pp. 3, 16). A factor above 20 needs |dark/active| below 0.05. The dark channel carries structure of about 0.2 cm⁻¹ that does not follow the line. Taking the spread as a magnitude, the data support at least about 6 times at single fields from 5.5 to 7 T and about 17 times in the 5.5-7 T average. A negative dark absorption is unphysical, and the positive side alone would allow more than 20 in the 5-7 T average (+0.01), but not at single fields (+0.13) or over 5.5-7 T (+0.06). Repeated, interleaved analyzer runs and field reversal would settle it.

#### I-2: The general statement needs its condition (F-02)

The abstract and §7 say magnon chirality in antiferromagnets is thus accessible without a single crystal. The evidence is one compound, one branch, in the regime γB greater than the gap. There the measured handedness is the sense of precession about the applied field. For a powder of isolated isotropic-g spins in the same geometry only one handedness absorbs [C-002, not cited in the paper], so the selectivity is the field-dominated limit and carries no information on the crystal or helix handedness. §6 states the condition and says lattice-tied handedness would average out; the abstract and §7 should carry both. Wording that would stand: "where the Zeeman frequency exceeds the gap, the handedness of magnons relative to the field can be read from a powder".

## 4. Minor and cosmetic points

- D-05: the Δχ² values excluding a DM-only gap come from a model that needs g 7% above EPR and misses other data, so they are not reliable significances.
- D-08: §7 gives 70-91 and 98-125 GHz without saying that each reading fails part of the data (field sweeps by 7-15 GHz; 8-10.5 K points by 4-14 GHz).
- D-09: the offset from the free-spin line persists above TN, so the flattening of the fitted intercept is weak support for the EPR reading.
- F-03: "any weakly anisotropic magnet" is a generalization from one compound; the line must also be in the window and resolvable.
- F-04: a vanishing spin-current polarization does not exclude other electric-dipole mechanisms.
- A-04 (cosmetic): "same measurement" refers to a pair of separate runs.
- The half-sum agreement (C-02) is close to 1 by construction of E± and is not a test.
- The g tensor in §5.1 has gab greater than gc; S1 computes with gc = 2.14 greater than gab = 2.12. The paper puts the effect at 0.6% of the field scale.
- The temperature scaling uses β = 1/4; the cited neutron study reports 0.358 [C-007]. Table S2 suggests an effect of about 3 GHz.
- The abstract's "two to four times" is 1.8 at 5 T with the 81 GHz reading of the gap.
- Fig. 2d error bars do not include the systematic scatter; the 4.5 T half-difference (1.41) lies outside both predictions.

## 6. References

Records of all main-text references with identifiers match. Kousaka et al. 2014 [C-001], Schmidt et al. [C-004] and Miyake et al. [C-003] support their use. The Tanaka 1992 and 1985 papers [C-005, C-006] and Adachi et al. [C-007] were read only as abstracts; parameter values from the first two were not verified. Palme et al., source of the 98.5 GHz gap, was not opened [C-008, unverified]. Reference [16] carries a published correction [C-010, not read]; it is background only.

## 7. Methods

Polarimetry is adequate to show a large dichroism but not to bound the weak channel at the few-percent level (no field reversal or repeats reported). Referencing, windowing and fit-bias treatment are sound. The spin-wave model is sound on circular locking and weaker on line positions and the gap. Phase purity is shown; pellet texture is not measured. Data are offered on request only.

## 8. What would settle the open questions

1. Interleaved ±45° runs at both field polarities, with a paramagnetic reference (resolves I-1; also tests the sense of rotation).
2. State the γB greater than gap condition in abstract and conclusion, or show the onset of dichroism as γB/gap crosses 1, for example at low field with a lower-frequency source (resolves I-2).
3. A joint fit of a full-helix model to all sweeps, or a direct low-temperature measurement of the gap on the same powder.
4. Deposit raw time traces and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: the pellet holds both handednesses and all orientations | established (on published growth work, not measured here) |
| B-01: one line that moves up with field | established |
| C-04: one polarization absorbed more than 20 times as strongly | established in part |
| C-05: precession about each grain's own axis ruled out | established |
| D-01: Zeeman frequency locks the axis in every grain | established (theoretical for "every grain") |
| F-02: magnon chirality in antiferromagnets accessible without a single crystal | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Both handednesses and all orientations in the pellet | 1 | Supported | none | Medium |
| A-02 | Single-phase powder | 1 | Supported | none | High |
| A-03 | Resolution and echo suppression | 1 | Supported | none | High |
| A-04 | Both helicities from the same measurement | 1 | Partially Supported | Cosmetic | High |
| A-05 | Analyzer angle bound | 1 | Supported | none | Medium |
| B-01 | A single line that moves up with field | 1 | Supported | none | High |
| B-02 | Line position, strength and width at 8 K | 1 | Supported | none | High |
| B-03 | Only resonance to 1.05 THz | 1 | Supported | none | Medium |
| C-01 | Dichroism follows the mode | 2 | Supported | none | High |
| C-02 | Half-sum matches prediction | 1 | Supported | none | High |
| C-03 | Half-difference excludes grain-axis precession | 2 | Supported | none | Medium |
| C-04 | Active channel more than 20 times stronger | 2 | Partially Supported | Major | Medium |
| C-05 | Precession about each grain's own axis is ruled out | 2 | Supported | none | Medium |
| C-06 | Analyzer line separation | 2 | Supported | none | Medium |
| D-01 | Zeeman frequency locks the axis in every grain | 2 | Supported | none | Medium |
| D-02 | Dark fraction below 0.6% in the model | 1 | Supported | none | Medium |
| D-03 | DM-only gap | 1 | Supported | none | High |
| D-04 | Anisotropy from the single-crystal gap | 1 | Supported | none | Medium |
| D-05 | DM-only gap excluded for two ground states | 2 | Partially Supported | Minor | Medium |
| D-06 | Why the fits need g = 2.26 | 1 | Supported | none | Medium |
| D-07 | Single-crystal gap within the two readings | 1 | Supported | none | Medium |
| D-08 | Gap values in the conclusion | 2 | Partially Supported | Minor | High |
| D-09 | Flattening near TN favours the EPR reading | 2 | Partially Supported | Minor | Medium |
| E-01 | Line continues above TN | 1 | Supported | none | High |
| E-02 | Offset is not a field error | 1 | Supported | none | Medium |
| E-03 | Same transition above and below TN | 1 | Supported | none | Medium |
| F-01 | Handedness of excitations not measured before | 2 | Supported | none | Low |
| F-02 | Magnon chirality accessible without a single crystal | 2 | Partially Supported | Major | Medium |
| F-03 | Generalization to many frustrated magnets | 2 | Partially Supported | Minor | Medium |
| F-04 | No electroactive mode expected | 2 | Partially Supported | Minor | Low |
| F-05 | Polar phase at 14-16 T | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Kousaka et al., Crystal growth of chiral magnetic material in CsCuCl3, J. Phys.: Conf. Ser. 502, 012019 (2014) | full_text | confirmed |
| C-002 | J. Nehrkorn, A. Schnegg, K. Holldack, S. Stoll, General magnetic transition dipole moments for electron paramagnetic resonance, Phys. Rev. Lett. 114, 010801 (2015) | full_text | confirmed |
| C-003 | A. Miyake et al., Magnetic field induced polar phase in the chiral magnet CsCuCl3, Phys. Rev. B 92, 100406(R) (2015) | full_text | confirmed |
| C-004 | S. Schmidt et al., ESR modes in CsCuCl3 in pulsed magnetic fields, Solid State Commun. 108, 509 (1998) | full_text | corrected |
| C-005 | H. Tanaka, U. Schotte, K. D. Schotte, ESR modes in CsCuCl3, J. Phys. Soc. Jpn. 61, 1344 (1992) | abstract | confirmed |
| C-006 | H. Tanaka, K. Iio, K. Nagata, Electron paramagnetic resonance in the quasi-one-dimensional Jahn-Teller crystals. I. CsCuCl3, J. Phys. Soc. Jpn. 54, 4345 (1985) | abstract | confirmed |
| C-007 | K. Adachi, N. Achiwa, M. Mekata, Helical magnetic structure in CsCuCl3, J. Phys. Soc. Jpn. 49, 545 (1980) | abstract | confirmed |
| C-008 | W. Palme, F. Mertens, O. Born, B. Lüthi, U. Schotte, Magnetic resonances in CsCuCl3, Solid State Commun. 76, 873 (1990) | metadata | unverified |
| C-009 | C. M. Morris, R. Valdés Aguilar, A. V. Stier, N. P. Armitage, Polarization modulation time-domain terahertz polarimetry, Opt. Express 20, 12303 (2012) | abstract | confirmed |
| C-010 | Publisher Correction to C. Kim et al., Nat. Mater. 19, 980 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Raw data and code were not available; all numbers from data are as printed or read from figures.
- Palme et al. 1990 was not opened; Tanaka 1992, Tanaka 1985 and Adachi 1980 were read as abstracts only; several publisher hosts were not reachable from the session.
- The full-helix calculation is classical linear response with a fixed pitch and uniform damping, on a subset of gaps and fields; its code is not part of this review folder.
- The novelty search (F-01) was two web searches.
