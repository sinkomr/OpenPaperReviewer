# Checklist and reference triage

## Part A: Checklist

Techniques: STM topography; gate-dependent dI/dV spectroscopy and grids; peak fitting; tip-gate electrostatic modelling; self-consistent Hartree continuum model. Ad hoc items were written for the first, second, third and fifth. Except where a source is named, ad hoc benchmarks are marked as unverified judgement. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and supplementary movies available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis code or full parameter set available? | C-AVAILABILITY | SI 7, Methods |
| P-3 | Does each headline quantity carry a realistic uncertainty? | C-UNCERTAINTY | Fig. 5b, ED Fig. 9 |
| P-4 | Are uncertainties carried into θ, ν, D and model parameters? | C-UNCERTAINTY | ED Table 1, Eq. 1–6 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 2, ED Fig. 7 |
| P-6 | Were selection of datasets and analysis protected against expectation? | C-CONTROLS | Fig. 5b |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | charging, tip, setpoint, strain, corrugation |
| P-8 | Is every processing and fitting step described and robust? | C-PROCESSING | SI 7 |
| P-9 | Is the evidence proportionate for tier-3 claims? | C-EVIDENCE | mechanism, topology |
| P-10 | Do independent measurement types support each headline? | C-EVIDENCE | all |
| P-11 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY | text vs ED/SI |
| P-13 | Can quoted numbers be recomputed? | C-CONSISTENCY | moiré period, 27.1 meV |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | SI 4, SI 9 |
| P-15 | Do separate panels show separate data? | C-CONSISTENCY | Fig. 4, ED, SI |
| P-16 | Are the number of devices, regions and tips stated? | C-STATISTICS | θ dependence |
| P-17 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS | SI 6, SI 9 |
| P-18 | Are setpoint effects in constant-current dI/dV maps controlled? | ad hoc (unverified judgement) | Fig. 4, ED 3–6 |
| P-19 | Is the tip-height range large enough to change tip gating appreciably? | ad hoc (unverified judgement) | ED Fig. 5 |
| P-20 | Are moiré twist angle and strain extraction parameters stated? | ad hoc (unverified judgement) | SI 1 |
| P-21 | Are "orbitals" separated from energy cuts of a shifting peak? | ad hoc (unverified judgement) | Fig. 4 |
| P-22 | Does the Coulomb model keep the layer dependence over the stack? | ad hoc (benchmarks: arXiv:2312.11617, arXiv:2608.12452) | Methods |
| P-23 | Are model parameters fixed independently of the data they reproduce? | ad hoc (unverified judgement) | Fig. 3i–k |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the 57 main-list references with identifiers, plus three whose DOIs broke across lines. Reference 64 is "In preparation" (not checkable). References without identifiers were not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 30 | sole source of transport θ threshold | Fig. 5b, p. 14 | matches | none found | high |
| 11 | D8 transport data; QAH onset field | Fig. 1f, SI 5 | matches | none found | high |
| 56 | upper layers conform to interface | p. 7, Methods | matches | none found | high |
| 59 | source of V1 and moiré potential size | Methods, SI 5 | matches | none found | high |
| 28 | interaction-scheme theory, ξ dependence | p. 4, 13, Methods | matches | none found | high |
| 60 | tight-binding; "direct potential negligible" | p. 11, Methods | matches | none found | high |
| 69 | moiré potential on R3G | p. 15 | matches | none found | medium |
| 77, 78 | prior predictions of imprinting | Note added | matches | none found | medium |

Background, low priority: 1–10, 12–27, 29, 31–55, 57, 58, 61–63, 65–68, 70–76, 79–82. Record notes: ref. 16 year differs (cited 2025; registry 2026). Notices: refs 46, 47 and 53 carry corrections (background only). SI ref. 21 gives arXiv:2505.01767 under a different title from main ref. 13.

Incomplete citations: ref. 64 "In preparation". 

Relevant uncited work: arXiv:2608.24684 (STM on R4G and R5G/hBN moiré-distant surfaces, attributing the modulation to atomic corrugation). It is numbered after the version reviewed, so it is concurrent and not an omission.
