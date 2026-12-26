# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: flux growth; single-crystal XRD; EDS; DC magnetometry; heat capacity; magnetotransport and Hall. Ad hoc items were written for SCXRD, phase purity, magnetometry and transport of flux-grown crystals.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY 1 | Data statement |
| P-2 | Is analysis described well enough to redo? | C-AVAILABILITY 2 | Methods |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | All |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | Tables, transport |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3-5, S1, S3 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 3, 4, S1, S2 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Magnetism, transport |
| P-8 | Randomization or blinding? (dropped: not applicable to this study type) | C-CONTROLS 2 | none |
| P-9 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | Headline interpretations |
| P-10 | Does evidence match the size of each claim? | C-EVIDENCE 1 | All |
| P-11 | More than one kind of measurement per headline claim? | C-EVIDENCE 2 | Headlines |
| P-12 | Conclusions matched to results? | C-EVIDENCE 3 | Abstract, Sec. IV |
| P-13 | Any value beyond established limits, and accounted for? | C-EVIDENCE 4 | Saturation moment |
| P-14 | Is every processing step described? | C-PROCESSING 1 | chi, CW fit, Hall |
| P-15 | Are raw data available? | C-PROCESSING 2 | Figs. 3-5 |
| P-16 | Do features survive processing choices? | C-PROCESSING 3 | CW window, Hall slope |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | All |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | TN, n, MR |
| P-19 | Exclusions and selections disclosed? | C-STATISTICS 3 | EDS, data ranges |
| P-20 | Scatter consistent with the measurement? | C-STATISTICS 4 | All plots |
| P-21 | Uncertainties stated? | C-UNCERTAINTY 1 | TN, moments, n |
| P-22 | Uncertainties propagated? | C-UNCERTAINTY 2 | Derived values |
| P-23 | Calibration and mass normalization described? | C-UNCERTAINTY 3 | Magnetometry |
| P-24 | Is Cu/Zn site assignment supported by something that can tell Z = 29 from 30? Is residual density accounted for? | ad hoc SCXRD | Table I, SM VII |
| P-25 | Is the phase of each measured crystal (and stacking order) verified, e.g. by 00l diffraction? | ad hoc phase purity | Sec. II, III.A |
| P-26 | Are flux and impurity contributions quantified, and the mass basis checked against the saturation moment? | ad hoc magnetometry | Figs. 3, 4, S1 |
| P-27 | Is superconducting flux excluded from transport below Tc and Hc of Pb? | ad hoc transport | Fig. 5, S3 |
| P-28 | Is a claimed magnetic structure supported by a probe of the structure, or stated as a proposal? | ad hoc magnetism | Sec. III.B |

Benchmarks for the ad hoc items: the physical requirements they state are matters of logic or are read from the paper's own data (Pb superconductivity is invoked by the paper itself). No outside benchmark is cited for them, so they are unverified professional judgement.

## Part B: Reference triage

Record checks were run by DOI for refs. 1, 2, 5, 7, 13, 17, 22, 24, 34, 35, 37 (DOIs supplied by the reviewer from volume and page; all matched). Ref. 7 carries an erratum (doi:10.1038/nature04773); no claim leans on it. Refs. 4, 23, 25, 40: the DOI tried by the reviewer was not found in the registry, which says nothing about the reference; not checked. The paper's list prints no DOIs.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 22 | Source of parent values (TN, a, c, Cp), and of the EuZn2As2 transport character | I, III.A-C, Table I, Fig. 3c | matches; no notice | high |
| 24 | Source of TC = 34 K, MR and Cp of EuCu4As2 | I, III.B-C, Fig. 3c | matches; no notice | high |
| 23 | Lattice constants of EuCu4As2 | III.A, Table I | not checked | medium |
| 25 | Metallic and FM EuCu4As2 | I | not checked | low |
| 8, 40 | Charge-transfer driving force for intergrowth stability | III.A | not checked | low |
| 38, 39, 41 | Strain and polytype mechanisms | III.A | not checked | low |

Background, low priority: refs. 1-7, 9-21, 26-37, 42, 43 (no mismatch found among those checked).

- Incomplete citations: ref. 36 has a placeholder URL (".../xxxxxx"). Ref. 35 (ShelXle) is cited for SHELXT/SHELXL refinement; it is the ShelXle interface paper.
- Relevant work not cited: X. Chen et al., arXiv:2509.17761 (Eu2CuZn2As3, a Eu-Cu-Zn-As intergrowth containing EuZn2As2 units), a closely related system a reader would expect.
