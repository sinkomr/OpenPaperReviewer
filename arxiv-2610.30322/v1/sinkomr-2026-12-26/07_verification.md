# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Frasca et al. (arXiv:2312.00748) | full_text | error | unsupported | The statement "gain is referred to the device input" removed from B-02, D-07 and methods Topic 1; "at the device input" in the source refers to pump power. Replaced by what it states (about 7 dB insertion loss, loss calibration). Its use for √G × bandwidth is valid. No verdict depended on the removed statement |
| C-010 | Aumentado 2020 (reference 1 of the paper) | metadata | could not open | | Stays unverified; one further web search gave only the publisher abstract page |

Record lookup (scripts/verify_citations.py): 10 of 10 match; a correction notice is on the record of C-001. The stored quotations of C-001 to C-009 were matched mechanically against the downloaded arXiv PDFs. The C-004 and C-001 quotations lose the square-root sign in text extraction, as their notes or the reference file say. Reference 45 of the paper was looked up in Crossref (Commun. Phys. 6, 317), which agrees with what the review says.

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | 4.8 and 1.9 MHz from (G − 1)B | 4.81, 1.90 | (10^0.70 − 1) × 1.2; (10^0.34 − 1) × 1.6 | yes |
| D-03 | 2.7 and 2.4 MHz from √G × B | 2.69, 2.37 | 2.239 × 1.2; 1.479 × 1.6 | yes |
| D-03 (added) | 2.4 and 1.7 MHz from √(G − 1) × B | 2.40, 1.74 | 2.003 × 1.2; 1.090 × 1.6 | added |
| D-03, D-02 | 3 dB widths 1.0 and 1.8 MHz; shaded 1.5 and 1.9 MHz | 1.0, 1.8; 1.5, 1.9 | pixel extents of the traces in Fig. 3f | yes (± 0.2) |
| D-03 | 2.2 and 2.7 MHz with traced widths | 2.24, 2.66 | 2.239 × 1.0; 1.479 × 1.8 | yes |
| C-01 | modes 4.3215, 4.344 GHz | 4.3220, 4.3439 | row maxima in Fig. 3a | yes (± 0.001) |
| C-01 | degenerate modes 4.332, 4.350 | 4.3322, 4.3498 | 4.341 ∓ 0.0088 | yes |
| C-01 | Δ = −16.5 MHz; splitting 24 MHz; weight 0.16; from splitting alone 14 MHz, 0.19 | −16.5; 24.1; 0.158; 14.0, 0.19 | 4321.5 + 4344 − 2 × 4341; √(16.5² + 17.6²); ½(1 − 16.5/24.1); √(22.5² − 17.6²) | yes |
| C-01 (added) | Fig. 4a: Δ = −11 MHz, weight 0.23 | −11.4; 21.0; 0.23 | 4324.3 + 4345.7 − 2 × 4341.4 (about −12.8 with 4341) | added |
| D-01 | about 20 MHz | 20.2 | 4339.9 − 4319.7 | yes |
| D-02 | 16.7; ratio 11 to 13 | 16.7; 10.6 to 13.5 | 20/1.2; 20.2/1.9, 20.2/1.5 | yes (rounded) |
| C-05 | idler 4.29–4.31 (A′), 4.35–4.37 GHz (B′) | same | 2 × 4.320 − (4.33 to 4.35); 2 × 4.340 − (4.31 to 4.33) | yes |
| B-02 | 1 + 10^0.5 = 4.2 (6 dB) | 4.16, 6.2 dB | idler 5 dB above the pump-off peak | yes |

## 3. Quotations

All 26 claim texts were matched against the paper's text by build_claims.py: 24 exact, 2 not found. C-02 and F-01 were checked by hand and are verbatim; the misses come from a subscript (fpump) and a line-break hyphen ("kinetic-inductancemediated"). Quotations from the paper in the phase files matched. Body-text page numbers throughout the review were one too high against the PDF's page order (for example, the gain definition is on page 4, not 5); figure pages 13 to 16 were right.

## 4. Consistency

No difference in verdict, severity or confidence was found between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The caption says the field is only "close to" degeneracy, and no result needs equal mixing | no | severity lowered, Major to Minor | Fig. 3 caption (p. 15) states the approximation; Conclusions (p. 7) say "at the anticrossing region". The 3.4 dB gain, 20 MHz shift and strong coupling hold with a detuned magnon. The text's "degenerate" is still contradicted |
| D-03 | The formula is stated openly with four references, and at 3.4 dB no √G form is exact | in part | answered with evidence; confidence High to Medium | — (stands: the three opened references do not give the formula; √(G − 1) still leaves a ratio of 1.4, not 2.5) |
| D-04 | It is hedged ("likely"), and the conclusion gives another account of the lower gain | no | severity lowered, Major to Minor | Sec. on hybrid modes (p. 6), "likely due to"; Conclusions (p. 7), "the additional magnonic contribution and associated dissipation". No conclusion rests on halved pump efficiency |
| D-05 | "Route" claims only that the field moves the gain, which two settings show | yes, in part | kept Major; confidence High to Medium, since experts might weigh it differently | — |
| D-06 | The modes tune continuously (Fig. 1b) and the photon component carries the nonlinearity | yes | none | — |
| D-07 | The sentence defines "true power amplification" by its own "i.e." | no | answered with evidence; kept | — (the Conclusions' "effective ... parametric amplifier" still needs "relative to pump-off") |
| F-02 | The Conclusions say "promising platform" | yes | none | — (the abstract says "establish") |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Source said to refer gain to the device input | Restated; C-001 marked corrected | group_B, group_D, 05_methods, ref_14, citations.json, synthesis Appendix B | B-02, D-07 | no |
| 2 | Body-text page numbers one too high | Reduced by one | 00 to 06 files, claims.json | most | no |
| 3 | C-01 severity ignored the caption's "close to"; Fig. 4a frequencies not mentioned | Severity Minor; range 11–16 MHz; issue moved to the minor list; Major issues renumbered | group_C, 06_synthesis, claims.json | C-01, D-04 | severity only |
| 4 | D-03 did not say that √G × bandwidth is a high-gain form, or that the traced widths are output widths | Caveats and √(G − 1) values added; confidence Medium | group_D, 06_synthesis | D-03 | confidence only |
| 5 | D-04 severity | Minor | group_D, 06_synthesis | D-04 | severity only |
| 6 | D-05 confidence | Medium | group_D, 06_synthesis | D-05 | confidence only |
| 7 | C-04 marked as blocked by C-01 although it fails on its own; its block misread the text as calling branch B weaker | Dependency and sentence removed | group_C, registry, claims.json | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement attributed to C-001 in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Aumentado 2020), only the statement that it was not reached; no verdict rests on what it says. It is one of the paper's four references for the gain–bandwidth formula, so D-03 does not claim that none of the four gives it.
