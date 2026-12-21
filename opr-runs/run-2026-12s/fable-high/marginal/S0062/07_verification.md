# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper and the downloaded sources, and not the reasoning that produced the review. The mechanical checks were run first: the record lookup on `citations.json` (17 of 17 records match; C-001 carries a 2020 author correction, already noted) and the claim check that builds `claims.json` (39 of 39 claim texts found exactly in the paper's text).

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | no source gave an error or could not be opened | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017 (17 sources).

Every outside source cited in phases 1 to 6 is one of these 17; a search of the phase files found no other DOI, arXiv identifier, URL or named work.

How each was checked in this phase:

- Opened by the checker in full text, because a Critical or Major finding or a Contradicted verdict rests on it: C-001 (seven vortices with a zero mode, three without; levels 0, 0.65, 1.37, 1.93 meV; the remark on levels near the gap edge), C-002 (ratio 1:2.7:4.2 against 1:3:5; levels at half-odd-integer μ), C-003 (peak width 0.3 meV against a total broadening of about 0.28 meV; "about 20% success rate" in "more than 150 measurements"; model parameters taken from measurement), C-004 (preprint abstract; "about 80 % and 40 % of vortices host the ZVBS"; cross-correlations with Se density, defects and gap all small; the published abstract in the saved publisher page), C-005 (the quoted sentence is about the 1-QL film, Sec. III B and its Fig. 4a, and the film is read there as topologically trivial), C-006, C-009 (text and its Fig. 3e, rendered: the vortex-core spectrum at 8 T on a 40-unit-cell film has asymmetric subgap features and no peak at zero bias), C-010 and C-011.
- C-010 and C-011 had been read as abstracts only. The full texts (arXiv:1206.3169v2 and the open-access article) were opened in this phase: abstract, introduction or discussion, and conclusion read, the rest searched. Both support what the review says of them. Access is now `full_text`. One sentence about them was too strong and was reworded (correction 5).
- Quotation confirmed in the source text, for sources behind Minor findings only: C-007, C-008, C-013 (searched in full for "polar": it occurs only in "p-polarized"), C-014, C-016 (abstract).
- Record and abstract fetched again from OpenAlex and the quotation confirmed: C-012, C-015, C-017.

