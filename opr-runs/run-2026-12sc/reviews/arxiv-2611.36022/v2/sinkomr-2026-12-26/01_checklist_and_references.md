# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: (a) infrared thermography, (b) rf power-balance measurement and coupling (S-parameters), (c) thermal interpretation of an in-air surrogate for vacuum baking. Ad hoc items are written for all three. No user concerns. No core card was dropped; C-CONTROLS items on blinding and C-STATISTICS significance tests do not apply to this kind of engineering measurement.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do temperatures and powers carry uncertainties, carried into ΔT and P_diss? | C-UNCERTAINTY | Tables I–III, pp. 6–10 |
| P-3 | Are instruments calibrated and the calibration described? | C-UNCERTAINTY | Figs. 4, 5, 8 |
| P-4 | Is there a comparison that separates cavity effects from setup effects (feed port swap, repeat run)? | C-CONTROLS | Figs. 9–17 |
| P-5 | Are processing steps (fits, exclusions, line placement) described? | C-PROCESSING | Figs. 5, 15 |
| P-6 | Does each conclusion match a result at the same scope? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do values agree between sections, figures and listing? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | powers, ΔT sums |
| P-9 | How many independent runs stand behind each value? | C-STATISTICS | all results |
| P-10 | Is surface emissivity set or measured in situ against contact sensors, with reflections considered? (Benchmark: unverified judgement.) | ad hoc, IR thermography | pp. 3–4, 10 |
| P-11 | Is the camera's spatial sampling consistent with its optics? (Geometry calculation; no external benchmark.) | ad hoc, IR thermography | p. 2 |
| P-12 | Is the power into the cavity wall separated from power leaving through other ports and reflected? (Benchmark: unverified judgement; standard microwave power balance.) | ad hoc, rf power | p. 5 |
| P-13 | Is drive frequency tracking during thermal detuning described? (Benchmark: arXiv:2412.13628 reports periodic retuning was needed.) | ad hoc, rf power | p. 2 |
| P-14 | Are the room-temperature HOM-coupler reflection values in line with independent work? (Benchmark: arXiv:1902.03172.) | ad hoc, coupling | Fig. 6 |
| P-15 | Is the transfer from air to vacuum supported by a heat-balance estimate (conduction length against surface loss)? (Benchmark: wall thickness from Aune et al., arXiv:physics/0003011; the estimate is the reviewer's own.) | ad hoc, thermal | pp. 1, 11 |

## B. Reference triage

Record check by `verify_citations.py` (DOI/arXiv only) and web search, 2026-12-26. No notices found on any checked record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] Schöder et al., PRAB 29, 074401 (2026) | support for poor FPC coupling; mode alternation; field non-flatness | pp. 1, 9, 11 | matches | high |
| [6] Glock et al., arXiv:2412.13628 | prior heating work, same cavity | pp. 1–2 | matches | medium |
| [11] Aune et al., PRSTAB 3, 092001 | cavity geometry for simulation | p. 5 | matches | medium |
| [10] Wanzenberg, TESLA 2001-33 | passband and cutoff | p. 2 | not checked (host blocked; title found by search) | medium |
| [1] Posen et al. | background: thermal treatments raise Q0 | p. 1 | matches | low |
| [4] Tamashevich et al., SuST 38, 045006 | background: in-situ baking | p. 1 | matches (abstract page opened) | low |
| [9] Schöder et al., IPAC'26 | FPC coupling limit | p. 1 | not checked (host blocked) | low |

Other background references, low priority: [2] (found; title "Systematic Investigation of Mid-T Furnace Baking for High-Q Performance", which the paper's entry omits), [3], [5], [7] (no DOI given; not checked).

**Incomplete citations:** none are placeholders; [2], [5], [7], [9] give no title, which appears to be a style choice.

**Uncited relevant work:** P. Berrutti et al., "Low RF power plasma ignition and detection for in-situ cleaning of 1.3 GHz 9-cell cavities", arXiv:1902.03172. It feeds 1.3 GHz 9-cell cavities at room temperature through their HOM couplers on the first and second dipole passbands and states the coupling there, which a reader of a paper on the "reversed role of HOM couplers" would expect to see.
