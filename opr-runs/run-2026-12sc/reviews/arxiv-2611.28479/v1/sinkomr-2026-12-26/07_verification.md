# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

`verify_citations.py` matched all nine records (C-004's title was compared by hand). C-001 was reread in full (arXiv v1). C-002, C-006, C-008 and C-009 were checked against the saved texts; the C-002 discussion of mechanisms was reread. The abstracts of C-003, C-004, C-005 and C-007 were fetched again from OpenAlex. Refs. 41, 45 and 46 are named only in triage and in B-03 as not opened; no statement rests on them.

## 2. Numbers

Digitization was repeated with an independent script on the embedded Fig. 2 image.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 | r = 0.99 / 0.96 | 0.98–0.99 / 0.93–0.96 | ρxy against \|dρxx/dH\|, Gaussian smoothing 0–15 mT; peak offset up to about 0.01 T; rms residual about 5% / 12% of peak at 5 mT | yes, now given as ranges |
| D-02, I-1 | polarity scale ratio 1.8 | 1.86 | 0.98 mT / 0.53 mT | yes (amplitude ratio 112/62 = 1.8) |
| D-03, I-1 | offset "millitesla times aspect ratio" | ΔH = 4k(w/L): about 4 and 2 mT for L/w = 1 | Vxy = (ΔH/4) ∂Vxx/∂H; k = ρxy/\|dρxx/dH\| | no: inverted, corrected |
| C-10, I-1 | ρxy/ρxx 0.06 to 0.004 | 0.064 (ρxx 0.6) to 0.0035 (ρxx 6.5) µΩ·cm | positive branch | yes |
| C-02 | 19, 27, 41 | 19.0, 26.7, 41.2 | 112/5.9; 112/4.2; 243/5.9 | yes |
| D-02, E-04, I-1 | Fig. 4b domains ratio 1.07–1.09, no common axis | about 1.1–1.2; panel i shows a shared near-horizontal axis | earlier crops did not coincide with the panels; repeated on the panel bounds at several thresholds | no: removed |
| B-03 | ratio 1.32, 28 objects | 1.30–1.34, 27–29 objects (thresholds that keep ≥27) | second moments, Fig. 3c | yes |
| B-03 | histogram 1.26, sd 0.11 | 1.257, 0.113 | bins 2, 7, 10, 5, 4 | yes |
| D-05 | 0.94–0.98 | 0.939–0.975 | exp(−2π·2/λ), λ = 200, 500 nm | yes |
| B-01 | 1.6 times broader | 1.6 | 0.13/0.08 | yes |

## 3. Quotations

The claim check found 19 of 27 claim texts exactly and 2 as words only (A-02, D-02). C-05, C-06, C-09, C-10, D-01 and D-03 were not matched mechanically (page breaks and equation symbols); all eight were compared by hand with the text and are verbatim, apart from marked elisions.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The abstract says "suggesting"; fits and theory comparison are in Section 10 | partly | confidence lowered to Medium; severity kept (p. 5 calls it a "direct signature") | p. 9, "provided in Supplementary Section 10": fits exist that could not be read |
| D-03 | Controls show no signal (Figs. S3, S9); a static inhomogeneity does not give the sweep reversal or unequal polarities | partly | counter-evidence added; confidence Medium; severity kept | p. 9 and Figs. S3, S9: not supplied; controls are different films, so inhomogeneity of the Nb/SkX bars remains |
| C-02 | Against bare Nb's even part (about zero) the ratio is larger | yes, C-02 alternatives | none | — |
| C-04, D-06 | The controls are in Figs. S3, S9, S11 | yes (Cannot Evaluate) | none; the difference in thickness or growth surface stands | — |
| C-05 | Bubbles are present at point E; THE window in Fig. S4 | partly | wording softened | — |
| C-07 | Controls show no anisotropy (Fig. S9) | yes | none | — |
| C-10 | Anisotropy is then tested with orthogonal bars | yes, I-4 | none | — |
| D-04 | Argument given, details in Supplementary Note 10.4 | no | verdict changed to Cannot Evaluate | p. 9, "see Supplementary Note Section 10.4": the derivation cannot be judged unseen; severity kept because the main-text model has no sweep dependence |
| E-01, E-02, E-04, E-05 | Fig. 4 shows writing with transport and movement | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4b shape measurement used crops offset from the panels | statement removed | group_D, group_E, synthesis | D-02, E-04 | no |
| 2 | Field-offset estimate had the aspect ratio inverted | restated as ΔH = 4k(w/L) | group_D, synthesis | D-03 | no |
| 3 | "Follows almost exactly" overstated at positive field; smoothing dependence not given | ranges and mismatch stated; figure redrawn (the old one had a jagged derivative) | group_D, synthesis, figure | D-02, D-03 | no; confidence High to Medium |
| 4 | Bean explanation called asserted without calculation, though the paper refers to Note 10.4 | restated | group_D, synthesis | D-04 | Unsupported to Cannot Evaluate |
| 5 | C-002 cited without saying its signal does not follow the derivative relation | caveat added | group_D, ref_sengupta, citations | D-02, D-03 | no |
| 6 | Image E called mostly stripes; lattice at ±0.1 T called unlikely from 7.6 K images | softened | group_B, group_C | B-02, C-05 | no |
| 7 | run.json said partial verification | set to all | run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003, C-004, C-005, C-006, C-007, C-008 and C-009 were judged from abstracts or selected passages; C-002 from its abstract and selected passages. The supplementary material and the data behind the figures were not available.
