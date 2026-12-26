# Phase 1: Checklist and reference triage

Phase 1 Part A was done by the main agent; this run had no tool for starting sub-agents (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose `applies_when` line matches:

- `references/checklists/physics/condensed-matter/nmr-musr.md` (T-NMR-MUSR): ZF/LF/TF μSR data used for claims about spin (field) dynamics.
- `references/checklists/physics/soft-matter/glass-transition.md` (T-GLASS-TRANSITION): the paper reports Tg and relaxation rates of a glass former.
- `references/checklists/physics/soft-matter/polymers.md` (T-POLYMERS): polymer melts with quoted molar masses and Mn-dependence fits.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): every claim rests on fitted parameters and on the number of modes found.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one sample per molecular weight, from three suppliers, compared with one another.
- `references/checklists/physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT used to support the description of the Mu states.

Considered and not selected: `physics/condensed-matter/specific-heat.md` (DSC is used only for Tg, which T-GLASS-TRANSITION item 1 covers).

Techniques without a card: the use of the diamagnetic-muon nuclear dipolar linewidth as a measure of local packing, and the empirical EA/Kubo-Toyabe parameter mapping. T-NMR-MUSR covers μSR only in part. No ad hoc items were added: none could be tied to a benchmark source opened in this run, and the relevant questions are covered by T-MODEL-FITTING and the core cards.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Figs. 3–5, Table III |
| P-2 | Is the analysis code available or described well enough to reimplement? | C-AVAILABILITY 2 | Eqs. (5)–(11), Sec. V fits |
| P-3 | Does each quantity have the same value everywhere? | C-CONSISTENCY 1 | TF field; PM3/PM7; ΦE in text vs Table III; E_E vs E0 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 34 % yield; 0.83 factor; θ ≈ 4 Å³; Eqs. (15), (17) fits |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 4(a) trend; Fig. 3 caption equations |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 5 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Λ, T* vs Mn (same-Mn samples of different microstructure; high-cis reference) |
| P-8 | Were steps taken against expectation bias (blinding, pre-fixed analysis)? | C-CONTROLS 2 | Mode assignment and fixed parameters |
| P-9 | Is every ordinary alternative to each headline interpretation tested? | C-CONTROLS 3 | Packing interpretation; E/JG assignment |
| P-10 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Packing claim |
| P-11 | Does more than one independent measurement support each headline? | C-EVIDENCE 2 | Packing (no density or scattering data); modes |
| P-12 | Do abstract and summary match the body without overstatement? | C-EVIDENCE 3 | Abstract, Summary |
| P-13 | Does any value lie beyond established limits, and is it addressed? | C-EVIDENCE 4 | Implied local proton density change |
| P-14 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | Global fits, Af handling, second-stage fits |
| P-15 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Only Fig. 2 (one sample, one T) |
| P-16 | Do the features survive reasonable processing changes? | C-PROCESSING 3 | Fixed ν0, number of modes, T* criterion |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | One sample per Mn |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Λ trend; Φ values |
| P-19 | Are analysis choices fixed in advance or disclosed? | C-STATISTICS 3 | Number of modes, fixed parameters |
| P-20 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS 4 | Fig. 4(a), Fig. 3(c) |
| P-21 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Table III, Λ, T* |
| P-22 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | θ, 0.83 factor, β |
| P-23 | Is instrument calibration described? | C-UNCERTAINTY 3 | Total asymmetry 0.24, Ab, thermometry |
| P-24 | Are nuclear and electronic contributions separated, with LF showing static vs dynamic? | T-NMR-MUSR 5 | Λeff, νeff; dissolved O2; residual radicals |
| P-25 | How was the signal from muons stopping outside the sample measured and subtracted? | T-NMR-MUSR 6 | Ab = 0.013(2); plastic cells |
| P-26 | Is the muon site identified and is the muon's effect on its surroundings considered? | T-NMR-MUSR 8 | Mu+ site; Λintra |
| P-27 | Which criterion and rate define Tg, and with what thermal history? | T-GLASS-TRANSITION 1 | Table I DSC |
| P-28 | Were measurements made on a state that had stopped evolving (cooling protocol, waiting)? | T-GLASS-TRANSITION 2 | μSR temperature protocol |
| P-29 | Did the sample stay amorphous and homogeneous? | T-GLASS-TRANSITION 3 | Low-cis PB, all T |
| P-30 | How is the relaxation time defined, over how many decades, and is it robust to the fitting function? | T-GLASS-TRANSITION 4 | νm from νeff; Fig. 5 |
| P-31 | Which method gave Mn, Mw and dispersity? | T-POLYMERS 1 | Table I |
| P-32 | Is the polymer measured the polymer characterised (degradation, processing)? | T-POLYMERS 2 | Storage between 2014–2015 measurement proposals and now; irradiation |
| P-33 | Over what range and regime is a molar-mass exponent fitted? | T-POLYMERS 5 | β in Eq. (18); Eqs. (15), (17) |
| P-34 | Is the model's functional form and number of free parameters justified and resolvable? | T-MODEL-FITTING 1 | Eqs. (5)–(11) with 4–10 points |
| P-35 | Are parameter correlations reported? | T-MODEL-FITTING 2 | Φ, E, ν0 in Table III |
| P-36 | Does the objective function match the noise? | T-MODEL-FITTING 3 | χ² fits |
| P-37 | Are residuals shown? | T-MODEL-FITTING 4 | Figs. 2–4 |
| P-38 | Which criterion supports the number of components or preferred model? | T-MODEL-FITTING 5 | Number of JG modes; LKT vs GKT |
| P-39 | Which parameters were fixed or tied, and how do results change? | T-MODEL-FITTING 6 | ν0 = 10^12 s^-1; E presumed at 0.118 eV |
| P-40 | How were fit uncertainties obtained? | T-MODEL-FITTING 7 | Table III, Fig. 4 |
| P-41 | How many samples were made and measured? | T-REPRODUCIBILITY 1 | One per Mn |
| P-42 | Is the spread between samples related to measured sample properties? | T-REPRODUCIBILITY 3 | Microstructure, supplier, dispersity |
| P-43 | Are preparation and handling details reported? | T-REPRODUCIBILITY 4 | Purification, end groups, degassing |
| P-44 | Is the time between preparation and measurement and the storage stated? | T-REPRODUCIBILITY 5 | Measurement dates not given |
| P-45 | Is the functional named and justified? | T-FIRST-PRINCIPLES 1 | B3LYP/cc-pVDZ |
| P-46 | Does the structural model correspond to the sample? | T-FIRST-PRINCIPLES 3 | Three-unit oligomers vs polymer |
| P-47 | Does the calculation make a prediction that could disagree? | T-FIRST-PRINCIPLES 7 | cis vs trans hyperfine; Λintra |

Dropped card items that plainly do not apply: T-NMR-MUSR 1–4 and 7 (Knight shift, superconducting state, NMR recovery, line assignment, penetration depth); T-GLASS-TRANSITION 5–7 (dynamic heterogeneity measures, confinement length, jamming); T-POLYMERS 3, 4, 6, 7 (solution concentration regime, solvent quality, crystallinity, gel point); T-MODEL-FITTING 8 (instrument response; relaxation times are far longer than the time resolution); T-REPRODUCIBILITY 2, 6, 7 (replicate pieces, interlaboratory comparison, round robin); T-FIRST-PRINCIPLES 2, 4, 5, 6 (convergence, strong correlation, spin-orbit, gap comparison).

No user concerns (standard review).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on all references with an identifier (27 entries; output summarised below). Identifiers were found by Crossref bibliographic search.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Takeshita et al., PRB 111, 214208 (2025), doi:10.1103/lzc5-7n6x | Source of numbers (Mu yields ≈35/65 %, E-process energy 0.118 eV), DFT basis, high-cis comparison | Intro; Secs. III, V | matches | none found | high |
| [9] Kadono, arXiv:2610.16006 | Theoretical basis of the empirical Λeff/νeff model (Eqs. 5–6) | Intro; Sec. IV | matches in authors, title, identifier; the reference gives no year (record: 2026, v3 of 7 Dec 2026) | none found | high |
| [25] Fetters et al., Macromolecules 27, 4639 (1994), doi:10.1021/ma00095a001 | Source of a number (Me ≈ 2k Da) | Sec. V | matches | none found | medium |
| [26] Fetters, Lohse, Colby, Physical Properties of Polymers Handbook, ch. 25 (2007) | Source of the same number | Sec. V | not checked (book chapter; host not reachable) | not checked | medium |
| [3] Kanaya et al., J. Chem. Phys. 140, 144906 (2014), doi:10.1063/1.4869541 | One of several supports for E-process energy and JG background | Intro; Sec. V | matches | none found | medium |
| [8] Ito and Kadono, JPSJ 93, 044602 (2024), doi:10.7566/JPSJ.93.044602 | Basis of a method (G^EA by Monte Carlo) | Sec. I | matches | none found | medium |
| [24] Hiraishi et al., PRB 113, 064312 (2026), doi:10.1103/ll61-rx4f | Basis of a method (Λ read as Gaussian Δ) | Sec. IV | matches | none found | medium |
| [16] Pratt et al., Polymer 105, 516 (2016), doi:10.1016/j.polymer.2016.07.078 | Basis of the DFT method; prior μSR on polymers | Secs. I, III, V | matches | none found | medium |
| [27] Fox and Flory, J. Appl. Phys. 21, 581 (1950), doi:10.1063/1.1699711 | Theoretical basis of Eq. (15) | Sec. V | matches | none found | medium |
| [29] Simha and Boyer, J. Chem. Phys. 37, 1003 (1962), doi:10.1063/1.1733201 | Source of a number (Δα·Tg = 0.113) | Sec. V | matches | none found | medium |
| [14] Mashita et al., Polymer 105, 510 (2016), doi:10.1016/j.polymer.2016.07.050 | Background (prior μSR on PB) | Sec. I | matches | corrigendum: doi:10.1016/j.polymer.2025.129357 (this is the paper's own ref. [15]) | low |
| [21] Hiraishi et al., J. Appl. Phys. 132, 105701 (2022), doi:10.1063/5.0102204 | Background (Mu relaxed-excited states) | Sec. III | matches | erratum: J. Appl. Phys. 137, 049901 (2025), doi:10.1063/5.0253759 | low |

Background, low priority, records match with no notices: [2], [4], [5], [7], [10], [11], [12], [13], [15], [17], [18], [19], [20], [22], [23] (online 2012, print 2013), [28]. Not checked: [1] (book, no identifier).

Incomplete citations: [9] has no year. No "[ref]" placeholders and no citation without an entry.

Relevant work not cited: none named. A reader would expect a measurement of bulk density (or of the inter-chain distance from the first peak of the static structure factor) for these or comparable PB samples to accompany the packing claim, but no specific source was opened in this run, so none is named.
