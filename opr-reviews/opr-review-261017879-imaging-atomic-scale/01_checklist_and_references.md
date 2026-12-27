# Phase 1: Checklist and reference triage

Single-agent run: the card selection below was done in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): STM topography, STS, gap map.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): resistive transition and Tc.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): XRD used to "confirm the bulk misfit structure".
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): cross-sectional HAADF-STEM.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe resistivity.
- `references/checklists/physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): CVT growth, composition.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Dynes fits.
- `references/checklists/physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): lattice spacings from STM images/FFTs, Fourier filtering.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): 2.0 K STS temperature used in BCS comparison.

Considered and not selected: `condensed-matter/van-der-waals-materials.md` (concerns exfoliated or grown thin layers and devices; this is a bulk crystal), `condensed-matter/scanning-probe-microscopy.md` (STM is covered by the dedicated STM/STS card), `condensed-matter/composition-analysis.md` (no composition measurement is reported; the gap is captured by T-CRYSTAL-GROWTH item 5).

Techniques with no card: none that matter to the headline.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available with an identifier? | C-AVAILABILITY 1 | Availability statement (DOI 10.17617/3.IMYAUM) |
| P-2 | Is the analysis (FFT measurement, Dynes fitting, gap-map fitting) described well enough to repeat, or is code available? | C-AVAILABILITY 2 | Figs. 2–4 |
| P-3 | Does each quantity (0.33 nm periodicities, Δ, Tc) have one value throughout? | C-CONSISTENCY 1 | pp. 3–5, captions |
| P-4 | Can derived numbers (BCS Δ0, Δ(0.75Tc), lattice spacings from FFT radii) be recomputed? | C-CONSISTENCY 2 | p. 4; Fig. 2(e,f) |
| P-5 | Do the figures show what the text says (FFT peak radii vs stated spacings; XRD "single crystal" vs "powder")? | C-CONSISTENCY 3 | Figs. 1(b), 2(d–f) |
| P-6 | Are Fig. 3(b) and 3(c) independent measurements (different noise)? | C-CONSISTENCY 4 | Fig. 3(b,c) |
| P-7 | Is there a control for the gap-map null result (e.g. a region where modulation should appear, or a sensitivity estimate)? | C-CONTROLS 1 | Fig. 4 |
| P-8 | Are ordinary alternatives to the surface-registry interpretation tested (scanner calibration, imaging of only one sublattice, tip effects)? | C-CONTROLS 3 | pp. 3–4 |
| P-9 | Are alternatives to the proximity interpretation tested (tunnelling through a thin SnS layer into NbS2)? | C-CONTROLS 3 | p. 5 |
| P-10 | Does more than one method support the surface-registry claim? | C-EVIDENCE 2 | pp. 3–4 |
| P-11 | Are abstract and conclusion statements matched in scope to the body (e.g. map only on SnS)? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-12 | Are processing steps (Fourier filter of Fig. 2(d), normalization of spectra) described, and are features visible before processing? | C-PROCESSING 1–3 | Figs. 2(d), 3, 4 |
| P-13 | How many samples, cleaves, areas, tips and spectra underlie each result? | C-STATISTICS 1, 3 | Figs. 2–4 |
| P-14 | Is the scatter in the gap map consistent with the per-pixel fit uncertainty? | C-STATISTICS 4 | Fig. 4(b,c) |
| P-15 | Do Δ values carry uncertainties with stated origin, and are lattice spacings given with uncertainties? | C-UNCERTAINTY 1–2 | p. 4; pp. 3–4 |
| P-16 | Is the STM scanner calibration described? | C-UNCERTAINTY 3; T-STM-STS 8; T-IMAGE-ANALYSIS 3 | Fig. 2 |
| P-17 | Is the measured signal and the surface/bulk relation justified (surface termination, relaxation)? | T-STM-STS 1, 3 | pp. 3–5 |
| P-18 | Are spectra shown not to depend on tip and setpoint? | T-STM-STS 2, 4 | Figs. 3–4 |
| P-19 | Is the energy resolution (2.0 K, Vmod 0.06/0.03 mV) adequate for a 0.33 meV gap? | T-STM-STS 5 | Figs. 3–4 |
| P-20 | How were gap values extracted (Dynes fit, broadening, temperature), with fit quality and spread? | T-STM-STS 7; T-MODEL-FITTING 1, 2, 6, 7 | p. 4; Figs. 3–4 |
| P-21 | Are fitted parameters (Δ, Γ, T) correlated, and which were fixed? | T-MODEL-FITTING 2, 6 | p. 4 |
| P-22 | Are drift, scan-line artefacts and Fourier filtering shown not to create the measured lattice features? | T-IMAGE-ANALYSIS 4, 5 | Fig. 2(c–f) |
| P-23 | How were the imaged fields chosen and how many were analysed? | T-IMAGE-ANALYSIS 7 | Figs. 2, 4 |
| P-24 | Does the resistance fall to zero within a stated resolution, and how is Tc defined? | CL-SUPERCONDUCTIVITY 1, 4 | Fig. 3(a) |
| P-25 | Is there a thermodynamic or magnetic signature of bulk superconductivity? (optional for a known superconductor) | CL-SUPERCONDUCTIVITY 2, 3 | Fig. 3(a) |
| P-26 | Are XRD peaks assigned and compared with a reference pattern; can a 00l pattern confirm the in-plane misfit structure? | T-XRD 1, 8 | Fig. 1(b) |
| P-27 | Is the STEM specimen preparation and the field examined adequate for "without observable stacking faults"? | T-ELECTRON-MICROSCOPY 1, 3, 5 | Fig. 1(c) |
| P-28 | Is the resistivity geometric factor stated; is excitation-dependence checked? | T-TRANSPORT 2, 6 | Fig. 3(a); Methods |
| P-29 | Was the crystal composition measured rather than assumed? Which crystal was used for each measurement? | T-CRYSTAL-GROWTH 5, 8 | Methods |
| P-30 | Is the sample temperature during STS known (thermometer, junction temperature)? | T-CRYOGENICS-THERMOMETRY 1, 2 | p. 4 BCS comparison |

