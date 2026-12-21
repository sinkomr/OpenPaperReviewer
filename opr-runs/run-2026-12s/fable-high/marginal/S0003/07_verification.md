# Verification log

Done in a fresh context: yes
Web access: yes (restricted to an allowlist; pubs.acs.org and www.science.org return HTTP 403, so sources published there were read as abstracts from the OpenAlex and Crossref records)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020 (20 sources).

How each was checked in this phase:

- Collection: a search of phases 1 to 6 for citation ids, DOIs, arXiv numbers, URLs and author names found 20 outside sources, all with an entry in `citations.json`. Other works named in `01_checklist_and_references.md` are the paper's own references in the record table; the review attaches no statement to them beyond the record check.
- Records: the record lookup matched 19 of 20; for C-014 it returned HTTP 429, and the record (Giovanni et al., Science Advances 2, e1600477, 2016) was then confirmed by hand at Crossref. C-007's "title not found" is the subscript in "MoS2"; the title agrees.
- Opened again in this phase, with the recorded quotation found in the text: full text for C-001 (publisher page), C-002 (publisher page), C-004 (arXiv PDF v1), C-014 (PubMed Central XML record; the article page returned a challenge page), C-016 (OSTI accepted manuscript), C-017 (author-hosted PDF); abstract, or abstract and captions, for the other fourteen (OpenAlex, Crossref or the publisher page).
- Sources behind Major findings and the Contradicted verdict: C-002 (E-07) full text, the passage reads as quoted and continues "is indicative of strong e-p coupling"; C-001 (E-10, F-03) full text, it names PEA2PbI4 as one of its two compounds; C-004 (E-05) full text; C-016 (C-05) full text, and its Fig. 2c was looked at again: the ordinary index at 1.96 eV lies at about 2.05, consistent with the text's Δn of more than −0.3 at 600 nm; C-017 (E-10) full text; C-015 (C-03, C-05) and C-020 (D-05) abstract only, publisher pages refused. The statements attached to C-015 and C-020 are sentences of their abstracts, quoted in full, and no verdict rests on either alone.
- C-020: the sentence "this study identifies a momentum-indirect emission mechanism" is in the abstract as held by both OpenAlex and Crossref.
- C-009: the quotation is on the Extended Data Table 1 page of the article, not on the article page; the URL in `citations.json` now points there.

## 2. Numbers