The local copies in the working folder were used after checking, from the first lines of each, that each is the paper it is filed as. Where the layout text had interleaved two columns, the PDF was converted again in reading order.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-4: flux quantum | 2068 T·nm² | 2067.8 T·nm² | h/2e = 6.62607×10⁻³⁴ / (2 × 1.602177×10⁻¹⁹) Wb = 2.0678×10⁻¹⁵ Wb | yes |
| E-02, I-4: flux quanta in the frame | 2.2, 3.4, 4.5 | 2.24, 3.35, 4.47 | 68 nm × 68 nm = 4624 nm²; 4624 × B / 2067.8 for B = 1.0, 1.5, 2.0 T | yes |
| C-07, I-2: level ratios from the text | 2.26 ± 0.37; 2.48 ± 0.60 | 2.258 ± 0.368; 2.481 ± 0.602 | 2.1/0.93 with relative errors 0.13/2.1 and 0.14/0.93 in quadrature; 1.96/0.79 with 0.22/1.96 and 0.17/0.79 | yes |
| C-07: ratios from the figure | 2.43; 2.58 | 2.43; 2.58 | 2.36/0.97; 2.04/0.79 | yes |
| C-07, C-06: spacings | 0.79, 0.93, about 1.17 meV | 0.79, 0.93, 1.17, 1.17 | 2.1 − 0.93; 1.96 − 0.79 | yes |
| C-05, I-2: width of the zero-bias peak in Fig. 2I | about 0.9 mV (crossings −0.53 and +0.40 mV) | 0.92 mV (crossings −0.54 and +0.38 mV); 0.84 mV with the higher minimum as baseline | pixel reading of the 450-dpi crop: axis −10 to +10 mV over 563.5 px; peak 1.13, minima 0.335 and 0.47; row at the half level 0.767 | yes |
| C-05: peak against the outside conductance | 1.4 to 1.8 times | 1.43 to 1.77 | 1.13/0.79; 1.13/0.64 | yes |
| C-01, C-08, D-01, I-2: slope of the dispersing branch in Fig. 3F | 0.09 to 0.10 meV/nm on each branch | −0.072 ± 0.004 and +0.090 ± 0.015 meV/nm | least-squares lines through the 21 marker centres of each branch, read from the 450-dpi crop (axes: 51.8 px/nm, 86.4 px/mV); end points alone give 0.09 for both | no: corrected (correction 1) |
| C-01, C-08, D-01, I-2: where the branch reaches zero energy | 19 to 20 nm, the vortex centre | 14.2 nm (negative branch) and 17.3 nm (positive); at the centre, 21 nm, the lines stand at −0.49 and +0.34 meV | intercepts of the same fits; centre from Fig. 3H, whose 40 nm cut runs from −21 to +19 nm | no: corrected (correction 1) |
| C-08, I-2: distance within which an ordinary branch looks unsplit | below 2, 2.6 and 4.7 nm for widths 0.37, 0.5 and 0.9 meV | 2.3, 3.1 and 5.5 nm | width / (0.072 + 0.090 meV/nm); with the review's 0.19 meV/nm: 1.9, 2.6, 4.7 | arithmetic yes; changed with the slope (correction 1) |
| C-08: splitting expected at 3 to 5 nm | ±0.3 to ±0.5 meV | ±0.2 to ±0.45 meV | 0.072 × 3 = 0.22; 0.090 × 5 = 0.45 | changed with the slope (correction 1) |
| C-10, I-2: Δ²/EF | 0.97; 0.17; 0.43 meV | 0.968; 0.171; 0.426 | 4.4²/20; 1.85²/20; 2.92²/20 | yes |
| C-03 (random): level spacing | 0.028 meV; 0.011 meV | 0.0284; 0.0114 | 2.92²/300; 1.85²/300 | yes |
| C-02 (random): kF from the modulation wavevector; slope from the paper's parameters | 1.3 nm⁻¹, about four times 0.3; 0.009 meV/nm, about ten times below the measured slope | 1.33 nm⁻¹, 4.4 times; 0.009 meV/nm, 8 to 10 times below 0.07 to 0.09 | 2.65/2; 0.3 × 0.03 | yes; wording now "eight to ten times" |
| D-01 (random): lowest level of an ordinary sequence | about 0.45 meV | 0.45 meV | 0.9/2 | yes |
| C-001 ratios quoted in C-07 (random) | 1 : 2.1 : 3.0 | 1 : 2.11 : 2.97 | 1.37/0.65; 1.93/0.65 | yes |
| Appendix A counts (random) | 7, 19, 7, 1, 5 | 7, 19, 7, 1, 5 | counted from `claims.json` | yes |

Figure values checked again by eye, because Major findings rest on them: the bright zero-bias feature in Fig. 3B runs from about 17.5 to 24 nm (agrees); the L−2 markers in Fig. 3G cluster at about −2.4 mV next to the frame edge at −2.5 (agrees); Fig. 4B to D show one bright region at 1.0 T, one bright spot and a broad raised area at 1.5 T, and two or three regions at 2.0 T, one cut by the frame (agrees).

## 3. Quotations

All 39 claim texts were matched against the paper's text by the claim check: 39 exact.

Every quoted string in the blocks of C-07, C-08, D-01, D-03, D-04, D-07, E-01, E-02, E-03, E-04 and E-06 and in the synthesis was searched in the paper's text. All quotations from the paper are verbatim and correctly located, with one exception: the Summary of E-04 quoted "controlled platform for fusion", where the paper has "controlled platform for fuse MZMs" (correction 3).

Not matched in the paper's text, and why: quotations from sources (C-003, C-004, C-005, C-009, C-010), each found in its source by hand; the reviewer's own phrases "more vortices" and "more zero modes" in E-02, which are not quotations; the paper's title, which the layout text prints as "Bi2 Te3/FeTe".

Quotations in the blocks of Minor claims were not checked beyond the claim texts.

## 4. Consistency

