# Verification log

Done in a fresh context: yes
Web access: yes (partial: arxiv.org, export.arxiv.org, api.crossref.org, api.openalex.org and api.semanticscholar.org were reachable; publisher sites, PubMed Central, institutional repositories and reference tables were not)

Scope: the synthesis, the citations table, the registry and the scrutiny blocks of groups A, B, D and E were read in full; group C, the methods file, the extraction file and the reference files were searched. The paper's text was read in full. The mechanical checks were run first: `verify_citations.py` (16 matches of 16) and `build_claims.py` (55 claims, 0 problems, 2 warnings).

## 1. Sources

All 16 sources in the citations table were reopened in this phase: the six arXiv full texts (C-001, C-002, C-004, C-006, C-014, C-016) were downloaded and searched, and the ten indexed abstracts (C-003, C-005, C-007 to C-013, C-015) were fetched again through OpenAlex. Every recorded quotation was matched against the fetched text by program. All matched; for C-003 the match holds once the TeX markup of the indexed abstract is removed, as the table's note already says.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Teweldebrhan and Balandin, Appl. Phys. Lett. 94, 013101 (2009), read as arXiv:0812.0571 | full_text | error | unsupported | The record and the quotation are right, and the uses for B-01, B-14 and P-26 stand. One statement attached to it in B-05 (that the comparisons [36] and [37] were "cases of beam damage with no solvent involved") is not in the source, whose samples were "cleaned using the standard procedure"; [37] was never opened. Patched in place: B-05 now says only that [36] follows damage against dose and names no solvent as a cause, and that [37] was not opened. The verdict on B-05 does not lean on this sentence. Status: corrected. |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016 (15 sources).

Checks made on the sources behind Major findings:

- C-014 (I-1): the sentence with "∆Etherm = 3.5kB T" is in the text accompanying Fig. 4 and refers to "differential conductance spectra due to the Fermi function". The source works at 0.01 to 5 K; applying the formula at 298 K is the review's own step, as `ref_C014.md` says.
- C-016 (I-5): the quotation is the last sentence of the caption of Figure S12, and the main text says the same of XPS after one hour in ambient for "all materials except TaS2". The source does not mention TiTe2.
- C-005 (I-5): only the abstract can be reached. It names WSe2, MoS2 and SnSe2 and no other material. The statements that [24] does not study TiTe2 now carry the words "by its abstract" wherever they occur.
- C-002, C-003 (I-3, I-6): 8 GPa and 5.4 GPa are in the sources as quoted; so are a = 3.76416 Å and c = 6.46711 Å at about 0.36 GPa.
- C-001 (I-7, D-04, D-05): -0.8 eV, 3.777 (6.495) Å, 92 ± 3 K and the 28 meV pseudogap at 4.2 K are in the source as quoted.

The paper's references [22], [27], [31], [32], [37], [41] and [43] appear in the review only as records looked up or as sources that could not be opened. No statement of the review rests on what they contain, so they have no entry in the citations table.

## 2. Numbers

