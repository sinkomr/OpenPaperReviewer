# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the local source copies, but not the reasoning that produced them)
Web access: yes (nature.com, pmc.ncbi.nlm.nih.gov, arxiv.org and the Crossref API reachable; static-content.springer.com, journals.aps.org, pubs.acs.org and mdpi.com blocked by the network proxy)

## 1. Sources

`citations.json` was built from Appendix B of the synthesis and every C-0nn id in the phase files (17 sources). `verify_citations.py` on it: 17 records match on first author, year and (where the reference gives one) title; the first run hit HTTP 429 on C-013, and the retry matched. No correction or retraction notices.

The sources that Critical or Major findings and Contradicted verdicts rest on (C-001, C-002, C-003, C-004, C-008, C-009) were re-read from the full-text copies saved in Phase 4 (`refs/r18.txt`, `r26.txt`, `r9.txt`, `r32.txt`, `bench/d.txt`, `bench/b.txt`). Each recorded quotation was found verbatim, and each supports the statement the review attaches to it. Details:
- C-002 ([26]): the DFT sentence ("This n-type doping is independent of whether H+ goes in interstitially or into the vdW gaps, however, the H–Te moiety appears most stable within the vdW gap") and the Te 3d signature ("The upshift Δ = 1 eV in binding energy due to [Te–H]− moiety…") are in the main text. The calculation uses pristine Bi2Te3 slabs (Fig. 4 caption), so "bonding at regular sites without defects" is a fair description. The material is Bi2Te3, not MST, as the review already says.
- C-001 ([18]): the quotations on the FM→AFM switch, the hole-density reduction and its self-limiting nature are verbatim. The main text also says "hydrogen mainly binds to Mn on the vacant Sb sites (SbMn antisites)". The review used this in G-03 but not in the defence of G-01, G-09 and G-10, so it was added there (correction 2). An attempt in Phase 7 to read [18]'s supplementary XPS failed: the PMC copy (PMC11561300) returned a browser challenge, and the publisher's file host is blocked.
- C-003 ([9]): "Sb Mn is the most stable donor, while V Mn , V Sb , and Mn Sb are acceptors" and "Te- p orbitals dominate the variation of the density of states near the VBM" are verbatim.
- C-004 ([32]): the abstract quotation is verbatim.
- C-008 and C-009: no quotation was recorded in Phase 4. Supporting quotations were taken from the arXiv texts: the matrix-element, resolution and secondary-background passage (Damascelli, Sec. II.D), and the passages on surface photovoltage as a rigid time-dependent shift and on the excitation-density dependence (Boschini, Secs. VI and V).

No source has the result error. One source could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | supplementary information of [18] (part of C-001) | none (PMC challenge page; springer static host blocked) | could not open | — | the review already lists it as unread (Appendix C); no verdict rests on it; noted in G-09 and G-10 |

Valid: C-001, C-002, C-003, C-004, C-008, C-009 (6 sources, full text, confirmed). Record only, unverified as to content: C-005, C-006, C-007, C-010 to C-017 (11 sources). No Contradicted verdict or Critical severity rests on any of them.

## 2. Numbers

