# Checklist and reference triage

## Part A: Checklist

Techniques: high-field thermopower; resistivity; Boltzmann transport calculation; vortex-thermopower modelling; phenomenological two-component transport model. Ad hoc items are written for the first, third, fourth and fifth.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is an uncertainty stated for S, Tc*, fitted and modelled quantities? | C-UNCERTAINTY | Figs. 1–5 |
| P-3 | Is the thermometry calibration, including in field, described? | C-UNCERTAINTY | Methods |
| P-4 | Are there controls or nulls (field reversal, zero-field agreement, non-superconducting reference)? | C-CONTROLS | Figs. 3, 4, 7 |
| P-5 | Are ordinary alternatives to the SC-fluctuation reading tested? | C-CONTROLS | Results |
| P-6 | Is each processing step (symmetrisation, subtraction, shifting) described and robust? | C-PROCESSING | Figs. 4D, 7 |
| P-7 | Is the evidence proportionate to the tier-3 claims? | C-EVIDENCE | Discussion |
| P-8 | Do abstract and conclusions match the results? | C-EVIDENCE | Abstract, Discussion |
| P-9 | Do the same data agree between figures? | C-CONSISTENCY | Figs. 1–5, 7 |
| P-10 | Do quoted numbers and formulas recompute? | C-CONSISTENCY | Eqs. (1), (9); text |
| P-11 | How many crystals, and how representative? | C-STATISTICS | Methods |
| P-12 | Are analysis choices (τ(φ) form, scaling factor, reference trace) disclosed and fixed? | C-STATISTICS | Figs. 2, 4D, 5 |
| P-13 | Does the Boltzmann S(H) use the full σ and α tensors? Benchmark: mixed-state treatment of Hall-angle effects on the Seebeck coefficient, Ri et al. [C-011]; Mott relation sign, Georges and Mravlje [C-001] | ad hoc (Boltzmann) | Eqs. (9), (10); Fig. 4B |
| P-14 | Does the CDL mechanism respect the particle-hole and Onsager symmetry of the thermopower? Benchmark: Müller et al. [C-002] | ad hoc (two-component model) | Eqs. (5) |
| P-15 | Is linear MR from recombination applied in its regime of validity? Benchmark: Alekseev et al. [C-004] | ad hoc (two-component model) | Eqs. (6)–(8) |
| P-16 | Does a vortex-thermopower reproduction use inputs from the same crystal and no free scale? Benchmark: Ri et al. [C-011] | ad hoc (vortex model) | Fig. 5 |
| P-17 | Are thermometers and ΔT in field validated for high-field thermopower? Benchmark: the cited apparatus paper [C-017] (unverified judgement: it states no field calibration) | ad hoc (thermopower) | Methods |

No core card was dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` (44 references with a DOI or arXiv identifier supplied by this review: all match). Notices: Ref. [37] carries a published correction (same journal); nothing here rests on a corrected statement as far as could be told. No retraction found on any record looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 45 | tight-binding basis of all simulations | p.3, p.10 | matches | high |
| 53 | τ input, ℓ ≈ 3 nm, τ(φ) consistency | p.3, p.4, p.10 | matches | high |
| 43 | Nernst input of vortex model; Tν; fluctuation precedent | p.3, p.5 | matches | high |
| 61 | MR input of vortex model; MR to 200 K | p.5, p.9 | matches | high |
| 71 | linear-MR mechanism | p.8 | matches | high |
| 38 | SC fluctuations, inhomogeneity, support for topology | p.6–8 | matches | high |
| 35 | Dirac analogue | p.2, p.8 | matches | high |
| 60 | scaling factor precedent, Eq. (2) | p.5 | matches | medium |
| 31, 30 | MR form and real-space picture | p.1, p.7 | matches | medium |
| 44 | p*, all samples beyond it | p.3, p.5 | matches | medium |
| 51, 52 | precedent for τ(φ) | p.3 | matches | medium |
| 46 | S(T) precedent | p.3 | matches | medium |
| 36, 37 | pairing above Tc | p.2, p.7 | matches; [37] has a correction | medium |
| 40, 41 | pairing survives above Tc (theory) | p.2, p.8 | [40] matches | medium |
| 12 | Hall sign and nH | p.1, p.3 | matches | medium |

Background, low priority: 1–11, 13–29, 32–34, 39, 42, 47–50, 54–57, 59, 62–70, 72, 73. Among these, by reading the list: Ref. [58] (Cyr-Choinière et al.) is printed as "Nature 406, 486 (2009)", which is the volume and page printed for Ref. [57] (2000); the DOI record looked up in this run (10.1038/nature07931) gives Nature 458, 743 [C-018]. Refs. [9], [46] and [68] have garbled author strings ("Y. Hayden, S. M. an Tanabe", "Tailleffer", "H. andLi"). Books and references without identifiers were not checked.

Incomplete citations: Ref. [27] is a preprint printed with an empty journal field; Ref. [64] lacks an article number.

Relevant work not cited: M. Müller, L. Fritz, S. Sachdev, Phys. Rev. B 78, 115406 (2008) [C-002], on thermoelectric response at and near particle-hole symmetry in a magnetic field, which bears directly on the central mechanism.