Figure values were read again, with new scripts, from the embedded images named in the brief.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, A-02, I-6 | nitrogen fill gives 2.1-21 Torr at 1000 C, 0.003-0.03 atm | 2.14-21.4 Torr; 0.0028-0.028 atm | 0.5 and 5 Torr x 1273.15 K / 298.15 K; divided by 760 | yes |
| A-02 | 1.62 mmol Te; at least 740 Torr must be Te vapour | 1.623 mmol; 739-758 Torr | 0.2071 g / 127.60 g/mol; 760 - 21.4 and 760 - 2.1 | yes (739 rounded to 740) |
| A-01, B-13, I-3, section 6 | cited pressures about 5e4 times 1 atm | 5.3e4 (5.4 GPa); 7.9e4 (8 GPa) | 5.4 GPa and 8 GPa / 1.01325e-4 GPa | yes |
| A-03, A-09, I-7 | Te/Ti = 1.47 | 1.471 | (0.2071 / 127.60) / (0.0528 / 47.867) = 1.6230 / 1.1031 | yes |
| D-04, D-05, I-1 | kB T = 25.7 meV; 3.5 kB T = 90 meV; eleven times the gap; kB T three times the gap | 25.68 meV; 89.9 meV; 10.9; 3.12 | 8.6173e-5 eV/K x 298 K; x 3.5; / 8.22 meV | yes |
| D-03, D-05, I-1 (Fig. 9(b)) | plateau 12.9 mV wide at 5 pA and 15.5 mV at 10 pA; onsets -7.6/+5.3 and -8.7/+6.8 mV | 13.2 mV and 15.4 mV; onsets -7.1/+6.1 and -8.3/+7.0 mV | axis from tick marks (9.83 px per mV, 250 px per nA); column centroids of the red points against the zero-bias baseline | yes, within the +/-1 mV stated; one pixel is 4 pA, so the 5 pA threshold is at the limit of the image |
| D-05, I-1 | plateau is 1.6 to 1.9 times 8.22 mV | 1.57 to 1.89 (first reading); 1.61 to 1.87 (second) | 12.9 / 8.22, 15.5 / 8.22; 13.2 / 8.22, 15.4 / 8.22 | yes |
| D-03, I-1, methods Topic 6 (Fig. 9(b)) | curve reaches 1 nA "at 22 mV" | -0.99 nA at -22.0 mV; +0.88 nA at +22.0 mV; +0.99 nA at +23.5 mV | same reading | corrected to "22-24 mV" |
| D-03 (Fig. 9(a)) | slope 3.36 pA/mV, about 300 megaohm, 66 pA at 20 mV; factor of about 8 against 0.51 nA | 3.42 pA/mV, 292 megaohm, 66-71 pA; 0.51 nA; factor 7.3-7.8 | linear fit over +/-20 mV; 1 mV / 3.42 pA; 513 pA / 66 pA | yes |
| B-06, I-3, methods Topic 3 | undistorted cell along <011>: ratio 1.12; angles 63.5, 63.5, 52.9 degrees | 1.1223; 63.54, 63.54, 52.91 | g(100) = 2/(a sqrt 3) = 0.3060 per Å; g(01-1) = sqrt(0.3060^2 + (1/c)^2) = 0.3434 per Å; cos = 0.5 x 0.3060 / 0.3434; third angle 180 - 2 x 63.54 | yes |
| B-06, I-3 (Fig. 3(b)) | net vectors 37.5, 42.3 and 43.2 px; ratios 1.13 and 1.15; angles 63, 64 and 52 degrees | 37.8, 43.1 and 43.4 px; 1.14 and 1.15; 63.7, 64.5 and 51.8 degrees | spot centroids of the 162 strongest maxima outside the inset, least-squares net (78 spots within 4 px, rms 2.0 px) | yes |
| B-06 (added in this phase) | a <011> axis lies 30.5 degrees from [001] | 30.5 | arctan(3.774 / 6.415), since b is perpendicular to c | new |
| A-08, I-3, I-7 (Fig. 3(a)) | bar 105 px for 0.2 per Å; net vectors 47.1 and 47.2 px at 60.5 degrees; spacing 0.090 per Å; cell needs 0.306 per Å; factor 3.4 | bar 105 px; 47.0 and 47.4 px at 59.8 degrees; 0.0899 per Å; 0.3060 per Å; 3.40 | 47.2 / 105 x 0.2; 1 / (3.774 x cos 30); ratio | yes |
| A-08, section 2 (Fig. 3(a)) | 187 of the 200 strongest spots lie on the net | 137 of 200 within 4 px (126 within 3 px, 150 within 6 px); chance level 3 % | a different spot finder (local maxima after background subtraction), rigid net over the whole field | no: the count was not reproduced; the conclusion (one hexagonal net) was. Both readings are now given. |
| B-12, B-10 (Fig. 5) | Te 307 to 65 px, Ti 262 to 38, Cu K-alpha 112 to 56, Si absent to 92; falls of 4.7, 6.9 and 2.0 | Te 305 to 63, Ti 260 to 35, Cu 110 to 54, Si absent to 90 (each +/-5 px) | peak tops against the baseline in the image; 307/65, 262/38, 112/56 | yes |
| D-01, I-2 | 27 nm is some forty layer heights | 42 | 27.23 nm / 0.65 nm | yes |
| A-06 (chosen at random) | n x d = 6.281, 6.396, 6.424, 6.452 Å; fit c = 6.50 Å, offset +0.48 degrees, residuals below 0.03 degrees; misses +0.30, +0.09, -0.06, -0.36 | 6.281, 6.396, 6.424, 6.452; c = 6.500, offset +0.477; residuals 0.00, -0.02, +0.04, -0.02; misses +0.30, +0.09, -0.06, -0.36 | Bragg's law with 1.5418 Å; one-offset fit over c in steps of 0.001 Å | residuals corrected to "0.04 degrees or less"; the rest agrees |
| B-02 (chosen at random) | Te and Ti fall by 2.4 and 3.4 relative to Cu | 2.36 and 3.45 | (307/112) / (65/56); (262/112) / (38/56) | yes |
| C-04 (chosen at random) | sensitivity factors predict Te/Ti = 5.7 for TiTe2 | 5.70 | 2 x 5.705 / 2.001 | yes |
| C-02, C-07 (chosen at random) | anode difference 233.0 eV | 233.0 | 1486.6 - 1253.6 | yes |
| C-08, C-10 (chosen at random) | doublet splittings 6.07 and 10.39 eV | 6.07 and 10.39 | 461.07 - 455; 582.53 - 572.14 | yes |