Values read from Figs. 2 and 4 were recomputed in this phase from the path coordinates of the SVG conversions (axis ticks and marker centres), independently of the extraction notes.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-05, I-1: Fig. 2c, IX yield at lowest and highest power | 37.7 % at 0.63 μW; 8.1 % at 139 μW | 37.8 %; 8.1 % | marker centres against ticks at 1, 10, 100 % (28.54 pt per decade) and 1, 10, 100 μW (35.72 pt per decade) | yes |
| C-03, I-1: yield ratio at 4.47 μW | 23.1 / 0.64 = 36 | 23.2 / 0.64 = 36.0 | same markers | yes |
| C-06: yield ratio against power | 52, 43, 36, 15 at 0.63, 1.07, 4.47, 139 μW | 52.3, 43.0, 36.0, 15.2 | same markers | yes |
| C-01, C-03, C-05, C-06, I-1: count ratio IX / XA in Fig. 2a | 11.8 (energy axis) to 15.4 (wavelength axis) | 11.6–12.3; × (1.64/1.43)² = 15.3–16.2 | trapezoid integral of the blue curve below 1.565 eV (289.8 counts·eV) over the red curve, 1.55–1.75 eV (24.9) or 1.58–1.70 eV (23.9); wavelength weighting by E⁻² | yes |
| C-03: uncorrected part of the advantage | factor 2.3–3.1 | 36 / 15.4 = 2.3; 36 / 11.8 = 3.1 | division | yes |
| C-05, C-07, I-1: Fig. 2f, MoSe2/PEA | n = 34, mean 35.2 %, median 35.4 %, range 10.0–65.4 %, 13 above 40 %, one above 60 %, next 59.1 % | n = 34, mean 35.1 %, median 35.3 %, range 10.0–65.3 %, 13 above 40 %, one above 60 %, next 59.0 % | 34 marker centres against ticks at 0.1, 1, 10, 100 % (24.3 pt per decade) | yes, within 0.1 |
| C-06, C-08: mean ratio to monolayer MoSe2 | 35.2 / 0.60 = 59 | 35.1 / 0.594 = 59.1 (n = 15) | same | yes |
| C-08, D-05, I-2: mean ratio to WSe2/MoSe2 | 35.2 / 0.49 = 71 | 35.2 / 0.49 = 71.8; from the unrounded means 35.11 / 0.491 = 71.6 (n = 9) | division | no: 72, not 71. Corrected (row 1 of section 6) |
| D-02, D-04, D-05, I-2: count ratio IX_T/P to IX_T/T, Fig. 2d | about 30 (32) | 31.6 (30.9–33.4 for an upper limit of 1.52–1.45 eV on the WSe2/MoSe2 band) | 268.9 counts·eV below 1.565 eV over 51.1 / 6 = 8.51 counts·eV below 1.50 eV | yes |
| D-03: share of the IX band in the WSe2/MoSe2 spectrum | about half | 8.51 / 16.98 = 0.50 | same curve, whole range | yes |
| D-04, I-2: Fig. 2e | 288 maximum at 4.5 μW, 116 minimum, 250 at 12.5 μW; 250 / 30 ≈ 8 | 288 at 4.47 μW, 116 at 139 μW, 250 at 12.5 μW; 250 / 31.6 = 7.9 | nine marker centres; ticks at 100 and 1000 (61.24 pt per decade) | yes |
| D-05: radiative lifetime implied for IX_T/P | 12 to about 120 ns | 4.2 / 0.35 = 12.0 ns; 43 / 0.35 = 123 ns | decay constant divided by yield | yes |
| D-05 (added in this phase): ratio if all 27 devices are averaged | above 200 | 35.2 / (0.49 × 9 / 27) = 215 | non-emitting devices counted as zero | new |
| E-05, I-3: S·ħω from the fit | 205 meV | 18.1 × 11.3 = 204.5 meV | product | yes |
| E-05, I-3: effective phonon of the calculation | 21.9 meV; Ed / (S·ħω) = 1.96 | 401 / 18.3 = 21.9 meV; 401 / 204.5 = 1.96 | division | yes |
| E-05: widths from the paper's equation | 138 meV (80 K), 192 meV (180 K); 231 meV at 80 K for the calculated pair | 138.1, 192.1; 230.6 | 2.36 √S ħω √coth(ħω / 2kBT), kB = 0.08617 meV/K | yes |
| E-05: ħω / 2kBT and departure of coth from 1/x | 0.82 to 0.36; 21 % to 4 % | 0.82, 0.36; 21.4 %, 4.4 % | x·coth x − 1 | yes |
| E-05, I-3: alternative fit | (66 meV)² + 187 meV²/K · T through both ends; S·ħω ≈ 195 meV | 139.0 meV at 80 K, 195.0 meV at 180 K; 187 / (2.36² · 2kB) = 194.8 meV | high-temperature limit of the same equation | yes |
| E-05: Fig. 3e end points (raster) | ≈ 139 and ≈ 195 meV | ≈ 139 and ≈ 194 meV | figure looked at again; 26.7 px per 10 meV between the 150 and 180 ticks | yes |
| E-02, I-3: Fig. 3c (raster) | electron density on about two Mo atoms; hole density on every Pb–I unit drawn | the same: cyan on two adjacent Mo of seven drawn; yellow along all four Pb of the perovskite layer | panel looked at again at 400 dpi, enlarged; caption gives electron cyan, hole yellow | yes |
| E-03, I-3: emission energy implied by Fig. 3d | near 1.0 eV, 0.47 eV below the observed band | 70.9 + 401 = 472 meV; in Fig. 3d the excited-state minimum is near 1.39 eV and the ground state there near 0.40 eV, a vertical gap of about 0.99 eV | sum, and figure looked at again | yes |
| E-07: ratio of the values of ref. 36 to 0.4 | four to eight times | 1.6 / 0.4 = 4.0; 3.1 / 0.4 = 7.8 | division | yes |
| E-10, I-3: spread among the 34 devices | factor 6.5 | 65.4 / 10.0 = 6.5 | division | yes |
| C-05, I-1, methods: pump intensity at the MoSe2 on the flake, relative to bare oxide | 0.17 at 65 nm; 1.08 to 0.06 for 20–80 nm | 0.173; 1.078 (20 nm) to 0.061 (80 nm); 0.15–0.20 at 65 nm for n = 2.10–2.00 | normal-incidence squared modulus of (1 + r) at the top surface of air / PEA (n = 2.05) / 300 nm SiO2 (1.457) / Si (3.88 + 0.02i) at 633 nm, over the same without PEA (1.407) | yes |
| C-05, methods: change in out-coupling | 0.6 to 2.2 | 0.65 (20 nm) to 2.08 (80 nm) | same quantity at 850 nm on the flake (n = 1.94) over 756 nm on bare oxide | yes |
| F-01, F-03, I-4: Fig. 4a peak energies and widths | 1.39–1.80 eV; 126–161 meV | 1.388–1.796 eV; 124–160 meV | six curves, 4 meV bins, contiguous half-maximum width | yes, within the bin |
| F-01, I-1: monolayer WS2 lines | 2.04 and 2.08 eV, above 1.959 eV | 2.037 and 2.082 eV; 1239.84 / 633 = 1.959 eV | local maxima of the orange curve | yes |
| F-02, I-1, methods: count ratio WSe2/PEA to monolayer WSe2, Fig. 4a | 15 | 11.4 over the whole plotted monolayer curve (12.9 counts·eV); 14.0 for 1.60–1.80 eV; 19.8 for 1.68–1.78 eV; heterostructure 147.1 counts·eV | trapezoid integrals | in part: 15 lies inside a range of 11–20 set by the integration window. Corrected (row 2 of section 6) |
| F-02: reported PLQY per integrated count, heterostructures against monolayer WSe2 | within a factor of 1.6; 4.5 to 7 times lower for the monolayer; correction factor about 6 | spread 1.76; 3.2–9.8 times lower; 87 / (11–20) = 4.4–7.6 | printed PLQY over integral | in part. Corrected (row 2 of section 6) |
| F-02, I-1: yield ratio WSe2/PEA to WSe2 | 87 | 43.4 / 0.5 = 86.8 | printed labels of Fig. 4b | yes |
| Others, chosen at random | 4.7-fold fall of the yield (C-04); 2.3 decades of power (A-06); about 90 W cm⁻² (C-05); spread of log10 yield half that of the monolayer (C-10) | 37.7 / 8.1 = 4.65; log10(139 / 0.63) = 2.34; 1 μW / π(0.6 μm)² = 88 W cm⁻²; 0.19 against 0.38 | division | yes |

