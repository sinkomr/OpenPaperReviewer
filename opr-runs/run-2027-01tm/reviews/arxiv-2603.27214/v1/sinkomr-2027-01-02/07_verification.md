# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-018 (18 sources).

All 18 records match (`verify_citations.py`: 18 matches). For C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-011, C-013 and C-018 the recorded quotation was found verbatim in the copy read in Phase 4, and the passages behind the Major findings were re-read there (preprints for C-001, C-002, C-003, C-007, C-008). The abstracts of C-004, C-009, C-010, C-012 and C-014 to C-017 were re-read through OpenAlex; full texts not opened. Quotations of C-009, C-010 and C-012 were extended to cover the statement each is cited for. The search found no outside source cited in phases 1 to 6 without an entry; references that were only record-checked carry no statement in the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G-03, I-3 | 1.5×10⁻⁸ to 0.027 meV; six orders | 1.5×10⁻⁸ to 0.027 meV; 6.3 orders | 1·exp(−2·1.5·6)=1.5×10⁻⁸; 1.5·exp(−2·0.5·4)=0.027 | yes |
| D-03 (Contradicted) | film 12.3-13.0, bare 13.4-14.7 nm | film 11.5-12.4, bare 12.9-14.3 nm | exponential, zero offset, free amplitude, on colour-selected pixels of Fig. 3f | ordering yes; values depend on fit form; synthesis now says so |
| C-04, C-05, I-2 | Fig. 2g film 0.57 at 3 T against 0.52 in Fig. 2f; 0.89 at 5 T; no film point at 5 T | same | read again from a 900 dpi render of Fig. 2f,g | yes |
| A-01 | apex 54.4° | 54.4° | 2·arcsin(0.365/0.798) | yes |
| A-04 | cell sides about 3.5 nm, long diagonal about 6 nm | 3.52, 5.98 nm (short diagonal 3.72) | reciprocal-vector differences of the two quoted lattices | yes |
| D-02 | 89, 49, 28 nm | 89.2, 48.9, 28.2 nm | (2Φ0/√3B)^½ at 0.3, 1, 3 T | yes |
| Methods Topic 4 | 1.6-2.1 T | 1.63, 2.11 T | Φ0/(2πξ²), ξ = 14.2, 12.5 nm | yes |
| C-007 reading | J1/J2 ~ 3.35 | 3.35 | −4·cos147° | yes |

## 3. Quotations

All 30 claim texts compared mechanically with the paper: 29 exact, 1 (G-01) matches when numbers and symbols are ignored; it was checked by hand against IV and is correct. The short quotations from the paper in the Major blocks and the synthesis were checked against the text; none was found wrong.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` (rebuilt with `build_claims.py`). The citation-verification value in the synthesis and `run.json` said partial; the citations table gives all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Bulk CrBr2 is helimagnetic (ref. 28) and the abstract says "candidate" | yes, I-1 | none: title and IV state it as fact | — |
| C-05 | The linear fits of Fig. 2g nearly coincide; vortex maps and spacing agree (Fig. 3); position explains point differences | partly | answered in I-2; Major follows from the headline rule, since "nearly identical" must be narrowed to "similar" | — |
| F-01 | No subgap band and no clean-edge state, whatever the magnetic order | yes, I-1 | none: the null holds for the probed islands, not for a system of measured helimagnetic order | — |
| F-02 | IV (iii): no band splitting or Shiba bands, so coupling is weak; the film is insulating | yes, I-3 | none: the weak effective coupling is granted, the stated cause is not tested | — |
| G-01 | An order-of-magnitude argument; the conclusion rests on the spectra anyway | partly | answered in I-3; kept, as IV offers this estimate as the explanation | — |
| G-03 | Every value in the stated ranges is below 0.1 meV | no | answered with evidence in I-3: the prefactor, not the arithmetic, is the fault | — |
| G-05 | Ref. 47 answers ref. 46; the MnTe double gap is a moiré effect, not strong exchange | partly | answered in I-4; kept, as CrBr3 is disputed and the MnTe spectrum is not unchanged | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | DFT values for CrCl3 used without the source's caveat that only relative J is relied on | caveat added | 06_synthesis.md, group_G.md, citations.json | G-03 | no |
| 2 | MnTe double gap reported without the source's moiré attribution | added | 06_synthesis.md, citations.json | G-05 | no |
| 3 | Replies on the G-03 arithmetic and on Figs. 2g and 3 not addressed | added to I-2, I-3 | 06_synthesis.md | C-05, G-03 | no |
| 4 | ξ refit values depend on fit form | range widened and stated | 06_synthesis.md, group_D.md | D-03 | no |
| 5 | Minor point on panel order of Fig. 3(g),(h): the sentence has no "respectively", so no error | removed | 06_synthesis.md | none | no |
| 6 | "has no relation to the prefactor" overstated; 100 meV model not marked disputed | reworded | group_G.md | G-01, G-03 | no |
| 7 | "et al. et al." in Appendix B; garbled reference range in Appendix C | fixed | 06_synthesis.md | none | no |
| 8 | Citation verification given as partial | set to all; finish date set | 06_synthesis.md, run.json | none | no |
| 9 | Incomplete quotations and `used_for` entries | completed | citations.json | G-01, G-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-009, C-010, C-012 and C-014 to C-017 were confirmed from abstracts only, and several others from preprints.
