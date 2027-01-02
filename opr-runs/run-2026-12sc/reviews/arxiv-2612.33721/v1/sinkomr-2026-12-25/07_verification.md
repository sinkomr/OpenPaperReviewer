# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Puphal et al. 2023 | full_text | error | other (values taken from the wrong table row) | patched in A-02 and ref_46; verdict unchanged |
| C-004 (B-02 use) | Puphal et al. 2023 | full_text | error | unsupported ("needs further study" is in ref. 8, not ref. 46) | B-02 reattributed to C-001 |
| C-020 | Eremets et al. 2022 | full_text | error | other (quotation had an extra word) | quotation made verbatim |
| C-021 | Cheng et al. 2012 (ref. 49), added | abstract | could not open (abstract gives no bulk modulus) | none | unverified; no statement rests on it |

Valid: C-001, C-002, C-003, C-005 to C-019 (18 sources). Record lookup: all records resolve; C-012 and C-013 were flagged only because the reference text had no year, now added. Recorded quotations of C-001 to C-019 match the text or abstract of the source mechanically. C-001, C-002, C-004, C-005 and C-006 were reopened in full text; C-003 and C-007 as abstracts (the published full text behind C-007 was not reachable).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-3 | at least 20 % of Ni; about 6 wt% | 22 %; 5.7 wt% | 0.135/0.6 = 0.225; 0.225 × 58.69/229.6 = 0.0575 | yes |
| B-04 | M saturation 0.135 µB/f.u. at 300 K (Fig. 2c, read at 300 dpi) | 0.135 | read off panel | yes |
| B-04 | χ(300 K) about 0.4 emu mol-1 Oe-1 | about 0.25 | read off Fig. 2b, enlarged | no, corrected |
| D-02 | a −3.6 %, c −5.6 % (9.5-45.5 GPa) | 3.6 %, 5.6 % | (3.893−3.751)/3.893; (3.274−3.091)/3.274 | yes |
| D-02 | against ambient −5.4 %, −8.0 % | 5.3 %, 8.0 % | (3.96258−3.751)/3.96258; (3.36198−3.091)/3.36198 | yes (5.3 used in synthesis) |
| C-01 | 90 % line meets curves near 80 K | about 80 K | read off Ext. Fig. 4a | yes |
| A-04 | weak Raman band near 550 cm-1, in powders and crystals | about 525 cm-1; distinct in crystal spots only | read off Fig. 1e | no, corrected |
| E-07 | Hg-1223 maximum near 15 GPa against about 31 GPa; membrane star 67 K at 91 GPa | same | Fig. 5 against Fig. 3 of the ref. 24 preprint | yes |
| E-01 | 2.16 K/GPa | 2.16 | (96−18)/(56.9−20.8) | yes |
| D-04 | 52.79 Å3; 1.4 % | 52.79; 1.36 % | 3.96258² × 3.36198; 1 − 52.07/52.79 | yes |
| D-05 | 178.66 is 17-21 % above 147-152 | 17.3 %, 21.4 % | 178.66/152.3; 178.66/147.2 | yes |
| A-02 | agreement with ref. 46 within 0.002 Å | 0.009 and 0.013 Å (pulverized crystal) | 3.96258−3.9540; 3.3744−3.36198 | no, corrected |

## 3. Quotations

All 32 claim texts match the paper's text exactly (build_claims.py). Other short paper quotations in the blocks were not separately sampled.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis appendix was updated for D-02, D-03 and E-02; no other difference found. 00_extraction.md repeated the Raman and susceptibility misreadings and was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Identical spectra and uniform La:Ni show uniformity whatever the bands are | yes (uniformity does not fix oxygen or phase; one crystal) | none | — |
| A-04 | The text claims only agreement with the authors' powder, confirmed by XRD | yes; the powder also lacks a distinct 525 cm-1 band | none (evidence added) | — |
| B-03 | Glassy signatures match powders without Ni (ref. 45) | yes | none | — |
| B-04 | XRD (Fig. 1b) shows only a weak Ni reflection | no | answered: no weight fraction is given, so it does not bound the amount | — |
| C-01 | The claim is of onset, with zero resistance, field response and two crystals | yes | none | — |
| C-03 | "Emerges" means first observed; ambient data show no drop | yes: nothing between 0 and 20.8 GPa | none; a headline claim standing only in narrower form is Major | — |
| D-02 | Isotropic only relative to membranes; the figures show both axes | verdict stands (c/a ratio of changes about 1.5) | severity lowered to Minor | p. 5-6: the statement serves only a hedged mechanism; Abstract and Conclusion do not use it, so every conclusion stands once corrected |
| E-02 | Offered only as "may be due to" | partly | severity lowered to Minor | p. 6: "may be due to"; Conclusion (p. 6) states the trend without any mechanism |
| E-05 | A platform claim needs only reproducible transitions in crystals | yes (phase identity and volume fraction open) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 46 lattice constants were 0.3 GPa values | pulverized-crystal and ref. 45 values | group_A, ref_46, citations | A-02 | no |
| 2 | Weak Raman band placed at 550 cm-1 and said to be in powders | about 525 cm-1, crystal spots; powders at most a shoulder | 00_extraction, group_A, synthesis | A-04 | no |
| 3 | χ(300 K) read as 0.4 | 0.25 | 00_extraction, group_B | B-04 | no |
| 4 | Ref. 46 cited for "needs further study" | ref. 8; added ref. 46's pulverized-crystal pellet result | group_B | B-02 | no |
| 5 | Ref. 46 said to show anisotropic compression to 12 GPa without qualification | noted that its 6 GPa point does not | group_D, ref_46 | D-02 | no |
| 6 | D-03 judged Unsupported although the version that could settle it was not read | Cannot Evaluate | group_D, ref_24, synthesis | D-03, E-02 | yes: D-03 Unsupported to Cannot Evaluate |
| 7 | D-02, E-02 rated Major | Minor; finding I-5 moved to section 4 | group_D, group_E, synthesis | D-02, E-02 | severity only |
| 8 | Film and membrane rate range given as 0.65-0.96 K/GPa | about 0.4-1.2 K/GPa | group_E | E-01 | no |
| 9 | Fig. 5 caption and legend swap of Crystal #5 and #6 symbols not noted | added | 00_extraction, synthesis | none | no |
| 10 | Eremets quotation not verbatim | fixed | 05_methods, citations | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-021 (ref. 49, La4Ni3O8 bulk modulus); none, D-05 says that value was not checked.