Not recomputed: the exponent P^0.71 and the 59 % share of the blueshift below 12.5 μW (A-07, C-04, both Minor; Fig. 2b is a colour map).

## 3. Quotations

All 50 claim texts and every other quoted string of four words or more in the phase files (240 strings) were compared mechanically with the paper's text and with the fetched sources.

- Claim texts: 44 matched exactly. Six were not matched by the script and were compared by hand; all six are verbatim. A-08 and B-04 run across a page break (the page footer intervenes); E-03, E-08 and G-03 contain a hyphen or dash at a line break ("lattice-deformation", "Pb–I", "high-efficiency"); F-01 is intact in the text. None of the six belongs to a Major finding.
- Quotations from the paper inside the blocks of the Major findings and of E-07: all found.
- Not verbatim: one. `01_checklist_and_references.md` quoted "regardless of twist angle"; the paper has "regardless of the twist-angle" (p. 2). Corrected.
- Quotations from sources: all found. Those from C-004 and C-017 are interleaved with a second column in the PDF text and were read by eye; that from C-012 was read in the Crossref abstract.
- Not matched and left as they are: strings that join two quotations with an ellipsis (`00_extraction.md`, `04_references/ref_14.md`), the quotation of the arXiv listing's abstract in `00_extraction.md` (not rechecked), and the review's own phrases in quotation marks.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the corrections. The validator found no claim whose verdict, severity or confidence differs between its scrutiny block, the synthesis table and `claims.json`. Counts: 13 Supported, 21 Partially Supported, 2 Unsupported, 1 Contradicted, 13 Cannot Evaluate; 12 Major, 24 Minor, 1 Cosmetic; 8 headline claims.