No claim differed in verdict, severity, confidence or tier between its scrutiny block, Appendix A of the synthesis and `claims.json`, before or after the corrections. `claims.json` was built by the claim check, not typed, and rebuilt after the blocks changed. The `used_for` lists in `citations.json` were recomputed from the files and agreed with what was there.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Every vortex whose spectrum is shown has the zero-bias peak (Fig. 2I, Fig. 3), every vortex in Fig. 4B to D is bright at zero energy, and the supplement may hold the count. | yes, in the block and I-1: no spectra for the vortices of Fig. 4, and a bright zero-energy core is what any vortex with closely spaced levels shows. The review had not said that supplementary figures numbered S1, S5 and S9 are cited nowhere and unseen. | answered with evidence: that caveat added to E-01, I-1 and Appendix C. Severity re-rated: the claim is a headline claim, no passage of the paper gives a count, and the spectra shown are for one vortex, possibly two, so no narrower universal statement stands. Critical kept. | — |
| C-07 (Major) | The paper says "approximately"; a level at zero with one pair beside it already separates an integer from a half-odd-integer sequence, and a ratio of 2 is within the quoted uncertainties. | yes, in D-01 alternatives (a) and (c): the zero level disfavours a half-odd-integer sequence, but it is the peak whose origin is in question, so the independent test is the ratio, one value of 2.3 to 2.5 with the second level at the gap edge. | answered with evidence: a cross-reference added to C-07. Severity re-rated: the abstract's "integer-quantized" must be weakened to "compatible with". Major kept. | — |
| C-08 (Major) | Fig. 3H and I follow the zero-bias peak out to 20 nm from the centre, far beyond the range in which an ordinary branch would split, and the fitted lines of the dispersing branch do not reach zero at the centre. | no | answered with evidence, added to C-08: Fig. 3H and I give a fit amplitude and no peak position, and level off at 0.15 to 0.2 of the maximum beyond about 12 nm, where Fig. 3B shows no zero-bias feature; position is given only in Fig. 3G, within about 5 nm. The second half of the reply is right and led to correction 1. Major kept. | — |
| D-01 (Major) | Discrete, non-dispersing levels near ±0.9 meV cannot come from a branch with a level spacing of 0.03 meV, so a second set of states exists; its zero-energy member with an isotropic profile is the Majorana mode. | yes: the review grants the second set and "consistent with", and names two ordinary readings (a) and (b) that the paper does not exclude. | none, apart from correction 1. Severity re-rated: the paper's own introduction says "consistent with", but its title, abstract and p. 6 go on to "compelling" and "observed", so the hedge does not lower it. Major kept. | — |
| D-03 (Major) | The two sets need two bands with very different Fermi energies (a dispersing branch against levels about 0.9 meV apart), so they come from two layers. | no | answered with evidence, added to D-03: two bands are not two layers; the tunnelling is into the top surface and a hybridized interface band is not excluded. Major kept. | — |
| D-04 (Major) | The paper calls it "a natural assignment", which is a hedge; and the cited vortex data on FeTe were taken at 8 T, so they do not bear on 1 T. | in part | answered with evidence: the abstract, p. 3 and the summary on p. 7 state the FeTe origin as a result ("two layer-derived branches ... originating from the Bi2Te3 and FeTe layers"), so the hedge is not kept; the 8 T caveat was missing and was added to D-04 and I-3. Major kept. | — |
| D-07 (Major) | The sentence claims only that observations "support a scenario"; the paper calls the origin "puzzling" and gives a second scenario; nothing in the abstract or summary depends on it. | no | severity lowered to Minor. Verdict unchanged (Unsupported). | p. 7, "However, the origin of this MZM is puzzling"; p. 7, "may produce an effect analogous to Te annealing"; p. 7, "On the other hand, the top layer Bi2Te3 may provide a charge transfer effect ..." to "the interface regulation also offers the possibility to realize topological superconductivity in this heterojunction". The paper states the limitation itself, and its abstract and its summary (p. 7 to 8) do not assert a topological superconducting phase of FeTe, so every stated conclusion is left as it was; the layer origin is judged separately in D-04. |
| E-02 (Major) | Fig. 4B to D show one, two and three vortices at 1.0, 1.5 and 2.0 T in one area: the number is tuned by field. | yes: the block grants the tuning of the number of vortices and says that a Majorana mode in each is not shown. | none. A headline claim narrowed to the number of vortices. Major kept. | — |
| E-03 (Major) | A larger island holds more flux at a given field; this follows from flux quantization and needs no figure. | yes: "An expectation, not a result of this paper"; p. 3 says the configurations were realized "By varying the magnetic field and the lateral size of Bi2Te3 islands", and no figure compares islands. | none. A conclusion stated in the abstract, p. 3 and p. 7 that needs evidence it lacks. Major kept. | — |
| E-04 (Major) | A statement of significance; islands with one, two and three vortices are shown. | yes: the block states the narrower platform statement that the evidence supports. | none, apart from correction 3. Major kept. | — |

