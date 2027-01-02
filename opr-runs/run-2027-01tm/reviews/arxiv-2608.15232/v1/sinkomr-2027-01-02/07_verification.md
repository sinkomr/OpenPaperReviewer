# Verification log

Done in a fresh context: yes
Web access: yes (some repository hosts blocked by the session network)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wang et al. 2015 | full_text | error | unsupported | The review said Bi2Se3-thickness dependence was used; the paper uses a fixed 20 QL film (CoFeB thickness varies). Reworded in E-01 and synthesis I-2; verdict unchanged |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). All seven DOI records match (`verify_citations.py`). C-007 was upgraded from abstract to full text (nature.com), which confirms it concerns domain-wall depinning. C-006 stays at abstract: OpenAlex lists open copies at DORA PSI, research.tue.nl and KOPS, which Phase 4 had not found; the session network refused all three hosts. The factor 1/2 was re-read in C-001 (Eqs. 16, 20, 26) and C-002 (Eq. 1). The quotations for M_s, Pt moment and shielding in C-004 were found in the preprint.

## 2. Numbers

Values read from Fig. 4 and Fig. 3 on renderings at 400 and 600 dpi.

| Where | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | 10.6±4.8, 12.2±4.6, 8.7±1.4 | same within 0.1 | Fig. 4d markers and caps | yes |
| C-04, I-1 | 0.7-0.9 error bars | 0.72, 0.87 | 3.5/sqrt(4.65²+1.35²); 4.05/sqrt(4.65²+0.4²) | yes |
| B-03 | slopes 8.6, 9.0, 7.6 | same | Fig. 4a line ends, e.g. (0.234-0.030)/(4.12-1.76) = 0.086 mT per 1e10 | yes |
| B-03 | zero crossings 1.4, 0.8, 1.1 | same; all five temperatures 0.8-1.5 | J0 = J1 - B1/slope | range corrected |
| B-03, I-3 | B/J at 3e10: 4.6, 6.6, 4.8 | same | 0.137/3, 0.198/3, 0.145/3 (x 100) | yes |
| C-02 | 3.8, 2.3, 2.0, 2.8 | same | 8.7/2.3, 8.1/3.5, 7.7/3.9, 8.7/3.1 | yes |
| C-02 | 5.9 over Ta(2)/MML at 100 K | 5.4 | 8.1/1.5 | no, corrected |
| C-02, I-5 | "about 2-6" at matched T | 2.0-5.4 resolved; 11 for MML at 290 K (0.7±3) | 7.7/0.7 | no, corrected to about 2-5 |
| D-02, I-6 | 60 %; 0.7 % | 0.59; 0.0067 | 4.8/8.1; exp(-5) | yes |
| E-06, I-7 | 0.06, 0.10; doubled 0.12-0.19 | 0.062, 0.098; 0.12-0.20 | M_s t = 2.64e-3 A; x 3.04e15 x B/J | upper value corrected |
| B-01 | which prefactor the data imply | not decidable | refit of Fig. 3b curves: K = 1.4-1.7, 0.8-1.2, 0.35-0.64 ohm for B_K = 0.5, 0.65, 0.8 T; R_AHE 1.18 | added |
| B-05 | W about 16 um | J axis implies 10.0 um | 8 mA / (2.35e10 x 33.9 nm) | both now stated |
| A-04 | 19-24 % | 18.9-24.3 % | Fig. 2b | yes |

## 3. Quotations

All 34 claim texts were matched mechanically: 31 exact. A-03 and C-07 matched as words only; their numbers were checked against the paper text by hand and agree. E-07 was not matched because a page break splits "heterostructures"; it is verbatim (pp. 13-14).

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis appendix was updated for B-04 (confidence). No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | 5 and 15 K both lie above the higher-temperature values, and a rise is known for Bi2Se3 | yes: excess is within the error bars; other system | answered with evidence; added that the 15 K fits are not shown | — |
| E-01 (Critical) | The Bi2Se3 enhancement is itself evidence of TI spin current; Discussion hedges ("likely") | partly | kept: the enhancement is a different claim (C-03, E-03); the abstract is unhedged and no passage separates surface from bulk or interface | — |
| B-01 | Definitions in the supplement absorb the factor | yes, as Low confidence | none; Fig. 3b refit cannot decide | — |
| B-03 | The paper states the offset itself (p. 11) | yes | kept Major: abstract and conclusions use the slopes as torque per current without that caveat | — |
| B-04 | Examples are in the supplement | partly | noted; confidence lowered High to Medium (C-006 abstract only, examples unseen) | — |
| C-01 | 12 is what Fig. 4d shows, with its error bar | yes | none | — |
| C-02 | The twin Ta(2)/MML gives 5.4 at 100 K | no | added; kept Major since 290 K gives 2.9 and no reference was measured at 15 K | — |
| C-05 | Shunting is smooth while the rise is sharp | yes: rise not resolved | none | — |
| D-01 | Competition of sources is offered (p. 14) | yes (D-03) | none: signs of two controls are still not shown | — |
| D-02 | Ta torque has the other sign, so a negative sign needs another source | yes: Pt within the MML or intermixing | none | — |
| E-02 | Wording is only "consistent with" | yes | kept Major: p. 14 states attenuation of TI spin current without hedge, and it is not isolated | — |
| E-03 | Twin comparison shows a Bi2Se3-related source | yes | none (already the surviving narrower form) | — |
| E-04 | Hedged with "likely" | yes | none: the behaviour it explains is unresolved | — |
| E-06 | Large relative to the controls | yes | added that pp. 13-14 call the values comparable to literature | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-005 misdescribed (thickness dependence) | Method reworded; C-005 marked corrected | group_E, synthesis, citations | E-01 | no |
| 2 | Ratio 5.9, range 2-6 omitted the MML 290 K value | 5.4; about 2-5 for resolved references | group_C, synthesis | C-02 | no |
| 3 | Zero-crossing range 0.8-1.4 | 0.8-1.5 | group_B, synthesis | B-03 | no |
| 4 | "Ordinary for heavy-metal stacks" had no source | Removed; replaced by the paper's own comparison | group_E, synthesis | E-06 | no |
| 5 | 0.12-0.19 | 0.12-0.20 | group_E, synthesis | E-06 | no |
| 6 | Width 16 um only | Added 10 um implied by the J axis | group_B, synthesis | B-05 | no |
| 7 | B-04 confidence High on an abstract | Medium | group_B, synthesis | B-04 | no |
| 8 | Refs 48, 49 access and search record | Updated | ref_48, ref_49, synthesis, citations | B-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: all (C-006 at abstract level).
Sources still unverified and the statements that rest on them: none.
Not checked: the Supplementary Information and raw data (unavailable); published versions of C-001 to C-005; full text of C-006; the Fig. 1c micrograph scale was not re-measured.