Observation, not changed: by a plain count that includes the heading and the field list, the blocks of C-05 and D-05 are about 660 and 640 words, above the 600 of the rubric for a headline claim. The validator does not test this.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05, C-03, C-06, C-07, F-02 (I-1) | The method exists: "Details of the PLQY calculation are provided in Supplementary Note 2" (p. 4), and the collection efficiency of the setup was measured (author contributions, p. 11). A gap between count ratios and yield ratios is what a correct absorption and response correction produces. | In part. The verdict is Cannot Evaluate, not Unsupported, and the review says the correction can go either way. It said the main text gives "no collection efficiency" without noting the statement on p. 11. | answered with evidence: the sentence now says that no value is given and that the author-contribution statement says it was measured. Verdict and severity unchanged: three headline numbers need evidence that is not public, and survive as "reproducibly bright in counts". | — |
| C-06 (I-1), conditions | The power and temperature are stated: Fig. 2f caption "under ~1 μW excitation", Methods "measured at 77 K". | Yes: the review reports both and says only that the abstract omits them. On its own that point is Minor; the Major rating rests on the unavailable conversion. | none | — |
| D-04 (I-2) | The ratio is defined as an "effective" one and the model is in Supplementary Note 3. | Yes: Cannot Evaluate for that reason, with the measured input (about 30) set beside the output (250). | none | — |
| D-05 (I-2) | (a) "Efficiency" means yield, and no claim about a rate is made. (b) Counting the 18 non-emitting WSe2/MoSe2 devices would raise the ratio of means above 200, so "two orders of magnitude" is conservative. (c) The device compared is a good one: its interlayer band "dominates" (p. 4). | (a) yes: the review's narrower statement is itself one about yield. (c) yes, under D-03. (b) no. | answered with evidence: the block now gives the figure for all 27 devices and says why it does not help, since a set in which two thirds of the devices are dark, made without the steps the paper's own introduction calls necessary (p. 2), measures that set and not the class. The narrower statement is now worded "the emitting WSe2/MoSe2 devices made in this study". Verdict and severity unchanged. | — |
| E-02 (I-3) | The claim is comparative, and Fig. 3c shows the difference. An exciton is self-trapped if either carrier localizes with the lattice; the isosurface level sets how extended the hole looks. | In part: the strongest reading grants the difference. The figure was looked at again in this phase and shows what the review describes. The reply about the isosurface level cannot be tested without Supplementary Note 4, which the block says. | none. Re-rated: the mechanism in the abstract is trapping by the perovskite lattice that hosts the hole; a calculation that localizes the electron in MoSe2 weakens the support for that headline statement, which is the test for Major. | — |
| E-05 (I-3) | S is the dimensionless coupling, and 18.1 ± 2.6 against 18.3 is agreement; the fitted ħω is an "average phonon energy" and need not equal an effective mode of the calculation. | Yes: the paper defines Ed as the energy difference between the two configurations in the ground state (p. 6), which with S = Ed / ħΩ [C-004] fixes ħΩ = 21.9 meV; the paper's own equation then gives 231 meV against 139 meV measured. | none. Re-rated: a headline claim ("Both experiment and calculation reveal a Huang–Rhys factor exceeding 18", p. 3) that stands in a narrower form is Major by the rubric. | — |
| E-10 (I-3) | The paper only suggests it: "might be self-trapped" (p. 5), "a plausible explanation" (p. 6), "We suggest" (abstract). All 34 devices and seven combinations are bright, which a defect origin would not give. The band needs MoSe2 and lies 0.25 eV below the extrinsic band of PEA2PbI4. | Yes: the review quotes the hedges and says the title, the sentence judged and the section headings do not carry them; it counts the uniform brightness in favour of an intrinsic origin; its alternative is an interlayer transition through in-gap or interface states, which needs both layers. | none. Re-rated: the paper states the hedge, but its title ("Self-Trapping Enabled") and the sentence at p. 6 ("consistently support the self-trapped IX picture … enables") go on without it, so the rule for a stated limitation does not reduce this to Minor. | — |
| F-03 (I-4) | The six combinations are of the same family, so the same mechanism is the natural reading of the same width. | Yes: the analysis made for MoSe2/PEA is not repeated for any of them, and for MoSe2/PEA it does not establish self-trapping. | none | — |
| F-04 (I-4) | The sentence is hedged and states its own limit: "Although it is impractical to explore all possible material combinations, our results nevertheless suggest" (p. 7). | Yes: the block quotes both. The section heading (p. 7) and the title of Fig. 4 (p. 15) read "Universality of self-trapped IXs in TMD/2D perovskite heterostructures" without the hedge. | none. Re-rated: the limitation is stated by the paper, which would make it Minor, but the heading and the figure title go on to ignore it, and it is a headline claim that stands only in the narrower form "found in all seven combinations tested". Major. | — |
| E-07 (Contradicted, Minor) | Values of 1.6–3.1 are small beside 18, and reference [35] does report S below 1. | Yes: the sentence says 0.4 is "consistent with previously reported values"; reference [36], on the same exciton, reports values four to eight times larger and calls the coupling strong; reference [35] is on a different exciton. C-002 was opened in full in this phase. | none | — |

