# Phase 1: Checklist and reference triage

This run had no tool for spawning sub-agents, so Part A was written in the main agent (allowed by SKILL.md).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and method cards selected:

- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): the paper refines crystal structures and reports lattice parameters from SCXRD.
- `references/checklists/physics/condensed-matter/vibrational-spectroscopy.md` (T-VIBRATIONAL-SPECTROSCOPY): Raman spectra are the basis of the charge and Hg-content claims.
- `references/checklists/physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): claims rest on crystals being representative of a morphology class.
- `references/checklists/physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): EPMA and EDX Hg contents are compared with Raman values.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): ν27 comes from two-Lorentzian fits.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the comparison is between crystal classes measured on few crystals; a "best crystal" is refined.

Not selected: T-ANALYTICAL-EM (the EDX data are imported from [8], not shown; the composition card covers the comparison); T-PHOTOELECTRON-SPECTROSCOPY (XPS is mentioned but no data are shown; handled as claim C-13); CL-SUPERCONDUCTIVITY (no superconductivity data in this paper; shielding values are imported from [8]). Techniques used without a card: none that carries a headline.

No concerns were given at intake (standard review), so there are no `user` items. No `ad hoc` items were needed.

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | Table I, Fig. 2, Table II |
| P-2 | Is the analysis described well enough to repeat (code or detail)? | C-AVAILABILITY 2 | Raman fits, SHELXL refinements |
| P-3 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | ν27 values, x values, abstract vs text |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Sec. 3.1 percentages; Eq. (3); Sec. 3.2 uncertainties |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 1, Fig. 2 |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY 4 | Fig. 2(a) panels |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | ρ = +0.5 references; chloride pair |
| P-8 | Protection against expectation (blinding, fixed analysis)? | C-CONTROLS 2 | Choice of "best crystal"; fit choices |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | ν27 shift: charge vs structure/orientation; twinning vs polymorph |
| P-10 | Tier-3 evidence strength | C-EVIDENCE 1 | No tier-3 claim; expected not applicable |
| P-11 | Independent lines of evidence per headline | C-EVIDENCE 2 | Raman vs elemental vs structural x |
| P-12 | Conclusions matched to results | C-EVIDENCE 3 | Abstract and Sec. 4 wording |
| P-13 | Values beyond established limits | C-EVIDENCE 4 | Expected not applicable |
| P-14 | Every processing step described | C-PROCESSING 1 | Raman baseline and fit |
| P-15 | Unprocessed data shown | C-PROCESSING 2 | Fig. 2(a) points |
| P-16 | Robust to processing choices | C-PROCESSING 3 | One vs two vs three Lorentzians; ν3 admixture |
| P-17 | Number of independent samples stated | C-STATISTICS 1 | Raman and SCXRD crystals per type |
| P-18 | Effect sizes with uncertainties | C-STATISTICS 2 | A − B differences |
| P-19 | Analysis choices disclosed | C-STATISTICS 3 | Best crystal; location averaging |
| P-20 | Scatter consistent with stated uncertainty | C-STATISTICS 4 | ±0.55 cm−1 vs location/crystal scatter |
| P-21 | Uncertainty stated for each quantity | C-UNCERTAINTY 1 | Table I (Type A bromide), Table II |
| P-22 | Uncertainty carried through, incl. calibration | C-UNCERTAINTY 2 | Eq. (3); Δx |
| P-23 | Calibration described | C-UNCERTAINTY 3 | Si calibration; Eq. (2) |
| P-24 | Lattice parameters: calibration and systematic errors | T-XRD 4 | Table I comparisons at 0.1–0.5 % level |
| P-25 | Refinement: fit and plausibility shown, not only indices | T-XRD 6 | Table I R1/Rint; P21/c model; twinning |
| P-26 | Laser power, heating checks | T-VIBRATIONAL-SPECTROSCOPY 1 | Sec. 2 |
| P-27 | Spectral axis calibration and resolution vs shifts claimed | T-VIBRATIONAL-SPECTROSCOPY 2 | 1.6 cm−1 shift vs 2.6 cm−1 resolution |
| P-28 | Background subtraction and band fitting, stability | T-VIBRATIONAL-SPECTROSCOPY 3 | Two-Lorentzian fits |
| P-29 | Band assignment against references and selection rules | T-VIBRATIONAL-SPECTROSCOPY 4 | ν27 assignment after [12] |
| P-30 | Polarisation and scattering geometry | T-VIBRATIONAL-SPECTROSCOPY 5 | No analyser; ν3 admixture |
| P-31 | One cause or several for a band shift | T-VIBRATIONAL-SPECTROSCOPY 6 | ν27 shift attributed to charge |
| P-32 | Growth route and conditions reported | T-CRYSTAL-GROWTH 1 | Sec. 2 |
| P-33 | Measured vs nominal composition | T-CRYSTAL-GROWTH 5 | Hg content per type |
| P-34 | Homogeneity within crystal and batch | T-CRYSTAL-GROWTH 6 | ≥ 3 locations; batches |
| P-35 | Single grain vs twinned / intergrown | T-CRYSTAL-GROWTH 7 | Type A bromide |
| P-36 | Which sample each measurement used | T-CRYSTAL-GROWTH 8 | Sec. 2 last sentence |
| P-37 | Composition measured on the samples reported | T-COMPOSITION-ANALYSIS 1 | Table II |
| P-38 | Standards and matrix effects | T-COMPOSITION-ANALYSIS 4 | Standardless EDX/EPMA |
| P-39 | Sampled volume and phase specificity | T-COMPOSITION-ANALYSIS 6 | Raman vs EPMA probed volumes |
| P-40 | Model and number of components justified | T-MODEL-FITTING 1 | Two Lorentzians |
| P-41 | Correlated parameters | T-MODEL-FITTING 2 | ν27 vs ν2/ν3 overlap |
| P-42 | Residuals shown | T-MODEL-FITTING 4 | Fig. 2(a) |
| P-43 | Fixed parameters and constraints | T-MODEL-FITTING 6 | Fit range, baseline |
| P-44 | How fitted uncertainties were obtained | T-MODEL-FITTING 7 | ±0.55 cm−1 |
| P-45 | Instrument resolution vs fitted widths | T-MODEL-FITTING 8 | 2.6 cm−1 resolution |
| P-46 | Yield; best vs typical specimen | T-REPRODUCIBILITY 1 | Best Type A bromide crystal |
| P-47 | Independent preparations | T-REPRODUCIBILITY 2 | Batches, two growth sites |
| P-48 | Sources of variation between samples | T-REPRODUCIBILITY 3 | Raman vs EPMA crystals |
| P-49 | Ageing and sample history | T-REPRODUCIBILITY 5 | XPS on "non-fresh" crystals |
| P-50 | Comparison with other laboratories | T-REPRODUCIBILITY 6 | Structural x from [1, 6, 14]; structure from [9, 14] |

