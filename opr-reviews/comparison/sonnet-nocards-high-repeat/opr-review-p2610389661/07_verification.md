# Verification log

Done in a fresh context: no. This run had no tool for sub-agents, so the whole method, including Phase 7, was run by one agent that had written the earlier phases. The check is therefore not independent of the earlier reasoning; automated checks (quotation matching, consistency parsing, `verify_citations.py`, `validate_review.py`) were used to reduce this.
Web access: yes

## 1. Sources

Sources whose result is error or could not open. All other sources in `citations.json` were opened at the access level recorded there and support what the review attributes to them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Ref. 16 as cited (Caron et al., PRB 85, 180405(R)); the DOI resolves to a Ba1-xKxFe2Se3 paper | metadata | could not open the cited work (record mismatch) | not applicable to the review: the error is in the paper's citation | Review states the mismatch (G-02), uses the source only as a bibliographic record, status unverified |
| C-018 | Ref. 18 as cited (PRB 92, 054520) | none | could not open (no record at Crossref or doi.org) | not applicable to the review | Review states it was not found (Phase 1, ref_18.md), nothing rests on it, status unverified |

Valid (opened and supporting what the review attributes): C-001 to C-016, C-019, C-020 (18 sources). Level reached: full text C-001 to C-004 (C-004 main text only); abstract C-005 to C-016, C-019, C-020 (the abstract was reached through the publisher page for C-005 and C-006 and through the OpenAlex record for the others).

Errors found in the review's own working and corrected during the run:

- A guessed DOI for the GALAXIES paper (ref. 42) was flagged by `verify_citations.py` as a mismatch; the right DOI (10.1107/S160057751402102X) was found and rechecked: matches.
- OpenAlex gave an open-access link for ref. 20 that pointed to an unrelated arXiv paper (on solid oxygen); it was discovered when the file was opened, not used, and the claim G-06 remained Cannot Evaluate on the abstract only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, Table S1 volumes | V = 521.58, 495.16, 450.99, 431.09, 414.29, 403.9 | 521.58, 495.16, 450.99, 431.09, 414.29, 403.9 | a x b x c at each pressure | yes (all six) |
| A-01, volume uncertainty at 0.3 GPa | a(13) cannot give V(3) | sigma_V about 0.77 A^3 | 521.58 x 0.013/8.787 | yes (inconsistent as stated) |
| A-01, ref. 9 and ref. 3 comparison | 0.3 GPa cell identical to 295 K values; 6 K values 0.5 to 0.7% smaller | a: 0.71%, b: 0.54%, c: 0.50% | (8.787 - 8.7248)/8.787 etc. | yes |
| A-02 | volume change 5.1% (0.3 to 1.5) and 8.9% (1.5 to 5.5) | 5.07% and 8.92% | (521.58 - 495.16)/521.58; (495.16 - 450.99)/495.16 | yes |
| B-04, neutron volumes (Table S2) | 493, 468 +/- 4, 447.8, 429.8 A^3 | 493.3 +/- 4.4; 468.3 +/- 3.7; 447.8; 429.8 | 8.652 x 10.886 x 5.238; 8.564 x 10.537 x 5.190; 8.4609 x 10.2587 x 5.1595; 8.3903 x 10.0105 x 5.1176; sigma_V from the relative errors in quadrature | yes |
| B-04, equivalent XRD-scale pressure | about 1.7, 3.9, 6.2 to 6.3, 9.5 to 10.2 GPa | 1.66, 3.93, 6.21, 10.19 (linear interpolation between the Table S1 volumes); 1.63, 3.71, 6.30, 9.50 (Birch-Murnaghan fit to Table S1) | interpolation and a three-parameter fit to the six Table S1 points | yes; offsets at 5.5 and 7.7 GPa of 1.6 and 1.4 to 1.5 GPa |
| D-05, midpoints | 6.5 +/- 1 and 9.0 +/- 0.8 GPa | 6.5 +/- 1.0; 9.0 +/- 0.8 | (5.5 + 7.5)/2, half-gap; (8.2 + 9.8)/2, half-gap | yes |
| D-03 | 3% drop at 7.5 GPa | 3.1% | 1 - 2.20/2.27 (values read from Fig. 4b) | yes |
| D-04 | 58% drop at 8.2 GPa | 57.9% | 1 - 0.67/1.59 (values read from Fig. 4b) | yes |
| D-06 | rho rises 0.015 to 0.02 mOhm cm (3.5 to 5.6%) | 0.0149 and 0.0203 mOhm cm; 3.5% and 5.6% | A x 1600 K^2 with A = 9.29e-6 and 1.27e-5; divided by rho0 = 0.421 and 0.363 | yes |
| D-06 | A in text equals Fig. S3 labels | 9.29e-6 and 1.27e-5 | text 9.3e-6 and 12.7e-6 | yes |
| C-02 to C-05, S/S0 | 0.93, 1.00, 0.60, 0.53, 0.30, 0.44, 0.24, 0.20, 0.14, 0.15 at 0, 1.8, 3.2, 5.3, 7.1, 9.4, 12, 14.1, 17.7, 20.1 GPa | same | pixel positions on the zoomed Fig. 3b: y = (453 - pixel)/(453 - 106); x checked against the legend pressures of Fig. 3a (all ten agree within one pixel of 15.15 px/GPa) | yes (read to about 0.03) |
| C-04 | mean 0.18 at 12 to 20.1 GPa | 0.18 | mean of 0.24, 0.20, 0.14, 0.15 | yes |
| C-05 | suppression 55 to 70% at 7.1 to 9.4 GPa | 70% (7.1) and 56% (9.4) | 1 - 0.30; 1 - 0.44 | yes |
| C-06 | local moment 1.2 muB at 7.1 GPa if S0 = 4 muB | 1.2 (and 1.76 at 9.4 GPa) | 0.30 x 4; 0.44 x 4 | yes |
| E-01, H-02 | ruby uncertainty 0.4 GPa at 8 GPa | 0.375 at 7.5 GPa; 0.41 at 8.2 GPa | 5% of the pressure | yes |