The numbers behind the Critical and Major findings and the Contradicted verdicts, plus five others (marked *):

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, Fig. 1g | +16 %, +14 %, −17 % | +16.3 %, +14.1 %, −17.3 % | 2.00/1.72, 1.78/1.56, 1.05/1.27; readings re-checked on `fig1g-3.png` (y: 97 px per 2 eV from EF; x: 82.5 px per unit) | yes |
| B-04/B-08, arrow energies | −0.7, −1.8, −8.8 eV | −0.72, −1.79, −8.7 eV | (y_arrow − y_EF)/97 px × 2 eV on the 400-dpi crop | yes (−8.8 ± 0.2 holds) |
| B-10, Fig. 4a (FM) | "≈0.2 (10–15 %)" | ≈0.2 absolute; +12 % at −2.0 eV, +25 % at −0.33 eV, +34 % at −0.2 eV | pixel trace of `fig4-6.png` (3.0 at y = 103, 0.0 at y = 467 display px): 1.81→2.03, 0.75→0.94, 0.51→0.68 | **no**: the relative change near V2 is ≈25 %; corrected (correction 1) |
| B-10, Fig. 4b (AFM) | V1 1.20 vs 1.02, V2 1.20 vs 1.05 | +18 %, +14 % | ratio | yes |
| E-01, Fig. 3 | E2/E1 0.62 → 0.61 | 0.615 → 0.606 | 40/65, 20/33 (legend colours reversed relative to the brackets, as the review notes; readings checked on `fig3-5.png`) | yes |
| E-01, Fig. 4c | ≈1/3 decrease | 0.33 | (45 − 30)/45 | yes |
| E-02 | ×3.2 (Fig. 3), E2/E1 ×2.7, ×2.5 (Fig. 4d) | ×3.25, ×2.75, ×2.5 | 130/40; (130/65)/(40/55); 150/60 | yes |
| D-09 | +0.25 ± 0.12, +0.70 ± 0.21, +0.40 ± 0.05 ps; +11 %, +29 %, +70 % | 0.25 ± 0.117, 0.70 ± 0.206, 0.40 ± 0.054; 10.6 %, 29.2 %, 70.2 % | differences of the printed fits, quadrature sums of their errors | yes |
| D-07 | 67 meV vs "100 meV" | 67 meV | 0.554 − 0.487 eV | yes |
| C-03 / I-5 estimate | 0.157 eV; 22 (45) meV; 5–75 meV range | 0.157 eV; 21.7 (45.3) meV; 4.9–75 meV | E = 3.81 eV Å² (3π²p)^(2/3)/(m*/m0): p = 10⁻⁴ Å⁻³ gives 0.0786/0.5 = 0.157 eV; ΔE = E(1 − 0.8^(2/3)) = 0.138 E; extremes 0.0786 × 0.3^(2/3)/1.0 × 0.138 and 0.0786 × 3^(2/3)/0.3 × 0.138 | yes |
| *F-10 kinetic energies | ≈270–320 eV; ≈50–60 eV | 273, 317; 50, 58 eV | 850 − 572 − 4.5; 850 − 528 − 4.5; 95 − 40 − 4.5; 95 − 32 − 4.5 | yes |
| *F-01/F-08 Sb 3d component spacing | 1.2 eV | ≈1.2 eV | Fig. 5c peaks 1 and 2 at ≈528.9 and ≈530.1 eV | yes |
| *F-07 Te 3d shoulder | ≈+1 eV | ≈+1 eV | Fig. 5b as-grown shoulder at ≈573.2 eV against the main 3d5/2 line at ≈572.2 eV | yes |
| *F-10 Sb 4d spin-orbit splitting | 1.3 eV | ≈1.3 eV | Fig. 5d, ≈33.9 − 32.6 eV | yes |
| *A-01 dose ratio | twofold | 2.02 | 93 h/46 h | yes |

## 3. Quotations

