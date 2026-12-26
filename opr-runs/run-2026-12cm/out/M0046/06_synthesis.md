# Review of "Semimetal to Topological Surface State transition in Bi0.85Sb0.15(111)"

| | |
|---|---|
| Paper | arXiv:2612.37455v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium (Phases 0–6), 1.5 as reported by the tool (Phase 7) |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 35 T, sub-100 mK magnetotransport on a 41 nm (100 BL) and a 1.6 nm (4 BL) Bi0.85Sb0.15(111) film. It says both change from a semimetal near 15 T, the thick film into a quantum Hall system and the thin one into a topological surface state (TSS) with a π Berry phase, with a common oscillation field and a Zeeman-to-cyclotron ratio of 1.6. The integer quantum Hall effect in the 100 BL film is clear and is reproduced by the deposited raw data. The 4 BL oscillations are shifted by half a period from those of the thick film, as a π phase would give, but the identification of a topological surface state is not established: the 4 BL Hall measurement does not behave consistently under field reversal, and nothing else separates the 4 BL carriers from a spin-split two-dimensional gas. No transition at 15 T to a single surface band is demonstrated in the thin film.

**In plain language.** The thick film behaves as a good two-dimensional conductor, with the stepped Hall resistance expected in a strong magnetic field. The very thin film shows an interesting difference in its oscillations, but these measurements do not show that it becomes a special "topological" conductor in high field. Some plotted and quoted numbers need correction.

## 2. What the paper establishes

- Integer quantum Hall plateaus ν = 2–5 with vanishing ρxx at ν = 3, 4, 5 in the 100 BL film (B-01, B-02), consistent with N ≈ 2.0×10^12 cm^-2 and no extra valley degeneracy (B-03). A ν = 6 plateau develops on rotation, visible in the deposited Hall data (B-08).
- A second, opposite-sign carrier population matters at low field in the 100 BL film and not above about 15 T (part of B-05).
- The 4 BL film shows large ρxx oscillations at fields comparable to the 100 BL features, with maxima near integer F/B (C-09) and with minima where the thick film has maxima (part of C-03).
- The two films oscillate at the same field to within a few per cent (C-01).
- Odd-filling gaps of the 100 BL film close on tilting, giving EZ/ħωc = 1.6±0.1 (D-03).
- Growth and film structure are supported by the group's earlier work (A-01, F-04), and the raw sweeps are openly deposited (A-05), which is a real strength.

## 3. Main problems

### 3.1 Critical

#### I-1: No demonstrated transition to a single topological surface band (C-04, C-05)

The change at 15 T in the 4 BL film is mainly growth of the oscillation amplitude. Maxima below 15 T already sit at integer F/B, so the phase does not change there. No zero-degree Hall trace is shown, and the raw one has large oscillations but no step to a new level. Transport does not locate carriers at Γ. The paper uses a spin degeneracy of 2 and level pairs n↑, n↓ for the 4 BL film, the structure of an ordinary spin-split 2D gas, not of one helical Dirac cone [C-001]. Gate or thickness dependence, or a reliable two-band analysis of the 4 BL tensor, would be needed.

### 3.2 Major

#### I-2: The π Berry phase is shown only as a phase shift in ρxx (C-03)

The 4 BL maxima (F = 80±2 T, intercept 0.12±0.14) and the four minima above 14 T (81±6 T, −0.47±0.30, one standard error) do place the ρxx minima near half-integer F/B, and σxx formed from Fig. 3 has its minima at the same fields. That tensor comes from contacts that fail a field-reversal check (I-3), the fit spans only a few low levels, and the carriers are not identified. A reliable σxx on a second device would settle it [C-001].

![Fan diagrams refitted](figures/fan_refit.png)

*What to look at. Right: the fifth 4 BL point (lowest field) is what moves the free fit away from the paper's line; it lies between two integer maxima and is not a reliable index 6. Left: the 100 BL re-indexing of I-5. Redrawn by this review from points read off Fig. 2d of Holmes et al., arXiv:2612.37455v1 (CC BY 4.0).*

#### I-3: 4 BL contacts do not give a trustworthy tensor (A-03, C-06)

At 27.3° the 4 BL ρxx differs by factors of 1.3 to 2.8 between field directions, against the statement of correct symmetry. From 17 to 27 T the raw Hall signal is about +3 kΩ in both directions, so the "quenched" 0.2–0.3 kΩ is a small antisymmetric remainder [C-017].

