# Phase 1: Checklist and reference triage

Run as a single agent (no sub-agent tool was available in this session; see 07_verification.md).

## Part A: Checklist

### Cards selected

Card paths are relative to `references/checklists/` of the skill.

- Core, all: `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.
- `physics/condensed-matter/topological-insulators.md` (CL-TOPOLOGICAL-INSULATORS): the paper reports topological surface states, a nontrivial crystalline invariant and QAH behaviour from calculation.
- `physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): the paper reports quantized Hall and edge (hinge) channel transport in a (simulated) device.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): the paper fits an exponential decay (ξ = 7.3, Fig. 2(f)) and a quadratic dispersion (Fig. 1(e)) and bases claims on them.

Considered and not selected: `physics/condensed-matter/transport.md` (experimental resistance measurements; none here), `physics/methods/first-principles-evidence.md` (no DFT), `physics/condensed-matter/topological-semimetals.md` (no Weyl/Dirac semimetal claim).

Techniques used in the paper with no card: tight-binding slab calculations of topological invariants (Kubo/Chern marker), equilibrium Green's-function current densities, and multiterminal Landauer–Büttiker transport with Büttiker dephasing probes. Ad hoc items below cover these.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (marker values, transmissions, conductivities) available? | core/availability §1 | Figs. 2–7 |
| P-2 | Is the code available, or the numerical procedure described well enough to reimplement (grids, η, lead geometry, probe spacing L)? | core/availability §2 | Secs. III–IV, App. B–D |
| P-3 | Does each quantized quantity (Ctop, Iy plateau, ΔT, σxy) carry a stated numerical precision or deviation? | core/uncertainty §1 | Figs. 2(a), 2(e), 3(b), 4(b), 5–7 |
| P-4 | Are uncertainties from model choices (Weff geometric factor, Γφ range, probe placement) carried into σxy? | core/uncertainty §2 | Eq. (13), Fig. 4 |
| P-5 | Is there a control in which the effect should be absent (for example no top mass, or mass on both surfaces with opposite sign) and is it shown absent? | core/controls §1 | Fig. 3(b) (+m,−m) |
| P-6 | For each headline interpretation, are ordinary alternatives tested by calculation rather than argued? | core/controls §3 | Secs. III–IV |
| P-7 | Does more than one independent kind of calculation support each headline claim? | core/evidence §2 | Abstract sentence 7 |
| P-8 | Does each conclusion in the abstract and Sec. V correspond to a specific result, stated no more strongly? | core/evidence §3 | Abstract, Sec. V |
| P-9 | Is each step from raw output to plotted quantity described (tensor inversion, normalization by Weff, fit windows)? | core/processing §1 | Eq. (13), Fig. 2(f) |
| P-10 | Do the features claims rest on survive reasonable changes in processing/numerical parameters (k-grid, η, Weff, probe density)? | core/processing §3 | Figs. 2, 4, 5(d) |
| P-11 | Does each quantity have the same value wherever it appears (slab thickness, energies, colour conventions)? | core/consistency §1 | Figs. 1–2, App. A |
| P-12 | Can derived numbers be recomputed from given values (projected parameters, gaps, decay factor)? | core/consistency §2 | Eq. (A2), App. A |
| P-13 | Does each figure show what the text says? | core/consistency §3 | Figs. 1–7 |
| P-14 | Are the choices of shown energies, configurations and parameter ranges disclosed and justified? | core/statistics §3 | Figs. 4, 7 |
| P-15 | For disorder averages, is the number of realizations stated and the spread consistent? | core/statistics §1, §4 | Fig. 7(c,d) |
| P-16 | What establishes that the bulk invariant is nontrivial, and is the conclusion stable under changes of model or parameters? | CL-TOPOLOGICAL-INSULATORS §1 | Sec. II, App. A |
| P-17 | What shows the claimed boundary state is the topological one (connects bulk bands, protected by symmetry) and not an ordinary surface state? | CL-TOPOLOGICAL-INSULATORS §2 | Fig. 1, Fig. 6(a) |
| P-18 | What fraction of the computed conduction or signal comes from the boundary states versus the metallic background? | CL-TOPOLOGICAL-INSULATORS §4 | Figs. 3, 4 |
| P-19 | For the QAH claim, is σxy quantized with the longitudinal response stated, the accuracy of quantization stated, and the dependence on the time-reversal-breaking term shown? | CL-TOPOLOGICAL-INSULATORS §8 | Figs. 3, 4 |
| P-20 | Is the Hall value shown for several contact pairs or geometries together with the longitudinal response? | T-QUANTUM-TRANSPORT §2 | Figs. 3, 4, 5 |
| P-21 | Is the fitted functional form (exponential decay) justified, and is it compared against the alternative form (power law) the claim contrasts it with? | T-MODEL-FITTING §1, §5 | Fig. 2(f) |
| P-22 | Are fit residuals or the fit window shown, and is fit quality judged by more than R²? | T-MODEL-FITTING §4 | Fig. 1(e), Fig. 2(f) |
| P-23 | Is a fitted parameter (ξ) given with an uncertainty? | T-MODEL-FITTING §7 | Fig. 2(f) |
| P-24 | Is the Chern marker / Kubo sum converged in the momentum grid, and is the treatment of the gapless point at EF stated? Benchmark: Bianco and Resta, PRB 84, 241106(R) (2011), doi:10.1103/PhysRevB.84.241106 (local Chern marker). | ad hoc | Eq. (7), Fig. 2(a) |
| P-25 | Is the dephasing-probe model in a regime where it is a controlled approximation (Γφ relative to the relevant gaps, probe placement relative to the chiral channel), and is the Hall response shown to be independent of probe parameters in the limit claimed? Benchmark: Büttiker, PRB 33, 3020 (1986), doi:10.1103/PhysRevB.33.3020; Xing, Sun and Wang, PRB 77, 115346 (2008), doi:10.1103/PhysRevB.77.115346. | ad hoc | Sec. IV, App. B |
| P-26 | Is the conversion from multiterminal resistances to σxy, σxx shown to be insensitive to the geometric factor used for a non-uniform conducting sheet? Benchmark: Zhou et al., PRL 129, 096601 (2022), doi:10.1103/PhysRevLett.129.096601 (same procedure for semimagnetic TI). | ad hoc | Eq. (13), Weff |
| P-27 | Is finite-size hybridization between the chiral channel and the metallic surface controlled (thickness much larger than decay length, or shown irrelevant)? | ad hoc (standard practice; benchmark: same as P-26) | App. B, Lz = 11 vs ξ = 7.3 |

