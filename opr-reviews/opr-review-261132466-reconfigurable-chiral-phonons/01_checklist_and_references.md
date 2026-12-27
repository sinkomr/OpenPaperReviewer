# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- T-VIBRATIONAL-SPECTROSCOPY, `references/checklists/physics/condensed-matter/vibrational-spectroscopy.md` (Raman spectra, mode assignment, polarization selection rules).
- T-VAN-DER-WAALS, `references/checklists/physics/condensed-matter/van-der-waals-materials.md` (twisted multilayer graphene; claims depend on layer number, twist angle, stacking).
- T-FIELD-EFFECT-DEVICES, `references/checklists/physics/condensed-matter/field-effect-devices.md` (back-gated device used to tune the response).
- T-FIRST-PRINCIPLES-EVIDENCE, `references/checklists/physics/methods/first-principles-evidence.md` (first-principles phonons and band structures used to support interpretation).
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md` (one sample per configuration).
- T-SAMPLE-ENVIRONMENT, `references/checklists/physics/methods/sample-environment.md` (gate-voltage sweeps).

Techniques with no card: helicity-resolved (circularly polarized) Raman spectroscopy as a probe of phonon chirality; tight-binding resonance-Raman calculations. Ad hoc items for the first are P-36 to P-38.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | all figures |
| P-2 | Is code available or analysis described well enough to repeat (DoCP extraction, tight-binding Raman calculations)? | C-AVAILABILITY 2 | Eq. 1, Figs. 4b, 5b2, 5d, 5f2 |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | DoCP values in text vs Figs. 2d, 3d, 4, 5 |
| P-4 | Can derived numbers be recomputed (Eq. 3, DoCP ranges)? | C-CONSISTENCY 2 | Eqs. 2–3; Figs. 4d, 5b |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3c, 4c, 5a |
| P-7 | Is there a control in which the effect should be absent, shown absent? | C-CONTROLS 1 | t(2+2)LG; 1LG (Fig. S1) |
| P-8 | Protection against expectation (blinding, fixed analysis)? | C-CONTROLS 2 | all |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | optical artefacts, strain, twist-angle mismatch, doping |
| P-10 | Is the evidence proportionate to the size of each claim? | C-EVIDENCE 1 | headline claims (none tier 3) |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-12 | Do conclusions match the body, stated no more strongly? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | DoCP bounded by ±1 |
| P-14 | Is every processing step described (baseline, normalization, intensity definition)? | C-PROCESSING 1 | DoCP spectra and values |
| P-15 | Are unprocessed spectra shown with processed results? | C-PROCESSING 2 | Figs. 2c, 3c vs 2d, 3d |
| P-16 | Do features survive reasonable processing changes? | C-PROCESSING 3 | DoCP values |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | all sample comparisons |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | DoCP comparisons |
| P-19 | Are analysis choices (which spot, which sample is shown) disclosed? | C-STATISTICS 3 | representative spectra |
| P-20 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS 4 | Fig. 4d, 5b1 error bars |
| P-21 | Does each quantity carry an uncertainty, and how obtained? | C-UNCERTAINTY 1 | DoCP values in text; twist angles |
| P-22 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | DoCP |
| P-23 | Is calibration of each instrument described? | C-UNCERTAINTY 3 | helicity optics, spectral axis |
| P-24 | Laser power, spot, exposure, and absence of heating effects? | T-VIBRATIONAL-SPECTROSCOPY 1 | all Raman data |
| P-25 | Spectral axis calibration and resolution? | T-VIBRATIONAL-SPECTROSCOPY 2 | C modes ~20–40 cm⁻¹ |
| P-26 | Background subtraction and band fitting? | T-VIBRATIONAL-SPECTROSCOPY 3 | intensities in Eq. 1 |
| P-27 | Band assignment against references and allowed modes? | T-VIBRATIONAL-SPECTROSCOPY 4 | C2,1, C3,j, C4,j, G |
| P-28 | Scattering geometry and polarizations relative to the crystal stated, and polarization dependence shown? | T-VIBRATIONAL-SPECTROSCOPY 5 | Fig. 2b; only cross-circular spectra shown |
| P-29 | When a change is attributed to one cause, are others excluded? | T-VIBRATIONAL-SPECTROSCOPY 6 | DoCP changes with θ, Eex, Vg |
| P-30 | How were layer number and twist angle determined in the measured region, with what uncertainty? | T-VAN-DER-WAALS 1, 2 | all samples |
| P-31 | Homogeneity of twist angle and strain across the probed region? | T-VAN-DER-WAALS 3 | two or three sites per sample |
| P-32 | Bubbles, wrinkles, and clean probed spot? | T-VAN-DER-WAALS 4 | all samples |
| P-33 | Dielectric environment stated for each data set, and the same in comparisons? | T-VAN-DER-WAALS 8 | bare samples vs hBN-covered device; calculation |
| P-34 | Forward and backward gate sweeps, sweep rate, hysteresis, and leakage? | T-FIELD-EFFECT-DEVICES 3, 4; T-SAMPLE-ENVIRONMENT 3 | Fig. 5e,f1 |
| P-35 | Do calculations match the measured structure and test the interpretation rather than only illustrate it? | T-FIRST-PRINCIPLES-EVIDENCE 3, 6, 7 | Figs. 2e, 4b, 5b2, 5d, 5f2 |
| P-36 | Is the helicity purity (extinction of the unwanted circular component) of excitation and detection calibrated at each laser line, including through the objective and dichroic or beam-splitting optics? Benchmark: selection rules for helicity-resolved Raman [C-004, Tatsumi et al.]. Marked as unverified judgement for the calibration part. | ad hoc | Fig. 2b; all DoCP |
| P-37 | Are co-circular (σ+σ+, σ−σ−) spectra shown to confirm the E-mode selection rule in each stack? Benchmark [C-004]. | ad hoc | Fig. 2c, 3c |
| P-38 | Is a reference sample with known zero DoCP measured with the same optics at each laser energy, to exclude instrumental helicity asymmetry? Benchmark [C-004]. | ad hoc | 1LG (Fig. S1), t(2+2)LG |
| P-39 | How many samples per configuration; is a typical or best sample shown; independent preparations? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2 | Figs. 2–5 |

Dropped card items: C-CONTROLS 2 kept as P-8 but blinding is rarely applicable; T-VIBRATIONAL-SPECTROSCOPY 7 (intensity ratios as quantitative measures of defects/size) and 8 (infrared geometry) do not apply; T-VAN-DER-WAALS 5 (strain vs doping), 6 (contacts), 7 (processing history) only marginally apply and are covered under P-29 and P-32; T-FIELD-EFFECT-DEVICES 1, 2, 5–8 (mobility, threshold, contact resistance, Hall density, electrolyte gating, figures of merit) do not apply to a Raman-only gated device; T-FIRST-PRINCIPLES-EVIDENCE 1, 2, 4, 5 (functional, convergence, correlation, SOC) are not decisive for graphene and are folded into P-35; T-REPRODUCIBILITY-ACROSS-SAMPLES 3–7 and T-SAMPLE-ENVIRONMENT 1, 2, 4, 5 do not apply or are folded into P-39 and P-34.

## Part B: Reference triage

Record check: 49 of 50 references were looked up through Crossref bibliographic search and then checked with `scripts/verify_citations.py` (run once on the list); all 49 returned `matches`, and no correction, expression of concern or retraction was reported. Ref. [18] (Born and Huang, book) was not checked by the script; a Crossref record for the 1996 Oxford edition exists.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Wu et al., Nat. Commun. 5, 5309 (2014) | basis of method (C-mode assignment, linear chain model, resonance of C modes in t(m+n)LG) | pp. 2, 3, 5, 7 | matches (doi:10.1038/ncomms6309) | none found | high |
| [43] Carozo et al., PRB 88, 085401 (2013) | sole support for "C2,1 phonons in t(2+1)LG are resonantly excited within the vHS range at Eex = 2.33 eV" at 12.5° | p. 5 | matches (doi:10.1103/PhysRevB.88.085401) | none found | high |
| [39] Loudon, Adv. Phys. 13, 423 (1964) | theoretical basis (Raman tensors, Eq. 2) | pp. 4, 5, 7 | matches | none found | high |
| [37] Wu et al., ACS Nano 9, 7440 (2015) | theoretical basis (D3 vs C3 symmetry of t(n+n)LG and t(m+n)LG) | pp. 3, 7 | matches | none found | high |
| [31] Tatsumi et al., PRB 97, 195444 (2018) | theoretical basis (PAM selection rule) | pp. 2, 3 | matches | none found | high |
| [38] Drapcho et al., PRB 95, 165417 (2017) | sole outside support for the 1LG validation ("prior reports") | p. 3 | matches | none found | medium |
| [48] Moon et al., PRB 90, 155427 (2014) | one of two supports for gate-induced interlayer potential | p. 9 | matches | none found | medium |
| [49] Zhang et al., Nat. Commun. 15, 3737 (2024) | one of two supports for gate-induced interlayer potential in twisted monolayer-bilayer graphene | p. 9 | matches | none found | medium |
| [50] Zhang et al., ACS AMI 12, 46900 (2020) | sole support for attributing the gate-induced C-mode frequency shift to doping-modified interlayer coupling | p. 9 | matches | none found | medium |
| [40] Pimenta et al., PCCP 23, 27103 (2021); [41] Han et al., JPCL 13, 1241 (2022); [42] Mei et al., Nanoscale 16, 4004 (2024) | one of several supports for complex Raman tensor elements under resonance | p. 5 | matches | none found | medium |
| [44]–[46] | basis of method (third-order perturbation Raman, quantum pathways) | p. 7 | matches | none found | low |
| [22], [23], [47] | background (twist-angle-dependent vHS) | pp. 2, 7 | matches | none found | low |
| [34] Tan et al., Nat. Mater. 11, 294 (2012) | background (shear mode of multilayer graphene) | pp. 3, 5 | matches | none found | low |

Background, low priority: [1]–[17], [19]–[21], [25]–[30], [32], [33], [35], [36] — all records match. [36] is cited with a malformed DOI string ("10.1038/s41567026-03274-8") and no volume or pages; the record found is Nature Physics 22, 1100 (2026), doi:10.1038/s41567-026-03274-8. [18] is a book, not checked by the script.

### Incomplete or placeholder citations

- [36]: DOI string missing a hyphen and no volume/pages (cosmetic).
- "see Methods" (pp. 8, 9) points to a Methods section that contains only a pointer to the Supplementary Materials, which were not supplied.

### Relevant work not cited

None named. (A candidate source on helicity-resolved Raman of layered materials was considered, but the identifier recalled for it resolved to an unrelated paper, so it is not cited.)