## 3. Quotations

All 46 claim texts were compared by script with the extracted text of the paper after normalizing whitespace: all match verbatim (one claim, D-06, had been typed with look-alike symbols and was replaced by the exact characters). Locations were checked by hand against the page images for Figs. 1 to 4 and S1 to S3 and Tables S1 and S2. Quotations from the paper inside the scrutiny and synthesis files were matched by script against the paper and the opened reference texts; the matches failed only for the author's own paraphrases and quotation marks around phrases of the review, which were reworded (G-02 and A-05). Quotations from abstracts reached through OpenAlex or the publisher page were copied from those pages.

## 4. Consistency

A script parsed the verdict, severity and confidence of every claim block in `03_scrutiny/`, the rows of Appendix A in `06_synthesis.md` and `claims.json`: no differences. The Phase 3 files, the synthesis table and `claims.json` were generated from the same data, so agreement is by construction. Headline status in `claims.json` and the registry agree after A-02 was set to non-headline (registry change made in Phase 3; the extraction list was updated).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-02, E-03 (Critical) | The overlap holds within the quoted pressure uncertainties, the samples come from one batch, and the Discussion calls the orbital picture an interpretation. | yes: E-02 shows the uncertainties omit a 1.5 GPa scale offset, the sample differences and the thin resistive evidence | none; the Critical verdict stands on separate samples and no same-sample measurement |
| D-03 (Critical) | The onset is defined at the maximum of rho(T), as is common, and the downturn is reproducible between runs. | partly: the review notes the criterion and the 3% size; reproducibility is not described in the paper | none; verdict stays Unsupported (see correction 9 for severity) |
| D-04 (Major) | The 58% drop at 22 K is too large for a normal-state crossover and DAC measurements with solid media seldom reach zero resistance (as in the reference work). | yes: the verdict is Partially Supported and records this | none |
| C-05 (Major) | The abstract states the total suppression across the range measured, not at the onset of superconductivity. | yes: the verdict states the narrow form | none |
| C-06 (Major) | The XES local moment does not change with temperature (stated for BaFe2Se3 by the same group), so 300 K versus 10 K is not a problem. | partly: added to the alternatives in this phase, noting it is not shown for BaFe2S3 | wording added in C-06; verdict unchanged |
| C-07 (Major) | FeS2 as the S = 0 reference and IAD are standard (their ref. 27). | yes | none |
| B-02, B-04 (Major) | The Pb gauge is in situ; the lattice-volume comparison mixes powder and single-crystal data from different temperatures and media. | yes: the review lists these as alternatives and states the 5.5 GPa cell has a large uncertainty | none |
| D-05, E-01 (Major) | Pressure scales differ between laboratories and media; the window is an explicit bracket. | yes | none |
| F-01, F-03 (Major) | The text hedges ('points to', 'most natural interpretation'); phase separation is excluded by the constancy of the moment. | yes: F-01 is Partially Supported; the constancy of a single-peak moment cannot give the ordered fraction | none |
| F-04 (Contradicted, Minor) | The 2.8 muB value could come from the Supplementary Notes of ref. 22. | partly: the Supplementary Notes of ref. 22 were not read; the main text gives 2.8 muB as the ambient value and 2.1 and 1.9 muB under pressure | caveat added in F-04; verdict unchanged, confidence kept High because the main text is explicit |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry marked A-02 as a headline claim although neither title nor abstract depends on it | A-02 set to non-headline; extraction headline item 6 replaced by the overlap claim | `02_claims_registry.md`, `00_extraction.md` | A-02 | no (severity of a partial verdict now Minor) |
| 2 | Phase 1 cross-reference to F-02 for the phase-separation point | changed to F-03 | `01_checklist_and_references.md` | none | no |
| 3 | A-04 literature cited "powder XRD at 300 K to 13 GPa" for ref. 9, but the text read gives no pressure range | reworded to "under pressure, also down to 10 K; range not stated" | `03_scrutiny/group_A.md` | A-04 | no |
| 4 | D-06 percent change given as 4 to 5%; recomputation gives 3.5 to 5.6% | corrected | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-06 | no |
| 5 | C-011 (Rueff 1999) recorded at full text although only the abstract and opening were read | access set to abstract | `citations.json` | C-07 | no |
| 6 | Lattice parameters at 0.3 GPa found identical to ref. 9's 295 K values; not noted before | note added to A-01, A-02 and the synthesis | `03_scrutiny/group_A.md`, `06_synthesis.md` | A-01, A-02 | no |
| 7 | Ordered-moment literature value "1.02 muB" attributed to Chi; Chi's own value is 1.04(3) | corrected | `03_scrutiny/group_B.md` | B-06 | no |
| 8 | Statement about "13 to 14 K at 11 to 11.5 GPa" for ref. 9 | reworded to "about 13 K at 11 GPa and Tc = 14 K" | `03_scrutiny/group_D.md` | D-04 | no |
| 9 | The validator reported that D-03 (headline, Unsupported) had severity Major. Re-judged on the merits, not to satisfy the validator: 7.5 GPa is the only superconducting pressure within the error of the order seen at 7.7 GPa, so if D-03 fails the nominal overlap of E-01 is at most marginal and the headline coexistence loses its last nominal support. Severity Critical is therefore correct under the rubric's rule, and was changed from Major | D-03 severity Major to Critical; synthesis Section 3.1 updated | `03_scrutiny/group_D.md`, `claims.json`, `06_synthesis.md` | D-03 | severity only (Major to Critical) |
| 10 | The validator reported that F-07 (flagged headline, Unsupported) had severity Major. Re-judged on the merits: F-07 is a downstream significance statement that rests on E-02 and F-01 and that neither the title nor the abstract depends on (the registry's own definition of headline); its failure changes no conclusion, so it is not a headline claim and its severity is Minor (rubric: a supporting detail changes if the claim fails). Verdict Unsupported unchanged | F-07 headline flag set to no, severity Major to Minor; synthesis moved it to Section 4 | `02_claims_registry.md`, `03_scrutiny/group_F.md`, `claims.json`, `06_synthesis.md` | F-07 | severity only (Major to Minor) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-017 and C-018 are used only to state that the cited record does not match or was not found).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (ref. 16 as cited; supports nothing, used to state a record mismatch in G-02) and C-018 (ref. 18; supports nothing). Sources reached at abstract level only (C-005 to C-016, C-019, C-020) carry statements in G-02 (C-016), G-06 (C-013), H-03 (C-009), C-07 (C-007), B-04 (C-010) and D-04 and D-05 (C-005); none of these underlies a Critical severity or a Contradicted verdict.
