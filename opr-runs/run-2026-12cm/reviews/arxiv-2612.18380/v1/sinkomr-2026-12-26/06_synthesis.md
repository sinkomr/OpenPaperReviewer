# Review of "Complex Structural Evolution and Compressibility of β-Cu₂V₂O₇ under Pressure"

| | |
|---|---|
| Paper | arXiv:2612.18380v1 (journal version Inorg. Chem. 65, 26766, doi:10.1021/acs.inorgchem.6c05246 [C-016]; only its record and abstract read) |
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

The paper follows β-Cu₂V₂O₇ by single-crystal diffraction in helium to 12.6 GPa and reports β → β′ (0.3 GPa) → γ′ (3.3 GPa) → γ″ (8.4 GPa), with DFT support. The phase sequence, the new cells and most structural detail hold up: bond distances recompute from the tabulated coordinates. Several compressibility results do not hold as written. Most important, the paper's own β′ cell volumes give a bulk modulus near 104 GPa, not 88 GPa; the β-phase value rests on two points; and a stepwise stiffening across the high-pressure phases is not established. The increase in stiffness from β to the high-pressure phases does hold. No finding is Critical.

**In plain language.** Squeezing this copper vanadate in helium makes it change crystal structure three times, and the evidence for those changes is good. Some of the stiffness numbers are reported more precisely, or differently, than the data allow, although the new forms are clearly stiffer than the starting one. Why an earlier experiment saw something else is still open, as the paper says.

## 2. What the paper establishes

