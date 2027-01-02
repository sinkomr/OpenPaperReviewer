# Verification log

Done in a fresh context: yes (a separate agent that had the review files and the phase files, not the reasoning that produced them)
Web access: yes (arXiv text already downloaded in this run; OpenAlex and the record lookup queried in Phase 7)

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014 (13 sources). All 13 records match the registry lookup (`verify_citations.py`). The 12 full-text quotations were found mechanically in the arXiv text; the C-014 abstract was fetched again from OpenAlex and contains its quotation. The sources behind Major findings (C-001, C-002, C-003, C-004, C-012, C-014) were opened and the relevant passages reread.

The paper's refs. [31] and [44] appear by number in the review but no statement of the review rests on their content, so they have no entry.

Descriptions of sources corrected (the citations themselves stand): C-002's threshold near 75 kV/cm is for the long-lived transmission change, and its ionic Raman route is a proposal; refs. [10] and [13] had a citation verdict of Contradicts for a use the paper does not make of them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1: static/phonon field ratio | 0.027; intensity 7e-4 | 0.027 and 7.5e-4 for equal linewidths; 0.014 and 1.9e-4 if the 2Omega line is twice as broad | I = \|s + p cos wt\|^2: A1 = 2sp, A2 = p^2/2, s/p = A1/(4 A2) = (0.35/3.2)/4; with A2 peak height halved, (0.35/3.2)/8 | Arithmetic yes; the assumption was too strong. Restated as a range, with the phase caveat |
| E-02: residual Raman exponent | 0.7, 0.4 | 0.7, 0.4 | 2.8 - 2.1; 2.5 - 2.1 | yes |
| A-03: implied ZnTe value times optical factors | about 11 pm/V | 11.2 | 0.5 x sqrt(500) | yes |
| A-03, G-07: amplitude ratio bound | 0.045 | 0.0447 | 1/sqrt(500) | yes |
| C-04: measured IR(Omega)/IR(2Omega) | 0.11 | 0.113 | 0.21/(2 x 0.93) | yes |
| C-04: simulated ratio | 0.31 | 0.307 from the stated readings (plot not reread) | 0.23/0.75 | yes |
| F-01: hidden c-axis ratio | up to about 0.2 | 0.12-0.24 | (0.1 to 0.2)/0.85 | yes |

Normal-incidence symmetry argument (C-02, G-02): checked. In Cmcm the mirrors normal to a and to c both contain b, so the ideal (010) surface is mm2 with its twofold axis along b. A rank-3 component with all indices in {a, c} has an odd number of either a or c, and one of the two mirrors forbids it. The argument holds for an ideal termination at normal incidence; it does not cover a surface layer that has lost the mirror normal to a.

Fig. 3 and Fig. 4e were looked at again; the readings behind E-01 to E-03 and G-03 stand.

## 3. Quotations

All 37 claim texts were matched against the raw paper text: 33 exact, 1 as words only (A-03), 3 not found (C-01, C-04, E-01). Those three and A-03 were checked by hand: hyphenation, line breaks and the exponent account for the differences, and all four are verbatim at their stated locations. None belongs to a Critical or Major finding.

## 4. Consistency

