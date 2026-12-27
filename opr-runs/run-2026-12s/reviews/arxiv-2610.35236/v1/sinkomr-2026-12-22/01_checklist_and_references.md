# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: STM/STS, XPS quantification, electron diffraction, ARPES, elastic modelling of dislocations. Ad hoc items were written for STM/STS, XPS and ARPES. All seven core cards apply.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, with a statement? | C-AVAILABILITY | whole paper |
| P-2 | Is the SI needed for a main result available? | C-AVAILABILITY | SIMS, annealing, XPS |
| P-3 | Do u0, b, h, L, composition, gap and 65 meV carry uncertainties? | C-UNCERTAINTY | 2.3, Table 1, 2.5 |
| P-4 | Are uncertainties propagated into derived values? | C-UNCERTAINTY | Δa/a, h |
| P-5 | Are piezo, XPS sensitivity and energy calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | SrF2 vs InP vs InTe/SrF2 |
| P-7 | Are ordinary alternatives tested? | C-CONTROLS | gap modulation, state assignment |
| P-8 | Are processing steps described and raw data shown? | C-PROCESSING | derivative ARPES, XPS fits, STS |
| P-9 | Do features survive other processing choices? | C-PROCESSING | XPS fits, STS threshold |
| P-10 | Is the strength of evidence proportionate? | C-EVIDENCE | device and spin claims |
| P-11 | Is each conclusion tied to a result? | C-EVIDENCE | abstract, conclusions |
| P-12 | Do values exceed established limits? | C-EVIDENCE | gap, lattice parameters |
| P-13 | Are samples and values the same everywhere? | C-CONSISTENCY | T, thickness, spacing |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | ratios, models, a0/√n |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 4, 6 |
| P-16 | Are replicate samples, regions and spectra stated? | C-STATISTICS | STM, STS, XPS |
| P-17 | STS: are setpoint, modulation, onset criterion and tip checks given? | ad hoc, benchmark Feenstra et al., Surf. Sci. 181, 295 (1987), doi:10.1016/0039-6028(87)90170-1 (not opened: unverified judgement) | Fig. 6 |
| P-18 | XPS: are attenuation lengths, sensitivity factors and model-data misfit reported? | ad hoc, benchmark Seah & Dench, Surf. Interface Anal. 1, 2 (1979) (record only: unverified judgement) | Table 1 |
| P-19 | ARPES: is two-dimensionality shown by photon-energy (kz) dependence? | ad hoc, benchmark Damascelli et al., arXiv:cond-mat/0208504 (opened) | Figs. 4, 5 |

## Part B: Reference triage

Records were looked up with `verify_citations.py` or Crossref where an identifier was available or could be found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [4], [5] | prior ARPES of MnTe bulk bands, growth | intro, 2.1, 2.5 | matches | medium |
| [6], [7] | TN, lattice constants, epitaxy | intro, 2.1 | matches | medium |
| [16] | source for rock-salt InTe lattice constant; also surface states | intro, 2.3 | matches (arXiv title differs from the one cited) | high |
| [25] | basis of Eq. 1 | 2.3 | matches (Crossref 10.1016/S0169-4332(96)00999-3) | medium (not opened) |
| [26] | basis of Δa/a formula | 2.3 | matches | medium (not opened) |
| [29] | rock-salt InTe | 2.3 | matches | high |
| [34] | probing depth | 2.4 | matches | medium (not opened) |
| [35]-[37] | "agrees well" with optical gap | 2.5 | [35] Crossref 10.1016/0038-1098(77)90984-x; [36], [37] match | high |
| [38], [39] | InTe gap smaller than MnTe | 2.5 | [38] Crossref 10.1039/D1TC00876E; [39] not checked | high |
| [14], [15] | surface effects on spin texture and AHE | intro | match | low |

Background, low priority, not all checked: [1]-[3], [8]-[13], [17]-[24], [27], [28], [30]-[33], [39]-[45]. [1] lookup failed (HTTP 429); [2] matches.

Incomplete or placeholder citations: none found in the text. Note the cited title of [16] differs from the arXiv title of the version opened.

Relevant work not cited: none identified. A prior MnTe-on-InP and SrF2 growth paper that is cited as [7] gives the surface lattice parameters as a0/√2 (used in claim A-01).
