# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ocelic et al. 2006 | metadata | could not open (publisher page redirects to a host outside the allowed network) | | keep as unverified; checklist benchmark only, no verdict rests on it |
| C-009 | Wilkinson et al. 2016 | metadata (record lookup); text not opened | could not open (publisher sign-in redirect; repository copy behind a browser check) | | keep as unverified; checklist benchmark only |

Valid: C-001 to C-007 (7 sources). All nine records match on the record lookup. The recorded quotations of C-001 to C-007 were matched mechanically against the saved source texts (letters and digits only). C-001 to C-003 were re-read for the strain convention and coefficient. The correction to ref. 36 (doi:10.1038/ncomms9080) was not opened; the review already says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | about 23 meV, 1.742 to 1.765 eV | 1.742, 1.765 (peak 1.766) | Fig. 2D re-read at 450 dpi | yes |
| D-04, D-05 | markers about 1.69–1.75 eV; apex about 1.748 | 1.695 to 1.749 | Fig. 5G re-read at 450 dpi | yes |
| C-04, C-08 | 23 meV is 0.19–0.37 % | 0.19, 0.37 | 23/120; 23/63 | yes |
| C-08 | at 2.0 µm model about −30 meV, data about +15 meV | −28 to −31, +15 | Fig. S6C re-read at 450 dpi | yes |
| C-08 | ratio to ref. 15 about 5–20 | 5 to 20 | 2/0.4; 4/0.2 | yes |
| C-03 | factor of two in modelled shifts | 2.0 against ref. 16; 1.05 against ref. 17 | 63/(63/2); 63/(120/2) | only against ref. 16; corrected |
| E-03 | gap about 180 meV | 178 meV | 1.745 − 1239.84/791 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text: 36 exact, 1 (D-05) as words only across a page break, 2 (A-04, C-08) not matched because of line-end hyphenation ("sub-diffraction", "nano-indentation"). The three were compared by hand with pp. 1 and 5–6 and are verbatim.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` was found before the corrections. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | co-recorded topography and optics tie the shifts to the deformation | yes | none | — |
| B-07 | tears are also shown by SEM in ref. 34 | yes (other samples) | none | — |
| C-03 | the paper's own range runs to −120 meV/% at 10 K, which per unit trace is about −60, close to −63 | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | p. 4, "-63 to -120 meV/% strain" with refs. 16, 17: with the 10 K value the curves of Figs. 5G and S6 stay essentially as plotted, so no conclusion changes; it assumes the compressive value holds in tension, hence not Supported |
| C-04 | the claim is hedged ("suggesting") | yes; the abstract states it without the hedge | none | — |
| C-05 | adhesion to PMMA under plastic flow is the known indentation process (p. 4, Fig. 4) | yes | none | — |
| C-06 | tearing is supported by Fig. S7 and ref. 34 | yes | none | — |
| C-08 | the comparison is with topography-based estimates, which give 10–40 % | yes (crater unmeasured) | none | — |
| C-09 | puncturing is offered as "likely" in the conclusion | yes; p. 4 states it without the hedge | none | — |
| D-04 | the range describes the data of Fig. 5C,D, which reach about 1.755 eV in Fig. 5E | partly | severity lowered (Major to Minor); verdict kept because the text cites the Fig. 5G markers | Fig. 5E and p. 6 (redshift at the 11 and 30 µm pillars): the tensile reading does not use the upper figure, so correcting the range leaves the conclusions standing |
| D-05 | differences come from non-uniform relaxation over a gridded area | no | answered with evidence: untested, and only one pillar is compared; block and synthesis updated | — |
| D-08 | flank redshifts show tension | yes | none | — |
| D-09 | modelled 1 % strain is far below breaking strain | yes | none | — |
| D-10 | the claim says only that the strain differs | yes; strain is not extracted and the devices differ | none | — |
| E-02 | the argument needs only emission from both techniques | no | severity lowered (Major to Minor) | p. 6, "single photon emission common to both techniques (Figures S10, S11)": the following argument does not use the yield, so it stands once "high yields" is dropped |
| E-03 | the emitter lies far below the resolved exciton landscape | yes | none; blocked-by E-02 removed, since the claim also fails for lack of co-location | — |
| E-05 | exciton energy is an established strain gauge | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 left out the 10 K coefficient that nearly offsets the factor of two | block rewritten; main problem I-3 moved to the minor points; later main problems renumbered | group_C.md, 05_methods.md, ref_16.md, 06_synthesis.md, claims.json | C-03, C-08 | yes: C-03 Contradicted, Major to Partially Supported, Minor |
| 2 | D-04 rated above what its correction changes; Fig. 5E values near 1.755 eV not mentioned | severity and text revised | group_D.md, 06_synthesis.md, claims.json | D-04 | severity Major to Minor |
| 3 | D-05 did not address the paper's explanation | added | group_D.md, 06_synthesis.md | D-05 | no |
| 4 | E-02 rated above what the argument depends on | severity revised | group_E.md, 06_synthesis.md, claims.json | E-02, E-03 | severity Major to Minor |
| 5 | E-03 listed as blocked by E-02 although it fails on other grounds too | blocked-by removed | group_E.md, claims.json | E-03 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the background-suppression benchmark in the checklist and methods Topic 2) and C-009 (the data-deposition benchmark in methods Topic 6). No verdict or severity rests on either.