After the corrections, verdict, severity, confidence and summary of all 37 claims agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json`. No difference was found beyond those introduced and then propagated by this phase.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The measurement is at normal incidence, where an ideal (010) surface emits no in-plane SH; only a-axis drive shows the effect | partly; the review wrongly said the incidence angle was not stated | answered with evidence; Major kept (headline; a distorted surface layer, stray light and depth remain untested) | p. 4 states normal incidence; it removes one alternative only |
| E-02 | The exponents are "approximately" 3 and have no uncertainties, so the remainder may be 1 | no | reply added; verdict and Major kept, confidence High to Medium | — |
| E-03 | "Typically" is a general statement; ionic Raman in ZrTe5 is only proposed; bismuth is another material, and the Raman-related peaks appear below its threshold with no onset | no | verdict lowered, Contradicted to Unsupported; confidence High to Medium; Major kept | p. 3, Fig. 3b (signal below 200 kV/cm, no threshold) and p. 4 ("typically"): the sources do not show the statement false for these crystals, but no field scale is given, so the exclusion stays unshown |
| E-04 | Second-order drives give a quadratic law, and the residual exponent is far below 2 | no | reply added and answered: holds only without saturation; a carrier-mediated drive is quasi-linear [C-012]. Verdict and Major kept, confidence High to Medium | — |
| F-02 | The a/c contrast and Fig. 4 fits pick out a; the cited reports are on other samples and by transport | yes, in F-02 | answered with evidence: ref. [20] also has x-ray data, including a Tp = 140 K crystal; Major kept | — |
| F-03 | No c-axis fundamental is seen at comparable field | yes, F-01 | none; a non-detection without a limit | — |
| G-02 | The claim says only "favor", and normal incidence excludes a generic surface | partly | reply added; Major kept (headline; nothing discriminates bulk from a distorted surface layer) | p. 4 supports disfavouring an ideal surface, not favouring the bulk over a surface layer |
| G-03 | The 275 K peak is visible and the 300 K feature sits at the same frequency | yes, G-03 | none; Major follows from the headline rule | — |
| H-03 | The paper cites refs. [20-22] and claims a structural, not transport, observation | yes, H-02 and H-03 | none; ref. [20] already reports a structural (x-ray) observation | — |
| H-05 | Normal incidence, a/c contrast and field scaling together point to the bulk | partly | reply added; Major kept (depth and stray light untested) | — |
| H-02 (was Major) | "These measurements" are the transport probes named in the sentence before; that is true of them | no | verdict lowered, Contradicted to Partially Supported; severity lowered, Major to Minor | p. 5, "transport evidence ... magnetochiral anisotropy, Rashbarelated signatures, and the nonlinear Hall effect [20-22]". The sentence is correct for those; the missing x-ray result needs a correction, and its consequences are already carried by H-03, F-02 and F-03 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the TFISH incidence angle was not stated; p. 4 states normal incidence | Removed the statement and the off-normal alternative; restated the surface alternatives | 00, 03 (C, G, H), 05, 06 | C-02, G-02, H-05 | no |
| 2 | E-03 Contradicted rested on a proposed route in other crystals and a threshold in another material | Unsupported; title, reasoning and summary rewritten | 03 E, 04 (10, 45), 05, 06, claims.json | E-03 | yes |
| 3 | H-02 judged a sentence about transport measurements as Contradicted | Partially Supported, Minor | 03 H, 04 (20), 06, claims.json | H-02 | yes |
| 4 | Static-field estimate assumed equal linewidths and zero relative phase | Range 1e-4 to 1e-3, assumptions stated | 03 C, 05, 06 | C-02 | no |
| 5 | Quasi-linear law above threshold in ref. [45], and the exponent argument against quadratic drives, were missing | Added; also C-002's 1.2 THz emission, a point partly in the authors' favour | 03 E, 06, citations.json | E-04 | no |
| 6 | The Bi2Se3 comparison omitted its 30 degree incidence and C3v surface | Added | 03 C, 06, citations.json | C-02 | no |
| 7 | Ref. [20]: transport polar axis and x-ray distortion not distinguished; Tp = 140 K result and the retained mirror normal to a not noted | Added | 03 F, 04 (20), 06, citations.json | F-02, F-03 | no |
| 8 | Refs. [10] and [13] given citation verdicts for uses the paper does not make | Corrected to the paper's actual use | 04 (10, 13) | none | no |
| 9 | Missed citation-form slip: ref. [49] (tunneling) cited as photoemission | Added as cosmetic | 03 G, 06 | G-01 | no |
| 10 | E-02, E-04 confidence High for judgements experts could weigh differently | Medium | 03 E, 06, claims.json | E-02, E-04 | no (confidence) |

Final sweep: after corrections, a search of every phase file found no source marked as an error and no remaining statement that the incidence angle is not stated.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-014 was read as an abstract only. Sources read as arXiv versions, not the published ones.