All 61 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 54 exact, 1 on words only (G-01: the "H+" superscripts), and 6 not found (A-03, B-02, E-03, F-09, G-03, G-10). All seven were checked by hand against the text and the PDF, and all are verbatim. They differ from the extraction only where the extraction joins words at line breaks ("ptype", "stoichiometrydependent", "Sb-TeMn") or sets symbols differently. The quotations in the Critical and Major blocks were also checked by hand ("slightly broader", "only at negatively-charged sites", "we showed", "our results reveal", the Fig. 5 caption). Other quotations inside the blocks were not matched mechanically.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`, before and after the corrections: 0 problems. Appendix A was compared mechanically with `claims.json` (tier, verdict, severity, confidence) for all 61 rows, and none differs. The group-summary counts agree with the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-09 (Critical) | [18] reports from XPS in MST that hydrogen "mainly binds to Mn on the vacant Sb sites", an acceptor in [9], and that it lowers the hole density; the conclusion only restates that picture | no, not explicitly (only in G-03) | answered with evidence: it is [18]'s result, from supplementary data not reproduced here; this paper's spectra do not test it, show no chemical-potential shift (C-01), and assign their one defect feature to a donor (F-09). "We showed" does not stand, and the paper's evidence supports no narrower form of a defect-compensation claim. Severity re-rated on the rubric: Critical kept | — |
| G-10 (Critical) | the same: [18] proposes Mn-on-Sb binding and Mn–H–Te moieties from XPS and DFT; the three spectroscopies all change | in part (F-07, E-04, B-06) | answered with evidence: none of the cited spectral changes is site-resolved, and the Te 3d change is not the Te–H signature of the cited [26] (F-07); "our results reveal" claims what [18] proposed. Critical kept | — |
| G-01 (Contradicted, Major) | [26] is Bi2Te3, not MST; in MST, [18] finds binding at defect sites | no | answered with evidence: [18] supports a preference for defect sites, not the "only"; [26]'s DFT for pristine Bi2Te3 shows stable H–Te bonding without defects, and the paper itself calls H amphoteric (p. 4). Verdict and severity kept; block updated | — |
| F-07 (Contradicted, Major) | [26] is cited for Te electronegativity, not for its XPS signature; in MST, passivated under-coordinated Te could lose a high-BE shoulder instead | in part ("the material differs") | none: the paper presents its Te 3d change as consistent with [18, 26], and the cited XPS signature of Te–H is a component that appears, not one that disappears; [18]'s MST XPS (supplementary) could not be opened. Medium confidence kept | — |
| F-01 (headline, Major) | the raw core-level spectra show clear changes | yes, F-01 block | none | — |
| B-04, B-10 (headline, Major) | the raw spectra and difference curves are shown; the changes are visible by eye | yes (Topic 3) | none; B-10 number corrected (≈10–25 %) | — |
| B-06, B-08 (Major) | resPES places Mn 3d weight at two of the three arrowed energies | yes, B-08 block | none | — |
| D-13 (headline, Major) | the absolute changes are small, and the paper defines its "band gap" as E2 − E1 (p. 4) | yes (I-5 grants the absolute size) | none: the as-grown fluence is not stated, and the 29–70 % relative changes in decay time stand; as a headline Partially Supported claim it is Major under the rubric's headline rule | — |
| E-01, E-03, E-04, G-11 (Major) | Fig. 4c is normalized to E1 and shows a conduction-band-specific drop | yes, E-01 block (Fig. 3 shows E1 and E2 halving together) | none | — |
| G-04, G-05, G-07, G-08, G-13 (Major) | the abstract says "indicate", and [18] supplies the magnetic and reversibility evidence | yes, in their blocks | none | — |

No finding's verdict or severity was lowered. The blocks for G-01, G-09 and G-10, and I-1 of the synthesis, now state the authors' strongest reply ([18]) and the answer to it.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | FM Fig. 4a difference given as "10–15 %"; at V2 it is ≈25 % (0.75 → 0.95 at −0.35 eV) | stated as ≈10–12 % near V1 and ≈25 % at V2; ranges in the synthesis and methods changed from ≈10–20 % to ≈10–25 % | 03_scrutiny/group_B.md (B-10), 00_extraction.md, 05_methods.md, 06_synthesis.md (Secs. 1, 2, I-3) | B-10, B-04 (synthesis range) | no |
| 2 | The defence of the mechanism findings left out [18]'s main-text statement that hydrogen "mainly binds to Mn on the vacant Sb sites" (an acceptor in [9]), the authors' strongest reply; I-1 said the premise was contradicted by "the cited work" without that qualification | reply and answer added to G-01, G-09 and G-10 (C-001 and C-003 added to their bases); I-1 retitled ("acceptor-only premise") and now states [18]'s support and why it does not rescue "we showed"/"our results reveal"; notation caveat for SbMn added; Sec. 6 entry for [18] updated | 03_scrutiny/group_G.md, 06_synthesis.md, claims.json (rebuilt), citations.json | G-01, G-09, G-10 | no |
| 3 | C-008 and C-009 had no recorded quotation or URL | quotations from the arXiv full texts and URLs recorded | citations.json | B-02, B-04, B-05, B-10, D-05, D-08, D-09, D-12, D-13, E-01, E-02, E-04, G-11 | no |

Final sweep: after the corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error), and no remaining "10–20 %" or "10–15 %" figure for the valence-band change.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-005 ([10]) and C-007 ([11]): the antisite concentrations (A-04, Cannot Evaluate) and the antisite attribution of the gap difference (D-08, Unsupported on the paper's own evidence).
- C-006 ([35]): the gap comparison (D-06, Cannot Evaluate).
- C-010, C-011, C-013: the benchmarks for XPS referencing, the Shirley background and hydrogen identification (Topics 2 and 5, checklist items P-26, P-27, P-29), used as standard practice only.
- C-012: the mean-free-path part of F-10 (Minor).
- C-014, C-015: the conduction-band part of B-11 (Minor).
- C-016, C-017: the Mn 2p component assignment (F-03, Minor).
- The supplementary information of [18] (C-001), which holds its XPS evidence for the hydrogen sites in MST.
