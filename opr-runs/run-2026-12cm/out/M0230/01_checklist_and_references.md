# Phase 1: Checklist and reference triage

## A. Checklist

Techniques that carry the headline: THz spectroscopy of a double-sided thin film; lattice Bogoliubov-de Gennes (BdG) modelling of a disordered superconductor and its optical conductivity; a multi-parameter fit of model to data; cross-section TEM. Ad hoc items were written for the first three and one for TEM.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and fitted quantities carry uncertainties, propagated into ξ_V in nm? | C-UNCERTAINTY | pp. 3-5, Figs. 4, S1, S2 |
| P-3 | Is there a control where subgap absorption should be absent, and are alternatives tested by measurement? | C-CONTROLS | pp. 1-5 |
| P-4 | Is every processing step described (inversion, normalization, frequency scaling, plotted range)? | C-PROCESSING | Figs. 4, S1 |
| P-5 | Does each conclusion correspond to a result stated no more strongly? | C-EVIDENCE | abstract, p. 5 |
| P-6 | Is there more than one independent line of evidence for the mechanism? | C-EVIDENCE | pp. 3-5 |
| P-7 | Do samples, values, figures and text agree; can quoted numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | How many films, TEM fields and disorder realizations stand behind each result? | C-STATISTICS | pp. 3-5 |
| P-9 | Do analysis choices (parameters, range shown) get disclosed and varied? | C-STATISTICS | Fig. 4 |
| P-10 | Is the computed conductivity gauge invariant (collective modes), and is this stated? | ad hoc, C-001 | p. 2, Figs. 2(c), 4 |
| P-11 | Is the optical threshold compared with the spectral gap of the same calculation, not only with the mean pairing amplitude? | ad hoc, C-001 | Figs. 2, 4 |
| P-12 | Are lattice size, broadening and finite-size convergence given, with ξ_V and ξ0 small against the box? | ad hoc, unverified judgement | pp. 2-4 |
| P-13 | Are the model's disorder strength and scattering rate matched to the film's (k_F l, ħ/τ against 2Δ)? | ad hoc, unverified judgement | pp. 2, 4 |
| P-14 | Is pair breaking (Dynes) or a two-film gap spread compared with the same THz data? | ad hoc, C-006 | pp. 3-5 |
| P-15 | Is a TEM length scale taken from a stated number of domains with a stated spread? | ad hoc, unverified judgement | Fig. 3 |

No core card was dropped. The protection-against-expectation item of C-CONTROLS was not turned into a separate question: randomization and blinding do not apply to this design.

## B. Reference triage

All 36 main references and supplement references [2] and [7] matched their records (title, first author, year) in an identifier lookup on 2026-12-26. Reference [16] carries a correction notice on its record; it is background (one of two "many others compounds" examples).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Seibold et al. | theoretical basis for "only the mean gap moves the threshold" | p. 1 | matches | none | high |
| [21] Fan et al. | collective modes as a source of subgap absorption; bears on the unreferenced next sentence | p. 1 | matches | none | high |
| [4] Sherman et al. | same | p. 1 | matches | none | high |
| [23] Khvalyuk, Feigel'man | same | p. 1 | matches | none | medium |
| [24] Ghosal et al. | basis for E_G > mean Δ | pp. 1-2 | matches | none | medium |
| [32] Noat et al. | NbN grain structure as source of correlated disorder | p. 3 | matches | none | high |
| [31] Lin et al. | NbN grain sizes | p. 3 | matches | none | medium |
| [18] Bolle et al. | prior subgap absorption in NbN | pp. 1, 3 | matches | none | high |
| [5] Cheng et al. | prior subgap absorption | p. 1 | matches | none | medium |
| [19] Fominov, Skvortsov | inhomogeneity attribution | p. 1 | matches | none | medium |
| [2] Zimmermann et al. | comparison curve | pp. 1, 4 | matches | none | medium (no open copy found) |
| [29] Villegier et al. | film growth | p. 3 | matches | none | medium (open copy host not reachable) |
| [26] Neverov et al. | "far from the localization regime" | p. 2 | matches | none | low |

Background, low priority, records match: [1], [3], [6]-[17], [22], [25], [27], [28], [30], [33]-[36], supplement [2], [7]. Supplement [1] (Born and Wolf), [4], [5], [6] are textbooks, not checked.

Incomplete or placeholder citations: none. The statement that twin domains are "intrinsic to NbN(111) growth unless one of the two orientations is selectively suppressed" (pp. 3-4) has no citation of its own.

Relevant work not cited:

- Skvortsov and Feigel'man, "Subgap states in disordered superconductors", arXiv:1305.6300 (C-010), and Feigel'man and Skvortsov, arXiv:1112.2874 (C-011): spatial inhomogeneity of the pairing field, with a finite correlation length, produces subgap tail states in the density of states.
- Cea et al., "Optical excitation of phase modes in strongly disordered superconductors", arXiv:1401.3637 (C-012): subgap optical absorption from phase modes in a BdG state with random disorder.
