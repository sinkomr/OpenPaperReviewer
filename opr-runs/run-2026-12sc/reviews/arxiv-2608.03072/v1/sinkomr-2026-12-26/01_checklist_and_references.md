# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: DC transport critical currents (ad hoc items written), high-pressure diamond-anvil-cell measurement (ad hoc), second-harmonic generation polarimetry (ad hoc), Landau-Ginzburg modelling (none; covered by core cards).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Are supplementary items that carry results available? | C-AVAILABILITY | Figs. S1-S12 |
| P-3 | Do Ic, ΔIc and η carry uncertainties, carried through? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Are current source, pressure and field calibrations described? | C-UNCERTAINTY | pp. 3-5 |
| P-5 | Is there a condition where the effect should be absent, and is it absent? | C-CONTROLS | Figs. 2, 4 |
| P-6 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | SDE, SHG |
| P-7 | Is the extraction of Ic and the SHG fit described? | C-PROCESSING | Figs. 2-4 |
| P-8 | Does the evidence match the size of the tier-3 claims? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do text, figures and captions give the same values? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers (η, cycle count) be recomputed? | C-CONSISTENCY | p. 3, Fig. 3 |
| P-11 | How many devices, loadings and repeated sweeps lie behind each result? | C-STATISTICS | all transport |
| P-12 | Are choices of which curves and devices to show disclosed? | C-STATISTICS | Figs. 1-3 |
| P-13 | Does ΔIc(B) obey Ic+(B) = \|Ic−(−B)\| expected with only B breaking time reversal? | ad hoc; Yuan and Fu, arXiv:2106.01909 | Fig. 3D, abstract |
| P-14 | Are current-odd heating effects (thermoelectric, Peltier) at contacts excluded? | ad hoc; Nagata et al., arXiv:2409.01715 | p. 3, p. 5 |
| P-15 | Is the zero-field asymmetry larger than the sweep-to-sweep scatter of the switching current? | ad hoc; unverified judgement | Fig. 2 |
| P-16 | Is thermal history separated from pressure as the variable? | ad hoc; unverified judgement | Fig. 2 |
| P-17 | Is SHG referenced to ambient pressure on the same flake, and is the flake a transport device? | ad hoc; unverified judgement | Fig. 4 |

No core card was dropped. Benchmarks for P-15 to P-17 were not sought; they stand as unverified judgement.

## B. Reference triage

Record checks by `verify_citations.py` on the identifiers, run 2026-12-26. The paper prints no DOIs; DOIs were supplied by the reviewer. Where the registry had no record for a supplied DOI (refs 23, 51), the DOI was wrong on the reviewer's side and the record is marked not checked, not a mismatch.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 10 | comparison: ambient NbSe2 SDE is field-odd | pp. 2, 4, 5 | matches | none reported | high |
| 19 | sole support for polarization-SDE link; prior zero-field, field-even SDE | pp. 2, 6 | matches | none reported | high |
| 37 | one of several: field-free SDE without TRS evidence | p. 2 | matches | none reported | high |
| 8 | theoretical basis of TRS requirement | pp. 2, 6 | matches | none reported | high |
| 52 | sole support for "BCS temperature dependence" of Ic | p. 5 | matches | none reported | medium |
| 58 | basis of the magnetic-order speculation | p. 6 | matches | none reported | medium |
| 51 | sole support for thickness dependence of SHG | p. 5 | not checked | none seen | medium |
| 23 | one of several: field-free SDE without TRS evidence | p. 2 | not checked | none seen | medium |
| 15 | finite-momentum pairing | pp. 5, 6 | matches | none reported | low |
| 22, 32 | several supports: field-free SDE | p. 2 | matches | none reported | low |
| 56 | several supports: dissipative route | p. 6 | listed year 2025 is not the preprint's first year (2023) | none reported | low |

Background, low priority, record not checked (no identifier printed): 1-7, 9, 11-14, 16-18, 20, 21, 24-31, 33-36, 38-50, 53-55, 57, 59.

Incomplete citations: none found. Ref [46] is the Supplemental Material itself.

Relevant work not cited: none named beyond the above. The thermoelectric explanation is in ref 37, which the paper cites without mentioning it.
