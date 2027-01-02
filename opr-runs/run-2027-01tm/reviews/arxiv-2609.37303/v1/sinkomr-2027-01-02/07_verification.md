# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No cited source was found in error and none was unreachable at the level recorded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-012 (12 sources). All 12 records match by DOI. Quotations or abstracts were checked again against the downloaded copies (C-002 to C-006), Europe PMC (C-001) and OpenAlex abstracts (C-007 to C-012).

C-012 (Zhang et al. 2011) was cited in the C-07 block without an entry in the citations table or a recorded quotation. Its abstract was opened in this phase, supports the statement, and the entry was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | R ≈ 2.2 μm; 9–90× thickness | 2.20 μm; 9–88× | 0.0276·128·20^1.67/(53^0.889·7.0) | yes (formula itself recalled) |
| C-05, I-2 | transmission 0.038, 6.6×10⁻⁸, 1×10⁻¹⁴; 6×10⁻⁵ at k = 1 | 0.038, 6.8×10⁻⁸, 1.0×10⁻¹⁴, 5.7×10⁻⁵ | exp(−2·4πk·d/633) | yes |
| D-01, B-01 | cations 24.9–35.7 at.% | 24.9–35.7 | Bi+Sb per column of Table S1 | yes |
| D-05 | Te/Se 4.95, 9.17, 7.52, 4.57, 5.17, 3.97; 4.12 at 73 nm | same | Te/Se per column | yes |
| D-03 | R² 0.91, 2.16 at 246 nm, slope 0.0107 /nm | 0.907, 2.16, 0.0107 | unweighted least squares | yes |
| D-04 | unweighted R² 0.25, 0.58, 0.64 | 0.25, 0.58, 0.64 | unweighted least squares | yes |
| D-04 | labels "do not follow from the tabulated data" (verdict Contradicted) | weighted fits to plotted values: Bi/Sb 0.95–0.99, thin Te/Se 0.995–0.999; thick Te/Se without 73 nm 0.75–0.76 | weights 1/σ², σ read from Fig. 5c, floored at 0.05, 0.1, 0.2 | no: verdict changed |
| B-03 | mean 1.76 μm | 1.756 μm (n = 243) | Σcounts·bin centre / n | yes |
| A-02 | Bi/Sb 0.86, Te/Se 1.11 | 0.86, 1.11 | from Fig. S2b values | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text by `build_claims.py`: 31 exactly. D-04 (figure labels joined by ellipses) and B-04 (a hyphenated line break) were checked by hand and are verbatim. The short quoted phrases in the blocks of the Critical and Major findings were found in the paper.

## 4. Consistency

Before the corrections no claim differed between its block and the synthesis table that the checks showed. `claims.json` was then built from the registry and blocks with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The paper says EDS on the thinnest platelets is more uncertain | no | answered with evidence: the caveat covers Bi, not substrate, formula or thicker platelets | — |
| D-02 | Te/Se falls from about 9 to 1; dilution by substrate cannot change that ratio | no | answered with evidence; confidence lowered to Medium | — |
| D-03 | The Bi/Sb rise is in the table | yes, inherits D-01 | none | — |
| D-04 | The fits are weighted by the plotted error bars | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Fig. 5c, error bars on the points: weighted fits reproduce both 0.99 labels. The figure–table conflict is carried by D-05 |
| D-05 | Even the table gives two regimes with very different slopes | no | verdict lowered (Contradicted to Partially Supported); severity kept Major | Table S1, 32.5–246 nm: Te/Se 9.17 to 3.97 below 49 nm, then slow decline |
| C-04 | The MoS2 G band is present and sharp in platelet spectra | no (synthesis said the strong band was missing) | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major) | Fig. S3, 32.5 and 54.5 nm; Fig. 5b: some MoS2 signal is collected. C, D, F remain unassigned; Fig. S1f added as a counter-indication |
| C-05 | G is also fitted at 143 and 180 nm, so the substrate is seen through thick platelets | no | answered with evidence (optical estimate; Fig. S1f) | — |
| E-01 | Worded "suggests" | yes: correlation rests on unreliable quantities | confidence lowered to Medium; verdict kept | — |
| E-02 | Offered as tentative and plausible | partly | severity lowered (Major to Minor) | Abstract ("tentatively attributed") and Sec. 3, p. 12 ("A plausible primary driver"): read as a hypothesis, no other conclusion changes |
| E-05 | The disorder features are the split E2g, not the substrate bands | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Sec. 3, p. 9 (two components linked to anion disorder) and p. 12: disorder is compatible with the data and no other conclusion rests on "pronounced" |
| B-01 | Facets and tetradymite Raman bands identify the phase | yes | none | — |
| F-02 | "Baseline" is a modest word | yes: no structural or validated compositional data | none | — |
| C-07 | A21g has the widest range | yes: no sensitivity measure, largest errors | none | — |
| C-08 | The fitted values do fall up to 49 nm | yes: rests on two points of a weak shoulder | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | R² labels called contradicted without testing weighted fits | Block rewritten | group_D, synthesis, methods | D-04 | yes |
| 2 | Te/Se two-regime claim called contradicted although the table keeps two slopes | Narrower form stated; blocked-by D-01 added | group_D, synthesis | D-05 | yes |
| 3 | Synthesis said the strong MoS2 band was missing where weak ones are claimed; it is dominant in two spectra and present in others; Fig. S1f not used | C-04 re-judged; I-2 and I-3 rewritten; summary and headline table updated | group_C, synthesis, ref_33 | C-04, C-05 | yes (C-04) |
| 4 | E-05 called contradicted although p. 9 ties the split E2g to disorder | Block rewritten | group_E, synthesis, methods, citations | E-05 | yes |
| 5 | E-02 rated Major for a tentative explanation | Severity Minor | group_E, synthesis | E-02 | no |
| 6 | D-02 and E-01 confidence; Te/Se dilution point unanswered | Answer added; confidence Medium | group_D, group_E, synthesis | D-02, E-01 | no |
| 7 | Glass stated to contribute to EDS regardless of the unstated MoS2 thickness; paper's own EDS caveat not mentioned | Both stated | group_D, synthesis | D-01 | no |
| 8 | [31] cited without a table entry | C-012 added | group_C, citations, synthesis | C-07 | no |
| 9 | Awkward reference-record sentence | Rewritten | synthesis | — | no |
| 10 | Citation-verification line said partial although every table entry is confirmed | Set to all | synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all (every source in the citations table was opened, some only as abstracts).
Sources still unverified and the statements that rest on them: none in the citations table; C-007 to C-012 were read as abstracts only. Statements the paper takes from [37], [47] and [22] about sublimation, volatility and Se-induced shifts could not be checked from their abstracts (E-02, E-04). References [23], [24], [29] and [32] were checked as records only, which limits C-01, E-04 and A-03.
