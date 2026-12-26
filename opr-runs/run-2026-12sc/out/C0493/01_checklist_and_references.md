# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: SRF surface preparation; cryogenic vertical-test Q0 measurement; VNA spectrum and phase transfer; pressure-sensitivity regression; piezo excitation and RF-sideband ring-up for mechanical Q; time-domain multipacting simulation. Ad hoc items are written for Q0, mechanical Q, coupled-mode instability and multipacting.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried through, with calibration described? | C-UNCERTAINTY | Figs. 4, 6, 7, 9 |
| P-3 | Is there a control in which the claimed effect should be absent (pre-treatment Q0, π vs 0 drive, piezo-off)? | C-CONTROLS | §II, III |
| P-4 | Are ordinary alternatives tested, not only argued? | C-CONTROLS | §III B, IV |
| P-5 | Is every processing step (stitching, manual t_on, fit window) described, and does the result survive other choices? | C-PROCESSING | Figs. 4, 9 |
| P-6 | Is the evidence proportionate to each claim, and are conclusions no stronger than results? | C-EVIDENCE | abstract, §V |
| P-7 | Do values agree between text, figures and conclusion, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Are repeats and the number of independent measurements stated, and is scatter consistent with error bars? | C-STATISTICS | Figs. 6, 9 |
| P-9 | Is Rs consistent with BCS plus a plausible residual at 2.1 GHz and 2 K? | ad hoc: Aune et al., doi:10.1103/PhysRevSTAB.3.092001 | Fig. 6 |
| P-10 | Does the mechanical Q agree between ring-up, ring-down and earlier measurements in comparable set-ups? | ad hoc: Ballantini et al., SRF 2003 MOP31 | Fig. 9 |
| P-11 | When the upper mode is pumped, is a three-mode parametric (opto-mechanical) instability excluded? | ad hoc: Braginsky et al., arXiv:gr-qc/0107079 | §III B |
| P-12 | Is multipacting in a TE011 cavity tied to a surface electric field and a measured signature, at the energy where the effect is seen? | ad hoc: Ciovati et al., arXiv:1201.5386 | §III B, IV |

No core card was dropped. Randomisation and blinding (C-CONTROLS 2) do not apply to a single-cavity characterisation.

## B. Reference triage

Record checks by `verify_citations.py` on identifiers found for each entry (the paper prints few identifiers).

| Ref | Role; where cited | Record check | Priority |
|---|---|---|---|
| [1] Ballantini 2003 CQG | source of the 1.6 J quench and antenna breakdown (p. 8); history | matches; no open copy found | high |
| [3] Ballantini 2005 report | benchmark for Q0 (p. 4); source of Qm ~ 1e6 (p. 6) | matches | high |
| [4] Fischer 2025 | tuning; Cm ≲ 0.1 (p. 9); assumed Qm | matches arXiv record (year 2024 preprint, 2025 journal) | high |
| [11] Ballantini SRF 2003 | comparison for measured Qm (p. 6) | opened on jacow.org | high |
| [12] Berlin 2023 | assumed Qm (p. 6) | matches | medium |
| [13] Volkov 2010 | multipacting can excite unwanted modes (p. 6) | matches | high |
| [14] Kreps SRF 2009 | same (p. 6) | opened on jacow.org (TUPPO036) | high |
| [10] Marconato SRF 2025 | piezo calibration (p. 5); same cavity, earlier data | opened on inspirehep.net | medium |
| [15] Gué 2026 | basis of Eq. (A.1) | matches | low |
| [2], [5], [6], [7], [8], [9], [16] | background; [6]–[9] basis for the 10 % error | [7], [8] match; [2], [9] not checked (no identifier printed); [5], [6] not checked; [16] is a footnote | low |

Notices: none reported on any record checked.

Incomplete citations: the XFEL df/dp values (p. 5) carry no reference.

Uncited work a reader would expect: Braginsky, Strigin and Vyatchanin, Phys. Lett. A 287, 331 (2001) on parametric instability between two high-Q modes and an elastic mode (relevant to the π-mode observations).
