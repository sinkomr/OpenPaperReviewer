# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

How checked: all 7 records match by identifier lookup (`verify_citations.py`; for C-002, C-004, C-005 and C-006 the script could not match the title inside the reference text, and the record titles agree by eye). The recorded quotations of C-001 and C-003 to C-007 were found in the arXiv texts; C-002's abstract was fetched again from OpenAlex. Passages behind Major findings (C-001 for C-03 and G-05, C-003 for F-04) were re-read; C-005 energies for A-05 were searched. Published versions were not opened. The paper's ref. [36], named under G-08 as not opened, and a search-result article noted in the limits support no statement, so neither has an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, section 2 | 2.2 to 2.5 mV from 0 to ±9 T | 2.45 and 2.2 mV | −5.1 → −2.65 and −2.9 (Fig. 4i, viewed again) | yes |
| E-03 | 1.55 to 1.6 mV from 1 to 9 T | 1.6 mV | +: −4.25 → −2.65; −: −4.5 → −2.9 | yes |
| G-05, I-4 | spin Zeeman 0.058 meV/T, 0.52 meV at 9 T | same | µB = 0.05788 meV/T; ×9 = 0.521 | yes (g = 2, fixed E_F) |
| G-05, I-4 | slope 0.197 ± 0.03 meV/T | 0.197 end points; 0.216 least squares | mean of polarities at 1, 3, 6, 9 T: −4.375, −4.225, −3.25, −2.775; Σxy/Σxx = 7.94/36.75 | in part: it is the end-point slope; both now given |
| G-05, I-4 | 3.4 µB, about 2.4 µB beyond spin | 3.4 to 3.7; 2.4 to 2.7 | 0.197 and 0.216 / 0.0579, minus 1 | in part; corrected |
| G-04, I-4 | K̄′ disk negative on rim, weakly positive inside | same | Fig. 6e at 1200 dpi: blue ring, pale pink centre | yes |
| F-04, I-3 | weight near +1.5 mV, hump there at 0 T | same | Fig. 4a-c; text of Sec. II C | yes |
| C-04 | s at −2.9/−3.1 mV in Fig. 3, −5.1 in Fig. 4 | about −3.1 in both Fig. 3 panels | 900 dpi crop, 3b axis 3.54 px/mV | yes |
| D-03 | tunnelling factor 0.08 | 0.081 | exp[−2(√(1.1²+0.784²) − 1.1)×5] | yes (5 Å distance assumed) |
| E-01 | s* window rise about a quarter of the B⊥ effect | 0.026/0.10 = 0.26 | Fig. 4f,g | yes |
| E-02 | µ0Ms ≈ 0.86 T | 0.857 T | 36 µB per 489.7 Å³ | yes; c now cited, not recalled |

## 3. Quotations

All 38 claim texts were compared with the paper by `build_claims.py`: 26 exact, 8 as words only, 4 not found. The 12 not exact (B-01, B-02, D-01, D-04, F-01, F-02, G-03, G-04; A-03, A-06, B-04, G-02) were read against the text. All are verbatim and correctly located; the differences are symbols, line-break hyphens, a page break (B-04) and a marked ellipsis (A-03). The paper quotations inside the Major blocks and issues ("We tentatively assign", "This may explain", "only qualitative", the abstract phrases) are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No verdict, severity or confidence differed between blocks, synthesis appendix A and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (I-5) | Two crystals were studied and one termination predominates; Appendix A has more images | in part | text now records the two crystals; Major kept: nothing says the peak was seen on both or across positions, and Appendix A is described as images | — |
| D-03 (I-1) | The body calls the assignment tentative, then field data and slab DFT support it | yes | none; the abstract and conclusion drop the tentativeness | — |
| D-04 (I-2) | Remnant frustrated bands are far from E_F and dispersive; the disks match the rhombohedral model; ref. [46] ties the nodal lines to interlayer hopping | yes | none; interlayer hopping is not varied for the Fe3Sn2 band | — |
| F-03 (I-1) | The wording is "qualitatively", and h1, h2 are declared not reproduced | yes | none; "confirms" still exceeds a windowed integration | — |
| F-04 (I-3) | s* follows \|M⊥\| and the DFT gives a peak from K̄ alone at higher energy | yes | none; valley is not measured | — |
| G-04 (I-4) | Offered as an anticipation and called qualitative | in part | Major kept under the rubric's exception: the stated caveat concerns E_F, not DOS weighting or the interior sign, and the abstract and conclusion state the attribution without it | — |
| G-05 (I-4) | The shift exceeds spin Zeeman and the body hedges with "may" | yes | none; the abstract and conclusion state it without hedge | — |
| G-06 (I-4) | Fig. 5g,h does show the main peak moving up (−6 to −3 meV) on rotating the moments | no | answered with evidence: wording narrowed to the shift above saturation; verdict and severity unchanged | — |
| H-01 (I-2) | STM plus DFT and a model is the usual standard for this kind of demonstration | yes | none; blocked by D-03 and D-04 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said no calculation gives a field-dependent shift; Fig. 5g,h gives a rotation-induced one | narrowed to the persistent shift above saturation | group_G, 06 (summary, I-4), claims.json | G-06 | no |
| 2 | End-point slope presented as "the measured slope"; range of effective moment too narrow | both slopes and ranges given | group_G, 06 (I-4) | G-05 | no |
| 3 | Did not mention that two crystals were studied | added | group_C, 05, 06 (I-5, section 8) | C-03 | no |
| 4 | Figure offset "as large as" the 9 T shift (2 against 2.2 to 2.5 mV) | "comparable to" | group_C, 06 | C-04 | no |
| 5 | A lattice constant was marked as recalled | cited to C-003 | group_E, citations.json, claims.json | E-02 | no |
| 6 | Citation verification given as partial although every source relied on was opened and confirmed | all (C-002 at abstract level, for its flat-band statement only) | 06 header, run.json | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those relied on. Lin et al. was read as an abstract only, so its spectrum was not compared (B-02 stays Cannot Evaluate). Checklist items marked "unverified judgement" cite no source.
