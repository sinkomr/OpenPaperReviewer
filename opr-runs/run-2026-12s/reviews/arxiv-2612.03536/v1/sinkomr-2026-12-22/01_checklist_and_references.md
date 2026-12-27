# Checklist and reference triage

## Part A: checklist

Techniques: heat capacity, DC magnetometry, µSR, single-crystal and powder neutron diffraction, XRD. Ad hoc items written for µSR, neutron diffraction and magnetometry/heat capacity.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available in a usable form? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | Samples A/B, TN |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | f, entropy, widths |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-5 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY | Figs. 3, 5, S2 |
| P-7 | Is there a control or null? | C-CONTROLS | 20 K subtraction |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | stacking, disorder |
| P-9 | Is evidence in proportion to the claim? | C-EVIDENCE | vanishing coherence |
| P-10 | More than one independent line of evidence? | C-EVIDENCE | headline claims |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Values beyond established limits? | C-EVIDENCE | µeff, anisotropy |
| P-13 | Every processing step described? | C-PROCESSING | subtraction, fits |
| P-14 | Unprocessed data shown? | C-PROCESSING | Fig. 5 insets |
| P-15 | Robust to processing choices? | C-PROCESSING | CW and Debye fits |
| P-16 | Uncertainty stated and propagated? | C-UNCERTAINTY | M, Θ, S |
| P-17 | Calibration described? | C-UNCERTAINTY | neutron, moment |
| P-18 | Sample number stated? | C-STATISTICS | crystals |
| P-19 | Effect sizes and goodness of fit? | C-STATISTICS | model comparison |
| P-20 | Analysis choices disclosed? | C-STATISTICS | fit windows |
| P-21 | Scatter consistent with counting statistics? | C-STATISTICS | Fig. 5 |
| P-22 | Is the instrumental resolution given and the correlation length extracted from the width? | ad hoc (benchmark: C-013) | Fig. 5 |
| P-23 | Are competing magnetic models compared by goodness of fit, including other moment arrangements? | ad hoc (benchmark: C-014, unverified judgement) | Figs. 5c, S2 |
| P-24 | Are µSR volume fractions and onsets defined with background handled? | ad hoc (benchmark: C-015, unverified judgement) | Fig. 4 |
| P-25 | Are χ0 and the fit-range dependence of Curie-Weiss parameters reported? | ad hoc (benchmark: C-012) | Fig. 3 |

No core card was dropped.

## Part B: reference triage

Records were checked with verify_citations.py (48 of 49 entries with an identifier matched).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 33 Li 2023 | K2Ni thermodynamics, lattice constants, single anomaly, TN | intro, results | matches | none found | high |
| 34 Kim 2026 | K2Ni quasi-2D correlations, 120° order | intro, NPD | matches preprint arXiv:2602.24212 (journal record not checked) | none found | high |
| 46 Gui 2026 | concurrent study | note added | matches | none found | high |
| 28 Ghannadzadeh 2017 | interlayer coherence and order | intro | matches | none found | medium |
| 27 Li 2020 | interlayer coupling | intro | matches | none found | medium |
| 35 Tokiwa 2006, 36 Takatsu 2009 | broad anomalies elsewhere | heat capacity | matches | none found | medium |
| 39 Bieri 2012, 40 Zhu 2018 | 120° state "well-established" | model | matches | none found | medium |
| 44 Nakatsuji 2005, 45 Nambu 2009 | stacking faults in van der Waals magnets | discussion | matches | none found | medium |
| 37, 38 | Debye model | heat capacity | matches | none found | low |

Other references (background, low priority): 1-22, 24-26, 29, 30, 32, 42, 43, 47-50 match; 23 matches. Ref 25 carries a publisher correction (doi:10.1038/s41563-025-02399-0) and ref 26 a correction record; no claim leans on them. Ref 31: not confirmed (the DOI inferred from its volume and article number returned no record, and a title search found none). Ref 41 is the supplement.

Incomplete citations: none found. Relevant work not cited: none that can be named from an opened source.
