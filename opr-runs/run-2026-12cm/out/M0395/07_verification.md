# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network proxy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Deng 2022, Mater. Lett. | metadata | could not open (Phase 4) | none | stays unverified |
| C-015 | Wang 2022, Mater. Des. | abstract | could not open beyond abstract | none | stays unverified; E-11 Cannot Evaluate |
| C-016 | Wang 2022, Mater. Today Adv. | abstract | could not open beyond abstract | none | stays unverified |
| C-017 | Yuan 2018, IEEE EDL | abstract | could not open beyond abstract | none | stays unverified |
| C-018 | Hou 2021, J. Phys. D | abstract | could not open beyond abstract | none | stays unverified |

Valid: C-001 to C-013 (13 sources); none in error.

Record lookup: `verify_citations.py` reports 18 matches of 18 (C-018: title not compared automatically because the record holds markup). The sources behind Major findings were re-checked in this phase: C-001 (local arXiv copy), C-002 and C-003 (OpenAlex abstracts), C-005 (re-fetched), C-013 (local arXiv copy). C-012 (F-01, Contradicted) was checked in the local copy, in its incumbent-technology and AlGaN sections. C-004 was not re-opened (no Major or Contradicted finding rests on it); C-006 to C-011 rest on their Phase 4 quotations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | D* 5.3e10, 3.2e10, 3.3e12 Jones | 5.28e10, 3.19e10, 3.28e12 | R·√S/√(2e·Idark), S = 1.008e-3 cm2 | yes |
| D-05 / E-04 | EQE 3.2%, 0.97%, 904% | 3.20%, 0.97%, 903.8% | R·hc/(eλ) | yes |
| D-01 | device fraction 0.0355 | 0.03546 | 1.008e-7 / 2.843e-6 | yes |
| D-01, I-2 | total-spot reading 16, 3.3 mA/W, 1.96 A/W | 16.3, 3.3, 1.96 | Iph/(P·0.03546), inset end points 5.2 nA/9 µW, 1.8 nA/15.5 µW, 355 nA/5.1 µW | yes |
| D-01, I-2 | device reading "10 to 30 times below" | 10, 15, 23 times | Iph/P against stated R | yes |
| D-01 | 1.6 A/W needs about 10 µW | 10.2 µW | 5.1·(1.96/1.604)^(1/0.29) | yes |
| D-03 | 280 and 890 times; 30 to 200 | 277, 891; 29, 61, 85, 174 | Table 1; Fig. 6d-i | yes |
| D-02 | 47 mA/W at 280 nm | 47.0 | 1603.7/34.1 | yes |
| E-07, E-08, I-3 | 260 nm response 19, 33, 10% | 18, 37, 10% | Fig. 6b reads about 0.65 of 1.76 mA/W | a-plane corrected |
| A-08 | d(101) 2.40 Å | 2.40 | 1/√(1/4.397² + 1/2.861²) | yes |

## 3. Quotations

All 47 claim texts were compared with the paper. 46 were found once page numbers and symbols were allowed for. A-08 is interrupted in the extracted text by the page break and the Fig. 2 caption; checked by hand, verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No verdict, severity or confidence differs between blocks, synthesis appendix and `claims.json`. Counts: 18 Supported, 15 Partially Supported, 6 Unsupported, 3 Contradicted, 5 Cannot Evaluate; 6 Major, 22 Minor, 1 Cosmetic, 0 Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | A large amorphous fraction would show broad flanks beside the sapphire line; Fig. 4a,e,i shows none clearly | no | answered with evidence: no detection limit; 375 °C is below the temperature at which [C-003] obtained crystalline films | — |
| D-01 | Formula, area and spot are given; the m-plane inset gives the right order | partly | answered with evidence: no irradiance anywhere in the paper, response sublinear | — |
| E-01 | Spectra peak in the UV-C; p. 18-19 acknowledges a sub-bandgap response | partly | answered: abstract and conclusions drop the caveat; ratios at 280 nm are 4.5 to 34 | — |
| E-07 | Half maximum at 236-250 nm is above the gap; sub-bandgap response is acknowledged | partly | answered and reading corrected. Lowering to Minor considered and not made: onset depends on the criterion (at 10% of peak, r and a show no shift), and a headline claim that stands only in narrower form is Major by rubric | — |
| E-08 | The claim is about intrinsic absorption, and p. 22 puts the significance there | yes, in the block's strongest reading | none: the conclusions still claim an advantage for solar-blind detection that no device result shows | — |
| E-09 | Orientation is set by the substrate and the current gap is too large for thickness to explain | partly | answered: the gap between three samples is established, its cause is not | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | a-plane response at 260 nm read as 33% of peak | 37%; range 10 to 37% | group_E, synthesis | E-07, E-08 | no |
| 2 | "Half maximum near 240 nm" | 236-250 nm, per device | group_E, synthesis | E-07 | no |
| 3 | C-02 omitted the 4.64 eV hybrid-functional value that [13] also quotes | added | group_C, synthesis, citations.json | C-02 | no |
| 4 | A-01 did not use the 400 °C amorphous result or weigh the broad-band reply | added; C-003 added to basis | group_A, synthesis, citations.json | A-01 | no |
| 5 | E-06 did not say that [43] links both effects to oxygen vacancies | added | group_E, citations.json | E-06 | no |
| 6 | D-01 and I-2 omitted the paper's own explanation of the two-fold current gap | added | group_D, synthesis | D-01 | no |
| 7 | Major blocks did not state the authors' likely reply | added | group_A, group_D, group_E | A-01, D-01, E-01, E-07, E-09 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (what [20] reports, in F-02 and the references section); C-015 to C-018 (the rejection-ratio benchmark, E-11, Cannot Evaluate). Also not checked: supplementary Figs. S1-S7, the published version, references [4] and [36], and the Crossref correction notices on [10] and [19], which were taken from Phase 1. No raw data were available; figure readings are approximate.
