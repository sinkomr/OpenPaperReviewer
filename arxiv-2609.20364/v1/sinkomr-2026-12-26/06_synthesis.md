# Review of "Superconductivity in Pb2-xBixPd Single Crystals"

| | |
|---|---|
| Paper | arXiv:2609.20364, v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports growth and characterization of Pb2−xBixPd crystals, 0.2 ≤ x ≤ 1.8, and concludes that the structure changes from the Pb2Pd type to the Bi2Pd type, that the superconductors are weakly coupled, type-II, isotropic s-wave, and that substitution matters little. The structural change, bulk superconductivity at x = 0.2, 0.4, 0.6 and 1.8, and the type-II character stand. The main problems are in the quantitative analysis and in the reach of the conclusions: the tabulated carrier densities and Fermi temperatures do not follow from the stated equations, the magnetization scales behind the lower critical field disagree, and isotropy and "across the doped range" go beyond data taken on four compositions down to about 0.6 Tc.

**In plain language.** The authors made a family of crystals mixing lead and bismuth and showed that several of them superconduct. Several numbers in the main table are wrong or do not follow from the method described; for example, two key lengths are printed ten times too large. The claim that all the samples superconduct in the same simple way is stronger than the measurements can show.

## 2. What the paper establishes

- Two structure types at the two ends of the series, with two-phase samples at x = 0.8 and 1.0 (A-02).
- Zero resistance at x = 0.2, 0.4, 0.6, 0.8, 1.0, 1.8 (B-01), and bulk superconductivity at x = 0.2, 0.4, 0.6, 1.8 from both magnetization and specific heat (B-04, D-01). Using two independent bulk probes is a strength.
- Type-II behaviour with κ ≈ 6–19 (C-03), and upper critical fields far below the Pauli limit (B-11).
- Gap ratios and specific-heat jumps consistent with weak coupling (D-04, D-05).
- Normal-state resistivity is well described by the parallel-resistor form (B-02), with disorder well above that of Pb2Pd (B-03).
- Also supported: morphology (A-06), the empirical HC2 fits (B-08), comparison of lengths with Bi2Pd once units are fixed (C-02), falling HC (C-04), dirty limit (C-07), monotonic HC1, γn and λ (C-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The electronic parameters do not follow from the stated equations (C-06)

The tabulated n, m* and ξ0/le are reproduced by Eqs. 13–15 with ξ0/le set to ξGL/le, so Eq. 16 was not applied: as written it gives ξ0/le of about 30 to 10⁴ at the tabulated n. No other n works either: with Eq. 16, the λ predicted by Eqs. 13–15 stays above about 620–5800 nm, against 171–509 nm from the critical fields (the equations are those of [C-007]; Topic 5). n, le, TF, and so the Uemura positions, are therefore not established. An overestimate of ρ0 by factors of more than 2 to 11 would remove the conflict with Eq. 16 but would change the tabulated values. Eq. 13 as printed also has NA in the numerator. **Resolution:** publish the solution procedure with corrected equations, or measure n by the Hall effect.

#### I-2: The lower critical field rests on magnetization data with inconsistent scales (B-07)

For x = 0.4 the inset of Fig. 4a has a Meissner slope nearly 30 times smaller than the signal in Fig. 3c at the same field and temperature. No demagnetization correction [C-009] or sample dimensions are given, although the x = 1.8 crystals are layered and the others are not, and data stop at 0.53–0.66 Tc. HC1 feeds λ, HC and κ. **Resolution:** raw M(H) with units, dimensions, demagnetization factor and criterion.

#### I-3: Isotropic s-wave is stated more strongly than the data allow (D-03)

Specific heat starts near 1.9 K (T/Tc ≈ 0.6), BCS curves are shown for x = 0.2 and 1.8 only, and no other gap structure is fitted. The data are consistent with a single BCS gap; they do not exclude moderate anisotropy or two gaps. The Bi2Pd study that reached a single-gap conclusion used several probes and much lower temperature [C-002]. **Resolution:** calorimetry or penetration depth below about 0.3 Tc.

#### I-4: Conclusions reach beyond the compositions and quantities studied (E-05, E-03)

"Across the doped range, all superconducting samples" rests on four of nine compositions; x = 1.2–1.6 have volume fractions of 1.3 % or less, and x = 0.8 and 1.0 are two-phase. "Minimal role" holds for Tc and gap ratio within 0.2–1.8, not for type, critical fields, lengths or volume fraction. **Resolution:** name the compositions and quantities.

#### I-5: Monotonic lattice expansion is shown for only part of the series (A-04)

Lattice parameters are given for x = 0.2, 0.4, 0.6 and 1.8; none for 0.8–1.6. **Resolution:** tabulate all nine.

## 4. Minor and cosmetic points

- **Coherence length and penetration depth are ten times too large (C-01).** Eq. 7 with HC2 = 0.429 T gives ξ = 27.7 nm for x = 0.2; Table I prints 277.12 nm. Eq. 6 with HC1 = 10.92 mT then gives λ = 171 nm against 1705.72 nm. The factor is ten for all four compositions, and the parent columns carry it too: the cited sources give Pb2Pd λ = 1011.2 Å, ξ = 1817 Å [C-001] and Bi2Pd λ = 132 nm, ξ = 23.2 nm [C-002]. κ and the comparison with Bi2Pd are unaffected, so no conclusion changes, but the text and Table I need correcting before the values are reused.
- Table I HC2(0) = 0.446 T for x = 1.8 disagrees with the 0.28 T of Fig. 4b; ξ and κ for that sample depend on it (B-09).
- "HC2(0) increased with higher doping" fails at x = 1.8 (B-10).
- The quoted 110 % volume fraction for x = 1.8 recomputes to about 81 % from Fig. 3c (B-05).
- Tc/TF increases from x = 0.2 to 0.6; the text says it decreased (C-08). Conventional superconductors are not those with Tc/TF ≥ 0.1 (C-09).
- The x = 0 column lists the type-I field of 34 mT as HC1 (C-05).
- Resistive onset differs from magnetic Tc by 0.4–0.5 K at x = 0.4 and 0.8; Fig. 5 plots x = 0.8 near 3.37 K although the text gives 3.67 K (E-01, E-02).
- The boundary at x = 1 is not sharp (A-07).
- Space groups: I4/mcm is No. 140 and I4/mmm No. 139; the paper exchanges them (A-03) [C-008].
- θD exceeds θR by 14–36 % (D-06). Specific-heat jump values per sample are not given (D-02).
- The contrast with "previous reports" is not supported by the sources read (E-04) [C-005, C-006].
- Orientation data are shown for two compositions (A-01); EDX does not show homogeneity (A-05); the low-fraction signals at x = 1.2–1.6 are unidentified (B-06).

## 6. References

[29] and [38] support the parent values except where the paper changes a unit or a quantity [C-001, C-002]. [28] and [4] do not support the contrast sentence [C-005, C-006]. [25] could not be read [C-011]. An earlier polycrystal study of x ≤ 0.6 [C-004], read as an abstract only, reports the same up-down Tc pattern; the paper cites it but does not compare.

## 7. Methods

XRD identifies the structure types but lacks refinement statistics. Magnetization and calorimetry give convincing bulk transitions; the HC1 data need units and demagnetization. HC2 and gap analyses are extrapolations from T/Tc ≳ 0.6. Derived parameters have unit and procedure errors. No uncertainties on Table I and no deposited data.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Raw M(H), sample shapes and demagnetization factors.
2. The procedure for Eqs. 13–16, or a Hall measurement.
3. Low-temperature calorimetry or penetration depth with alternative gap fits.
4. Lattice parameters and phase fractions for all compositions.
5. Corrected Table I units and x = 1.8 column.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: structural change I4/mcm to I4/mmm | established |
| A-04: monotonic lattice expansion | established in part |
| C-03: Bi substitution gives type-II superconductivity | established |
| D-03: isotropic single-gap s-wave | established in part |
| D-04: weak coupling | established |
| E-03: substitution plays a minimal role | established in part |
| E-05: all superconducting samples weakly coupled type-II isotropic s-wave | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal growth and quality | 1 | Partially Supported | Minor | Medium |
| A-02 | structural change with Bi content | 1 | Supported |  | High |
| A-03 | space-group numbers | 1 | Contradicted | Cosmetic | High |
| A-04 | monotonic lattice expansion | 1 | Partially Supported | Major | High |
| A-05 | EDX composition and homogeneity | 1 | Partially Supported | Minor | Medium |
| A-06 | morphology follows structure | 1 | Supported |  | Medium |
| A-07 | boundary between the two structures | 1 | Partially Supported | Minor | High |
| B-01 | zero resistance | 1 | Supported |  | High |
| B-02 | resistivity fit and Debye temperature | 1 | Supported |  | Medium |
| B-03 | disorder from RRR | 1 | Supported |  | Medium |
| B-04 | bulk superconductivity | 1 | Supported |  | High |
| B-05 | volume fraction of x = 1.8 | 1 | Contradicted | Minor | Medium |
| B-06 | superconductivity at x = 1.2–1.6 | 1 | Partially Supported | Minor | Medium |
| B-07 | lower critical field values | 2 | Partially Supported | Major | Medium |
| B-08 | upper critical field fits | 1 | Supported |  | Medium |
| B-09 | HC2(0) of x = 1.8 | 1 | Contradicted | Minor | High |
| B-10 | HC2 rises with doping | 1 | Contradicted | Minor | High |
| B-11 | orbital pair breaking | 1 | Supported |  | High |
| C-01 | coherence length and penetration depth | 2 | Contradicted | Minor | High |
| C-02 | lengths compared with Bi2Pd | 1 | Supported |  | Medium |
| C-03 | type-II from the GL parameter | 2 | Supported |  | High |
| C-04 | thermodynamic critical field falls | 1 | Supported |  | Medium |
| C-05 | parent Pb2Pd values in Table I | 1 | Contradicted | Minor | High |
| C-06 | Fermi-surface parameters | 2 | Contradicted | Major | High |
| C-07 | dirty limit | 1 | Supported |  | Medium |
| C-08 | trend of Tc/TF | 1 | Contradicted | Minor | High |
| C-09 | Uemura criterion | 1 | Contradicted | Minor | High |
| C-10 | non-monotonic parameters | 1 | Supported |  | Medium |
| D-01 | bulk superconductivity from specific heat | 1 | Supported |  | High |
| D-02 | size of the specific-heat jump | 1 | Partially Supported | Minor | Low |
| D-03 | isotropic s-wave gap | 2 | Partially Supported | Major | Medium |
| D-04 | weak coupling | 2 | Supported |  | Medium |
| D-05 | electron-phonon coupling constant | 1 | Supported |  | Medium |
| D-06 | θD close to θR | 1 | Partially Supported | Minor | High |
| E-01 | agreement of Tc between probes | 1 | Contradicted | Minor | High |
| E-02 | range of Tc | 1 | Partially Supported | Minor | High |
| E-03 | minimal role of substitution | 2 | Partially Supported | Major | High |
| E-04 | contrast with previous reports | 1 | Unsupported | Minor | Medium |
| E-05 | all superconducting samples, one state | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Arushi et al. | full_text | confirmed |
| C-002 | Kacmarcik et al. | full_text | confirmed |
| C-003 | Biswas et al. | full_text | confirmed |
| C-004 | Wang and Tang | abstract | confirmed |
| C-005 | Hobou et al. | full_text | confirmed |
| C-006 | Sato and Ando | full_text | confirmed |
| C-007 | Mayoh et al. | full_text | confirmed |
| C-008 | spglib 2.8.0 space-group database (A. Togo and co-workers) | full_text | confirmed |
| C-009 | Prozorov and Kogan | full_text | confirmed |
| C-010 | Chamorro et al. | abstract | confirmed |
| C-011 | Wu et al. | metadata | unverified |

## Appendix C: Limits of this review

- References were read as arXiv versions, not published ones; [41] as an abstract; [25] not read; [26], [27], [57] not opened.
- [4] was searched by keyword, not read through.
- Values read from plots carry the stated reading uncertainties; ρ0 for the solution of Eqs. 13–16 is read from Fig. 3a (about ±0.01 mΩ·cm).
- Raw data were not available. Volume fractions for x = 0.8–1.6 could not be recomputed.
- Space-group numbers were checked against the spglib database, not the printed International Tables.
