# Verification log

Done in a fresh context: yes
Web access: yes (no new pages were fetched in this phase; sources were checked against the texts opened earlier in the run and by the record lookup)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Siebenaller et al., CLEO 2024 | none | could not open | — | stays unverified; content of a search summary removed from B-02, the synthesis and ref_3 |
| C-008 | Siebenaller, dissertation 2025 | none | could not open | — | stays unverified |
| C-009 | Regensburg thesis record | none | could not open | — | statement drawn from the search result removed; status removed |

The fetch of the pages for C-007 and C-009 had been denied; no further attempt was made by any route.

Valid: C-001 (abstract), C-002, C-003, C-004, C-005, C-006 (6 sources). `verify_citations.py`: 6 records match, 2 have no identifier. Quotations for C-002 to C-006 were matched mechanically against the opened texts; C-001 rests on the saved OpenAlex record.

## 2. Numbers

Figs. 2a, A5 and 3d were digitized again from the extracted images, independently of the earlier values.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1: power minima | 1.155, 1.228, 1.322 eV | 1.156, 1.229, 1.322 eV | 1239.84 / 1072.3, 1009.1, 938.0 nm | yes |
| C-04: peak positions | 1.155, 1.225, 1.313 eV | 1.154, 1.228, 1.306 eV | maxima of the black trace, Fig. 2a | yes, within 0.007 eV |
| 05 Topic 1: PR x P | 0.9, 1.3, 0.7, 2.1, 1.6, 4.4, 17, 25, 21 pA | 0.8, 1.4, 0.7, 2.1, 1.6, 4.3, 16, 25, 22 pA | median PR x P at the same energies | yes |
| C-04: no current maxima at the peaks | none | the current has shallow minima near 1.156, 1.228 and 1.324 eV | PR x P on a 6 meV grid, 1.15 to 1.36 eV | yes |
| C-01, I-2: sub-gap current | 0.7 to 2 pA, 14-fold power | 0.6 to 2.4 pA, 0.43 to over 6 mW | same grid | corrected |
| C-06, I-1: sideband energy | 170.8 meV, 1378 cm^-1 | 170.8 meV, 1378 cm^-1 | 2 x 85.4; / 0.12398 | yes |
| C-06: highest Raman mode | about 620 cm^-1 | about 615 cm^-1; two-phonon limit about 1240 cm^-1 | Fig. A1, plotted 100 to 700 cm^-1 | yes |
| D-10: exponents, 0 deg | 0.83, 0.72, 0.52 | 0.80, 0.71, 0.53 | log-log slope, 5-50, 50-110, 100-165 W/cm2 | yes, within 0.15 |
| D-10: exponents, 90 deg | 0.93, 1.07, 0.56 | 0.79, 1.11, 0.56 | same | yes, except the low range (difference 0.14) |
| B-08 | 9000:1 | 8997 | 5.83e-4 / 6.48e-8 | yes |
| 05 Topic 5: spot size | 21 and 70 um | 21 and 70 um | area = P / 165 W/cm2; area = 0.096 pA cm2/W / 2.5 nA/W | yes |

The phonon argument holds on the paper's own data: Table II gives transition energy 2 Eph, so a step of 85.4 meV in Eph is 170.8 meV in transition energy, and even 85.4 meV (689 cm^-1) lies above the highest mode shown.

## 3. Quotations

`build_claims.py` on the raw text: 32 claim texts exact, 5 as words only (A-03, A-07, D-01, E-01, E-02), 7 not found (B-01, B-09, C-01, C-02, D-06, D-07, D-12). Those not found, and A-07, were compared by hand with the layout text; the failures come from line breaks, symbols and the two-column layout, and no wording error was found in the passages compared.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks. No verdict, severity or confidence was changed in this phase.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | In Fig. 2a the 2PA curve follows the 1PA curve above 1.5 eV, and the current rises with power between 1.35 and 1.49 eV | partly | answered in I-2: separate axis scales; current does not follow the 1PA rise; wavelength and power change together | — |
| C-05 (Critical) | III.C says the origin cannot be determined conclusively | yes, I-1 | none: abstract and IV still assert excitonic transitions | — |
| C-06 (Critical) | Multiphonon sidebands | yes, C-06 block | none | — |
| D-12 (Critical) | Abstract says "consistent with", III.D asks for theory | yes, I-3 and D-12 | none: title and introduction assert a switchable shift current; kept at Medium confidence | — |
| B-02 (Major) | Refs. [3], [4] establish Cc | yes, I-6 | none: not opened, stays Cannot Evaluate | — |
| B-05 (Major) | III.A discloses that the fit was parametrized from PL and reflectance | yes | none: III.B still counts it as a third measurement | — |
| A-04, A-05, A-07 (Major) | Appendix A.2 calls the assignments preliminary | yes, I-5 | none: abstract and introduction state the direct gap without the caveat | — |
| C-02, C-03, C-04 (Major) | The structure is in the measured ratio | yes, I-1, I-2 | none | — |
| D-06, D-07, D-09, D-10, D-11 (Major) | The data are consistent with a shift current; theory is left to later work | yes, I-4 | none | — |
| E-01 (Major) | "candidate" is hedged | yes, I-7 | none: a polarization-sensitive candidate stands | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | What search-result summaries suggested about unopened sources was reported (rule 4) | Removed; only the fact that the sources were not opened remains; B-02 basis is now the paper passage | 06_synthesis, group_B, ref_3, 01_checklist, citations.json | B-02 | no |
| 2 | C-009 listed as unverified although its statement is dropped | status removed | citations.json, 06_synthesis | B-02 | no |
| 3 | Sub-gap current range and power factor slightly off | 0.6 to 2.4 pA, more than tenfold | 06_synthesis, group_C | C-01 | no |
| 4 | "Fig. A1 ends near 620 cm^-1" (it is plotted to 700) | "highest mode near 620 cm^-1" | 06_synthesis | C-06 | no |
| 5 | Overlay of 2PA and 1PA curves not addressed | Sentence added to I-2 | 06_synthesis | C-01 | no |
| 6 | D-13 low-power exponents stated as differing between angles | Restated: the difference shows at 50-110 W/cm2 | group_D | D-13 | no |
| 7 | "range matches are mostly wrong" | "none of the stated range matches holds as listed" | 06_synthesis | C-08 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error, and no remaining statement drawn from a search summary.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 and C-008 (Refs. [3], [4]): only the statement that the space group and SHG support were not checked (B-02, D-05). No verdict of Contradicted and no Critical severity rests on them.
