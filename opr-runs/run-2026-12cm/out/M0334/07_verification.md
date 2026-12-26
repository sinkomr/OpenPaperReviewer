# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error, and every source the review relies on could be opened at the level recorded.

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-012 (8 sources). Removed: C-003 (Klotz et al. 2009), mentioned in the draft limits but never used.

- Records: `verify_citations.py` gave 8 matches. It reports the known correction notice on C-008; its text was not opened.
- Reopened in this phase: C-001 (saved full text), C-002 and C-004 (abstracts, OpenAlex), C-005 and C-008 (saved preprint text), C-006 and C-007 (abstracts). C-002, on which the Contradicted verdict and Major severity of A-02 rest, states broadening first detected at about 0.9 GPa in silicone oils.
- C-012: recorded in the draft as unverified. The preprint arXiv:cond-mat/0305412v1 was opened and states the Ioffe–Regel condition used in D-09. The published version was not opened.
- The paper's background references appear in Phase 1 only, as record checks. No statement of the review rests on them, and they have no entry in the citations table. Rechecked here: the record for Ref. [17] (Faggin and Hines) is doi:10.1063/1.1804987 and matches; the Phase 1 record given for Ref. [5] (doi:10.1039/d1nr06899g) resolves.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-07 | 135 meV; 86 meV at 1 GPa | 135; 86 | 1239.84/526 − 1239.84/558; 1239.84/526 − 1239.84/546 | yes |
| I-4, C-01 | −62 line; −93 and −45 to −47 slopes; residuals +20, −32, +29; rms 19 to 8 meV | −62.2; −93, −45 to −47; +14 to +22, −32, +29; 18.6 to 7.8 | fits to 18 points read from Fig. 2b | yes |
| C-08, I-6 | STE/FE 0.51; 0.13–0.31; 0.08 | same | read again from Fig. 3 | yes |
| B-11 | 0.25 eV; ratio 1.3 | 0.248; 1.29 | 1239.84/527 − 1239.84/589; 0.320/0.248 | yes |
| B-02 | 11.1; 4.9 and 12.5 | 11.1; 5.0 and 12.1 | third-order Birch–Murnaghan fit to V/V0 read from Fig. 1, 0–6.5 GPa | yes, within errors |
| D-04 | 2.1 | 2.15 | ln(119/87)/ln(0.908/0.785) | yes |
| D-06 | Z* down by 1.6 | 1.57 | (0.47 × 0.86)^(-1/2) | yes |
| D-08 | rise 0.03–0.05 (vacuum, σ1 = 3); 0.02–0.035 and 0.06–0.09 (diamond, 5 and 10) | 0.029–0.054; 0.019–0.035; 0.057–0.09 | Fresnel, ε∞ = 3.6, 70 and 100 cm−1 | yes |
| D-09 | 232 Ω−1 cm−1 | 232 | 3.874×10⁻⁵ S / 1.672×10⁻⁹ m | yes |

Figure values behind the Critical and Major findings (Figs. 1, 2b and 3) were looked at again on 300 dpi renders.

## 3. Quotations

All 45 claim texts were matched against the paper's text: 40 exactly, 5 not found by the script (B-03, B-06, B-10, C-02, D-06). Each of the 5 was compared by hand and is verbatim; the misses come from column or page breaks, hyphenation and symbols.

## 4. Consistency

The scrutiny blocks, the synthesis table and `claims.json` (built by `build_claims.py`) agree after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Critical) | Sec. II reports the broadening directly: it forced manual peak picking, and the c error bars are said to exclude it | yes: a report is not a width, frame or line cut | none | — |
| C-07 (Critical) | The STE is weaker after 7.3 GPa than after any other cycle (0.08 against at least 0.13), and 558 nm is above the roughly 547 nm expected at 1 GPa | yes: the others span 0.13–0.51; the residual pressure is only "∼1 GPa" and the Fig. 2b bars are about ±10 nm | none | — |
| E-03 (Critical) | Offered as an attribution with tests proposed; the a, b step is real | yes: the step does not measure stacking order | confidence High to Medium (a judgement experts might weigh differently) | — |
| E-04 (Critical) | Sec. IV states that disorder accounts at most for the last stage and that the link is a coincidence in pressure; Sec. V calls it a hypothesis | partly: those caveats concern causality and extent, not the unshown disorder, and the abstract omits them | confidence High to Medium | — |
| A-02 (Major) | Sec. II says the two media differ in hydrostaticity; Liu et al. used the same oil | yes: neither shows the stress on this sample, and Sec. V still says hydrostatic pressure | none | — |
| B-07 (Major) | a and b could be refined to 10 GPa, so their reflections stayed usable | yes: refinement is not a width | none | — |
| B-10 (was Major) | The paper leaves the discrepancy open and no conclusion uses this sentence | no | severity lowered to Minor | Sec. IV, "the present data do not allow us to establish this"; the abstract and Sec. V do not use the bulk modulus, so every conclusion stands |
| C-01 (Major) | The residuals are within the plotted error bars | partly: the departure is smooth and the slope halves | confidence High to Medium | — |
| C-04 (was Major) | The paper says it did not quantify the intensity, and limits the role of disorder accordingly | no | severity lowered to Minor | Sec. III.B (no absolute scale) and Sec. IV (first caveat); no conclusion needs the absence of a step, and a step would not count against the paper's quenching claim |
| C-05 (Major) | Fig. 2a shows the FE ridge vanishing above about 6.8 GPa | partly | text of the block and I-5 now credit the map; verdict and severity kept, since the map is uncalibrated | — |
| C-08 (was Contradicted, Major) | Fig. 3 does show the STE failing to recover, as the sentence says | no | verdict changed to Partially Supported; Major kept, as the onset bracket has to be narrowed | — |
| C-09 (Major) | The FE recovers to 6 GPa and not after 7.3 GPa | yes: the upper point is at about 1 GPa | none | — |
| D-14 (was Major) | Offered beside an alignment caveat; no conclusion rests on it | no | severity lowered to Minor | Sec. V uses the infrared data to exclude a metallic transition, not to show the window is intrinsic; the XRD step (Fig. 1) stands on its own |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 marked Contradicted, although Fig. 3 agrees with the sentence that the STE fails to recover | Partially Supported; confidence Medium | group_C, synthesis | C-08 | yes |
| 2 | B-11 marked Contradicted, although the Fig. 2b error bars cover the difference and a smaller shift holds | Partially Supported; confidence Medium | group_B, synthesis | B-11 | yes |
| 3 | D-07 marked Contradicted, although the averaged statement in the same sentence holds | Partially Supported | group_D, synthesis | D-07 | yes |
| 4 | B-10, C-04 and D-14 rated Major although every conclusion stands | Minor; I-7 removed and I-3 and I-5 retitled | group_B, C, D, synthesis | B-10, C-04, D-14 | no |
| 5 | Confidence higher than the basis allows | Medium for C-01, D-12, E-03, E-04 | group_C, D, E, synthesis | same | no |
| 6 | Blocked-by entries for claims that fail on their own grounds; C-05 listed as depending on C-04 | removed | group_C, D, registry | C-05, C-08, D-13, D-14 | no |
| 7 | I-5 and the summary underplayed what Fig. 2a shows, and C-04 did not say which point of the curve it concerns | reworded | group_C, synthesis | C-04, C-05 | no |
| 8 | C-012 left unverified though an open preprint exists; Klotz mention with no use | C-012 confirmed; Klotz mention dropped | synthesis, group_D, citations | D-09 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-004, C-006 and C-007 were read as abstracts only; C-008 and C-012 as preprints.