Dropped card items: T-STM-STS 6 (band bending; the spectra interpreted are superconducting gaps of a metal), T-XRD 2–7 (no purity, size, refinement or phase-fraction claim), T-ELECTRON-MICROSCOPY 2, 4, 6 (no dose-sensitive claim, no diffraction, no SEM), T-TRANSPORT 1, 3–5 (no Hall or magnetoresistance data), T-CRYSTAL-GROWTH 1–4, 6–7 (growth route is given; no purity or anisotropy claim depends on them), T-MODEL-FITTING 3–5, 8 (no model-comparison claim), T-IMAGE-ANALYSIS 1, 2, 6, 8, T-CRYOGENICS-THERMOMETRY 3–7, C-CONTROLS 2 (blinding is not standard in this field; noted only).

No user concerns (standard review).

## Part B: Reference triage

The bibliographic records of all 30 references were checked with `scripts/verify_citations.py` on their DOIs in this run: all 30 match (first author, year and, where comparable, title), and no correction or retraction was reported for any of them.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Wiegers et al. 1988 | One of several supports: bulk structure, b ≈ 0.575 nm | pp. 2, 3, 4 | matches | none found | medium |
| [15] Meetsma et al. 1989 | Main support / source of number: bulk misfit structure, commensurate b, lattice parameters; the comparison that the surface differs from bulk | pp. 2, 3, 4 | matches | none found | high |
| [16] van Smaalen 1989 | One of several supports: superspace description | pp. 2, 3, 4 | matches (DOI in the PDF carries a stray "、" character) | none found | medium |
| [17] Bai et al. 2018 | Supports: monolayer-like 1H NbS2, Tc agreement | pp. 2, 4 | matches | none found | medium |
| [18] Li et al. 2022 | Source of number: Tc ≈ 2.7 K; noncentrosymmetry | pp. 2, 4 | matches | none found | high |
| [19] Skelton et al. 2017 | Theoretical basis: instability of distorted rocksalt SnS (surface-relaxation attribution) | p. 4 | matches | none found | medium |
| [20] Fang 2024 | Theoretical basis: stability of (SnS)1+xNbS2 under misfit (surface-relaxation attribution) | p. 4 | matches | none found | high |
| [21] Dynes et al. 1978 | Basis of method: Dynes formula | p. 4 | matches | none found | medium |
| [22] Guillamón et al. 2008 | Supports: bulk 2H-NbS2 superconducts, no CDW | p. 5 | matches | none found | medium |
| [23], [24] | SnS is a semiconductor | p. 5 | matches | none found | low |
| [25] Ivanova et al. 2026 | Source of number: c-axis coherence length of NbS2 ≈ 2 nm (proximity argument) | p. 5 | matches | none found | high |
| [26] Heil et al. 2017 | One of several supports: no static CDW in 2H-NbS2 | p. 5 | matches | none found | medium |
| [27] Leroux et al. 2018 | One of several supports: no static long-range CDW in 2H-NbS2 | p. 5 | matches | none found | high (several claims in the CDW argument lean on it) |
| [28]–[30] | Outlook (PDW, Josephson STM) | p. 5 | matches | none found | low |

Background, low priority: [1]–[13] (vdW heterostructures, moiré, misfit-compound reviews and examples). All records match; none carries a notice.

### Incomplete or placeholder citations

- None in the text. Cosmetic: the DOI of [16] ends with a stray "、" character; the "Bai et al." Tc agreement cites [17,18] without values.

### Relevant work not cited

None named with enough certainty to verify in this run. A reader would expect a comparison with earlier STM work on related misfit superconductors (e.g. the (LaSe)1.14(NbSe2) STM studies by the group of [8]); [8] itself contains STM on misfit compounds and is cited only as background. No additional source is introduced.
