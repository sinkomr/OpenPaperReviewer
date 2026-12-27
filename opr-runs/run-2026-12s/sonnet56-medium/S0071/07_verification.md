# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a wrong record or a nonexistent entry. The record lookup returned 14 matches (C-003 carries a journal correction, already noted).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | van Stokkum et al. 2004 | metadata | could not open | — | stays unverified; marked as not opened in B-08 and Topic 4 |
| C-004 (use) | Shih and Berkelbach 2024 | full_text | error | other: the review took only the 2.6 THz value and omitted that the source finds three twisting modes, about 1.6-2.5 THz | corrected in E-03, synthesis I-1, ref_18; E-03 re-judged |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-014 (12 sources). Quotations of C-001 to C-005 and C-014 were matched mechanically against the fetched texts; the abstracts for C-006 to C-012 were read again. C-004 is also valid as a source; only the use above was wrong.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 fit crest spacing | 0.56 ps | about 0.56 ps | crests of the dashed curve near 0.04, 0.61, 1.18, 1.73 ps on a 668 px/ps axis | yes |
| E-02, Topic 5 best sine | 1.84 THz, R^2 0.56; 3.6 THz R^2 0.04 | 1.84 THz, 0.55; 0.04 | own reading of 27 markers from a crop of Fig. 4a, least-squares sine plus offset (1.81 THz with a linear baseline) | yes |
| E-02 transform peak | 1.6-2.0 THz, bin 0.53 THz | 1.59-2.12 THz, bin 0.53 | DFT of the 27 points, 1/(27 x 0.07 ps) | yes |
| E-01 amplitude, pre-pump scatter | 1.0e-4; 0.65e-4 | 1.0e-4; 0.7e-4 | same reading; standard deviation of 6 points | yes |
| D-03 Se hole sum | 2.4e-4 to 2.0e-4 | 2.3-2.4e-4 to 2.0e-4 | Fig. 3d: 2.1 + 0.3; 1.0 + 1.0 | yes |
| Methods Topic 2 heating | 440 K, 900 K | 450 K, 910 K | 2.04e9 J/m3 / 2.23e6 J/m3/K, times 0.49 or 1 | yes |
| C-05 bleach loss | about 40% | 42% | 1 - 1.4/2.4 | yes |
| B-08 component ratio | about 20 times | about 13 times | 1.1e-3 / 8.4e-5 (Fig. S2) | no, corrected |

## 3. Quotations

The claim check compared all 40 claim texts: 37 exact, 1 (B-07) as words only, 2 not found (A-06, A-07). The three were checked by hand against the layout text and are verbatim apart from line-break hyphenation and superscripts. Other quotations inside scrutiny blocks were not all checked.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No disagreement with the synthesis table was found before the changes; E-03 and D-03 were then changed in the block, the synthesis and `claims.json` together. Verdict counts in the group E summary were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (was Critical) | 1.8 THz is inside the paper's own 1.69-5.25 THz range for 2D modes, and calculated twisting modes lie there | no | verdict Contradicted to Partially Supported; severity Critical to Major | p.10 (range of 2D modes), with C-004; twisting stays frequency-compatible at 1.8 THz, so a narrower form of the headline claim stands, though the 3.6 THz match does not (E-02 remains Contradicted) |
| E-05 | p.10 says the oscillation appears only in the positive signal, and the cosine phase points to displacive excitation | yes, in E-05 and E-04: other windows not shown, readout window is not the driver | none | — |
| D-03 | Cooling holes reach Se-richer states at Γ (Figs. 1c, 3e), so cooling is transfer | partly | answered; confidence High to Medium; severity kept (the abstract's identification from spectra does not stand, and the summed Se signal does not rise) | — |
| D-06 | Charge motion and the oscillation are both observed | yes | none | — |
| A-03 | Differential spectra cancel ground-state background | no outside evidence that it does; the paper claims good agreement | none | — |
| B-01, B-03, B-05 | Theory is only meant to give positions and relative intensities | yes: the positions themselves disagree | none | — |
| B-02 | Fig. 2a shows the 47.8 eV bleach persisting; a single SVD component forces one time trace | yes, both presentations noted; no trace at 47.8 eV | none (verdict is Unsupported, Medium) | — |
| B-06 | 0.4 eV can be read from the lineouts | yes: no position-against-time analysis | none | — |
| B-07, D-01, F-01, C-02, C-03, C-05 | The model states its limits; narrow bands are expected | yes, already rated as narrowed, not refuted | none | — |
| B-08 | Component 1 is only said to be "best described" by holes | yes: it also contains the electron bleach | none | — |
| B-10, C-06, D-02, E-07, E-01, E-04 | Offered as suggestions | yes: no model or measurement supports them | none | — |
| D-05 | Re weight is strong over much of the upper valence band | partly; Γ is Se-weighted | none (Medium confidence already) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 treated 2.6 THz as the only published twisting mode | three calculated twisting modes, about 1.6-2.5 THz; verdict, severity, synthesis text, tables and headline row updated | group_E.md, 06_synthesis.md, ref_18.md, citations.json, claims.json | E-03 | yes: Contradicted/Critical to Partially Supported/Major |
| 2 | D-03 did not answer the band-character argument | added and answered | group_D.md, 06_synthesis.md, claims.json | D-03 | no; confidence High to Medium |
| 3 | Auger recombination offered as an alternative without its reported ~20 ps lifetime | lifetime stated | group_B.md, group_D.md, citations.json | B-07, D-06 | no |
| 4 | Component size ratio overstated | "more than ten times" | group_B.md | B-08 | no |
| 5 | E-07 listed as blocked by E-03, though it fails for lack of its own evidence and E-03 no longer fails | Blocked-by line removed | group_E.md, claims.json | E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (that SVD components need a model before being read as species, B-08 and Topic 4; the B-08 verdict rests on Fig. S2a, not on C-013). Ref. 18 was read by abstract only (C-009), so the 1.69-5.25 THz range stays Cannot Evaluate (E-06).