Fig. 8(c) was also looked at again for E-02: the oxide components near 458.5 and 464 eV dominate and a weaker component near 455 eV remains, as the block says.

## 3. Quotations

All 55 claim texts were compared with the paper's text by `build_claims.py`: 53 match exactly. The two it could not find, D-04 and D-07, were checked by hand and are verbatim; the plain-text extraction drops a hyphen at a line break in each ("metalto-semiconductor", "airexposed"). D-04 is a Major finding; D-07 is Minor.

Every quoted passage of twelve characters or more in the scrutiny blocks, the synthesis, the methods file, the extraction file and the reference files was matched by program against the paper's text and the fetched sources. Not verbatim, and corrected: quotations of sources in which "×", "±" or "Å" had been typed as "x", "+/-" or "A" (A-06 and E-05 blocks, `ref_5.md`, `ref_42.md`). Left as it is: the quotation of C-003, from which TeX markup was removed, as its note says. The remaining misses were figure labels and paraphrase between two quotation marks, not quotations.

Locations were checked by page for the passages behind the Major findings and B-12 (pp. 2, 3, 4, 5, 6 and 7 of the PDF); all agree with the registry.

## 4. Consistency

None differed. After the corrections `claims.json` was rebuilt from the registry and the blocks, and a program compared it with Appendix A of the synthesis: 55 rows, the same verdict, severity, confidence and tier in each. The fifteen Major claims are the fifteen ids in the issue headings I-1 to I-8, each once. The six headline claims are all Partially Supported and Major, and section 9 describes each as established in part. The verdict counts in the synthesis (15, 24, 14, 1, 1) and the five group summaries agree with `claims.json`. No blocked claim is Supported.

## 5. Defence pass