#### I-4: The semimetal-to-semiconductor transition at 15 T is narrower than stated (B-05)

The data support a hole channel that stops mattering at high field. The criterion used (zero ρxx and plateaus) is also just where quantum Hall states become resolved.

#### I-5: 100 BL Landau indices at low field (B-06)

The minima at 10.3 and 8.3 T are indexed 7 and 8 but have F/B = 8 and 10. Re-indexed, the data are linear (83±2 T, intercept −0.08±0.13), and the "deviation at the transition" disappears.

#### I-6: Fundamental field equality (C-01)

Both films have Bf of about 40–41 T, equal within the ±1.3 T of Table I, not to ±0.4 T.

#### I-7: Tilted-field comparison of the two films (D-04, D-05, D-06)

The ν = 5 splittings of the two films close at similar angles. For ν = 3 the 4 BL upper minimum fades to a shoulder from about 32°, earlier than in the 100 BL film, and no 4 BL angle or uncertainty is derived. In Fig. 7 several 4 BL "minima" above 1/cos θ = 1.18 are shoulders, some carry 100 BL angle labels, and one is the end of a sweep. The ratio 1.6 is established for the 100 BL electrons, not for a TSS.

#### I-8: "Similar g, effective mass and transition properties to bulk" (D-07)

Tilting gives only the product g m*/me, and no bulk crystal was measured. Read as a comparison with the 100 BL film, which the paper treats as bulk-derived quantum-well states, the similarity holds for Bf and roughly for g m*, not for g and m* separately.

#### I-9: Bulk values (D-08)

3.2/250 is 0.013, not 0.009, and the cited source, which concerns Bi, gives a ratio near 1 for L electrons, not 1.6 [C-006].

## 4. Minor and cosmetic points

- A-04: angle confirmation by Hall effect is not shown.
- C-02: the stated 41.2 T and −0.5 follow only without the fifth plotted 4 BL point, and need uncertainties.
- B-04: Eq. (1) is the high-field two-carrier limit; the text justifies it as low-field. 522 vs 506 Ω/T.
- B-07: admixture "through the bulk" is not shown.
- C-08: RH of the 4 BL film depends on contact set (about 135–215 Ω/T).
- C-10: the factor of two borrows the hole density from the thick film, and the hybridized case (gv = 2) would double the density of Table I.
- C-11: Ref. 14 reports that S1 returns to the Fermi level only between 10 and 30 BL [C-002], against its use to support S1 pockets near M in the 4 BL film.
- E-01: the Fig. 8c points are not linear in 1/B, so a 9 T SdH frequency is not supported.
- D-01, D-02: the same sweeps are labelled 39.5°/34.5° (100 BL) and 37.0°/32.0° (4 BL).
- E-02: 4.5 meV diamagnetic shift is not possible in a 1.6 nm film with the quoted masses.
- E-03: "absence of true quantum Hall states in the case of the 100 BL device" should presumably read 4 BL.
- F-01: Ref. 28 says nothing about carrier densities. F-03: Ref. 14 has no 100 BL ARPES. F-05: the NISQ outlook rests on I-1.
- Reference list: Ref. 1 article number is 79, not 19 [C-018]; Ref. 12 is Science 323, not 322 [C-014].
- The abstract speaks of "a series of" devices; data from two are shown.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. 9, 11, 12, 15, 16, 19, 22 support their use. Refs. 13, 27, 30 support part of it. Ref. 14 supports the growth and gap statements and contradicts the S1-pocket statement. Refs. 28 and 33 do not support what they are cited for. Ref. 18 (abstract only) and Ref. 34 (record only) could not be judged.

## 7. Methods

Growth, high-field low-temperature measurement, 100 BL quantization and open raw data are sound. The gaps are in the 4 BL tensor (field-reversal asymmetry), Landau indexing and fit uncertainties, angle bookkeeping between figures, and consistency of quoted values.

## 8. What would settle the open questions

Items 1–3 are the smallest set for I-1 and I-2.

