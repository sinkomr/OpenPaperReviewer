# Review of "Effect of Indium doping on structural and thermoelectric properties of SnTe"

| | |
|---|---|
| Paper | arXiv:2604.11117, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports four Sn1-xInxTe samples (x = 0, 0.02, 0.04, 0.05), their X-ray diffraction analysis and room-temperature resistivity and thermopower. The data show a rocksalt majority phase, (200) peaks that broaden with x, and a small monotonic fall in refined lattice parameter. The two results singled out in the abstract are not established: no phase fraction is reported for the "maximum host phases" at x = 0.04, and the power factor there exceeds that at x = 0.02 by only 4% with no uncertainty. The embedded phases are never identified. The most important single gap is that the refinements and transport measurements are reported only as final numbers.

**In plain language.** The authors added a little indium to tin telluride, a material that turns heat into electricity. They show the crystal shrinks slightly. They do not show the data behind their statement about extra phases, and cannot yet say which of two indium levels works best.

## 2. What the paper establishes

- The samples' main phase has the rocksalt structure (narrower form of A-03).
- The (200) width rises with nominal In content (B-01), and the refined lattice parameter falls (B-04), in the direction published data predict.
- The plotted power factors follow from the plotted S and ρ (C-04, apart from axis units).
- The cited ZT of In-doped SnTe is what the source reports (D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Embedded phases and host-phase ranking are not shown (A-04, A-05)

The abstract states that refinement reveals a minute amount of embedded phases and that x = 0.04 has the most host phase. No phase is named, no fraction or agreement factor is given, and no fitted pattern is shown; Fig. 1a has no visible extra reflection and Sec. 3 calls the samples single phase. Refinement plots and a table of weight fractions with uncertainties would resolve it.

### 3.2 Major

#### I-2: The power-factor ranking is not resolved and the transport data are undocumented (C-01, C-05)

Fig. 2d gives 0.259 (x = 0.02) and 0.270 (x = 0.04) mW m⁻¹ K⁻², a 4% difference, with no uncertainty, method or specimen count. The undoped sample has S ≈ 2.5 µV/K, against about 34 µV/K near 315 K for undoped SnTe of similar ρ in a preprint [C-003]; its power factor (about 0.002) is some two orders of magnitude below the value from that work (0.31). The large rise from x = 0 in Fig. 2d therefore rests on an anomalous baseline. Replicates and a reference-material check would resolve it.

#### I-3: How much In entered the lattice is not established (B-05)

The contraction, 0.0034 Å at x = 0.05, is about half of the roughly 0.0065 Å expected from a linear a(x) through the published x = 0.7 value [C-004] (calculation; assumes linearity and unchanged vacancy content). No composition measurement is reported, and X-rays hardly distinguish In from Sn. ICP or WDS analysis of the matrix would resolve it.

#### I-4: The strain and dislocation analysis and its causes (B-07, B-08)

Only outputs are plotted: no W-H plots, contrast factors or instrumental correction. The relative dislocation densities (1.00, 1.45, 1.77, 1.93) match the squared strain ratios (1.00, 1.45, 1.76, 1.92); this is roughly expected if contrast factors change little, so the density curve adds little independent evidence. No data separate embedded phases from alloying or processing strain. The plots and inputs, and phase fractions per sample, would resolve it.

#### I-5: Electronic mechanism and structure-transport link are asserted (C-03, D-01, D-02)

No Hall data, Pisarenko analysis or calculation is presented. An In resonant level in SnTe is supported by other work [C-001], but nothing shows it here, or that embedded phases cause it. Hall measurements versus x and an analysis linking them to ρ and S would resolve it.

## 4. Minor and cosmetic points

- A-01: at the stated 973 °C, SnTe is molten [C-002]; either the route is melt-quenching or the unit should be K.
- A-02: no evidence that quenching prevented segregation.
- A-03: "single phase" conflicts with the embedded phases.
- B-02: other causes of broadening are not excluded.
- B-03: the plotted (200) shift (0.061°) is about four times what Fig. 2a implies (0.016°).
- B-06: tabulated atomic radii make In larger than Sn [C-005]; van der Waals radii are ordered the other way.
- C-02: "ρ decreases but S increases" holds for x = 0.02 and 0.04 against x = 0, not between doped samples.
- C-06: the Summary says the 4% sample has maximum S; Fig. 2c puts it at x = 0.02 (probably a slip for "power factor").
- C-04: the PF axis should read mW m⁻¹ K⁻²; the S axis values are in V/K.
- Reference [1] may be a book review cited under the book's author (unverified: record only [C-009]).

## 6. References

Reference [13] supports its use. The other references are background to the introduction; their records match apart from [1] [C-009], and they were not opened.

## 7. Methods

Rocksalt indexing and the power-factor arithmetic are sound. Synthesis temperature and composition, refinement reporting, line-profile analysis, transport measurement and uncertainties all have gaps (05_methods.md).

## 8. What would settle the open questions

1. Refinement plots, phase identities and weight fractions with uncertainties (resolves I-1).
2. Repeat S and ρ with a reference material and several specimens, including x = 0.
3. Matrix composition by ICP or WDS.
4. Hall measurements versus x.
5. W-H plots with instrumental correction.

Item 1 is the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: embedded phases present | not established |
| A-05: x = 0.04 has most host phase | not established |
| B-04: lattice parameter falls with In | established |
| B-05: In substitutes for Sn | established in part |
| C-05: x = 0.04 has highest PF | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis route | 1 | Contradicted | Minor | Medium |
| A-02 | Purpose of quenching | 1 | Unsupported | Minor | Medium |
| A-03 | Single phase | 1 | Partially Supported | Minor | High |
| A-04 | Embedded phases | 1 | Unsupported | Critical | High |
| A-05 | Most host phase at x = 0.04 | 1 | Unsupported | Critical | High |
| B-01 | (200) width grows | 1 | Supported | none | Medium |
| B-02 | Cause of broadening | 1 | Partially Supported | Minor | Medium |
| B-03 | Peak shift and lattice parameter | 1 | Partially Supported | Minor | High |
| B-04 | Lattice parameter falls with In | 1 | Supported | none | Medium |
| B-05 | Substitution of Sn by In | 1 | Partially Supported | Major | Medium |
| B-06 | Atomic radius argument | 1 | Partially Supported | Minor | Medium |
| B-07 | Strain and dislocation density estimate | 2 | Partially Supported | Major | Medium |
| B-08 | Cause of strain and dislocations | 2 | Unsupported | Major | High |
| C-01 | Room-temperature ρ and S | 2 | Partially Supported | Major | Medium |
| C-02 | ρ falls, S rises | 1 | Partially Supported | Minor | High |
| C-03 | Band-structure explanation | 2 | Unsupported | Major | High |
| C-04 | PF from ρ and S | 1 | Partially Supported | Minor | High |
| C-05 | Highest PF at x = 0.04 | 2 | Partially Supported | Major | High |
| C-06 | Maximum S at 4% | 1 | Contradicted | Minor | High |
| D-01 | Resonant level and Fermi shift | 2 | Partially Supported | Major | Medium |
| D-02 | Structure and transport corroborated | 2 | Unsupported | Major | High |
| D-03 | Cited ZT of In-doped SnTe | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2013 | full_text | corrected |
| C-002 | Wang et al. 2025 | full_text | confirmed |
| C-003 | Jamwal et al. 2023 | full_text | confirmed |
| C-004 | Smylie et al. 2019 | full_text | confirmed |
| C-005 | pymatgen element data | full_text | corrected |
| C-006 | McCusker et al. 1999 | metadata | unverified |
| C-007 | Ungár and Borbély 1996 | metadata | unverified |
| C-008 | Borup et al. 2015 | metadata | unverified |
| C-009 | Cannella 1974, Physics Today (record for reference [1]) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data, refinement files or supplementary material exist to check.
- Figure values were read from the embedded images.
- C-006 to C-008 (standard-practice benchmarks) were not opened; no verdict rests on them alone.
- C-009 was checked as a record only; the remark on reference [1] is unverified.
- References [1]-[12] were checked as records only.
- The published transport comparison is a single preprint with a different synthesis; the linear a(x) comparison extrapolates from x = 0.7.
- The 4% power-factor difference is judged against typical measurement practice, not a verified uncertainty budget.