Dropped card items: T-XRD 1, 2, 3, 5, 7, 8 (powder phase identification, purity, intensities, broadening, phase fractions, thin films); T-VIBRATIONAL-SPECTROSCOPY 7, 8 (no intensity ratios; no IR measured); T-CRYSTAL-GROWTH 2, 3, 4 (solid-state, melt and flux specific); T-COMPOSITION-ANALYSIS 2, 3, 5, 7 (ICP, light elements, detection limits); T-MODEL-FITTING 3, 5 (weighting and model comparison not at issue beyond P-40/P-44); T-REPRODUCIBILITY 4, 7 (covered by P-32; no round robin).

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on all references with a DOI or arXiv id (10 matches; refs 13 and 14 flagged "mismatch" only because the reference text gives no year: authors and identifiers agree). No notice of correction or retraction was found on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Tupe et al., JPS Conf. Proc. (SCES 2026), submitted | Sole support for morphology classification, crystal sizes, elemental x (Table II) and shielding/onset values | Sec. 1, 2, 3.2 (Table II), 3.3 | not found (unpublished, no identifier) | n/a | high (unavailable) |
| [11] Yamamoto et al., J. Phys. Chem. B 109, 15226 (2005), doi:10.1021/jp050247o | Basis of method: Eq. (2) calibration; source of IR ν27 of κ-HgBr | Sec. 3.2 | matches | none found | high |
| [12] Girlando, Phys. Rev. B 110, 035101 (2024), doi:10.1103/PhysRevB.110.035101 | Basis of method: ν27 Raman assignment; ν3 masking; same parameters in simulation | Sec. 3.2 | matches | none found | high |
| [13] Priya et al., arXiv:2605.16012 | Source of number: ≈ 20 cm−1 scatter, ±0.045 e | Sec. 3.2 | matches (no year in reference text) | none found | medium |
| [14] Priya et al., arXiv:2610.12044 | Source of number: structural x 2.90 ± 0.02 and 2.82 ± 0.02 | Sec. 3.2 | matches (no year in reference text) | none found | high |
| [9] Li et al., Chem. Mater. 10, 1521 (1998), doi:10.1021/cm9706457 | One of several supports: C2/c structure; twinning and monoclinic/orthorhombic domains | Sec. 3.1, 3.3 | matches | none found | high (supports the twinning scenario) |
| [10] Sari et al., Interactions 245, 191 (2024), doi:10.1007/s10751-024-02039-0 | One of several supports: C2/c for both types / κ-HgCl structure | Sec. 3.1 | matches | none found | medium |
| [7] Sari et al., J. Phys.: Conf. Ser. 2462, 012061 (2023) | One of two supports: two morphologies with different shielding | Sec. 1 | matches | none found | medium |
| [1] Lyubovskaya et al., JETP Lett. 46, 188 (1987) | Source of numbers: Tc ≈ 4.3 K, structural x = 2.89, C2/c | Sec. 1, 3.1, 3.2, Fig. 2 | not checked (no identifier) | not checked | medium |
| [6] Lyubovskii et al., J. Phys. I France 6, 1609 (1996), doi:10.1051/jp1:1996178 | Source of number: structural x = 2.78 for κ-HgCl | Sec. 1, 3.2, Fig. 2 | matches | none found | medium |
| [3]–[5] Oike et al. (PRL 2015; Nat. Commun. 2017; JPSJ 2024) | One of several supports: δ ≈ 0.11 hole-dopes; band-filling sensitivity of SC | Sec. 1, 3.3 | matches | none found | medium |

Background, low priority: [2] Sari et al., Solid State Phenom. 345, 47 (2023) (record matches).

**Incomplete or placeholder citations.** [8] is "submitted" with no identifier, yet it carries the elemental analysis, the shielding fractions and the morphology classification. Refs [13] and [14] give no year. No "[ref]" placeholders.

**Relevant work not cited for the point at issue.** Ref [14] (which the paper does cite, for x) reports that κ-HgBr crystals it studied are orthorhombic (Pmcn, β = 90°) with a pattern "well distinct" from twinned monoclinic crystals, and that the orthorhombic crystals also superconduct (verified in this run, C-006). The paper does not discuss this when interpreting the β ≈ 90° Type A bromide cell as possible twinning. Ref [9]'s abstract reports separate orthorhombic and monoclinic modifications, with only the monoclinic one superconducting (C-008); the paper cites [9] only for twinning and coexisting domains.