Each severity was rated again on the rubric's tests before the given rating was compared. No verdict, severity or confidence changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Sec. II says the fill was chosen so that the pressure is above 1 atm when hot; a nitrogen back-fill is in any case a higher pressure than an evacuated ampoule, and Te vapour adds to it. | yes, in the A-01 and A-02 blocks: the fill gives 2-21 Torr, the Te contribution depends on a volume that is not given, and nothing was measured or calculated | none; re-rated Major (headline; the narrower form, a sealed-ampoule growth with a nitrogen fill, stands) | — |
| A-02 | Te vapour alone can exceed 1 atm at the top of the temperature range. | yes: the block grants that this is possible in a small tube and says why it is not shown. (This checker's recollection, not opened and not used, is that tellurium boils a little below 1000 C, which would make the claim plausible only at the top of the stated 900-1000 C range.) | none; re-rated Major (the headline A-01 rests on it) | — |
| A-09 | The (00n) pattern matches 1T-TiTe2, the SAED net is hexagonal and XPS shows Ti and Te at telluride positions. | yes: the charge had Te/Ti = 1.47, Sec. I itself says several Ti-Te phases are hexagonal, and no composition is quantified | none; re-rated Major (headline; survives as "a layered Ti-Te compound with the layer period of 1T-TiTe2") | — |
| B-05 | The attribution is hedged ("We attribute", "potentially"), and p. 5 says "from the solvent and/or air". | yes: no control exists. The rule on limitations a paper states does not lower it: no limitation is stated, and Sec. V lists sensitivity "upon exposure to solvents (chemical sensitivity)" as observed. | none; re-rated Major (a conclusion of the summary must be given evidence it lacks). One sentence about [36] and [37] was corrected (section 1). | — |
| B-06 | Fig. 3(b) is plainly not hexagonal, the caption says it is the crystal after 1-2 min, and "monoclinic-like" is a hedge. | yes: the measured net matches the undistorted cell along <011> | answered with evidence: the block now says that this needs a rotation of 30.5 degrees or another grain, and that the orientation of (a) is not established; the verdict stands because nothing in the paper separates a new phase from a change of orientation | — |
| B-07 | The start and end states are shown, and the intermediate pattern is different from both. | yes: that is why the verdict is Partially Supported | none; re-rated Major (headline; survives without the monoclinic intermediate) | — |
| B-16 | The stability of ordinary TiTe2 in air is common knowledge, and Sec. I cites [22-24] for it. | yes: the sentence itself has no reference; [24] by its abstract studies WSe2, MoS2 and SnSe2; [23] is a band-structure paper | wording qualified ("by its abstract"; "[22] was not opened"); verdict stands; re-rated Major ("against convention" in Sec. V rests on it) | — |
| E-08 | XPS shows the oxidation, and the comparison is with what is generally known. | yes, as B-16 | none; re-rated Major (the conclusion survives without "against convention") | — |
| D-01 | The two values are measured roughness values; the images were left out. | yes: without images, scan sizes or statistics the values cannot be assessed | none; re-rated Major (the headline D-02 rests on it) | — |
| D-02 | XPS in the same paper confirms a surface layer. | yes: that is why the verdict is Partially Supported and not Unsupported | none; re-rated Major (headline; survives with XPS as its evidence) | — |
| D-04 | Whatever the theory says, Fig. 9(b) shows the current suppressed near zero bias; and XPS shows TiO2, a semiconductor, on the surface. | yes: the D-04 block accepts the changed curve and the oxidised surface, and shows that a plateau this narrow cannot be a density-of-states gap at 298 K; a +/-25 mV window cannot show an oxide gap | none; re-rated Major (headline; survives as a change from an ohmic to a non-linear tunnelling curve over an oxidised surface) | — |
| D-05 | "Around 8.22 meV" was read from the flat part of the curve and is hedged. | yes: no method or uncertainty, a plateau of 13-15 mV on re-reading, and the thermal resolution | none; re-rated Major (the headline D-04 rests on it) | — |
| E-01 | The sentence is hedged twice ("possible", "suggests"), and XPS shows the surface is not pure TiTe2. | yes: the hedge is noted as appropriate; the claim still stands in the abstract as a finding, and no Ti:Te ratio exists | none; re-rated Major (headline; survives as "the exposed surface departs from TiTe2 by oxidation") | — |
| E-02 | XPS shows a TiO2-rich surface, so it is no longer a dichalcogenide. | yes: the paper's own text (Sec. IV.iv, p. 6) says the oxidised Te peaks do not "dwarf the core Te 3d peaks", and Fig. 8(c) keeps a telluride-like Ti component | none; re-rated Major (a conclusion repeated in Sec. V must be given evidence it lacks) | — |
| E-03 | The extra lobes are there in Fig. 3(b). | yes: no reflection is indexed to an oxide, and the pattern is from a different, beam-exposed sample | none; re-rated Major (the headline E-01 uses it to join the diffraction to the surface) | — |
| B-12 (Contradicted, Minor) | The axis is in arbitrary units, so the two spectra may be scaled differently and heights cannot be compared between them. | yes: the block also compares within each spectrum, where the Si peak is absent beside strong Te, Ti and Cu lines before exposure and larger than all three after | none. The verdict attaches to the Si half of the sentence; the Cu K lines from the grid are accepted in the block. Basis: Fig. 5, re-read. | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 said that [36] and [37] were "cases of beam damage with no solvent involved" and attached C-004. C-004 does not say that, and [37] was not opened. | Sentence rewritten to what C-004 supports; C-004 set to corrected (unsupported) with a note; Appendix B updated | `03_scrutiny/group_B.md`, `citations.json`, `06_synthesis.md` | B-05 | no |
| 2 | "[24] does not study TiTe2" and "no cited source says it is inert in air" were stated without their access level; [24] was read as abstract only and [22] was not opened. | "by its abstract" and "was found to say" added; [22] named as not opened | `03_scrutiny/group_B.md` (B-16 block and summary), `03_scrutiny/group_E.md` (E-08), `05_methods.md`, `06_synthesis.md` (I-5) | B-16, E-08 | no |
| 3 | The synthesis said of Fig. 3(b) "the pattern is what the original lattice looks like after a rotation", which is firmer than the block (the geometry matches; nothing excludes it). The size of the rotation was not stated. | I-3 now says "consistent with ... a rotation of about 30 degrees ... a new phase is not needed to explain it"; the B-06 block gives the 30.5 degrees | `06_synthesis.md`, `03_scrutiny/group_B.md` | B-06, B-07 | no |
| 4 | Curve (b) of Fig. 9 was said to reach 1 nA "at 22 mV" and therefore not to have been taken at the stated set point. It reaches 1 nA at -22.0 and +23.5 mV; the inference holds unless the tip was moved after stabilisation. | "22-24 mV"; "which a junction stabilised at the stated set point ... would not do" | `03_scrutiny/group_D.md` (D-03), `05_methods.md`, `06_synthesis.md` (I-1) | D-03, D-04 | no |
| 5 | "187 of the 200 strongest spots" on the net of Fig. 3(a) was not reproduced (137 of 200 within 4 px with another spot finder). | Both readings given; "most of" | `03_scrutiny/group_A.md` (A-08), `06_synthesis.md` (section 2, Appendix C) | A-08 | no |
| 6 | A-06: fit residuals "below 0.03 degrees"; the largest is 0.04. | "0.04 degrees or less" | `03_scrutiny/group_A.md` | A-06 | no |
| 7 | Quotations of sources with "x", "+/-" or "A" typed for "×", "±" or "Å". | Characters restored | `03_scrutiny/group_A.md`, `03_scrutiny/group_E.md`, `04_references/ref_5.md`, `04_references/ref_42.md` | A-06, E-05 | no |
| 8 | `run.json` gave the review's end date as its start date. | `review.finished` set from the system clock at the end of this phase; the "Review" row of the synthesis header made to agree | `run.json`, `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The phrase "no solvent involved" no longer occurs in the files of phases 0 to 6 (it remains only in this log and in the note of C-004, as the record of the error), and C-004 is cited only for what its full text says (dose rate and dose in B-01 and P-26; evolution with dose in B-14; no solvent named as a cause in B-05).

## 7. Outcome

Citation verification: all.

Sources still unverified and the statements that rest on them: none in the citations table. Three limits remain and are stated where they apply. (1) Ten sources were read as indexed abstracts only; for C-005 the statement that [24] does not study TiTe2 is an inference from its abstract, and for C-010, C-011 and C-012 what is confirmed is what the abstract does and does not contain. (2) The statements listed in Appendix C of the synthesis as recollection (X-ray line energies, usual XPS line positions and widths) were not opened in this phase either; no Contradicted verdict and no Major severity rests on them. (3) The paper's references [22], [31], [32], [37], [41] and [43] were not opened, so whether any of them supports the air stability of TiTe2 ([22]) or c = 6.415 Å ([31], [32]) is not known.

Not reproduced: the count of 187 of 200 spots on the net of Fig. 3(a) (correction 5). Everything else that was recomputed agrees within the stated uncertainty.
