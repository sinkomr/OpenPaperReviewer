# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline claims: (T1) SANS multi-projection tomography with free-energy regularization; (T2) topological-charge and emergent-charge analysis of the reconstructed magnetization; (T3) Monte Carlo spin simulation. Ad hoc items were written for all three.

Benchmarks for ad hoc items: B1 = Henderson et al., Nature Physics 19, 1617 (2023), doi:10.1038/s41567-023-02175-4 (the paper's ref. 21, opened in full this run); B2 = Rybakov, Eriksson and Kiselev, Phys. Rev. B 111, 134417 (2025), doi:10.1103/physrevb.111.134417 (ref. 33, preprint arXiv:2412.17641 opened); B3 = elementary micromagnetics (the helix wavenumber q = D/2A that minimizes A q² − D q; derivation, no citation needed).

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the figures available, with a stated location? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the reconstruction and analysis code available or described well enough to redo? | C-AVAILABILITY 2 | SM methods |
| P-3 | Do reported quantities (Q, field, ⟨mz⟩, sizes) carry uncertainties and a way of obtaining them? | C-UNCERTAINTY 1 | Table I, Supp. Table I, Fig. 2 |
| P-4 | Are uncertainties of the reconstruction carried into derived objects (contours, Q, ρ_em)? | C-UNCERTAINTY 2 | Figs. 2–5 |
| P-5 | Are wavelength, voxel size and magnetization inputs calibrated and consistent? | C-UNCERTAINTY 3 | pp. 3, 11, 13 |
| P-6 | Is there a comparison in which skyrmioniums, merons or MP–AMP pairs should be absent, and is it shown (phantom, ordered state, second seed)? | C-CONTROLS 1 | pp. 4, 6, SM |
| P-7 | How were shown objects and regions selected; any protection against choosing what looks expected? | C-CONTROLS 2, C-STATISTICS 3 | Figs. 2, 3, 5 |
| P-8 | Is each ordinary alternative (reconstruction artefact, regularizer or seed bias, non-uniqueness, magnetic domains other than the claimed object) tested? | C-CONTROLS 3 | headline claims |
| P-9 | Is every processing step from SANS images to figures described with its parameters? | C-PROCESSING 1 | SM methods |
| P-10 | Are raw scattering data and fit residuals shown for the reconstructions used? | C-PROCESSING 2 | whole paper |
| P-11 | Do the claimed features survive changes of regularization weight, seed, h, and contour threshold? | C-PROCESSING 3 | Figs. 2–5 |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1–H5, H7 |
| P-13 | Is there an independent line of evidence (another technique, real-space imaging) for any headline claim? | C-EVIDENCE 2 | H1–H7 |
| P-14 | Does each abstract and discussion statement correspond to a result, no more strongly? | C-EVIDENCE 3 | abstract, pp. 2, 6, 7 |
| P-15 | Are values given once and consistently (wavelength, voxel size, terms in the simulation Hamiltonian, field values)? | C-CONSISTENCY 1 | pp. 3, 4, 11–13 |
| P-16 | Can derived numbers be recomputed (voxel size, volume, periods)? | C-CONSISTENCY 2 | pp. 11–13 |
| P-17 | Do figures show what the text says, with labels, scales and units? | C-CONSISTENCY 3 | all figures |
| P-18 | Do panels presented as different data show different data? | C-CONSISTENCY 4 | Figs. 5, Supp. 3 |
| P-19 | How many independent reconstructions, objects and regions support each statement? | C-STATISTICS 1 | Figs. 3–5, tables |
| P-20 | Are trends stated with their size and spread? | C-STATISTICS 2 | p. 4, SM p. 15 |
| P-21 | (T1) Does the angular coverage constrain structure along the beam on the scale of the claimed features? | ad hoc, B1 | p. 11, Figs. 2, 3 |
| P-22 | (T1) Does the paper state what a reconstructed volume represents (representative, not a real-space image)? | ad hoc, B1 | abstract, captions, pp. 4, 6 |
| P-23 | (T1) Is the reconstruction validated on digital phantoms for the features now claimed (skyrmionium, meron bundles)? | ad hoc, B1 | SM |
| P-24 | (T1) Is uniqueness examined (number of unknowns against data, repeated seeds)? | ad hoc, B1 | SM |
| P-25 | (T1) Are residuals or a goodness of fit given for each reconstructed state? | ad hoc, B1 | SM |
| P-26 | (T2) Is Q computed over a domain where it is a topological invariant (closed or uniform-boundary region)? | ad hoc, B2 | Table I, Supp. Table I, Fig. 2 |
| P-27 | (T2) Are monopoles identified by a stated integrated charge of about ±1, with threshold and smoothing stated? | ad hoc, B1 | Figs. 3, Supp. 2 |
| P-28 | (T2) Is the meron criterion the paper states (\|Q\| = 1/2) applied to the objects called merons? | ad hoc, B2 | pp. 1, 4, 5 |
| P-29 | (T3) Do the simulation parameters correspond to the sample (period, Ms, field)? | ad hoc, B3 | p. 12 |
| P-30 | (T3) Are lattice size, temperature, step count, disorder strength and initial state stated? | ad hoc, B3 | SM |
| P-31 | (T3) Does the simulation show the same objects and the same mechanism (ρ_em, Q) as claimed? | ad hoc, B3 | Fig. 4 |

Core-card items dropped: none entirely. C-EVIDENCE 4 (values beyond established limits) was dropped because the paper quotes no value near a theoretical or record limit. C-STATISTICS 4 (scatter against noise) was dropped because no measured series with error bars or scatter is plotted. C-CONTROLS 2 is kept only as a selection question (blinding and randomization do not apply).

## Part B: Reference triage

Record check: all 70 entries were resolved to a DOI or arXiv identifier (by bibliographic query to Crossref) and checked with `verify_citations.py` on 2026-12-23: 70 matches (authors, year, title). The paper gives no DOIs; identifiers were found by this review. One notice: ref. 39 carries a publisher correction (doi:10.1038/s41565-021-00985-2). No retraction or expression of concern on any record.

### References the argument leans on

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 21 | basis of the method; sole support for prior disordered-lattice results | p. 2, SM | matches | high |
| 51 | basis of the method | p. 2, SM | matches | high |
| 33 | basis for fractional topological objects and their invariants | p. 2 | matches | high |
| 16 | theoretical basis: meron \|Q\| = 1/2 | p. 1 | matches | high |
| 55 | source of sample phase diagram and magnetization inputs | p. 3, SM | matches | high |
| 56 | ordering procedure; disorder and labyrinth domains | pp. 3, 6 | matches | medium |
| 68 | source of the site-disorder mechanism | p. 6 | matches | medium |
| 57 | basis for bimeron picture | pp. 4, 5 | matches | medium |
| 58 | theoretical basis: meron–monopole coupling, priority statement | p. 5 | matches | medium |
| 63 | support for MP/AMP control of transitions | p. 5 | matches | medium |
| 66 | support for skyrmionium instability and bulk-DMI skyrmionium | p. 6 | matches | medium |
| 67 | support for disorder-generated skyrmioniums | p. 5 | matches | medium |
| 65 | support for bulk-DMI skyrmionium | p. 5 | matches | low |
| 10 | monopole-mediated unwinding | p. 2 | matches | low |
| 30, 43, 69, 70 | horizontal-tube nucleation hypothesis | p. 6 | matches | low |
| 54 | ordering method | p. 3, SM | matches | low |

### Background, low priority

Refs. 1–9, 11–15, 17–20, 22–29, 31, 32, 34–42, 44–50, 52, 53, 59–62, 64: background. All records match; ref. 39 carries a correction.

### Incomplete or placeholder citations

None found in the text. Ref. 21 is printed without volume or pages ("Nature Physics , 1 (2023)"); the published record is Nature Physics 19, 1617–1623.

### Relevant work not cited

None named. A search for an earlier three-dimensional experimental reconstruction of a skyrmionium in a bulk magnet found none.
