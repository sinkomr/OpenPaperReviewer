# Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal XRD, powder XRD, magnetometry with Curie–Weiss analysis, neutron powder diffraction, DFT+U. Ad hoc items were written for magnetometry, neutron diffraction, DFT and valence assignment.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are samples, compositions and numbers the same everywhere and recomputable? | C-CONSISTENCY, C-UNCERTAINTY | Tables 1–4 |
| P-2 | Are data and analysis available? | C-AVAILABILITY | p. 28 |
| P-3 | Are Curie–Weiss fits justified (window, χ0, curvature)? | ad hoc; benchmark C-010 (Mugiraneza and Hallas) | Fig. 4d |
| P-4 | Are fit windows and processing stated and robust? | C-PROCESSING | Fig. 4a, 5c, d |
| P-5 | Are magnetic reflections followed in temperature on each compound claimed to order? | ad hoc; unverified judgement | Fig. 5 |
| P-6 | Is the propagation vector unique, with competing vectors compared? | ad hoc; unverified judgement | pp. 21–23 |
| P-7 | Are statements about the magnetic structure limited to what was refined? | ad hoc; unverified judgement | pp. 22–23 |
| P-8 | Are DFT couplings converged and tied to the measured order? | ad hoc; unverified judgement | p. 24 |
| P-9 | Is evidence proportional to each claim? | C-EVIDENCE | all |
| P-10 | Is there a control for secondary phases in the magnetization? | C-CONTROLS | pp. 19–21 |
| P-11 | Are comparisons with independent work quantitative? | C-CONSISTENCY | pp. 24–25 |
| P-12 | Is the oxidation state tested by spectroscopy? | ad hoc; unverified judgement | pp. 15–16 |
| P-13 | How many specimens or batches carry each result? | C-STATISTICS | pp. 19–22 |
| P-14 | Are priority statements searched and bounded? | C-EVIDENCE | pp. 1, 26 |

No core card was dropped entirely; the blinding item of C-CONTROLS and the significance-test items of C-STATISTICS do not apply.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the entries with identifiers known to the reviewer; the paper prints few identifiers.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 39 Zhao et al. | only independent data on Cs4Cr7Te10 | pp. 5, 13, 24–25 | matches (arXiv:2604.12680) | none seen | high |
| 37 Ghazanfari et al. | structural and valence precedent | pp. 4, 16, 21 | matches (doi:10.1021/acs.chemmater.4c01764) | none reported | high |
| 16 Jeschke et al. | rarity and existing examples | pp. 3, 4 | matches (arXiv:2605.28821) | none seen | high |
| 9 Richter et al. | theory of the lattice | p. 3 | matches (arXiv:cond-mat/0412662) | none seen | medium |
| 14 Guo et al. | rarity survey | pp. 2–4 | matches (doi:10.1016/j.xinn.2025.100981) | none reported | medium |
| 31 Kobayashi et al. | direct exchange | p. 24 | matches (doi:10.1021/acs.inorgchem.6b00610) | none reported | medium |
| 38 Sheath et al. | CrO5 pyramids | pp. 4, 16 | not checked | not checked | low |

Background, not individually checked: 1–8, 10–13, 15, 17–30, 32–36, 40–58, 59–63 (6, 19, 33 and 35 were looked up and matched).

- **Incomplete citations:** reference 25 is "submitted for publication" with no title, venue or identifier.
- **Uncited relevant work:** Ghosh et al., arXiv:2612.02449 (1 Dec 2026), a Ti3+ fluoride ruby lattice posted ten days before; it does not affect the chalcogenide or Cr2+ priority statements.
