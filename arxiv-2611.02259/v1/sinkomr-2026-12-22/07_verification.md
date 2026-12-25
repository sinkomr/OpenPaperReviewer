# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Kondratenko et al. 2011 (ref. 25) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-014 | Zhang et al. 2023 (ref. 28) | metadata | could not open | — | added (was cited without an entry); statements in D-02 and D-03 that it "supports" or shows something established were reworded |

Valid: C-001 to C-011 and C-013 (12 sources). C-013 (ref. 11) was cited without an entry and was added after its abstract was read. All 12 records checked by `verify_citations.py` in citations.json at that time matched (two needed a retry after HTTP 429); C-013 and C-014 were matched by hand against the OpenAlex record. Abstracts were read through api.openalex.org.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, C-02 | Kraut combination; 0.21 and 0.08 eV | same | (99.51-29.48) - (98.79-28.97) = 70.03 - 69.82 = 0.21; 69.90 - 69.82 = 0.08; sign: Ge VBM binding energy is below Si's, so Ge valence edge is higher | yes |
| C-07 | printed equation gives about 140 eV | 139.85 | 69.82 + 70.03 | yes |
| C-02 | 0.19, 0.06 with VBM 0.32 | same | 70.03 - 69.84; 69.90 - 69.84 | yes |
| C-08, C-10 | 3d5/2 - VBM about 29.32 eV | 29.32-29.33 | centroid: 29.55 - 0.4x0.58 = 29.32; half-height midpoint of a 3:2 Gaussian pair, width 0.7-1.2 eV: 0.22-0.23 above 3d5/2 | yes; conversion does not depend on the convention |
| C-08, C-09, C-10 | VBO 0.43, 0.56; CBO +0.03, -0.10 eV | same | 0.08+0.35, 0.21+0.35; 0.46 - VBO | yes |
| C-11 | 0.13 eV | 0.13 | 70.03 - 69.90 | yes |
| C-11, methods | sputter times about 580 and 360 s | 570 and 360 s | last points in Figs. S5d, S6d | corrected to 570 |
| A-04 | strain about 0.005 %, out-of-plane -0.10 % | same | 0.0013 x 4.2 %; Bragg at 66.07 and 66.00 degrees | yes |
| C-06 | about 2 nm | 2.1 nm | 3 nm x ln 2 (assumed mean free path) | yes |

## 3. Quotations

All 40 claim texts were matched with `build_claims.py` against the paper's text: 36 exact. C-01 (matched as words only), B-01, C-07 and C-10 (not matched, because of superscripts, symbols and line breaks) were compared by hand with the layout text and are verbatim and correctly located. SI page numbering and Figs. S5-S8 were checked on rendered pages: SI printed page 2 and Fig. S1 are absent (SI p. 1 breaks off at "Collectively, these"; the next page is numbered 3). The readings of Figs. S7 and S8 (strong C 1s and unresolved Al 2p on the grafted interface; weak O 1s and noise-only C, F, Cl on the bonded one) agree with the review.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; the synthesis table and Appendix A were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 | Reproducible from Figs. 2, 3; same method for both; agrees with published Si-on-Ge offsets (0.17, 0.22 ± 0.13 eV) | literature range was given, not this agreement | verdict Unsupported to Partially Supported; severity Critical to Major | Figs. 2, 3 and Table 1 (p. 7-10): a positive offset follows with either Ge reference, so a narrower statement survives; the figure itself needs an uncertainty |
| C-09 | as C-08; 0.21 matches Si-on-Ge | no | verdict to Partially Supported; severity Critical to Major | Table 1, p. 10: positive for both references (0.21 to 0.56 eV) |
| C-10 | Table 1 gives CBO +0.24 and +0.38 by a standard method | partly | answered; Critical kept | none: the paper gives no uncertainty, and a lineup type has no narrower form covering both samples. The Kraut comparison (C-002, abstract) is an indication across different surface and method, not proof of error |
| C-12 | the difference follows from the VBOs whatever the common reference | no | verdict to Partially Supported; severity Critical to Major | Table 1 and Fig. 4, p. 10-12: the 0.13 eV difference is reference-independent |
| C-11, D-02, D-03 | analysed "under identical conditions" (p. 8) | phrase was omitted | quoted; Major kept | — (identical settings do not give replicates or one variable) |
| B-03 | Si-Ge alloy modes lie near 400 cm-1; only the bonded sample shows it | yes | none; Major kept | — |
| C-05 | position and line shape stable through profiling | yes | none; Major kept | — |
| D-01 | Ge moves 0.16 eV while Si moves 0.03 eV | yes | none; Major kept | — |
| A-03 | the paper says the methods differ and words the resemblance as expected | no | severity Major to Minor | p. 4 and SI p. 3: the limitation is stated; conclusions compare the sample as made |
| D-04 | wording is "possible"; conclusions do not use traps | no | severity Major to Minor | p. 11 wording and p. 12-13 conclusions, which cite chemistry and electrostatics |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Critical on offset values although a narrower statement stands | as in the defence pass | group_C, synthesis, claims.json | C-08, C-09, C-12 | yes |
| 2 | Literature comparison omitted that Si-on-Ge values agree with the paper | stated | group_C, synthesis | C-08, C-09 | with 1 |
| 3 | Doublet conversion presented as a bare assumption | robustness shown | group_C, synthesis | C-08, C-10 | no |
| 4 | Severity too high for stated or hedged statements | lowered to Minor | group_A, group_D, synthesis | A-03, D-04 | severity only |
| 5 | Refs 11 and 28 cited without table entries; ref. 28 described as supporting without being read | entries added, wording limited | group_B, group_D, citations.json | B-09, D-02, D-03 | no |
| 6 | "identical conditions" omitted; 580 s misread; reading list misdescribed (ref. 22 is the full-text one); method of ref. 26 overstated from its abstract | corrected | group_C, methods, extraction, ref_26, synthesis | C-11 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. 25; only the note in B-03 that it could not be read); C-014 (ref. 28; only the notes in D-02 and D-03 on what its title concerns). No Critical or Major finding and no Contradicted verdict rests on either.
