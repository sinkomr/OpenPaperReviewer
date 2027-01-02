# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: anomalous-Hall scaling analysis; Hall-effect carrier analysis (single- and two-band); structure and composition determination (XRD, EDS). Magnetometry is covered by the core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do σxy, n, µ, MS carry uncertainties, propagated from sample geometry and fits? | C-UNCERTAINTY | Figs. 2-5 |
| P-3 | Is instrument calibration (EDS standards) described? | C-UNCERTAINTY | p. 6 |
| P-4 | Is each headline interpretation tested against ordinary alternatives by a measurement or analysis? | C-CONTROLS | H3, H4, H7 |
| P-5 | Is extraction of ρyxA, σxy and the two-band fit described well enough to repeat? | C-PROCESSING | pp. 11-12 |
| P-6 | Is the evidence proportionate to each headline claim; are there independent lines? | C-EVIDENCE | H1-H8 |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, §4 |
| P-8 | Do values exceed an established limit, and is the limit really one? | C-EVIDENCE | A2 AHC |
| P-9 | Do text, figures and panels give the same values and samples? | C-CONSISTENCY | Figs. 2-5 |
| P-10 | Can derived numbers (n, µ, Al/Si, RRR, MR) be recomputed? | C-CONSISTENCY | pp. 8-11 |
| P-11 | How many independent crystals support each composition? | C-STATISTICS | whole paper |
| P-12 | Do the resistivity ranges in the scaling analysis discriminate ρxx from ρxx² (a proper test separates skew scattering by its dependence on residual conductivity)? Benchmark: Tian, Ye, Jin, Phys. Rev. Lett. 103, 087206 (2009), doi:10.1103/PhysRevLett.103.087206; Nagaosa et al., doi:10.1103/RevModPhys.82.1539 | ad hoc (AHE scaling) | Fig. 4 |
| P-13 | Is the regime (dirty, moderately dirty, clean) consistent with σxx? Benchmark: Onoda et al., doi:10.1103/PhysRevB.77.165103 | ad hoc (AHE scaling) | p. 14 |
| P-14 | Does the two-band parameter set reproduce ρxx(H) as well as ρyx(H)? Benchmark: as done in Wu et al., doi:10.1038/s41535-023-00537-y | ad hoc (Hall) | p. 11 |
| P-15 | Can the structure method distinguish ordered I41md from disordered I41/amd? Benchmark: SHG, Yang et al., doi:10.1063/1.5132958 | ad hoc (structure) | pp. 6-7 |
| P-16 | Are compositions given with uncertainties, and is the electron count consistent with the band-filling argument? Benchmark: EDX error stated as ±0.05 in Yang et al. | ad hoc (composition) | p. 8 |

Dropped: C-CONTROLS 2 (blinding, randomization) does not apply to this kind of measurement; C-CONSISTENCY 4 applies only as a check that the four compositions show distinct traces, which they do.

## Part B: Reference triage

| Ref | Role and where cited | Record check | Priority |
|---|---|---|---|
| 1 | Nagaosa RMP: theoretical basis (p. 3, p. 12) | matches | high |
| 2, 39 | Onoda: regime theory, "super-clean" (pp. 3, 13-15) | matches | high |
| 11-14 | skew scaling σ∝σ² (p. 3) | 11 matches (title has math markup) | medium |
| 26, 27 | CeAlSi pressure (27 cited for 5.6 GPa, p. 15) | 27 matches; 26 matches (DOI 10.1038/s41467-024-45658-5) | medium |
| 29 | Wu: MR, multi-carrier (pp. 4, 9) | matches | medium |
| 30 | Wang ARPES: 25 meV scale (p. 10) | matches | medium |
| 34 | Lyu: 2000 Ω-1cm-1, "identical growth process", off-stoichiometry (pp. 4, 6, 9, 11) | matches | high |
| 35 | Rong: 4200, σ² skew, ~400 intrinsic (pp. 4, 11) | matches | high |
| 36 | Yang PrAlGe1-xSix: ~400 "limit", SHG, PrAlGe intrinsic (pp. 7, 11, 13-15) | matches | high |
| 38 | Lou ARPES pockets (p. 10) | matches | medium |
| 40 | Pang CeAlSi1-xGex (p. 14) | matches | low |
| 44 | skew-scattering formula (p. 15) | Crossref title search: Phys. Rev. B 114, 045131, doi:10.1103/lr7n-yjhb; matches as cited | low |

Other references (3-10, 15-25, 28, 31-33, 37, 41-43, 45, 46): background, low priority; not individually checked except 33, which matches. [37] is the authors' own Supplemental Material, which was not supplied.

No notices were reported by the record check for the DOIs looked up.

Placeholder or misdirected citations: "[37]" (Supplemental Material) is cited on p. 10 for "the multi-pocket crossing region observed in ARPES", where [38] is evidently meant. [27] (domain-wall optics in CeAlSi) is cited for a pressure-induced AHE sign change.

Relevant uncited work: Tian, Ye and Jin (PRL 103, 087206) is the standard separation of intrinsic and extrinsic AHE that ref. [35] uses and the paper does not apply.
