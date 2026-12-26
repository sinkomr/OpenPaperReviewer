# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Li et al., arXiv:2609.08116 (paper ref. 55) | full_text | error | unsupported | patched: removed the statement that it finds stiffness proportional to thickness (F-03); redid the F-07 range from Fig. 4h |
| C-010 | Geilhufe et al., arXiv:1508.04113 | full_text | error | unsupported | removed: it does not establish a temperature dependence of the gap; B-03, B-08, checklist and methods now rest on C-007 alone |
| C-012 to C-020 | Paper refs. 23-29, 31, 32 | metadata | could not open (not opened) | — | added to the table as unverified; C-01, C-03 and G-01 mention them only as the paper reports them |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (9 sources). Records of C-001 to C-009 matched the lookup. Quotations of C-002 to C-006, C-008 and C-009 were matched mechanically in the text copies; those of C-001 and C-007, which two-column layout splits, were checked in a plain extraction. C-011 is a handle lookup, not a paper, so a record lookup does not find it; the lookup was repeated on 2026-12-26 (responseCode 100; the Zenodo record page returned 404).

Paper reference records: the 32 references with a saved identifier were looked up again. Refs. 26, 31 and 35 had wrong identifiers in the run's own list; the correct records were found by title search (noted in 01). The other references had been matched by title search only, and ref. 39 was not checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-2 | rise of about 40 %; 1.56 at 6 K | 1.40; 1.56 | 42.3/30.3; 39.5/25.4; Fig. 3c,d re-read | yes |
| F-03 | 15.8 K expected at n = 10 | 15.8 K; measured 42.5 K is 2.7 times that | 39.5 x 10/25 | yes |
| B-07, I-1 | occupation "about 1 % or less" | 1.4 % at 0.11 eV, 0.3 % at 0.15 eV | 1/(exp(E/25.85 meV)+1) | wording changed to 1.4 % or less |
| F-07, old I-4 | 3-20 UC | about 3-7 UC for the stoichiometric sample | Fig. 4h, sample A, Ks(0) 250-650 K / 40 UC = 6-16 K per UC; 45 K divided by this | no; corrected |
| E-03 | 7.9, 3.0, 4.2 K at m = 2, 4, 6 | same | Fig. 4c re-read; 10.8 - 2.9, 11.2 - 8.2, 12.9 - 8.7 | yes |
| D-02 | x = 0.2 onset about 9.7 K | about 9.7 K | Fig. 3c re-read at higher resolution | yes |
| H-01 | about 15 nm | 15.4 nm | 24 x 0.64 nm; the paper states about 15 nm (p. 19) | yes |
| A-02 | about +/-0.15 in x | 0.146 | 0.02/0.137 | yes |
| D-01 | Pearl length about 139 um | 139 um | hbar^2/(4 mu0 kB e^2 x 45 K) | yes |

## 3. Quotations

All 47 claim texts were compared mechanically with a plain extraction of the PDF: after the correction below, the rest were found exactly, as words only (symbols lost in extraction) or not at all. The six not found (B-06, B-09, D-08, E-01, G-01, G-03) were read by hand against the text and are verbatim across line and page breaks. One claim text was not verbatim: E-03 had "Tc = Tc,onset - Tc,0" where the page prints "ΔTc" (the extraction drops the Δ). The arXiv listing abstract quoted in 00 was compared with the saved listing page.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. After the changes below, the appendix of the synthesis was updated for F-07 and G-03; `validate_review.py` checks the rest.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Major) | 300 K was chosen to see above EF; arrows agree with the calculated states (p. 7, p. 14); Fig. S7 | partly | answered with evidence: Fig. 2k,l re-read, no resolved branch; agreement cannot be tested on an unresolved feature; S7 is calculation-related per the text and was not supplied | — |
| B-08 (Major) | the temperature change has a stated purpose (p. 14); SnTe is a known TCI | yes, B-08 | answered: the purpose is now stated; it does not remove the confound or show the inversion | — |
| B-09 (Major, headline) | the abstract says "track the evolution"; the end phases are established | yes, B-09 | none: the Dirac states in the same sentence are not resolved | — |
| B-10 (Major) | surface states are protected and expected at x >= 0.8 | yes, B-10 | none: "demonstrate" claims an observation | — |
| D-05 (Major) | p. 9 says "largely" and acknowledges moderate sample-to-sample variation; abstract and p. 12 claim only comparable values | yes, D-05, D-08 | none: p. 9 and p. 5 also conclude independence of x, which has to be narrowed to comparable values | — |
| F-02 (Major, headline) | pp. 10 and 12 say SnTe/FeTe | added | answered: title, abstract and p. 5 keep the (Pb,Sn)Te wording, so the limitation is not carried through | — |
| F-07 (Major) | the confinement conclusion rests on the thickness series; assumptions are stated and discussed in the SI | partly | severity lowered to Minor; the literature range was wrong (it mixed in non-stoichiometric samples) | p. 10, "superconductivity is confined to a limited vertical region" from Fig. 4d alone; p. 11, "Assuming comparable ρs per superconducting FeTe UC ... The assumptions and limitations of this estimate are discussed in the Supplementary Information". The conclusion survives because it does not use the 4-8 UC number |
| G-03 (Major) | the mechanism is offered only as possible | no | verdict lowered to Partially Supported, severity to Minor | p. 11, "A possible microscopic explanation is suggested by", "This exposure may serve as", "may undergo"; p. 12 summary, "potentially driven by". Every conclusion stands as a hypothesis; the uncited doping route is a caveat to it |
| H-01 (Major, headline) | "platform for exploring" is forward-looking; both ingredients exist in one heterostructure | yes, H-01 | none: coexistence with the Dirac states is what the sentence asserts, and they are not resolved | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-07 range of 3-20 UC used non-stoichiometric samples; "a much wider range" did not hold | about 3-7 UC, overlapping the paper's 4-8 | group_F, ref_55, synthesis | F-07 | severity Major to Minor |
| 2 | G-03 rated Major although the paper words the mechanism as possible | lowered; old main problem I-4 moved to section 4, I-5 renumbered I-4 | group_G, ref_uncited, synthesis | G-03 | Unsupported to Partially Supported; Major to Minor |
| 3 | C-001 credited with stiffness proportional to thickness | attributed to the paper's Fig. S8b; C-001 dropped from F-03 basis | group_F, citations | F-03 | no |
| 4 | "varying severalfold across a film" overstated C-001 | "nearly twofold within one field of view, wider between locations" | group_F, ref_55 | F-06 | no |
| 5 | C-010 cited for temperature dependence | removed | group_B, 01, 05, citations, synthesis | B-03, B-08 | no |
| 6 | E-03 quotation missing Δ | corrected | 02, group_E | E-03 | no |
| 7 | B-06 and B-08 did not mention why 300 K was used; B-06 mentioned a render resolution not needed | stated | group_B, synthesis | B-06, B-08 | no |
| 8 | F-02 did not address the paper's SnTe wording | added | group_F | F-02 | no |
| 9 | Refs. relied on but missing from the citations table | C-012 to C-020 added as unverified | citations, synthesis | C-01, C-03, G-01 | no |
| 10 | Wrong identifiers for paper refs. 26, 31, 35 | corrected | 01, synthesis, citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-010 appears only as removed; C-001 is marked corrected and is used only as now written.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 to C-020 (paper refs. 23-29, 31, 32): that other telluride neighbours, mostly hexagonal, give similar superconductivity (context for C-01, C-03, G-01). No Critical or Major finding and no Contradicted verdict rests on them. Published versions of the arXiv-read sources and the corrections to paper refs. 11 and 15 were not opened.
