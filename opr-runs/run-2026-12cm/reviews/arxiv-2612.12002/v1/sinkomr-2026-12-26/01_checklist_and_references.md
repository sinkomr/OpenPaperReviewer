# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: electrodeposition/EDS, GIXRD/STEM, VSM, MFM/AFM, micromagnetics, DFT. Ad hoc items were written for all six. Where an item gives "unverified judgement", no benchmark source was opened for it.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Do compositions, loops, moments and mechanisms carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1, 5; Table I |
| P-3 | Are there controls (bare substrate in VSM, non-magnetic tip or tip reversal in MFM, null correlation)? | C-CONTROLS | Figs. 4-6 |
| P-4 | Are processing steps (background, smoothing, coarse-graining) described? | C-PROCESSING | Figs. 5, 6, 8 |
| P-5 | Is each headline claim supported by evidence of matching strength and more than one method? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree between text, figures and tables, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | How many independent films per composition; how were images chosen? | C-STATISTICS | Figs. 4-6 |
| P-8 | Is the easy axis established from both loop directions (remanence, saturation field, anisotropy energy), with demagnetizing field considered? | ad hoc, VSM; Johnson et al. 1996 [C-010] (abstract) | Fig. 5 |
| P-9 | Are moments normalized to a measured film volume, and do in-plane and out-of-plane saturation agree? | ad hoc, VSM; unverified judgement | Fig. 5, Table I |
| P-10 | Is composition quantified including all detected elements, and is the RE shown to be metallic? | ad hoc, electrodeposition; Schwartz et al. 2004 [C-002] (abstract) for complexed aqueous baths | Fig. 1 |
| P-11 | Are MFM contrast and topography separated, and is correlation tested against a null? | ad hoc, MFM; Kazakova et al. 2019 [C-011] (abstract) | Fig. 6 |
| P-12 | Are micromagnetic parameters measured or justified (D against Dc, sign of Ku), and is the MFM signal computed from stray field? | ad hoc, micromagnetics; Rohart and Thiaville 2013 [C-008] | Sec. III.D |
| P-13 | Does a DFT anisotropy claim rest on computed anisotropy energies or orbital moments? | ad hoc, DFT; unverified judgement | Sec. IV |
| P-14 | Does local-structure evidence discriminate the assumed phase from pure Co or oxides? | ad hoc, STEM/GIXRD; unverified judgement | Fig. 3 |

No core card was dropped.

## Part B: Reference triage

Record checks were run with verify_citations.py on the DOIs found for refs 1-10, 18, 19, 27, 29-34; all 18 looked up match, no notices reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 27 (Li 2009) | support for the deposition recipe | p.2 | matches | high |
| 34 (Zhang 2020) | source of alpha, pol, Dbulk | p.6 | matches | high |
| 30 (Schwartz 2004), 31 (Mishra 2006) | basis for induced co-deposition | p.3 | matches | medium |
| 1 (Thorarinsdottir 2023), 2 (Finley 2016), 3 (Frackowiak 2022), 4 (Wilfong 2021) | PMA and compensation background; 1, 3, 4 cited for PMA in Sec. III.C | pp.1-5 | matches | medium |
| 19 (Mishra 2017) | ion-beam sputtering of Co-Tb; uniaxial anisotropy | pp.1, 5 | matches | medium |
| 26 (Mishra thesis) | deposition recipe | p.2 | not checked (no DOI) | medium |

Background, low priority: 5, 6, 7, 8, 9, 10, 18, 29, 32, 33 (records match); 11-17, 20-25, 28 (not checked).

Incomplete citations: none in the text. The "bulk experimental" moments in Table I carry no citation.

Relevant uncited work: none named; Rohart and Thiaville [C-008] is used here only to estimate the DMI threshold.
