# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source's result is "error" or "could not open". One attribution inside the review was wrong and was corrected (row below).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Qian et al. 2014, as cited in the C-01 block for the parent's Tc | full_text (preprint) | error in that one use | unsupported (theory of monolayers; no Tc of 2M-WS2) | use replaced by C-002 (8.6 K, 90.1 nm); the other uses of C-001 are valid |

Valid: C-001 (other uses), C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010 (9 sources). C-006 was opened as an abstract only and stays unverified: the abstract does not settle what the paper cites it for, and the review says so. C-010 (the paper's ref [40]) was added here, because the F-02 block relied on it without an entry. Record lookup: 10 of 10 match. Quotations of C-001 to C-008 were matched against the saved source texts by program (C-003 by reading, as a page break splits it); C-009 against the OpenAlex record fetched again; C-010 against the Crossref record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1: rise predicted and seen at 200 K | 1.5 predicted "as seen" | 1.50 predicted; 1.34 seen | exp(21/0.08617 × (1/200 − 1/300)) = 1.50; Fig. 4a at 800 dpi: 1.34 at 200 K, 1.135 at 250 K, giving Ea ≈ 15-16 meV | no; corrected |
| C-03, I-1: R(20 K)/R(300 K) from Ea | e^11.4 ≈ 9×10⁴ | 8.7×10⁴ | 243.7 × (1/20 − 1/300) = 11.37 | yes |
| C-03, I-1: plotted value at 20 K and 2 K | about 5 and 9 | about 4 and 8 | read from Fig. 4a at 800 dpi (3.9 at 20 K, 7.6 at 2.5 K) | no; corrected |
| C-03: 2Ea against PBE gap | 40-100 meV against 93-124 | same | 2 × (20 to 50); ED Fig. 6 values as extracted | yes |
| A-02: amine content | 0.47, 0.44, 0.46, 0.27, 0.53/0.67 | 0.47, 0.44, 0.46, 0.27, 0.53/0.67 | (100/residual − 1) × 247.97 / M(amine) | yes |
| A-03: spacings | 5.88 and 17.13 Å | same | 12.86 sin 113.9°/2; 17.15 sin 92.8° | yes |
| Topic 3: perfect-diamagnet value | −2.6 emu/(Oe mol); ratio 28; N ≈ 0.96 | −2.59; 27.8; 0.964 | V = 216 Å³/4 → 32.5 cm³/mol; −V/4π; 1 − 1/27.8 | yes |
| I-3: recovered shielding | about 46 % | 46 % | 33/72 | yes |

## 3. Quotations

All 39 claim texts were matched against `paper.txt` by `build_claims.py`: 21 exact, 15 as words only (symbols), 3 not found (A-01, A-09, F-05). The three were checked by reading: they differ only by a line-break hyphen or by a figure that splits the sentence across pages 4-5. The claim texts of the Major findings among the words-only matches (C-03, C-08) were read against the paper and agree. The other words-only matches were not checked symbol by symbol: A-08, B-01, B-02, B-04, B-05, C-01, C-02, C-06, D-01, D-04, E-02, E-05, F-02.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The F-03 change below was carried to the synthesis tables. No other difference was found; the validator checks the rest.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | The body compares only with the calculated gap and calls it broadly consistent; ref [18] reports a narrow gap | partly | answered with evidence: Ea is not reproduced even from Fig. 4a and does not describe the curve; [18] is described as mixed 2H/1T′ nanosheets. Critical kept: no narrower form keeps a measured gap | — |
| F-03 (was Critical) | DFT shows Z2 = 1 for separated layers, and the conclusion attributes topology to DFT | partly | verdict lowered to Partially Supported; severity lowered to Major; confidence Medium; blocked-by removed | Sec. 2.4, p. 9 and Conclusion, p. 12: a route to separated layers calculated to be topological survives. Realised physics and generality do not |
| C-03 (Major) | "Broadly consistent" is a hedged, order-of-magnitude statement | yes | none: the activation energy itself is not established | — |
| C-05 (Major) | PXRD and superconductivity return, so the metal returns | yes | none: about 46 % shielding and no R(T) of the recovered sample, so the headline needs evidence it lacks | — |
| C-07 (Major) | At 1-4 nm, interlayer hopping must be negligible, and the text says "most likely" | yes, in the strongest reading | none: separation is very probable, but monolayer-like electronic behaviour is not shown; confidence already Medium | — |
| C-08 (Major) | Insulating behaviour is what ref [5] predicts | yes | none | — |
| E-03 (Major) | Second control: bisignate features offset from absorption, as in ligand-capped quantum dots | no | answered with evidence: resemblance is not a measurement, and neither enantiomer changes sign above about 300 nm (Fig. 6b) | — |
| E-04 (Major) | CD features lie near WS2 absorption shoulders, where the amine is silent | yes | none: resonant chiral scattering is not excluded | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Tc of 2M-WS2 attributed to Qian (C-001) | now cites C-002 | 03 group C | C-01 | no |
| 2 | Plotted rise at 200 K given as 1.5, "as seen"; it is 1.34 | corrected, with the implied 15 meV stated; values at 20 K and 2 K corrected | 03 group C, 05, 06 | C-03, C-04 | no |
| 3 | E-03 block and I-4 did not answer the paper's second control | answer added | 03 group E, 06 | E-03, E-04 | no |
| 4 | F-03 rated Critical although a narrower form stands, which the block itself stated | Partially Supported, Major | 03 group F, 06 | F-03 | yes |
| 5 | F-02 relied on ref [40] without a citation entry and said it showed intercalation of 2M-WS2 | entry C-010 added; statement now attributed to the paper's own sentence | 03 group F, 06 | F-02 | no |
| 6 | C-008 said linear artefacts "are usually" removed by rotating and flipping | reworded to what the source reports, for thin films | 03 group E, 05 | E-03 | no |
| 7 | B-05 bullet did not say that the paper speaks of the inorganic layers | added | 06 | B-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref [16]), full text not opened; the review states only that its abstract concerns superconductivity and that its support for an insulating monolayer could not be judged. No verdict rests on it. C-002 was read as an abstract only; it is a basis for the Critical finding C-04 and for C-07, C-08 and C-09. Supplementary figures, including S23 (the activation fits), were not available.
