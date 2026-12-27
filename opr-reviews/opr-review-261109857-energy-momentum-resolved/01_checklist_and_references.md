# Phase 1: Checklist and reference triage

Run as a single agent (no sub-agent tool was available in this session; see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- T-ARPES, `references/checklists/physics/condensed-matter/arpes.md` (single-electron ARPES used for characterization and the energy reference; 2e-ARPES is a coincidence extension of it).
- T-DETECTOR-EFFICIENCY, `references/checklists/physics/methods/detector-efficiency.md` (claims rest on coincidence counts and background from dark/accidental counts).
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md` (Lorentzian widths in Fig. 4f).
- T-VACUUM-SURFACES, `references/checklists/physics/methods/vacuum-surfaces.md` (cleaved surface, signal decay over acquisition).
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md` (results appear to rest on one sample/cleave).

Considered and not selected: CL-SUPERCONDUCTIVITY (the paper does not claim that a material superconducts; Bi-2212 is a known superconductor), T-CRYOGENICS-THERMOMETRY (no measurements below 4 K), T-ATTOSECOND-PHYSICS (HHG is the light source but no claim rests on HHG properties), T-STRONG-FIELD-IMAGING (not strong-field ionization).

Techniques with no card: single-photon double photoemission / 2e-ARPES coincidence spectroscopy. Ad hoc items P-38 and P-39 below cover it.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3–4 available, and where? | C-AVAILABILITY 1 | Data availability; SI "Source Data files" |
| P-2 | Is the analysis code available or described precisely enough (bins, ε, smoothing) to reimplement? | C-AVAILABILITY 2 | Methods; SI III |
| P-3 | Does each quantity (FWHM values, temperatures, resolution) have one value throughout? | C-CONSISTENCY 1 | Abstract, p. 4, Fig. 4f |
| P-4 | Can derived numbers (χ²_red, σ bands, FWHM) be recomputed? | C-CONSISTENCY 2 | Supp. Fig. S5b; Fig. 4f |
| P-5 | Does each figure show what the text says (axes, labels, scales)? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3a/b, Fig. 4a–c |
| P-7 | Is there a control in which the effect should be absent, and is it absent there? | C-CONTROLS 1 | 200 K data; offset backgrounds |
| P-8 | Were steps taken against expectation bias (analysis fixed in advance, blind choices)? | C-CONTROLS 2 | Supp. Fig. S4 caption; data selection |
| P-9 | Is each ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | H1–H4, H7–H8 |
| P-10 | Is the evidence strong enough for the size of the claim (first observation)? | C-EVIDENCE 1 | H1, H9 |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1–H4 |
| P-12 | Does each conclusion in abstract/conclusion correspond to a body result, no stronger? | C-EVIDENCE 3 | Abstract; p. 5 |
| P-13 | Does any value lie beyond established limits (e.g. widths below resolution)? | C-EVIDENCE 4 | Fig. 4f vs 15 meV resolution |
| P-14 | Is every processing step described (background subtraction, smoothing, normalization, fitting)? | C-PROCESSING 1 | Eq. 2; Fig. 3 maps; Fig. 4 normalization |
| P-15 | Is unprocessed data (raw I(2), I_acc, signed excess) shown? | C-PROCESSING 2 | Figs. 3–4 |
| P-16 | Do the features survive changes in processing choices (ε, bin size, window, offsets used)? | C-PROCESSING 3 | P(2) definition; Fig. 3d window |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | Samples; all datasets |
| P-18 | Are effect sizes with uncertainties given (excess counts, significance of peak)? | C-STATISTICS 2 | Fig. 3c |
| P-19 | Were analysis choices (stopping time, windows, displayed data) fixed in advance or disclosed? | C-STATISTICS 3 | Supp. Fig. S4 caption |
| P-20 | Is the scatter consistent with the stated uncertainties? | C-STATISTICS 4 | Fig. 3c, Fig. 4e, Supp. Fig. S5b |
| P-21 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | FWHM; resolution; EF |
| P-22 | Are uncertainties propagated (calibration of EF into peak position)? | C-UNCERTAINTY 2 | Energy zero |
| P-23 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | EF reference; energy scale at two kinetic energies |
| P-24 | How was EF determined, and how do the stated energy/angular resolutions compare with the features claimed? | T-ARPES 1 | Fermi-level calibration; Fig. 4 widths |
| P-25 | Is the measured surface representative of the bulk? | T-ARPES 2 | Cleaved Bi-2212 |
| P-26 | Are intensity-based claims checked against matrix-element effects (other photon energies, geometries)? | T-ARPES 4 | Peak presence/absence; K map |
| P-27 | Are peak positions/widths shown not to change with photon flux (space charge)? | T-ARPES 5 | Fig. 3–4 |
| P-28 | If smoothed/filtered images are shown, are the unprocessed maps and fits to unprocessed curves given? | T-ARPES 6 | Fig. 3a,b, Supp. Fig. S3 |
| P-29 | Which procedure extracts the gap, and are its assumptions stated? | T-ARPES 7 | Supp. Fig. S1 |
| P-30 | Is the dark count/background rate measured under the same conditions and compared with the signal rate, subtracted with uncertainty? | T-DETECTOR-EFFICIENCY 5 | I_acc; P_B |
| P-31 | Are correlated false counts (crosstalk, afterpulsing, intensity-correlated counts) shown to be negligible for coincidences? | T-DETECTOR-EFFICIENCY 6 | M0 vs M±1 |
| P-32 | Are energy resolution and detector artefacts stated and distinguished from claimed features? | T-DETECTOR-EFFICIENCY 7 | 15 meV resolution; Fig. 4 |
| P-33 | Are detector efficiency and dark rate stable over the measurement, and monitored? | T-DETECTOR-EFFICIENCY 8 | Long acquisitions at each T |
| P-34 | Is the lineshape model justified and the number of parameters matched to what the data resolve? | T-MODEL-FITTING 1 | Lorentzian fits, Fig. 4 |
| P-35 | Do the weights/error model match counting noise? | T-MODEL-FITTING 3 | Fig. 4 fits |
| P-36 | Are residuals shown? | T-MODEL-FITTING 4 | Fig. 4d,e |
| P-37 | Where fitted widths are close to the resolution, was the model convolved with the instrument response? | T-MODEL-FITTING 8 | Fig. 4f (12–23 meV vs 15 meV) |
| P-38 | Is the true-to-random coincidence ratio (or the excess counts and accidental counts) reported for each dataset? (unverified judgement beyond the abstract of the benchmark) | ad hoc; benchmark Kamrla et al., arXiv:2111.09203 [C-008] | Figs. 3–4 |
| P-39 | For coincidence measurements, is the accidental background estimate (pulse-offset pairing) validated against the same-pulse channel in a region with no expected true coincidences? | ad hoc; benchmark Kamrla et al., arXiv:2111.09203 [C-008] | Supp. Fig. S3, S5 |
| P-40 | How long after cleaving was each dataset taken, and does the signal change over that time? | T-VACUUM-SURFACES 6 | 8.5/30/70/200 K datasets |
| P-41 | Could the probe beam alter the surface over the acquisition? | T-VACUUM-SURFACES 7 | Long XUV exposure |
| P-42 | How many samples were measured, and how many showed the effect? | T-REPRODUCIBILITY 1 | All 2e data |
| P-43 | Do replicates come from independent crystals/cleaves? | T-REPRODUCIBILITY 2 | All 2e data |
| P-44 | Is measurement order, ageing and thermal-cycling history stated? | T-REPRODUCIBILITY 5 | Temperature series |

Dropped card items: T-ARPES 3 (out-of-plane momentum; Bi-2212 is quasi-2D and no claim rests on kz); T-DETECTOR-EFFICIENCY 1–4 (no absolute or relative efficiency claim; dead time addressed in SI III C); T-MODEL-FITTING 2, 5, 6, 7 (single-peak fits, no model comparison; 7 partly overlaps P-21); T-VACUUM-SURFACES 1–5, 8 (base pressure and recipe are standard for cleaved Bi-2212; gas dosing not used; pressure absence noted under P-40); T-REPRODUCIBILITY 3, 4, 6, 7 (no inter-sample comparison or round robin).

## Part B: Reference triage

Record check: `scripts/verify_citations.py` was run on all 41 main-text references with a DOI and three SI references (identifiers found by a Crossref bibliographic query, then confirmed by the script). All 45 records checked `matches` (ref 30 was given its DOI by APS pattern and confirmed by the script). One notice: ref [29] carries an erratum (doi:10.1016/j.elspec.2024.147440).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Kouzakov & Berakdar, PRL 91, 257007 (2003) | Theoretical basis: zero-pair-binding-energy peak only below Tc; K = 0 | p. 3–4 | matches (doi:10.1103/physrevlett.91.257007) | none | high |
| [33] Mahmood et al., PRB 105, 064515 (2022) | Theoretical basis: zero-energy peak, K = 0 for uniform condensate, finite K for PDW; antinodal access | p. 3, p. 4 | matches (doi:10.1103/physrevb.105.064515) | none | high |
| [29] Zwettler et al., JESRP 270, 147417 (2024) | Basis of method: setup, resolution, "instrumental limitations" overcome | p. 2 | matches (doi:10.1016/j.elspec.2023.147417) | erratum doi:10.1016/j.elspec.2024.147440 | high |
| [19] / S11 Berakdar, PRB 58, 9808 (1998) | Theoretical basis of SI V model and of DPE from solids | p. 1; SI V | matches | none | medium |
| [17] Chiang et al., Prog. Surf. Sci. 95, 100572 (2020) | Comparison: DPE challenges; kinetic-energy sharing | p. 2, p. 3 | matches | none | medium |
| [34] Agterberg et al., Annu. Rev. CMP 11, 231 (2020) | Background for PDW statement | p. 4 | matches | none | medium |
| [30] Ding et al., PRB 54, R9678 (1996) | Comparison: expected Fermi surface/gap of Bi-2212 | p. 3 | matches (doi:10.1103/PhysRevB.54.R9678) | none | medium |
| [31] Hashimoto et al., Nat. Phys. 10, 483 (2014) | Background: nodal gap used for EF reference | p. 3 | matches | none | low |
| [35]–[37] Fong 1999; Guarise 2014; Mitrano 2018 | Background: collective spin/charge excitations | p. 5 | matches | none | low |
| [38]–[43] | Background: phase fluctuations, inhomogeneity | p. 5 | matches | none | low |
| S2 Gao et al., Nat. Commun. 15, 4538 (2024) | Source of tight-binding parametrization | SI II | matches | none | low |
| S8 Leitner et al., JESRP 250, 147075 (2021) | Basis of P(2) as squared SNR | SI III B | matches | none | low |

Background, low priority, records checked `matches`, no notices: [1], [3]–[16], [18], [21]–[28], [32], S10 (Hyndman & Fan). [2] (Tinkham textbook) and [44]/S9 (Chernick textbook) have no DOI or arXiv id: not checked. SI references S1, S3–S7, S11, S12 duplicate main-text references or are background; S3–S7 not checked separately.

### Incomplete or placeholder citations

- [22] gives "Phys. Rev. B 109 (2024)" with no article number (record: 094503). [6] "Rev. Mod. Phys. 93 (2021)", [36] "Nature Communications 5 (2014)", [43] "Nature Communications 9 (2018)", [18] "physica status solidi (b) 257 (2020)" give no article number. [44] gives no year. Cosmetic.
- No "[ref]" placeholders.

### Relevant work not cited

- Kamrla, Widdra, Chiang & Schumann, "Electron pair emission from surfaces: Some general experimental considerations", arXiv:2111.09203 [C-008]: discusses the true-to-random coincidence ratio for time-of-flight pair spectrometers with pulsed sources, the quantity a reader would want reported here. Abstract read.
