# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex records, Crossref, the downloaded preprints, one fetch of PubMed Central; publisher pages were not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Schmidt et al. 1992 | abstract | error | unsupported | exponents below 1 for free-to-bound and defect channels are not in the abstract; attributions removed or relabelled general knowledge; status corrected |
| C-012 | Zhou et al. 2022 | abstract | error | misattributed | first-author initial "S." corrected to "H."; status corrected |
| C-021 | Piacentini et al. 1982 (paper's ref. 16) | metadata | error | other | the triage said the record names a different first author; it does not; statement withdrawn; status removed |
| C-011 | Mooney and Kambhampati 2013 | metadata | could not open | — | stays unverified |
| C-019 | Bu et al. 2023 (ref. 26) | abstract | could not open (body) | — | added to the table; unverified |
| C-020 | Ho et al. 2021 (ref. 38) | metadata | could not open | — | added to the table; unverified |

Valid: C-002 to C-009, C-010, C-013 to C-018 (15 sources). Records of C-001 to C-020 match by DOI lookup.

Added in this phase: C-016 to C-021 (sources the review discussed without a table entry). C-010 was recorded as metadata only; its abstract is available from OpenAlex, was read, and is now confirmed and used in E-07. C-005's orbital statement, earlier seen only as a summary, was seen verbatim. The abstracts of refs. 36 and 44, which the review had called unread, are now used in C-07, B-05 and D-09.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-2: exponent at 2.6 eV, no offset | 0.73 | 0.72 ± 0.01 | least squares of ln I on ln E, eight digitized points | no, corrected |
| C-01: exponent with B = 40, 70, 100 | 0.84, 0.99, 1.29 | 0.84, 0.98, 1.28 | same on I − B | rounding, corrected |
| C-02, I-2: exponent at 2.2 eV | 0.56 (0.63–0.80 for B = 40–100) | 0.55 (0.63, 0.70, 0.80) | same | corrected to 0.55 |
| C-01: straight line | I = 115 + 225E, rms 32 | 115, 225, 31.7 | linear fit | yes |
| B-06, B-07, I-1: areas P4–P6 against P2+P3 | about equal | ratio about 1.2 | height × width read from Fig. 2a at 600 dpi: (151 + 91 + 236)/(179 + 225) | yes |
| B-06: unrelaxed to relaxed emission | 1e-4 to 1e-3 | same | 0.1 ps/1 ns to 1 ps/1 ns (time scales are general knowledge) | yes |
| B-03: component counts | 8 (Fig. 2d), 7 (Fig. 2c) | 8, 7 | counted at 600 dpi | yes |
| D-02: P3 shift | 36 meV | 35.6 meV | Fig. 4c at 700 dpi: 2.9607 − 2.9251 eV | yes |
| D-03: narrowing | 241 meV | 240–241 meV | 452 − 211 | yes |
| D-05: growth on cooling | 3.6 and 1.45 | 3.61, 1.45 | 5600/1550; 3050/2100 | yes |
| Methods Topic 4: Jacobian factor | about 5 | 5.06 | (4.5/2.0)² | yes |

## 3. Quotations

All 40 registry claim texts were matched mechanically against the paper's text: 40 exact. One quoted phrase in synthesis I-1 ("universal, intrinsic to P2S6") was a paraphrase in quotation marks; replaced by the paper's words. The Fig. 2a gap line (2.82 eV), the "Figure 2d" and "Figure 1a" references, the Fig. 1b caption and the two pulse-energy ranges were confirmed. Quotations from C-005 and from the abstracts used for Major findings were seen in the sources.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes. `claims.json` was rebuilt from the registry and blocks afterwards (0 problems) and Appendix A updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The gaps are estimates, given as a range that agrees with earlier work, and only need to lie well below 5 eV | no | severity Major → Minor | p. 4, "ranging from 2.6 – 2.8 eV, consistent with previously reported values" and the choice of a 5 eV laser. Error bars are needed, but the excitation argument stands; the band-edge assignment is judged separately (B-05, still Major). Opened preprints give 2.74 and about 2.9 eV |
| B-05 | The text calls P2 and P3 tentative | yes | none | abstract and conclusions drop the hedge |
| B-06, B-07 | Signal differs by compound and temperature; the attribution is worded "can be attributed" and Fig. 3 says "possible" | yes, I-1 | none | — |
| C-01 | Fig. 4a shows a straight line that fits | yes | none | one energy in one compound, against a plural claim |
| C-03 | Linear response is what excitons give in this regime | yes | reworded (C-001 attribution) | — |
| C-04 | Sub-linearity is the usual defect signature | yes | none | "proved" is not met |
| C-06 | The abstract speaks of the bands collectively, not of each compound | no | answered in the block; verdict and severity kept, confidence High → Medium | — |
| D-08 | MnPS3 shows the same trend, so the cation is not the cause | yes | none | a cause outside the crystal would also be common |
| D-09 | A body-text explanation that abstract and conclusions do not use | no | answered in the block; kept, since it is stated as the cause and supports D-08 | — |
| E-01 | Both Sc spectra peak at the gap and are narrower than the In spectra | yes | none | — |
| E-02 | Calculation puts In 5s and S 3p at the conduction-band bottom | partly | answered with evidence (C-005, Fig. 3); kept | — |
| E-03 | "HOMO" is a slip for LUMO | partly | severity Major → Minor | Fig. 3 and p. 4 place these states in the conduction band; with the word corrected no conclusion changes beyond what E-01 and E-04 already find |
| E-04 | Orbital localization is a standard qualitative argument, cited to ref. 27 | yes | none | — |
| F-01 | Ref. 38 saw one broad peak at 375 nm; DUV shows many | yes | answered with evidence (two-band preprint matches Fig. 2d maxima) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Statements attributed to C-001 beyond its abstract | removed or relabelled | group_C, 05, 06, citations | C-01, C-02, C-04 (basis), C-03 | no |
| 2 | Wrong author initial for C-012 | corrected | 06, citations | A-05 | no |
| 3 | False statement about ref. 16's record | withdrawn | 01, citations | none | no |
| 4 | A-03 rated Major | Minor; I-4 rebuilt on B-05 | group_A, 06 | A-03 | severity only |
| 5 | E-03 rated Major | Minor; moved to section 4 | group_E, 06 | E-03 | severity only |
| 6 | C-06 confidence High | Medium | group_C, 06 | C-06 | confidence only |
| 7 | Exponents rounded wrongly | 0.72, 0.55, 0.98, 1.28 | group_C, 06 | C-01, C-02 | no |
| 8 | Refs. 13, 36, 44 treated as unread or record only | abstracts read and used | group_B, C, D, E, 04, 06, citations | B-05, C-07, D-09, E-07 | no |
| 9 | Paraphrase shown as quotation | replaced by the paper's words | 06 | D-08 | no |
| 10 | Preprint evidence for F-01 understated | band energies added | group_F, 06 | F-01 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the withdrawn statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-011: the Jacobian relation in checklist P-17 and methods Topic 4 (it also follows from E = hc/wavelength).
- C-019, C-020: nothing in the review rests on them; they are listed as cited by the paper and not judged.
