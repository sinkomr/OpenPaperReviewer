# Phase 1: Checklist and reference triage

Run in a single agent: no sub-agent tool was available in this session, so card selection was done directly.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/evidence.md`, `core/consistency.md`, `core/processing.md`, `core/statistics.md`.

Technique and claim cards whose "applies when" line matches:

- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistance, Hall and magnetoresistance data, carrier density and mobility.
- `references/checklists/physics/condensed-matter/quantum-oscillations.md` (T-QUANTUM-OSCILLATIONS): SdH, effective masses, quantum lifetimes, densities from frequencies.
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): weak localization, conductance fluctuations, coherence lengths.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): LK, Dingle, two-channel Hall, HLN and 1D WL fits.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): temperature dependences at 1.6–15 K.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one or two devices per condition.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): claims rest on layer thickness and on film versus buffer contributions.

Considered and not selected: composition-analysis (Sn content by RBS is reported by reference and no claim rests on its accuracy), low-noise-electronics (lock-in used, but no claim rests on a signal near the noise floor beyond what P-29 and P-37 cover), sample-environment (tilt angle is covered by P-32).

Techniques with no card: none of headline importance. No ad hoc items were added.

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described in enough detail to repeat (smoothing, FFT window, fit ranges)? | C-AVAILABILITY 2 | SI S3–S6 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | lφ, n, F(θ), rL |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | τq, μq, n3D, L-valley n and μ |
| P-5 | Are thermometry, field and tilt angle calibrated? | C-UNCERTAINTY 3 | Sec. 3, Fig. 2e |
| P-6 | Is there a control comparison where the effect should be absent or different? | C-CONTROLS 1 | as-grown vs thinned; high-Sn vs low-Sn devices |
| P-7 | Were steps taken against expectation bias? | C-CONTROLS 2 | whole paper |
| P-8 | Are ordinary alternatives tested by measurement, not only argued? | C-CONTROLS 3 | Sec. 3.4 buffer mechanism, mass enhancement, UCF identification |
| P-9 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE 1 | no tier-3 claims; checked for scope |
| P-10 | Does more than one independent method support each headline claim? | C-EVIDENCE 2 | WL vs UCF; SdH vs Hall |
| P-11 | Do conclusions match results in scope? | C-EVIDENCE 3 | Abstract, Sec. 4 |
| P-12 | Are any values beyond established limits, and accounted for? | C-EVIDENCE 4 | τq, μq |
| P-13 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | thickness, n, lφ, exponents |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | n from F, μq, rL, lφ from Eq. 7 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2e,f, 3c, 4b, 4e |
| P-16 | Do separate measurements show different data? | C-CONSISTENCY 4 | SI-2c vs 3c; SI-4e vs 4d |
| P-17 | Is every processing step described? | C-PROCESSING 1 | background subtraction, FFT, rms |
| P-18 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. 3a, 4a, SI-1a |
| P-19 | Do features survive changes in processing? | C-PROCESSING 3 | SdH extraction, UCF rms |
| P-20 | Number of independent samples and unit of replication stated? | C-STATISTICS 1 | all device classes |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | mass vs L-valley mass |
| P-22 | Are choices of representative devices and data ranges disclosed? | C-STATISTICS 3 | "representative" nanowire |
| P-23 | Does scatter match the measurement? | C-STATISTICS 4 | Figs. 2c, 3d, 4e |
| P-24 | Contacts and terminal configuration stated, ohmic shown? | T-TRANSPORT 1 | all devices |
| P-25 | How were R converted to ρ, and thicknesses measured? | T-TRANSPORT 2 | SI Eq. 1, 9; Table 1 |
| P-26 | How were Hall offsets removed (field symmetrization)? | T-TRANSPORT 3 | Figs. 4b, SI-1b |
| P-27 | Is the single- or two-carrier Hall model tested? | T-TRANSPORT 4 | SI Eq. 3, 9; Fig. 4b |
| P-28 | Is current flow confined to the intended layer? | T-TRANSPORT 5 | buffer conduction |
| P-29 | Excitation level and heating checked? | T-TRANSPORT 6 | 10 μA, 100 nA |
| P-30 | Field window and number of periods stated for each FFT? | T-QUANTUM-OSCILLATIONS 1 | Figs. 2f, 3c |
| P-31 | How is each frequency assigned to an orbit? | T-QUANTUM-OSCILLATIONS 2 | Γ vs L attribution |
| P-32 | Is the angle range wide enough to decide dimensionality? | T-QUANTUM-OSCILLATIONS 3 | Fig. 2e,f |
| P-33 | Which Fermi-surface shape and degeneracies are used for density? | T-QUANTUM-OSCILLATIONS 4 | SI Eq. 1 |
| P-34 | LK fits shown with field window and T range? | T-QUANTUM-OSCILLATIONS 5 | Figs. 2b, 3e, SI-2f |
| P-35 | Dingle analysis shown and kept apart from transport mobility? | T-QUANTUM-OSCILLATIONS 6 | Figs. 2c, 3d |
| P-36 | Is the WL formula's regime shown to apply? | T-QUANTUM-TRANSPORT 4 | HLN, 1D WL |
| P-37 | Are periodic oscillations separated from aperiodic fluctuations? | T-QUANTUM-TRANSPORT 3 | Sec. 3.3 vs 3.5 |
| P-38 | Is the model form justified and the parameter number matched to the data? | T-MODEL-FITTING 1 | two-channel Hall; Dingle on 3 points |
| P-39 | Are correlated parameters reported? | T-MODEL-FITTING 2 | two-channel Hall |
| P-40 | Are residuals shown? | T-MODEL-FITTING 4 | all fits |
| P-41 | Which parameters were fixed, and what if changed? | T-MODEL-FITTING 6 | HLN prefactor; Γ parameters in Hall fit; meff = 0.08 m0 |
| P-42 | How were fit uncertainties obtained? | T-MODEL-FITTING 7 | meff, μq |
| P-43 | How is one model preferred over another? | T-MODEL-FITTING 5 | HLN vs 1D WL in nanowires |
| P-44 | Which thermometer, calibrated how? | T-CRYOGENICS-THERMOMETRY 1 | all T dependences |
| P-45 | Is the electron temperature equal to the bath temperature? | T-CRYOGENICS-THERMOMETRY 3 | 1.6 K data |
| P-46 | Thermometer magnetoresistance in field? | T-CRYOGENICS-THERMOMETRY 6 | LK fits up to 14 T |
| P-47 | How many devices were made and measured; best or typical? | T-REPRODUCIBILITY 1 | nanowires, Hall bars |
| P-48 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | "independently fabricated" |
| P-49 | Are differences between samples related to measured properties (composition vs geometry)? | T-REPRODUCIBILITY 3 | high-Sn wire vs low-Sn Hall bar |
| P-50 | How was the thickness of the thinned layer determined? | T-THIN-FILM-GROWTH 2 | Sec. 3.1, SI Eq. 1 |
| P-51 | Is the signal shown to come from the film and not the buffer? | T-THIN-FILM-GROWTH 7 | Sec. 3.4, SI S4 |

Card items dropped as plainly not applicable: T-QUANTUM-OSCILLATIONS 7 (Berry phase) and 8 (pulsed fields); T-QUANTUM-TRANSPORT 1, 2, 5, 6, 7 (plateaus, quantum Hall, nonlocal, Coulomb blockade, shot noise); T-MODEL-FITTING 3 and 8 (weighting for counted data, instrument response); T-CRYOGENICS-THERMOMETRY 2, 4, 5, 7 (no claim rests on them beyond P-44 to P-46); T-REPRODUCIBILITY 4–7 (growth by reference, no ageing, no interlaboratory comparison); T-THIN-FILM-GROWTH 1, 3, 4, 5, 6, 8 (growth reported elsewhere, no RHEED, strain, interface or ALD claims).

## Part B: Reference triage

`scripts/verify_citations.py` was run on 22 references with identifiers (DOIs supplied in the paper for refs 9 and 18; others looked up). Result: 20 matches, 1 mismatch (ref 31: only the year of the arXiv posting, 2004, differs from the 1991 book chapter; same work), 1 not found (ref 22: the identifier tried was wrong, so its record is not checked). No correction or retraction notice was reported for any record.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 18 | Kaul et al., Adv. Electron. Mater. (2024), doi:10.1002/aelm.202400565 | Source of numbers (as-grown Γ density 8 × 10¹⁶ cm⁻³, masses 0.034–0.061 m0, μq ≈ 2000, lφ ≈ 150 nm); basis of the multivalley picture | Intro p. 3; Sec. 3 p. 6–7; 3.1 p. 7–8; 3.5 p. 14 | matches | none found | high |
| 5 | Wirths et al., Nat. Photonics 9, 88 (2015) | Sole support for Γ–L separation 80–100 meV; one of three supports for buffer p-type conductivity | Sec. 2 p. 4, 5; Sec. 3.4 p. 12 | matches | none found | high |
| 6 | Elbaz et al., Nat. Photonics 14, 375 (2020) | Support for buffer p-type conductivity and vacancy acceptors | Sec. 2 p. 5; Sec. 3.4 p. 12 | matches | none found | medium |
| 19 | Assali et al., APL 114, 251907 (2019) | Main support for vacancy-related acceptors increasing with Sn, which underlies the compositional-control mechanism | Sec. 2 p. 5; Sec. 3.4 p. 12 | matches | none found | high |
| 28 | Lee & Stone, PRL 55, 1622 (1985) | Theoretical basis of UCF; cited for UCF scaling with the fractional contribution of the coherent channel | Sec. 3.3, 3.4, 3.5 | matches | none found | high |
| 29 | Lee, Stone & Fukuyama, PRB 35, 1039 (1987) | Theoretical basis of UCF amplitude and Eq. 7 | Sec. 3.4, 3.6; SI ref 11 | matches | none found | high |
| 31 | Beenakker & van Houten, Solid State Phys. 44, 1 (1991) (arXiv:cond-mat/0412664) | Basis of the 1D WL formula (SI Eq. 6) | Sec. 3.3; SI ref 9 | mismatch (year of arXiv posting only) | none found | medium |
| 24 | Hikami, Larkin & Nagaoka, PTP 63, 707 (1980) | Basis of WL fits | Sec. 3.1, 3.6 | matches | none found | medium |
| 23 | Ando, Fowler & Stern, RMP 54, 437 (1982) | Basis of LK/Dingle analysis | Sec. 3.1, 3.4; SI ref 3 | matches | none found | medium |
| 42 | Shamim et al., Sci. Rep. 7, 46670 (2017) | Comparison benchmark for lφ in group-IV systems | Sec. 3.6 p. 17 | matches | none found | medium |
| 14 | Blömers et al., Nano Lett. 11, 3550 (2011) | Comparison benchmark (InAs nanowires) | Intro; Sec. 3.3; Sec. 3.6 | matches | none found | medium |
| 43 | Lin & Bird, JPCM 14, R501 (2002) | Support for dephasing mechanisms (e-ph, thermal averaging) | Sec. 3.6 p. 17; SI ref 18 | matches | none found | medium |
| 37 | Altshuler, Aronov & Khmelnitsky, J. Phys. C 15, 7367 (1982) | Theoretical basis of e-e dephasing, T^-0.5 | Sec. 3.6 | matches | none found | medium |
| 34 | Heremans et al., PRB 63, 085406 (2001) | Source of Larmor-radius formula | Sec. 3.4; SI ref 8 | matches | none found | low |
| 32 | Kurdak et al., PRB 46, 6846 (1992) | 1D WL formula | Sec. 3.3; SI ref 10 | matches | none found | low |
| 30 | Beenakker & van Houten, PRB 37, 6544 (1988) | ACF / correlation field | Sec. 3.3, 3.6 | matches | none found | low |
| 38 | Yang et al., PRB 85, 085423 (2012) | Support for WL/UCF difference | Sec. 3.6 | matches | none found | medium |
| 4 | Moontragoon et al., Semicond. Sci. Technol. 22, 742 (2007) | Background: Sn shifts conduction-band minimum to Γ | Intro | matches | none found | low |
| 25, 26, 27 | Zhao 2019 (npj QM); Pan 2018 (Sci. Rep.); Zhao 2015 (PRX) | Examples of 2D and 3D angle dependence | Sec. 3.2 | not checked | not checked | low |

Background, low priority, record checked and matching: refs 1, 2, 9. Background, not checked (no identifier given in the paper, not looked up): refs 3, 7, 8, 10–13, 15–17, 20, 21, 33, 35, 36, 39, 40, 41. Ref 22 (Kaul et al., Commun. Mater. 2025): not checked (the identifier tried was not found; no identifier in the paper).

### Incomplete or placeholder citations

- Ref 12 carries "Science (1979)" in the venue (a reference-manager artefact); refs 5, 6, 8, 10, 13, 15–17, 22, 25, 26, 36 repeat volume/issue strings ("Nature Photonics 2015 9:2 9"). Cosmetic.
- Ref 21 has no page or article number; refs 7, 33, 39, 41 have no page numbers.
- The claim of an L-valley effective mass "~0.08 m0" (Sec. 3.1, SI S6) has no citation.
- The SI reference list is separate from the main list; SI refs 4 (Hurd), 6 (Newton), 7 (Weißhaupt), 16 (Van Cong) do not appear in the main list.

### Relevant work not cited

None named. (The review relies on the paper's own cited sources for the standard theory.)

## Reading list for Phase 4 (provisional; fixed in Phase 2)

High priority: refs 18, 5, 19, 28/29 (read as 29), plus 31 because SI Eq. 6 is taken from it.
