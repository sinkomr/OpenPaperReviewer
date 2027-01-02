# Checklist and reference triage

Techniques: dual-gated linear transport; second-harmonic (lock-in) magnetotransport; angle rotation; two-surface phenomenological modelling. Ad hoc items written for the second-harmonic measurement and the model. Core items dropped: C-CONTROLS 2 (randomization/blinding does not apply to a single-device sweep).

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY 2 | γ, Figs. 2–5 |
| P-3 | Each quantity carries an uncertainty? | C-UNCERTAINTY 1 | γ, R2ω |
| P-4 | Uncertainty carried into derived values? | C-UNCERTAINTY 2 | γ |
| P-5 | Calibration, lock-in phase and conventions stated? | C-UNCERTAINTY 3 | Figs. 2–5 |
| P-6 | Control where the effect should be absent? | C-CONTROLS 1 | R2ω |
| P-7 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | mechanism |
| P-8 | Processing steps described; raw data shown; robust? | C-PROCESSING 1–3 | antisymmetrization |
| P-9 | Evidence in proportion to claim; more than one line? | C-EVIDENCE 1–2 | H4–H8 |
| P-10 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-11 | Values beyond established limits? | C-EVIDENCE 4 | γ |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY 1 | Figs. 2, 3, 5 |
| P-13 | Derived numbers recomputable? | C-CONSISTENCY 2 | γ, ratios |
| P-14 | Figures show what text says? | C-CONSISTENCY 3 | all figures |
| P-15 | Separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2, 5 |
| P-16 | Number of devices stated? | C-STATISTICS 1 | whole paper |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS 2 | ratios |
| P-18 | Analysis choices disclosed? | C-STATISTICS 3 | bias points |
| P-19 | Scatter consistent with measurement? | C-STATISTICS 4 | Figs. 2b, 4 |
| P-20 | Thermoelectric contributions to V2ω tested? | ad hoc; benchmark C-002, which reports Hall-configuration checks against thermal effects | mechanism |
| P-21 | Coefficient normalised by geometry before comparing devices? | ad hoc; benchmark C-002, which compares η = ΔR/(R J B) | Table I |
| P-22 | Crystal orientation known when using rotation planes to test warping? | ad hoc; benchmark C-001 | Fig. 4 |
| P-23 | Gate-induced (bias self-gating) signals considered? | ad hoc; benchmark C-004 | gated data |
| P-24 | Model expression follows from its inputs and is used within validity? | ad hoc; benchmark C-003 | p.5 |

## Part B: Reference triage

Record check for all 47 references: Crossref lookups by title, then `verify_citations.py`; all records found and matching (Ref. 34's DOI 10.1103/8bjy-y4xf confirmed; Ref. 15 checked separately). Notices: Ref. 2 has a published correction; Ref. 30 has a publisher correction (missing data-availability statements, a volume-wide notice). Neither affects a claim reviewed here.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 11 | sole source of HgTe γ; precedent for the two-surface model | intro, p.5, Table I | high |
| 12 | basis of warping argument; source of Bi2Se3 γ | intro, p.6, Table I | high |
| 14 | theoretical basis of the proposed mechanism | p.4–5 | high |
| 34 | source of a Table I value; cited for capacitive check | p.3, Table I | high |
| 20 | source of a Table I value | intro, Table I | medium |
| 33 | theory of warping | p.2 | low |

Background, low priority: 1–10, 13, 15–19, 21–32, 35–47 (records match).

Incomplete citations: p.6 "previous works have observed a finite and clearly response in the xz plane" has no citation number.

Possibly relevant uncited work: none asserted (a candidate Bi2Te3 room-temperature study was seen only in search-result summaries and could not be opened; see F-04 in Group F).