The Contradicted verdict on E-06 was checked against its source (C-004, full text): the source tests the link between chemical disorder and the zero-energy state and finds none. Verdict and severity kept; one sentence about the source was reworded (correction 6).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The slope of the dispersing branch in Fig. 3F was given as 0.09 to 0.10 meV/nm on each branch, and its straight-line continuation was said to reach zero energy at the vortex centre. Fits to all the markers give 0.07 and 0.09 meV/nm, and the lines stand at −0.5 and +0.3 meV at the centre. | Slopes, the point of zero energy, the distances within which an ordinary branch would look unsplit (now 2.3, 3.1 and 5.5 nm, stated as good to a few nanometres) and the expected splittings restated; "extrapolates to zero" replaced by "points back to within about 0.5 meV of zero". The argument that the branch must contribute a zero-bias peak now rests on its level spacing and on C-005, not on the extrapolation. | 00_extraction.md; 03_scrutiny/group_C.md (C-01, C-02, C-08); 03_scrutiny/group_D.md (D-01); 06_synthesis.md (section 2, I-2, section 4, section 8) | C-01, C-02, C-08, D-01 | no. C-01 stays Supported (its claim is the linear dispersion); C-08 and D-01 were re-judged and stand, because the unsplit range of ±3 nm is still inside the range in which an ordinary branch would not be resolved |
| 2 | D-07 was rated Major although the paper presents it as one of two scenarios for an origin it calls puzzling. | Severity lowered to Minor; I-3 now lists D-03 and D-04 and names D-07 as Minor; D-07 added to section 4. | 03_scrutiny/group_D.md; 06_synthesis.md (I-3, section 4, section 8, Appendix A); claims.json | D-07 | severity only |
| 3 | The Summary of E-04 quoted the paper as "controlled platform for fusion". | Replaced by the paper's words, "controlled platform for fuse MZMs". | 03_scrutiny/group_E.md; claims.json | E-04 | no |
| 4 | D-04 and I-3 called the FeTe study "the one available" measurement, which the review cannot know, and did not say that its vortex data were taken at 8 T. | Reworded to "the study the paper itself cites"; the field and film thickness added; the absence of a zero-bias peak tied to its Fig. 3e. | 03_scrutiny/group_D.md; 06_synthesis.md (I-3, section 6); citations.json (note) | D-04 | no |
| 5 | D-03 said the two sources on proximity vortices "say nothing of a topological layer"; C-011 names topological superconductivity once, as a field of application. Both had been read as abstracts only. | Reworded; access for C-010 and C-011 raised to full_text after reading them. | 03_scrutiny/group_D.md; 04_references/ref_52.md; 04_references/ref_53.md; 06_synthesis.md (section 6, Appendix B, Appendix C); citations.json | D-03 | no |
| 6 | E-06 said C-004 "attributes" the variation to the field and to neighbouring vortices; the source reports the field dependence and offers disorder of the vortex arrangement as a possibility. | Reworded. | 03_scrutiny/group_E.md | E-06 | no |
| 7 | The review said Figs. S2 to S11 are cited in the text. The text cites S2 to S4, S6 to S8, S10 and S11; numbers S1, S5 and S9 are not cited and their content is unknown. | Stated in the opening lines, in I-1, in E-01 and in Appendix C. | 03_scrutiny/group_E.md; 06_synthesis.md | E-01 | no |
| 8 | Replies the authors could make were not answered in C-07, C-08 and D-03. | Answers added (see section 5); a few words trimmed in C-07, D-01 and D-07 to keep the blocks within the rubric's limits. | 03_scrutiny/group_C.md; 03_scrutiny/group_D.md | C-07, C-08, D-03 | no |
| 9 | Appendix C counted nine articles read as arXiv preprints. | Now eleven (C-001, C-003 to C-010, C-013, C-014). | 06_synthesis.md | none | no |
| 10 | `run.json` gave citation verification as partial while the synthesis said all. | Set to `all` in both, as the citations table makes it; finish date read from the system clock. | run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was), and no remaining use of the superseded slope, extrapolation or quotation.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Six sources were read as abstracts only (C-012, C-015, C-016, C-017) or in part (C-010, C-011: abstract, introduction or discussion, conclusion, and a search of the rest); each is cited only for what the part read states.

Not checked in this phase: the bibliographic records of the paper's 48 references that were not read; values read from figures behind Minor findings, apart from those in section 2; the arXiv record for notices on the paper. No person has checked this review.