Dropped as plainly inapplicable (experimental-only items): core/uncertainty §3 (instrument calibration), core/controls §2 (blinding), core/statistics §2 (significance thresholds), core/processing §2 (unprocessed data; partially covered by P-1), core/evidence §4 (no values beyond established limits), CL-TOPOLOGICAL-INSULATORS §3, §5, §6, §7 (spin-ARPES, band bending, WAL, QSH), T-QUANTUM-TRANSPORT §1, §3–§7 (series resistance, AB, WL, nonlocal artefacts, Coulomb blockade, shot noise), T-MODEL-FITTING §2, §3, §6, §8 (no multi-parameter fits with noise models or instrument response).

Unverified judgement: the ad hoc benchmarks are checked in Phase 7.

## Part B: Reference triage

All 61 references carry a DOI (taken from the PDF's link annotations) and were checked with `scripts/verify_citations.py` (run 2026-12-12; output kept outside the review folder). All 61 records match the reference text (authors, year, title; titles containing MathML were compared by hand and agree). Notices returned: correction notices on [13] (doi:10.1038/s41586-020-2237-5), [54] (doi:10.1038/ncomms2844) and [39] (the notice identifier equals the article's own DOI, so this looks like a registry artefact rather than a correction; not followed further).

### References that claims, numbers, methods or the argument lean on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Fu, PRL 106, 106802 (2011) | Theoretical basis: the model, C4 + T protection of QBT, surface mass Mτy, ν0 | Secs. I, II, V, App. A, D | matches | none | high |
| [35] Sun, Yao, Fradkin, Kivelson, PRL 103, 046811 (2009) | Theoretical basis: QBT winding, T-breaking gap gives Chern ±1, nematic splitting, interaction instabilities | Secs. I, II, App. D | matches | none | high |
| [34] Chong, Wen, Soljačić, PRB 77, 235125 (2008) | One of several supports: QBT effective theory, winding | Secs. I, II | matches | none | medium |
| [36] Wan, Han, Zhao, Sun, PRB 114, 055412 (2026) | Basis of method: layer Chern marker Eq. (7), ΔT Eq. (12), lead self-energies | Secs. I, III, IV | matches | none | high |
| [44] Wan and Sun, PRB 111, 045407 (2025) | Basis of method: σxy(l) = (e²/h)C(l) | Sec. III | matches | none | medium |
| [45] Wan and Sun, PRB 109, 195408 (2024) | Basis of method: current density Eq. (8) | Sec. III | matches | none | medium |
| [24] Zhou et al., PRL 129, 096601 (2022) | Basis of method (dephasing transport, tensor inversion) and comparison (half-quantized semimagnetic TI) | Secs. I, III, IV, V, App. B | matches | none | high |
| [30] Zou et al., PRB 105, L201106 (2022) | Comparison: half-quantized Hall, power-law edge-current decay | Secs. I, III, V | matches | none | high |
| [26] Zou et al., PRB 107, 125153 (2023) | Comparison: power-law boundary current | Secs. III, V | matches | none | medium |
| [25] Mogi et al., Nat. Phys. 18, 390 (2022) | Comparison / precedent: semimagnetic TI | Secs. I, III, V, App. D | matches | none | medium |
| [20] Wan, Liu, Sun, PRL 135, 186302 (2025) | Basis of method and framework: metallic QAH in ferromagnetic metals, dephasing criterion | Secs. I, IV, App. B | matches | none | high |
| [22] Liu, Wan, Sun, PRB 113, 205425 (2026) | Basis of method: Landauer–Büttiker with virtual probes | Sec. IV | matches | none | medium |
| [19], [21], [23] | Background: other metallic QAH proposals | Sec. I | matches | none | low |
| [46]–[49] Jackiw–Rebbi, Hatsugai, Sitte et al., Varnava–Vanderbilt | One of several supports: interface/hinge chirality from Chern mismatch | Sec. III | matches | none | medium |
| [50]–[53], [59] | Basis of method: Landauer–Büttiker, Büttiker probes | Sec. IV, App. B | matches | none | medium |
| [40] Zhang et al., PRA 83, 023615 (2011) | Support: Lz term gaps p-orbital bands | Sec. II | matches | none | low |
| [41], [42] Yoshimi et al.; Xu et al. | Support: independent gating of TI surfaces (material plausibility) | Sec. II, App. D | matches | none | low |
| [54] Hsieh et al., Nat. Commun. 3, 982 (2012) | Support for SnTe proposal | Sec. V | matches | correction doi:10.1038/ncomms2844 (not opened; no claim of the review rests on the corrected content) | medium |
| [55] Fang, Gilbert, Bernevig, PRL 112, 046801 (2014) | Support for SnTe proposal (integer QAH in TCI films) | Sec. V, App. D | matches | none | medium |
| [56] Schindler et al., Sci. Adv. 4, eaat0346 (2018) | Sole support: [110] strain gaps SnTe (100)/(010) while preserving (001) states | Sec. V | matches | none | medium |
| [57] Assaf et al., PRB 91, 195310 (2015) | Support: SnTe/EuS proximity magnetism | Sec. V, App. D | matches | none | low |
| [60] Xiao, Chang, Niu, RMP 82, 1959 (2010) | Background: T symmetry implies zero Hall response | App. C | matches | none | low |
| [61] Lu et al., PRX 11, 011039 (2021) | Precedent: surface-selective T breaking | App. D | matches | none | low |
| [58] Rice and Mele, PRL 49, 1455 (1982) | Background: chain model | App. A | matches | none | low |

Background, low priority, record matched, no notice unless named: [1]–[12], [14]–[18], [27]–[29], [32], [33], [37]–[39], [43]. Of these, [13] carries a correction notice (background; no claim leans on it) and [39] a registry artefact noted above.

### Incomplete or placeholder citations

- [12] Mogi et al., "Appl. Phys. Lett. 107 (2015)" gives no article or page number (the DOI in the PDF link, 10.1063/1.4935075, resolves to the correct record). Cosmetic.
- [5] venue printed in lower case ("science 329, 61"). Cosmetic.
- No "[ref]" placeholders or citations without an entry.

### Relevant work not cited

- R. Bianco and R. Resta, "Mapping topological order in coordinate space", Phys. Rev. B 84, 241106(R) (2011), doi:10.1103/PhysRevB.84.241106. A reader would expect the standard local Chern marker to be cited alongside the layer-resolved marker of Eq. (7). (To be verified in Phase 7.)