No verdict and no severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "35.2 / 0.49 = 71": the quotient is 71.8 (71.6 from the unrounded means) | 72 | `03_scrutiny/group_C.md` (C-08, three places), `03_scrutiny/group_D.md` (D-05, two places), `06_synthesis.md` (I-2, C-08 line) | C-08, D-05 | no |
| 2 | The count ratio of WSe2/PEA to monolayer WSe2 in Fig. 4a was given as 15 with no range; it is 11–20 depending on how much of the monolayer spectrum is integrated. The figures derived from it (correction factor "about 6", "4.5 to 7 times lower", "within a factor of 1.6") were too narrow. | "about 15 (11 to 20, depending on how much of the monolayer spectrum is integrated)"; correction factor "about 6 (4 to 8)"; "3 to 10 times lower"; "within a factor of 1.8"; the combined statement "2.3 to 6" became "2.3 to 8"; the summary of F-02 now reads "11–20-fold" | `03_scrutiny/group_F.md` (F-02), `05_methods.md`, `06_synthesis.md` (I-1), `claims.json` (rebuilt) | F-02, C-05 (through I-1) | no |
| 3 | "The main text gives no … collection efficiency" passed over the author-contribution statement that the collection efficiency of the setup was measured | the sentence now says that no value is given and that the statement says only that it was measured | `03_scrutiny/group_C.md` (C-05), `06_synthesis.md` (I-1) | C-05 | no |
| 4 | The narrower statement for D-05 read as a comparison with all WSe2/MoSe2 devices of the study; it is with the nine that emit. The reply that the dark devices raise the ratio was not addressed. | "the emitting WSe2/MoSe2 devices"; one clause added on the ratio over all 27 devices (above 200) and why it describes the reference set | `03_scrutiny/group_D.md` (D-05), `06_synthesis.md` (I-2, section 9) | D-05 | no |
| 5 | Non-verbatim quotation "regardless of twist angle" | "regardless of the twist-angle" | `01_checklist_and_references.md` | none | no |
| 6 | `citations.json`: C-014 pointed to an article page that now returns a challenge page; C-009 pointed to the article page, while its quotation is on the table page; C-004 pointed to the abstract page | URLs set to the pages actually read (PubMed Central XML record; Extended Data Table 1 page; arXiv PDF v1); notes updated for the sources opened again in this phase | `citations.json` | none | no |
| 7 | Appendix C of the synthesis did not say that the sub-agent's four sources had been opened again, or that the thin-film estimate uses handbook indices for Si and SiO2 that are not tied to a cited source | both stated | `06_synthesis.md` | none | no |
| 8 | `run.json` carried a placeholder for citation verification | `citation_verification` set to `all`, `verification_context` to `separate`, `finished` to the output of `date -u +%F` | `run.json` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Fourteen sources were read as abstracts only (C-003, C-005 to C-013, C-015, C-018, C-019, C-020); each is confirmed for the sentence quoted from its abstract or captions, and the synthesis marks what those abstracts do not settle (E-08, E-09). The paper's supplementary material was not available, which is a limit of the review and not of the citations.
