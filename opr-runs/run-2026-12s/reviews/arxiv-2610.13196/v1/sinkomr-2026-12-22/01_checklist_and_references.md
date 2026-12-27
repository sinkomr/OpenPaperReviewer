# Checklist and reference triage

## A. Checklist

Techniques: low-temperature DC transport spectroscopy of an etched graphene DQD; electrostatic (capacitance) analysis of stability diagrams; line-shape fitting with Stoof-Nazarov and non-equilibrium Green's-function models. Ad hoc items are written for all three. The benchmark for ad hoc items is the double-dot transport review, van der Wiel et al. (C-003, arXiv:cond-mat/0205350).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and code for the main results available? | C-AVAILABILITY | p. 22 |
| P-2 | Uncertainties stated and obtained how, including model assumptions? | C-UNCERTAINTY | t, f, Γ, E_C, E_m |
| P-3 | Calibration (lever arms, bias, current) described? | C-UNCERTAINTY | all energies |
| P-4 | Control where the effect should be absent or changed (t tuned by Vt)? | C-CONTROLS | Fig. 2D, 3 |
| P-5 | Ordinary alternatives for line width and shape tested? | C-CONTROLS | Fig. 3 |
| P-6 | Processing and fit procedure described and robust? | C-PROCESSING | Fig. 3B |
| P-7 | Each conclusion matched to a result, no stronger? | C-EVIDENCE | abstract, p. 13 |
| P-8 | More than one independent line of evidence for headline values? | C-EVIDENCE | t, f |
| P-9 | Values beyond or compared with earlier records? | C-EVIDENCE | p. 11 |
| P-10 | Same samples and values everywhere; recomputable; figures match text? | C-CONSISTENCY | all |
| P-11 | Number of devices and triangle pairs stated? | C-STATISTICS | all |
| P-12 | Stoof-Nazarov conditions (large bias, strong Coulomb blockade) met and formula used with consistent units? | ad hoc (C-003) | Eq. 1 |
| P-13 | Source and drain potentials and bias window entered correctly in the transport model? | ad hoc (C-003) | Eqs. 3-4 |
| P-14 | Fit parameter degeneracy examined (t, Γ_L, Γ_R)? | ad hoc (unverified judgement) | Fig. 3B |
| P-15 | Tunnel coupling separated from capacitive coupling and inelastic or thermal broadening? | ad hoc (C-003) | Figs. 2-3 |

No core card was dropped. Image-duplication (C-CONSISTENCY 4) was checked by eye on Figs. 1-3; panels differ.

## B. Reference triage

Records were checked with `verify_citations.py` on the 64 entries with identifiers (first pass 58 matched, 6 rate-limited; refs 1-12, 49 and 51 were re-run and matched).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 37 | the only support for "remains ... unexplored" in THz | p. 3 | matches | high |
| 43 | theoretical basis of DQD analysis | pp. 5, 7, 9 | matches | high |
| 23 | source of d ≈ 230 nm | pp. 3, 13 | matches | high |
| 36 | source of the 50 GHz benchmark | p. 3 | matches | high |
| 26-34 | benchmark for "three times higher" | p. 11 | matches | medium (checked as a set against outside work) |
| 47, 48 | Eq. 1 and spinless theory | pp. 9, 11 | matches | medium |
| 51 | Meir-Wingreen formula | p. 10 | matches | medium |
| 22 | level spacing 1.7 meV; charging blockade | pp. 7, 9 | matches | medium |

Background, low priority: all other references. The record check flags a "correction" on ref 60 whose DOI is the article's own; it was not resolved and no claim leans on it.

Incomplete citations: none seen.

Relevant work not cited: M. R. Gräber et al., Molecular states in carbon nanotube double quantum dots, Phys. Rev. B 74, 075427 (2006), which reports t = 310-360 µeV (C-002); a reader would expect it next to the claim on p. 11 about earlier condensed-matter two-level systems.
