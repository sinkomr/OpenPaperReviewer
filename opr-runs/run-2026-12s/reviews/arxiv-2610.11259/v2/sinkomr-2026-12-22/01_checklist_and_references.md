# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: (a) four-probe DC critical-current measurement in liquid He; (b) magnetostatic (FEM) field modelling of the coil. Ad hoc items are written for both. Their benchmarks are physics arguments from the paper itself or ref. 26; where none is verified the item is marked judgement. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 13 |
| P-2 | Do headline values carry uncertainties, including field and criterion? | C-UNCERTAINTY | Abstract, Figs. 2-3 |
| P-3 | Is Hext calibrated and its alignment quantified? | C-UNCERTAINTY | §5.3 |
| P-4 | Is there a null and a polarity-reversal control? | C-CONTROLS | Figs. 1, 3, S6, S7 |
| P-5 | Are ordinary alternatives (lead quench, joints, heating, history) tested? | C-CONTROLS | §2 |
| P-6 | Is the Ic criterion applied consistently and are conclusions robust to it? | C-PROCESSING | Figs. 1, 2, S6, S7 |
| P-7 | Is the evidence proportionate to record and application claims? | C-EVIDENCE | §§2-4 |
| P-8 | Do text, figures and captions agree? | C-CONSISTENCY | whole |
| P-9 | How many devices and sweeps support each result? | C-STATISTICS | §§2, 5 |
| P-10 | Is magnetic history (flux trapping) controlled and stated? | ad hoc (Ic measurement; ref. 26) | §5 |
| P-11 | Are current leads and joints shown not to limit Ic? | ad hoc (Ic measurement; judgement) | Figs. S2, 3 |
| P-12 | Is the field model consistent with a screening superconductor? | ad hoc (field modelling; judgement) | Fig. S4 |
| P-13 | Are model geometry and measured geometry the same? | ad hoc (field modelling; judgement) | pp. 6, 20 |
| P-14 | Is rectification shown with alternating current? | ad hoc (diode demonstration; judgement) | title, §3 |

## Part B: Reference triage

Records were checked with scripts/verify_citations.py on 2026-12-22.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 18 Brooks et al. | benchmark for large-ΔIc devices (15%, 181 A) | §1, Fig. 4 | DOI printed is that of ref. 17 (mismatch); true DOI 10.1063/5.0248777 | high |
| 32 Hinlopen et al. | record DC benchmark | Fig. 4 | matches (arXiv) | high |
| 26 Ichikawa et al. | lead Ic consistency, straight-wire data, M(H) | §2-1, Figs. S1, S3 | matches | high |
| 1 Ma et al. | source of comparison data | Fig. 4 | matches | medium |
| 12 Hou et al. | 65% benchmark | §1 | matches | medium |
| 29 Heringhaus & Painter | solder resistivity | §2-2 | matches | medium |
| 17 Mizuno et al. | η > 50%, ΔIc < 1 A | §1 | DOI printed is that of ref. 18 (mismatch) | medium |
| 16 Wang et al. | perfect efficiency under microwaves | §1 | matches | low |

Background, low priority: refs 2, 4-11, 13-15, 19-25, 30. Records match for 4-11, 13-15, 19-25, 30. Refs 2 and 31: lookup failed (HTTP 429). Ref 3: identifier has no record in the registry queried (it may be registered with another agency); not checked. Refs 27, 28: book and software, not checked. No retraction or correction notice was reported for any record that resolved.

Incomplete citations: ref. 18 ends in a stray "a." and carries the wrong DOI; ref. 31 lists one author twice.

Relevant work not cited: T. Golod and V. M. Krasnov, Nat. Commun. 13, 3658 (2022), reports DC critical-current nonreciprocity "of an order of magnitude" from self-field in niobium junctions. A reader would expect it because it is a self-field diode with an efficiency close to the values claimed as records.
