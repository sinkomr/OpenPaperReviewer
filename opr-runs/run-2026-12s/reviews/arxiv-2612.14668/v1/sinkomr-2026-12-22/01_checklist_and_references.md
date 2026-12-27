# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available and complete? | C-AVAILABILITY | p. 5 |
| P-2 | Are p, sigma, h calibrated, and are uncertainties given for pc, t, h? | C-UNCERTAINTY | Figs. 1-3 |
| P-3 | Is there a control or null that could show the symmetry or collapse failing? | C-CONTROLS | Figs. 2-4, S9 |
| P-4 | Is processing (normalization, pinning of pc, fit constraints) disclosed, and could it create the result? | C-PROCESSING | Figs. 1-3 |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | all |
| P-6 | Do values and statements agree across text, figures and supplement? | C-CONSISTENCY | all |
| P-7 | Are repeats, samples and cycles stated? | C-STATISTICS | Figs. 1-3 |
| P-8 | Is apparent hysteresis separated from instrumental or thermal lag between channels (several rates extrapolated to zero, time constants, time shift test)? | ad hoc: transport with simultaneous optics; no benchmark source found, unverified judgement | Figs. 1, 2 |
| P-9 | Is the optical phase fraction cross-checked (imaging, XRD)? | ad hoc: phase-fraction measurement; benchmark C-006 | p. 2 |
| P-10 | Does a scaling collapse vary the scaling variable (here h) over a useful range and compare alternative exponents? | ad hoc: critical scaling; no benchmark source opened, unverified judgement | Fig. 3 |
| P-11 | Are duality inferences limited to what the Keller-Dykhne theorem gives (phase-interchanged media, isotropic, 2D)? | ad hoc: 2D duality; benchmark C-001 | pp. 2-3 |
| P-12 | Are percolation exponents compared with the accepted 2D values? | ad hoc: percolation; benchmark C-002 | pp. 2-3 |

Techniques with ad hoc items: simultaneous transport/optics, optical phase fraction, critical scaling, 2D duality, percolation exponents. No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| [8] Qazilbash 2007 | support for percolating, extended-structure growth | p. 1 | matches (arXiv:0801.1171) | medium |
| [10] Liu 2016 | critical-cluster evidence; uncorrelated percolation fails | p. 1 | matches (arXiv:1502.05426) | medium |
| [12] Sharoni 2008 | uncorrelated percolation fails | p. 1 | matches (arXiv:0803.1190) | medium |
| [31] Burgy 2003 | first-order percolation speculation | p. 1 | matches (arXiv:cond-mat/0207560) | medium |
| [48-51] Dykhne, Keller, Mendelson, Torquato | theoretical basis (duality) | pp. 2-3, SM V | not checked | high; basis checked against an independent statement (C-001) |
| [72,73,77] Straley, Efros-Shklovskii, Clerc | scaling form, t = s ≈ 1.3 | p. 3 | not checked | high; value checked against C-002 |
| [97] Mendelson 1997 | correlated placement gives Sykes-Essam lattices | p. 9 | not checked | medium; not reachable |
| [18] Rozen 2006 | optical weighting of phases, 2D percolation in VO2 | p. 2 | not checked | medium; not reachable |
| [20] Lin 2022 | cluster-number comparison | p. 4 | not checked | low |
| [57,59] McLachlan | GEM formula | p. 2 | not checked | low (formula checked algebraically) |
| [86] Kirkpatrick 1971 | simulation benchmark | SM III | not checked | low |

Background, low priority, not checked (Crossref returned HTTP 429): [1-7], [9], [11], [13-17], [19], [21-30], [32-47], [52-56], [58], [60-71], [74-76], [78-85], [87-96], [98]. Ref [98] is the Zenodo data deposit (host blocked).

Incomplete or duplicate citations: [37] and [39] are identical entries. No placeholders found.

Relevant work not cited: Chang et al., "Surface versus bulk characterization of the electronic inhomogeneity in a VO2 film" (arXiv:0707.4516, C-006) measured the metallic fraction with bulk-sensitive XRD and fitted sigma(p); a reader would expect a comparison of the phase-fraction method with it.
