# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: PLD growth; XRD; STEM/TEM; four-probe R–T and I–V in a PPMS under continuous laser illumination; magnetotransport. Ad hoc items were written for illuminated transport and magnetotransport (the headline techniques). None for PLD, XRD or STEM.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, and in what form? | C-AVAILABILITY 1 | p. 12 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | p. 3–4 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | Figs. 2, 3, 5 |
| P-4 | Are calibrations (laser intensity, thermometry) described and carried through? | C-UNCERTAINTY 2, 3 | p. 3, 6 |
| P-5 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | Figs. 2–4 |
| P-6 | Were ordering or expectation effects guarded against? | C-CONTROLS 2 | power sweeps |
| P-7 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | p. 9–11 |
| P-8 | Are processing steps (Tc extraction, dR/dT, Fig. 5 curve) described? | C-PROCESSING 1, 3 | Figs. 1g, 4, 5 |
| P-9 | Are unprocessed R–T data shown for headline values? | C-PROCESSING 2 | Figs. 2e, 3b |
| P-10 | Does the evidence match the size of each tier-3 claim? | C-EVIDENCE 1, 2 | p. 10 |
| P-11 | Do conclusions match results in scope? | C-EVIDENCE 3 | abstract, summary |
| P-12 | Are any values beyond established limits? | C-EVIDENCE 4 | all |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-14 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | p. 4, 6, 9 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | all |
| P-16 | Do panels presented as separate measurements differ? | C-CONSISTENCY 4 | Figs. 2–4 |
| P-17 | How many films and repeats? | C-STATISTICS 1 | all |
| P-18 | Are effect sizes compared with their reproducibility? | C-STATISTICS 2, 4 | Figs. 2d, 2g |
| P-19 | Are excluded points and choices disclosed? | C-STATISTICS 3 | Fig. 2g (no 833 point) |
| P-20 | Is the film temperature under illumination measured or calibrated independently of the cryostat thermometer? | ad hoc (benchmark C-017: light-on/off heating of about 1.5 K reported in an illuminated YBCO-based superlattice) | Figs. 2–5 |
| P-21 | Is absorbed power known for each wavelength and thickness? | ad hoc (unverified judgement) | Figs. 2–3 |
| P-22 | Are light-induced changes tested for persistence or reversibility after the light is off, as an oxygen or photodoping mechanism would require? | ad hoc (benchmark C-014) | p. 10 |
| P-23 | Is there a dark in-field curve to separate laser effects from ordinary field broadening? | ad hoc (unverified judgement) | Fig. 4 |

No user concerns. No core card dropped.

## Part B: Reference triage

Record checks by Crossref lookup and `scripts/verify_citations.py` (16 of 18 with agreeing records; the two flagged were lookup artefacts resolved to the correct DOI by hand). No correction or retraction notice was reported.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 3 | source of δ optimum and limit | p. 2, 10 | matches (10.1016/0921-4534(88)90015-9) | medium |
| 7 | vacancy sites, formation energies, 900 nm defect level | p. 2, 10 | matches | high |
| 9 | prior low-power Tc rise; PPC | p. 2, 9 | matches | high |
| 14 | phonon modes; vacancy formation by visible light | p. 2, 11 | matches | high |
| 18, 19 | hot spots under illumination | p. 7 | matches | medium |
| 20 | no photovoltage means few oxygen defects | p. 7 | matches | medium |
| 21 | 532 nm penetration depth | p. 9 | matches | high |
| 22, 23 | photon-induced vortex–antivortex pairs | p. 9, 10 | matches | medium |
| 8, 10, 11, 12, 13 | background for photo-effects | p. 2 | matches | medium |

Background, low priority: 1, 2, 4, 5, 6, 15, 16, 17 (records found; no notices reported).

Incomplete citations: none found. Ref. 7 is given without an article number (it is 114806). Fig. S7 is listed but not cited.

Relevant work not cited: R. El Hage et al., "Disentangling photodoping, photoconductivity, and photosuperconductivity in the cuprates", arXiv:2310.02761 [C-014], which treats persistent light-induced Tc and resistivity changes in oxygen-deficient YBCO.
