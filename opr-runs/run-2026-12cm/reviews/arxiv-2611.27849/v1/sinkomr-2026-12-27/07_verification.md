# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wang et al. 2023 | full_text | error | unsupported | dropped the B-01 sentence on trap-dependent behaviour; other uses hold |
| C-002 | J. K. Chin et al. 2006 | full_text | error | unsupported | rewrote what it reports (E-07, synthesis I-1, ref_R1); dropped A-09, E-04, E-06 and checklist attributions |

Valid: C-003, C-004, C-005, C-006, C-007 (5 sources).

Records: `verify_citations.py` on `citations.json` gave 7 matches. C-003's title was compared by hand, because the registry record carries markup. Sources were read from the copies downloaded in this run; the recorded quotations were matched against their text, apart from line breaks and symbols.

The statement that all 35 reference records match was checked against the run's lookup output. The first pass had one record not found ([10]) and one mismatch ([26]), both from wrongly typed DOIs; 10.1038/s41586-021-04250-3 and 10.1038/s41567-023-01994-9 were re-run here and match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | dips 0.34/0.31/0.26/0.15 (6 ms), 0.28/0.43/0.36/0.14 (8 ms) | same | own extraction from Fig. 7 panels, 91 rows; 31 to all rows and three smoothings move values by about ±0.1 | yes; 10 ms values (0.48/0.41/0.26) had been omitted, now added |
| B-02 | plateau or bump of 10% or less at 6–10 ms | local bumps 0–7% | own extraction from Fig. 2 | yes |
| B-01 | edge/centre about 0.65 and 0.35 at 6 ms | 0.61–0.69 and 0.38 | same | yes |
| E-01, E-09 | 491 and 6470 a0; 22 and 285 nm | 491, 6473; 22, 285 | a(B) of C-003, a_mm = 0.6a, size a/2 | yes |
| E-07 | opacity 0.2, 0.7, 2, above 10 | 0.23, 0.71, 2.4, 14 | (n0/2)·8πa_mm²·R_z, Thomas-Fermi, N0 = 9000 | yes, order of magnitude |
| E-08 | factor 0.995, 0.98, 0.92, 0.61 | same | arctan(x)/x, x = kL a/2; formula re-derived | yes |
| E-08 | barrier 0.34 against 0.39 ER | 0.335, 0.392 | Floquet, 54 kHz, V0 = 1.9 and 1.16 ER (re-run of the review's script after checking its drive amplitude) | yes |
| B-06 | 3k* = 0.64 and 1.01 | 0.642, 1.008 | 3 × p0 of Fig. 6(e),(f) | yes |
| B-06 | zone edge 0.5 ER (7 kHz) above minima | 0.57 ER (8.3 kHz) | same Floquet run | no; corrected |
| D-06 | 2.2±2.2, 0.4±1.1 um | 2.24±2.15, 0.41±1.11 | quadrature on Fig. 6 values | yes |
| C-02, C-04 | 124.7, 110.9 kHz; pulse width 9 kHz | 124.7, 110.9; 8.9 | plane waves; 0.886/0.1 ms | yes |
| C-01, C-05 | 0.027 against 0.012; "108 to 130 kHz" | 0.027, 0.012; above half peak about 102–132 kHz | Fig. 4 colour values | first yes; range reworded |
| A-09, B-05, A-08 | 218 um, 0.79; 0.06 ħkL; 439 and 125 Hz | same | ħkL t/m; sqrt(ħmω/2); geometric means | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 39 exact, 1 (C-05) as words only because a page number splits it; read by hand, it is verbatim. The phrases quoted in the E-07 and B-06 additions were checked against the text.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the registry and blocks with no problems. Appendix A, the headline table, section 3 headings and group counts were updated for the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | p0 at 203 Hz sits at the 54 kHz minimum | yes | none | — |
| A-05 | The observed lifetime gain shows the loss is reduced | yes: the gain is not traced to the step | none | — |
| A-08 | The perpendicular trap and second stage are the stated design | yes: trap strength and depth also changed | none | — |
| B-02 | The text says a maximum is "noticeable" at 203 Hz | yes: profiles show at most a weak bump | none | — |
| B-03 | Sec. II says x confinement changes too | partly: Abstract and Conclusion still attribute to the lattice direction | none | — |
| B-06 | It is offered as one of two explanations and hedged | hedge noted, severity had not followed | severity lowered to Minor | Sec. III pp. 7–8 ("We propose two explanations"; distinguishing is "challenging"); Conclusion ("may be caused"). The conclusion is already tentative and stands with the momentum caveat |
| C-02 | The Conclusion says only that both bands are occupied | yes: the Abstract says "roughly equally" | none | — |
| D-06 | Overlap depends on d relative to widths, which differ in situ | no | answered in the D-06 block: no widths reported | — |
| E-02 | The split is weaker at 750 G and the trend holds | no: the Major rating did not test this | severity lowered to Minor | Fig. 7(b), 10 ms row and 800 G column; the conclusion that the split weakens and disappears rests on these and stands |
| E-04 | Images show the split gone at 800 G and fainter at 750 G by 10 ms | no: 10 ms values were left out | verdict changed to Supported | Fig. 7(b): 800 G column; 10 ms row (dips 0.48, 0.41, 0.26, none). The claim is an observation about the images; cause is judged under E-07 and E-08 |
| E-06 | At 800 G and 6 ms the field is reached only 0.3 ms before release (Sec. III) | partly | answered: the 5.3 ms ramp is itself time at high field; synthesis wording corrected | — |
| E-07 | "both clouds expand and imaged at the same field" (Sec. III, p. 11) | no | answered in the block and I-1: the Conclusion has the second cloud released at 650 G; return-ramp timing is not stated | — |
| E-08 | Abstract says "suggest"; Conclusion calls the mechanism open | yes | none: the Abstract names size alone, and neither passage considers expansion collisions | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 called progressive weakening not shown, omitting the 10 ms row | verdict Supported, no severity | group_E, synthesis, claims.json | E-04 | yes: Partially Supported (Major) to Supported |
| 2 | E-02 rated Major although the trend it feeds stands | Minor; moved to section 4 | same | E-02 | severity only |
| 3 | B-06 rated Major despite the paper's own hedge | Minor; moved to section 4 | group_B, synthesis, claims.json | B-06 | severity only |
| 4 | C-002 described as washout above 750 G on release from a lattice | the limit is from a pulsed standing-wave test; rewritten | ref_R1, group_E, synthesis, citations.json | E-07 | no |
| 5 | C-002 cited for momentum calibration and for effects during shaking | removed | group_A, group_E, 01, 05, citations.json | A-09, E-04, E-06 | no |
| 6 | C-001 cited for a view on trap dependence it does not give | removed | group_B, citations.json | B-01 | no |
| 7 | The paper's "same field" sentence about Fig. 8 was not addressed | added | group_E, synthesis | E-07 | no |
| 8 | Opacity of about 2 at 750 G not squared with the split seen there | caveat added | group_E, synthesis | E-07 | no |
| 9 | Zone-edge energy 0.5 ER | 0.57 ER (8 kHz) | group_B | B-06 | no |
| 10 | "holds for several ms"; "would lengthen"; "can ... remove" | narrowed to what is known | group_E, synthesis | E-06, E-07, A-08 | no |
| 11 | F-02 said the structure is lost at 800 G, which E-07 leaves open | "not seen in images released at 800 G" | group_F, synthesis | F-02 | no |
| 12 | C-05 range wording | above half peak about 102–132 kHz | group_C, synthesis | C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a removed attribution.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as arXiv versions; published versions were not opened.
