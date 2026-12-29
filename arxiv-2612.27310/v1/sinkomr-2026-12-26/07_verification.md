# Verification log

Done in a fresh context: yes
Web access: yes (partial: arXiv copies, Crossref, OpenAlex and PubMed Central)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Elhamdi et al., Dalton Trans. 2023 [11] | abstract | error | unsupported | statement that it supports the whole prior-study description narrowed to "in part"; use against E-07 (687 nm) stands |
| C-006 | Popa et al. 2013 [45] | abstract | could not open (full text) | — | stays unverified; no verdict rests on it |
| C-007 to C-012, C-014, C-015 | references [42], [43], [44], [40], [22], [5], [27], [39] | metadata | could not open | — | stay unverified; reported as not judged |
| C-013 | Fang et al. 2002 [19] | abstract | could not open (full text) | — | stays unverified |

Valid: C-001, C-002, C-004, C-005 (4 sources), each re-read in this phase and matching its recorded quotation. The record lookup matched all 15 entries (for C-003 and C-013 the title was compared by hand, because of markup in the record). The search for open copies of the unverified sources was not repeated; Phase 4 had logged it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, x=0 refit 3.10–3.35 eV | 3.02–3.04 eV | 3.02 eV | least squares on blue pixels of Fig. 9, 11 points; slope 143 per eV | yes |
| D-05, drawn fit lines | 0.245 and 0.37 eV | 0.244 and 0.361 eV | Δ(hν)/Δ(ln α) on each curve's own axes: 0.170/0.695; 0.310/0.860 | yes, within ±0.01 |
| D-05, lines read on the other energy axis | 0.26 and 0.34 eV | 0.26 and 0.34 eV | 0.181/0.695; 0.291/0.860 | yes |
| B-05, ratio to nominal | 38, 39, 37 | 37.7, 39.1, 37.2 | 12.56/0.333; 13.03/0.333; 1.24/0.0333 | yes |
| B-05, Al/Zn | 1.35, 1.32 | 1.35, 1.32 | 50.22/37.22; 48.80/36.93 | yes |
| A-05, Ho mass fraction | 0.09 wt% | 0.090 wt% | 0.001 × 164.9/183.4 | yes |
| E-06, B | 650, 546, 501 cm⁻¹ | 650, 546, 501 | B = (2ν1² + ν2² − 3ν1ν2)/(15ν2 − 27ν1) with (18797, 25510), (18868, 24691), (18587, 23981) | yes |
| E-07, 2Eg | 722–734 nm; 688 nm = 14535 cm⁻¹ | 722–734; 14535 | 10⁷/13854 … 10⁷/13626; 10⁷/688 | yes |
| E-08, Cr with a Ho neighbour | 0.3 % | 0.3 % | 6 × 0.001/2 | yes |
| E-09, h | 1.3954, 1.3694 | 1.3954, 1.3694 | (918 − 649 or 654)/(918 × 0.21) | yes |
| A-06, sizes | 71 and 67 nm | 71.1 and 67.3 | intercept = 5.51e-3 − 2.14e-3 × 1.66 (x=0), 5.62e-3 − 2.14e-3 × 1.66 (x=0.001); 0.9 × 0.15406/intercept | yes |

Figure readings checked on page images: the inset legend of Fig. 10 (second), the Fig. 11 labels and curves, the single line in Fig. 13, the EDS spectra of Fig. 5.

## 3. Quotations

All 38 claim texts were matched against the paper's text: 37 exactly, 1 (C-01) as words only because of subscripts and line breaks; none missing. Quotations in the Critical and Major blocks were compared by hand with the layout text. One wording was misplaced: E-04 gave "distinct" as the abstract's word; it is the conclusion's (section 4). Corrected.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No verdict or confidence differed between blocks and the synthesis table. The one severity change (B-03) was applied to the block, the table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | XRD shows no Ho phase and EDS detects Ho | yes (A-05 internal evidence and alternatives) | none | — |
| B-03 | section 3.1 states the ZnO phase; "purity" means no foreign elements; no conclusion uses it | no | severity lowered, Major to Minor; verdict kept | section 3.1 and Table 1 (ZnO 4.76, 1.50 %); section 4 draws nothing from purity, so every conclusion stands once the sentence is corrected |
| B-05 | semi-quantitative EDS on which no conclusion rests | yes: it is the only composition check and the paper presents it as quantitative | none | — |
| D-01, D-02 | the stated windows (3.25 and 4 eV) isolate the host edge; 3.70 eV is near the literature gap | yes (D-02 literature and alternatives) | none | — |
| D-04 | n is close to 1/2 for both samples | yes: the test reuses the fitted gap | none | — |
| D-05 | the quoted values come from the fit output, not the drawn lines | yes (would settle it) | none | — |
| D-06, D-07 | a broad tail in doped samples indicates dopant disorder | yes: no undoped control | none | — |
| D-03 | the text offers only a suggestion | yes: neither difference it rests on is shown | none | — |
| E-03 | the text values are right and the figure labels wrong (390 nm in the earlier study) | partly | answered with evidence: the x=0.001 curve itself peaks near 417 nm | — |
| E-04 | the inset legend is a typing error | yes: the main x=0 curve shows the same structures | none | — |
| E-06 | the procedure (Eq. 9) is stated openly | yes: the inputs are inconsistent and C, α, ζ are assumed | none | — |
| E-07 | agreement is claimed only for the observed levels | yes: those levels set the parameters | none | — |
| E-08 | larger Ho3+ distorts neighbouring sites | yes: too few Cr ions neighbour Ho | none | — |
| E-09 | "delocalization" describes electron transfer in ionic bonding | yes (E-09 literature) | none | — |
| F-02 | two resonances are two kinds of centre | yes: none is assigned to a trap | none | — |
| F-03 | [43] reports similar lines | yes: amplitudes are uncalibrated | none | — |
| G-01 | the abstract only claims significance for applications | yes: no device-relevant property is measured | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 rated Major although the paper states the ZnO phase and no conclusion uses the purity sentence | Minor; moved from I-6 to the minor points | group_B.md, 06_synthesis.md, claims.json | B-03 | no (severity only) |
| 2 | "Blocked by" on claims that also fail for their own reasons | lines removed; dependencies remain in the registry | group_D.md, group_E.md | D-03, E-06, E-08 | no |
| 3 | "distinct" attributed to the abstract | attributed to the conclusion | group_E.md | E-04 | no |
| 4 | [11] said to support the whole prior-study description | narrowed to "in part" | ref_11.md, 06_synthesis.md, citations.json | none | no |
| 5 | E-03 did not answer the reply that the text values are right | sentence added | group_E.md, citations.json | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 to C-015 ([45], [42], [43], [44], [40], [22], [5], [19], [27], [39]). They underlie only the statements that these references could not be judged, and the remark in G-01 and I-5 that [22] concerns, by its title, another compound. No Contradicted verdict or Critical severity rests on them. The reference-list mismatches in Phase 1 were not all looked up again; [24] was confirmed against Crossref.