- A transition from β to a new C-centred monoclinic cell between 0.2 and 0.3 GPa with a 9.0 % volume drop (B-01, B-02); its CuO₆/CuO₅ and VO₄/VO₅ content (B-03, B-05).
- A triclinic γ′ phase at 3.3 GPa, distinct from the earlier γ (B-06, B-07), and a discontinuous change to γ″ at 8.4 GPa (B-08); return to the β′ cell on release (B-12).
- Over the sequence as a whole, coordination rises and volume collapses (B-11). This comes from β→β′→γ′; γ′→γ″ keeps the coordination and changes volume by about 1 %, as p. 17 and p. 23 say.
- A γ″ modulus of about 103 GPa, provided V0 is held near 122.7 Å³ or B0′ is near 4 (C-11).
- To the extent searched, these high-pressure cells are new (F-01).
- DFT reproduces cells and bond lengths closely (C-05, D-12), puts β′ and γ close in energy at low pressure (D-03, D-04, D-07), and finds β′ mechanically and dynamically stable (D-09 to D-11; the elastic matrices were rechecked here).
- Sound practice: helium medium, deposited CIFs, per-pressure refinement tables and cell volumes that let a reader redo the fits, and a discrepancy whose origin is stated to be open (A-01, A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The β′ modulus and the step-by-step stiffening do not follow from the tabulated volumes (C-09, C-12)

A refit of Table S2 (σ_P = 0.1 GPa) gives β′ B0 = 103 ± 5 GPa at the tabulated B0′ = 3.7, against 88(6); Table 3's β′ parameters miss the measured pressures by up to 0.37 GPa. Without any model, −ΔP/Δln V for β′ is 107 GPa at about 1.5 GPa, and the paper's own calculated elastic constants give 111 GPa at 1.8 GPa. With the same B0′ = 4 the refits give 103, 80 and 99 GPa for β′, γ′ and γ″, so the "systematic increase" of p. 27–28 is not shown. The rise from β to the high-pressure group holds. Resolution: state inputs and constraints and refit.

#### I-2: The β-phase modulus and the comparison of compressibility rest on one 0.2 GPa step (C-07, C-08)

The tabulated, rounded inputs give 50.9 GPa by the stated formula, against 53.9 (which an unrounded pressure near 0.21 GPa would give). The stated pressure errors allow about 38–64 GPa (±0.05 GPa) or 25–76 GPa (±0.1 GPa). The raw volumes do suggest less compression than in the earlier methanol–ethanol run [C-001], and the paper says only a few points exist, but "significantly" is not shown. Resolution: many points below 0.2 GPa with better pressure metrology.

#### I-3: Agreement between experiment and DFT is overstated (C-13, D-08)

Volumes agree within about 2 %. The statement that all four calculated moduli lie within experimental errors is not so: β is 64.7 against 53.9(3.0), a gap p. 26 itself calls small and typical, and the β′ data give about 103 against 87.1. Agreement in moduli is at the level of about 20 %.

#### I-4: Plotted enthalpies do not match the calculated volumes (D-05)

Since dH/dP = V, the γ′ − β′ curves of Fig. 4 imply −3.4 Å³ per formula unit near 3 GPa; Fig. 7 shows −8.3 Å³. The mismatch seems to lie in the β′ curve. The 4.2 GPa crossover is therefore not secured. Publishing E(V) points would settle it.

#### I-5: Helium uptake is not excluded (E-02)

All six β′ refinements keep residual peaks of +3.2 to +3.7 e/Å³ (Table S2), two to seven times those of the other phases, while the text says no significant residual density was found; their positions are not given. The V/Z comparison is with a different structure. β′ is seen only in helium, so this matters. Helium uptake is not shown either, and such peaks may well be a model or data problem.

## 4. Minor and cosmetic points

- A-02 (Minor): The SI tables give ±0.1 GPa for every pressure, twice the Methods figure.
- B-04 (Minor): Table 2 and the coordinates give the reverse: the 1.937–2.426 Å site is six-coordinated.
- B-09 (Minor): Discontinuities exceed errors, but several errors are above 0.02 %.
- B-10 (Cosmetic): Ref. 10, cited for the γ-phase distances, is a DFT study of TlVO4 [C-007].
- C-01 (Minor): Table S2 shows c, not b, is the most compressible axis of β′.
- C-02 (Minor): a and b are similar in length but a contracts twice as much as b.
- C-03 (Minor): α and γ change by about 1°, β by 0.2°.
- C-04 (Minor): γ″ angles change by at most 0.13° while its axes shorten about 1 %, so its strain is not taken up by shear, contrary to one sentence on p. 21.
- C-06 (Minor): The jumps are about 16 percentage points of a 24 % reduction, so about two thirds of it.
- C-10 (Minor): γ′ data allow about 80–100 GPa depending on the constraints, wider than 94(6); γ′ is stiffer than β in every case.
- C-15 (Minor): The cited paper’s abstract gives 52 GPa [C-003]; 58(9) is the Zn2V2O7 value in ref. 4 [C-002].
- D-01 (Minor): No magnetic-configuration energies are given.
- E-01 (Minor): A fluid medium carries no static shear, but bridging in the earlier run is not excluded.
- E-03 (Minor): No loading rates or waiting times are given for either run.
- E-04 (Minor): No dose or flux is varied or reported; an order-of-magnitude estimate gives heating of only a few kelvin.
- E-05 (Minor): The present data contain no variation of irradiation.
- E-06 (Minor): The two runs differ in outcome; which conditions matter is not isolated.
- F-02 (Cosmetic): The third transition is at 10.75 GPa.
- Table S4 is used twice as a label; the text calls the second one S5. Ref. 23 is printed as 1995 (record 1996) and ref. 24 as volume 24 (DOI is in volume 50). Table 1 and the SI differ in the last digits of some cell parameters.

## 6. References

Ref. 6 [C-001] supports the account of the earlier study (part read). Ref. 4 [C-002] supports three Zn₂V₂O₇ transitions but not "below 10 GPa". Ref. 42 [C-004] does report radiation altering a pressure sequence, which could equally apply to the present high-flux data. Ref. 5's abstract [C-003] gives 52, not 58(9) GPa; its full text was not read. Ref. 10 [C-007] is a TlVO₄ study and cannot be the source of the γ-phase distances. Ref. 8's abstract [C-009] concerns doped α-Cu₂V₂O₇ and mentions no Jahn–Teller distortion (not settled without the full text). The specific statements attributed to refs. 16, 35, 40 and 44 could not be checked [C-005, C-006, C-011, C-010]. Ref. 9's abstract [C-008] supports two FeVO₄ transitions below 5 GPa. Record details (unverified, records only): ref. 2 has a published erratum [C-017]; ref. 23 is printed as 1995 against a record of 1996 [C-018]; ref. 24 is printed as volume 24 against volume 50 [C-019].

## 7. Methods

Diffraction: sound for β, γ′, γ″; β′ refinements are weaker and need explanation. Pressure: two different uncertainties are quoted. Equation-of-state fitting: the weakest part (constraints and covariance not reported). DFT: stability tests sound; enthalpy–volume consistency needs checking. Comparison with the earlier run: no controlled variable. Availability: CIFs deposited.

## 8. What would settle the open questions

1. Refit the P–V data with stated weights, constraints and covariance (no new beamtime; smallest set for I-1).
2. Publish DFT E(V) points and recompute Fig. 4.
3. Report β′ residual-peak positions, solvent-mask count, twin and symmetry tests.
4. Dense β-phase points below 0.2 GPa with better pressure metrology.
5. He and ME runs on one beamline with a flux series, including an attenuated beam.

No finding is Critical, so no set is marked for Critical findings; items 1–3 address most Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: β′ appears at 0.3 GPa | established |
| B-06: γ′ is a new triclinic phase | established |
| B-08: γ′ to γ″ at 8.4 GPa | established |
| B-11: Coordination, collapse and connectivity across the sequence | established |
| C-07: β-phase bulk modulus | established in part |
| C-08: Lower compressibility than the ME study | established in part |
| C-11: γ″ bulk modulus | established |
| C-12: Stiffness rises along the sequence | established in part |
| D-07: Small enthalpy differences | established |
| D-08: EoS agree closely with DFT | established in part |
| F-01: Structures previously unreported | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Helium hydrostatic | 1 | Supported | none | Medium |
| A-02 | Pressure accuracy | 1 | Partially Supported | Minor | High |
| A-03 | Ambient structure | 1 | Supported | none | High |
| B-01 | β′ appears at 0.3 GPa | 2 | Supported | none | Medium |
| B-02 | Volume collapse at β to β′ | 1 | Supported | none | High |
| B-03 | Site content of β′ | 1 | Supported | none | High |
| B-04 | Which Cu site is five-coordinated | 1 | Contradicted | Minor | High |
| B-05 | VO5 site in β′ | 1 | Supported | none | High |
| B-06 | γ′ is a new triclinic phase | 2 | Supported | none | High |
| B-07 | γ′ polyhedra | 1 | Supported | none | High |
| B-08 | γ′ to γ″ at 8.4 GPa | 2 | Supported | none | High |
| B-09 | Size of discontinuities against errors | 1 | Partially Supported | Minor | High |
| B-10 | Literature distances cited to the wrong work | 1 | Contradicted | Cosmetic | High |
| B-11 | Coordination, collapse and connectivity across the sequence | 2 | Supported | none | Medium |
| B-12 | Persistence and reversibility | 1 | Supported | none | Medium |
| C-01 | Most compressible axis of β′ | 1 | Contradicted | Minor | High |
| C-02 | γ′ a and b behave alike | 1 | Partially Supported | Minor | High |
| C-03 | All γ′ angles change strongly | 1 | Partially Supported | Minor | High |
| C-04 | Shear accommodation in γ″ | 2 | Contradicted | Minor | High |
| C-05 | DFT follows the lattice data | 1 | Supported | none | Medium |
| C-06 | Share of volume loss from transitions | 1 | Partially Supported | Minor | High |
| C-07 | β-phase bulk modulus | 2 | Partially Supported | Major | High |
| C-08 | Lower compressibility than the ME study | 2 | Partially Supported | Major | Medium |
| C-09 | β′ bulk modulus | 2 | Contradicted | Major | High |
| C-10 | γ′ bulk modulus | 2 | Partially Supported | Minor | High |
| C-11 | γ″ bulk modulus | 2 | Supported | none | Medium |
| C-12 | Stiffness rises along the sequence | 2 | Partially Supported | Major | High |
| C-13 | DFT moduli within experimental errors | 2 | Contradicted | Major | High |
| C-14 | V0 decreases | 1 | Supported | none | High |
| C-15 | Comparison with α-Cu3V2O8 | 1 | Contradicted | Minor | Medium |
| D-01 | AFM ground state | 1 | Cannot Evaluate | Minor | High |
| D-02 | Cutoff convergence | 1 | Supported | none | High |
| D-03 | β′ and γ near degenerate | 2 | Supported | none | Medium |
| D-04 | β′ below γ | 2 | Supported | none | Medium |
| D-05 | γ′ overtakes β′ at 4.2 GPa | 2 | Partially Supported | Major | Medium |
| D-06 | γ″ at 8 GPa | 2 | Supported | none | Medium |
| D-07 | Small enthalpy differences | 2 | Supported | none | Medium |
| D-08 | EoS agree closely with DFT | 2 | Partially Supported | Major | Medium |
| D-09 | β′ mechanically stable | 1 | Supported | none | High |
| D-10 | β′ dynamically stable | 1 | Supported | none | Medium |
| D-11 | Transition not from instability | 2 | Supported | none | Medium |
| D-12 | Bond distances reproduced | 1 | Supported | none | High |
| E-01 | Non-hydrostatic stress excluded | 2 | Partially Supported | Minor | Medium |
| E-02 | Helium incorporation excluded | 2 | Unsupported | Major | Medium |
| E-03 | Kinetics excluded | 2 | Unsupported | Minor | Medium |
| E-04 | X-ray heating or excitation | 3 | Unsupported | Minor | Medium |
| E-05 | Present data suggest beam influence | 2 | Unsupported | Minor | High |
| E-06 | Conditions set the pathway | 2 | Partially Supported | Minor | Medium |
| F-01 | Structures previously unreported | 2 | Supported | none | Medium |
| F-02 | Zn2V2O7 transitions below 10 GPa | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Turnbull et al. 2022 | abstract | confirmed |
| C-002 | Díaz-Anichtchenko et al. 2020 (arXiv copy) | full_text | confirmed |
| C-003 | Díaz-Anichtchenko et al. 2021 | abstract | confirmed |
| C-004 | Efthimiopoulos et al. 2025 | abstract | confirmed |
| C-005 | Klotz et al. 2009 | abstract | confirmed |
| C-006 | Hong et al. 2025 | abstract | confirmed |
| C-007 | Ouahrani et al. 2024 | abstract | confirmed |
| C-008 | Gonzalez-Platas et al. 2020 | abstract | confirmed |
| C-009 | Das et al. 2025 | abstract | confirmed |
| C-010 | Wang et al. 2019 | metadata | unverified |
| C-011 | Guńka et al. 2018 | abstract | confirmed |
| C-012 | Kholiya et al. 2014 | full_text | confirmed |
| C-013 | Mouhat & Coudert 2014 | abstract | confirmed |
| C-014 | Angel 2000 | metadata | unverified |
| C-015 | Brese & O’Keeffe 1991 | abstract | confirmed |
| C-016 | Journal version of this paper (Crossref record and abstract) | abstract | confirmed |
| C-017 | Erratum to ref. 2 | metadata | unverified |
| C-018 | Kresse & Furthmüller 1996 (ref. 23) | metadata | unverified |
| C-019 | Blöchl 1994 (ref. 24) | metadata | unverified |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed; of the journal version only the record and abstract were read [C-016].
- CIFs and raw diffraction data were not examined, so residual-peak positions are unknown.
- The refits use the tabulated pressures with equal 0.1 GPa weights and no volume errors; the authors' fitting choices are unknown.
- Fig. 4 and Fig. 9 values were read from the plots.
- Statements resting on unverified sources: the negative-thermal-expansion reference (C-010, record only; noted under E-04), the Angel benchmark for checklist item P-16 (C-014), and the record details of refs. 2, 23 and 24 (C-017 to C-019).
- Ref. 6 was read only in part; refs. 16, 35, 40, 42, 5, 8, 9, 10 only as abstracts; ref. 44 only as a record. Several repository and facility hosts were blocked.
- The heating estimate uses an assumed flux, absorption coefficient and thermal conductivity; they were not verified.
- Bond-valence parameters were taken from memory; the source was opened only as an abstract.
- Novelty of the structures was checked by web search, not against crystallographic databases.