1. A 4 BL device (or contact set) passing reciprocity, with ±B ρxx and ρxy, converted to σxx.
2. Free fan fits and FFTs of σxx with the extrema tabulated.
3. A probe that separates surface from confined carriers: gating, a thickness series, or densities matched to ARPES of the same wafer.
4. One angle per sweep and a corrected Fig. 7.
5. Two-band analysis and temperature dependence through 10–20 T; separate m* from amplitude temperature dependence.
6. Correct Fig. 2d indices, the m* arithmetic, and Refs. 1, 12, 14, 28, 33 usage.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 100 BL integer quantum Hall plateaus | established |
| B-05: semimetal-to-semiconductor transition at 15 T | established in part |
| C-01: same fundamental field, 41.2±0.4 T | established in part |
| C-03: TSS with π Berry phase | established in part (phase shift in ρxx only) |
| C-04: semimetal-to-TSS transition in 4 BL | not established |
| C-05: one surface band at Γ | not established |
| D-05: ratio 1.6±0.1 for TSS states | established in part (100 BL electrons only) |
| D-07: TSS g, m*, transition like bulk | established in part (Bf and g m* against the 100 BL film) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial films | 1 | Supported |  | Medium |
| A-02 | Measurement conditions | 1 | Supported |  | Medium |
| A-03 | Field-direction symmetry | 2 | Contradicted | Major | High |
| A-04 | Angle calibration | 2 | Unsupported | Minor | Medium |
| A-05 | Data deposit | 1 | Supported |  | High |
| B-01 | Quantized plateaus | 1 | Supported |  | High |
| B-02 | Dissipationless states | 1 | Supported |  | High |
| B-03 | Quantum-well 2DEG, single valley | 2 | Supported |  | Medium |
| B-04 | Carrier densities | 2 | Partially Supported | Minor | High |
| B-05 | Semimetal-to-semiconductor transition | 2 | Partially Supported | Major | Medium |
| B-06 | Fan-diagram deviation marks the transition | 2 | Contradicted | Major | High |
| B-07 | Peaks between plateaus | 1 | Partially Supported | Minor | Medium |
| B-08 | Plateau at ν = 6 on rotation | 1 | Supported |  | Medium |
| C-01 | Same fundamental field | 2 | Partially Supported | Major | High |
| C-02 | Least-squares fit of 4 BL | 2 | Partially Supported | Minor | Medium |
| C-03 | π Berry phase | 3 | Partially Supported | Major | Medium |
| C-04 | Semimetal-to-TSS transition | 3 | Unsupported | Critical | High |
| C-05 | One surface band at Γ | 3 | Unsupported | Critical | High |
| C-06 | Quenched Hall effect | 3 | Unsupported | Major | Medium |
| C-07 | No quantum Hall plateau in 4 BL | 1 | Supported |  | Medium |
| C-08 | 4 BL semimetallic Hall density | 2 | Partially Supported | Minor | High |
| C-09 | Integer maxima in 4 BL | 1 | Supported |  | High |
| C-10 | Two surfaces explain factor of two | 2 | Unsupported | Minor | Medium |
| C-11 | S1 pockets seen by ARPES | 2 | Contradicted | Minor | High |
| C-12 | No valley degeneracy in S1 | 2 | Supported |  | Medium |
| D-01 | Odd gaps close with tilt | 2 | Partially Supported | Minor | High |
| D-02 | g m* from coincidence | 2 | Partially Supported | Minor | Medium |
| D-03 | Zeeman/cyclotron ratio, 100 BL | 2 | Supported |  | Medium |
| D-04 | Same closing angle in both films | 3 | Partially Supported | Major | Medium |
| D-05 | Ratio 1.6 for TSS states | 3 | Partially Supported | Major | Medium |
| D-06 | Fig. 7 extrema of 4 BL | 2 | Contradicted | Major | Medium |
| D-07 | TSS like bulk | 3 | Partially Supported | Major | Medium |
| D-08 | Agreement with bulk values | 2 | Contradicted | Major | High |
| E-01 | 9 T bulk oscillation | 2 | Contradicted | Minor | High |
| E-02 | Diamagnetic shift size | 1 | Contradicted | Minor | High |
| E-03 | Explains missing quantum Hall states | 2 | Contradicted | Minor | High |
| F-01 | Densities equal per Ref. 28 | 2 | Unsupported | Minor | High |
| F-02 | Above hybridization gap | 2 | Supported |  | Medium |
| F-03 | Wafers measured by ARPES | 1 | Partially Supported | Cosmetic | High |
| F-04 | Gap increased by confinement | 1 | Supported |  | High |
| F-05 | Use in NISQ devices | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Ando, Topological Insulator Materials, J. Phys. Soc. Jpn. 82, 102001 (2013) | full_text | confirmed |
| C-002 | P. Corbae et al., Hybridization gap approaching the two-dimensional limit of topological insulator BixSb1-x, arXiv:2409.11705 (2024) | full_text | confirmed |
| C-003 | L. Baringthon et al., Topological surface states in ultrathin Bi1-xSbx layers, Phys. Rev. Mater. 6, 074204 (2022) | abstract | confirmed |
| C-004 | H. M. Benia et al., Surface band structure of Bi1-xSbx(111), Phys. Rev. B 91, 161406 (2015) | full_text | confirmed |
| C-005 | J. E. Moore and L. Balents, Topological invariants of time-reversal-invariant band structures, Phys. Rev. B 75, 121306 (2007) | full_text | confirmed |
| C-006 | Y. Fuseya et al., Origin of the large anisotropic g factor of holes in bismuth, Phys. Rev. Lett. 115, 216401 (2015) | full_text | confirmed |
| C-007 | J. C. Y. Teo, L. Fu and C. L. Kane, Surface states and topological invariants in three-dimensional topological insulators: Application to Bi1-xSbx, Phys. Rev. B 78, 045426 (2008) | full_text | confirmed |
| C-008 | K. Lee et al., Electron and hole mobilities in semimetallic bismuth nanowires, Phys. Rev. B 82, 245310 (2010) | abstract | confirmed |
| C-009 | R. Yoshimi et al., Quantum Hall effect on top and bottom surface states of topological insulator (Bi1-xSbx)2Te3 films, Nat. Commun. 6, 6627 (2015) | full_text | confirmed |
| C-010 | H. S. Inbar et al., Structural inversion asymmetry in epitaxial ultrathin films of Bi(111)/InSb(111)B, Phys. Rev. Mater. 9, 054202 (2025) | full_text | confirmed |
| C-011 | J. T. Dong et al., Strain solitons in an epitaxially strained van der Waals-like material, Nano Lett. 24, 4493 (2024) | full_text | confirmed |
| C-012 | Y. Liu and R. E. Allen, Electronic structure of the semimetals Bi and Sb, Phys. Rev. B 52, 1566 (1995) | abstract | confirmed |
| C-013 | C. A. Hoffman et al., Semimetal-to-semiconductor transition in bismuth thin films, Phys. Rev. B 48, 11431 (1993) | abstract | confirmed |
| C-014 | D. Hsieh et al., Observation of unconventional quantum spin textures in topological insulators, Science 323, 919 (2009) | full_text | confirmed |
| C-015 | D. Hsieh et al., A topological Dirac insulator in a quantum spin Hall phase, Nature 452, 970 (2008) | full_text | confirmed |
| C-016 | Y. Yamaguchi et al., Insulating behavior in the quantum limit state of Bi1-xSbx (x ~ 0.04) in the vicinity of semimetal-semiconductor transition, J. Phys. Soc. Jpn. 94, 043701 (2025) | metadata | unverified |
| C-017 | S. Holmes, Semimetal to Topological Surface State transition in Bi0.85Sb0.15(111), data set, Zenodo (2026) | full_text | confirmed |
| C-018 | J. Preskill, Quantum Computing in the NISQ era and beyond, Quantum 2, 79 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 13, 18, 19, 27 read as abstracts only; Ref. 34 only as a record. Publisher pages refused access; the HAL and OakTrust copies are on hosts this environment blocks.
- Other sources were read as arXiv versions; published versions were not opened.
- Refs. 5, 23, 24 and most background references were not opened.
- The raw-data analysis assumes the deposit's column labels, gains and L/W values (8.5, 8.0), and currents from its file list (100 BL: 10 nA for the 26 November sweeps, 12 nA for later ones; 4 BL: 20 nA). It was not checked with the authors. Which contacts and sweeps the paper's figures use was inferred by matching peak positions.
- Extrema and fit uncertainties are this review's estimates (1 standard error); scripts are not part of the review folder.
- No numerical re-analysis of 100 BL Hall data after the change of contacts was attempted beyond what is stated.
