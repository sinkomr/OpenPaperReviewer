# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Valid: C-001 to C-015 (15 sources). All DOI records match by first author and year, and volume and page or article number agree with Crossref (titles that the script could not match because of markup were compared by hand). C-003 was checked against its Science record. Quotations were matched in the source texts; C-014 spans a page break and was checked by eye. C-003's quotation was replaced with one that states the T² dependence in oxygen-deficient SrTiO3. C-015 (ref. [60]) was added. Ref. [58] could not be opened; the review relies on no statement from it, so it has no citations entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-1 | sheet resistance 0.020 Ω | 0.0205 Ω | 27e-9 Ω·cm / 13.2e-7 cm | yes |
| B-06, I-1 | substrate 1.0e-3 Ω·cm | 1.02e-3 (n=1e18, μ=6000 gives 1.04e-3) | 0.0205 Ω × 0.05 cm | yes |
| B-06, I-1 | μ about 10 m²/Vs | 9.6 | 1/(2.4e27 × 1.602e-19 × 2.7e-10) | yes |
| B-06, I-1 | l about 24 μm; 1.3 μm | 24 μm; 1.25 μm | ħkFμ/e, kF=3.8e9 | yes |
| B-06 summary | about a thousand thicknesses | about 1800 | 24 μm / 13.2 nm | reworded "more than a thousand" |
| B-06, I-1 | ρ(300 K) 3.4 to 217 "nearly one composition" | 217 is the δ = 0 film | Figs. 2(a), S1(a), S3(a) | no; corrected |
| C-08 | cyclotron radius 45 nm | 45 nm | ħkF/(eB), 56 T | yes |
| D-05 | 0.57 μΩ·cm at 30 K | 0.572 | 1/[1.602e-19 × (1.95e21×4900 + 0.43e21×3150)] | yes |
| D-05 | 0.94 at 40 K; 7.2 at 100 K | 0.94; about 6.7-7.2 (reading) | same, Fig. 4(b) values | yes |
| D-05 | 0.127, 0.06, 0.016 μΩ·cm at 30 K | same within reading | Figs. 2(b), S3(b) | yes |
| D-02 | ratio 3.5 to 6 | 4.5 at 30 K, 3.5 at 40 K, up to about 6 | Fig. 4(b) | yes |
| B-01 | RRR ratio 2.3 | 2.29 | 776/339 | yes |
| B-04 | about 2e4 | 1.75e4 | 21 μΩ·cm / 1.2 nΩ·cm | yes |
| Eq. (4) note | 0.05 and 0.22 μΩ·cm/T | 0.047 and 0.22 | both forms with 30 K values | yes |
| Fig. S6 note | factor near 60 | about 61-63 | (55 T / ρ(0)) / plotted abscissa | yes |

## 3. Quotations

All 38 claim texts were matched against raw.txt by build_claims.py: 36 exact. C-03 (page break) and E-02 (hyphenation "out-of-plane") were checked by hand and are verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. No mismatch between blocks, synthesis table and claims.json remained. The input validator had reported that D-02 (Major) had no issue heading, and that the verification line did not follow from citations.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Critical) | δ = 0 and BaFe2As2 films on like substrates are ordinary | yes, I-1 | answered with evidence (block now states why it does not test the δ-rich growth) | — |
| E-03 (Critical) | Worded "most plausible"; TDS seen in other iron superconductors; Fe-free films show no MR | yes: substrate and other mechanisms untested, no Dirac-specific probe | none | — |
| F-01 (Critical) | Several independent lines of evidence | yes: none specific to Dirac states | none | — |
| F-02 (Critical) | "Promising platform" is prospective | partly: the sentence rests on "demonstrated coexistence", which is not shown | none | — |
| B-01 (Major) | Larger δ invariably gives large RRR (p. 4) | yes, narrower form | none (headline rule) | — |
| B-02 (Major) | The curves are direct measurements | yes | none | — |
| C-08 (Major) | Parent film shows small MR; LMR should be suppressed | yes: thick conductor and disorder not excluded | none | — |
| D-02 (was Major) | Same order of magnitude; only coexistence is concluded | no | severity lowered to Minor; headline flag removed (abstract claims coexistence, not comparability) | Abstract; p. 7: conclusions use coexistence only, with no compensation argument |
| D-03 (Major) | Values exceed 3000 at 30 K in the fit | yes: sample unidentified, no errors, depends on B-06 | none | — |
| D-05 (was Contradicted, Major) | Fitted film is another δ = 0.52 film; samples vary; 0.57 μΩ·cm is still far below the Fe-free film | no | verdict lowered to Partially Supported, severity to Minor | Fig. S7 caption (separate film), p. 4 ("sample and x-dependent variations"), Fig. S1(a); the low resistivity is measured directly (Fig. 2), so no conclusion depends on this sentence |
| E-02 (Major) | Confined film should give weaker in-plane disorder MR | partly | answered with evidence (C-015) | — |
| E-05 (Major) | TDS bands, not the Dirac point, cross E_F | partly | answered: crossing allows but does not corroborate | — |
| E-08 (Major) | Topological protection is a known explanation [21] | yes | none | — |
| E-09 (Major) | Type-II Fermi surfaces have electron and hole pockets | yes: the converse does not follow | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 judged against films other than the one fitted | Partially Supported, Minor; issue I-4 moved to Section 4 | group_D, synthesis | D-05 | yes |
| 2 | D-02 rated Major on a wording point | Minor, not headline | registry, group_D, synthesis | D-02 | no (severity) |
| 3 | δ = 0 film counted among films "of nearly one composition" | Restated | group_B, synthesis | B-06 | no |
| 4 | Replies missing from B-01, B-06, E-02, E-05 | Added | group_B, group_E, synthesis | same | no |
| 5 | Ref. [60] left unread | Opened, added as C-015 | group_E, citations, synthesis, 01 | E-02 | no |
| 6 | C-003 quotation did not state the T² dependence | Replaced | citations | B-03, B-06 | no |
| 7 | Substrate note in methods attributed the Nb-doped samples loosely | Restated with C-013, C-014 | 05_methods | none | no |
| 8 | Verification line "partial" although every relied-on source is confirmed | "all", with unopened paper references listed in Appendix C | synthesis, run.json | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none relied on. Many of the paper's own references were not opened (see Appendix C of the synthesis); the review does not judge what they contain.
