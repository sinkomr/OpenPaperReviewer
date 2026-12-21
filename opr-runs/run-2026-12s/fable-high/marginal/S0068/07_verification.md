# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files, the paper and the method, but not the reasoning that produced Phases 0 to 6. The record lookup (`verify_citations.py`) and the claim check (`build_claims.py --paper … --write`) were run before any reading, and again after the corrections.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

All ten records match on first author, year and title (`verify_citations.py`: 10 matches; no correction or retraction reported). What was opened in this phase:

- C-001 (Ref. 28, Liu et al.): the open-access article page, full text. Found as quoted: zero resistance "within the measurement resolution" at 5.73 K; "zv = 3.42 ± 0.25" for 500–700 mK; data to 60 mK; re-entrance at "magnetic field slightly >3.3 T"; the boundary "bends down at low temperatures <2.44 K" and is "quantitatively consistent with the theoretical expectation"; "the critical exponent zv of anomalous QGS diverges with decreasing field, which is opposite to normal QGS"; crossings from 3.29 to 4.15 T; the 3.5-ML film; the abstract sentence quoted in the citations table.
- C-002 (Ref. 41, Yadav et al.): the open-access article page, full text. The quoted sentence is in the abstract; the granularity-based model and the single-particle density-of-states argument are as the review describes; the word "Griffiths" does not occur in the article.
- C-003 (Ref. 27, Wang et al.): arXiv:2312.07354, full text. Found: "turns upward and deviates significantly from the WHH formula at lower temperatures"; "although the long-range superconducting order is destroyed, superconducting rare regions emerges"; "High quality filters are used in these works to exclude the influence of external high frequency noises"; Bc* = 2.64 T (Ga) and 3.28 T (NbSe2) in its table.
- C-004 (Ref. 46, Kovács and Iglói): arXiv:1005.4740, full text. Found: ν = 1.24(2), ψ = 0.48(2), νψ = 0.60(6).
- C-005 (Tamir et al.): arXiv:1804.04648, full text. Found: "this metallic state can be eliminated by filtering external radiation"; saturation with increasing current "can naturally be attributed to Joule heating".
- C-006 (Ref. 32, Poojary et al.): arXiv:2603.00954, full text and its Fig. 5. Found: the two quoted sentences on Js; Js shown only for 55 nm and 23 nm Nb2.5Sn films, about 32 K and 8 K at low temperature in Fig. 5(b); the crossover to an insulating state "at a thickness of approximately 11 nm"; "this effect becomes significant when Js is of the order of or less than the superconducting energy gap"; "a new material to explore disorder-driven quantum phase transitions".
- C-007 (Giazotto et al.): arXiv:cond-mat/0508093, full text. Found: Eq. (24), Pcoll = ΣV(Te⁵ − Tph⁵); "With typical values for Cu, Σ = 2 · 10⁹ WK⁻⁵m⁻³"; Table I of measured Σ.
- C-008 (Ref. 43, Postolova et al.): the open-access article page; only the abstract was read. The quoted sentence is there.
- C-009 (Ref. 29, Wang et al.): the publisher's site refuses requests from this environment. The abstract was read from the OpenAlex record of the article. Access changed from metadata to abstract, status from unverified to confirmed for the statement the review now attaches to it (an anomalous boundary at the LaAlO3/KTaO3(110) interface). The abstract does not mention spin-orbit interaction; that part of the paper's claim E-05 remains unchecked and the review says so.
- C-010 (Ref. 45, Del Maestro et al.): new entry. The E-07 block stated what this source concerns although only its record had been confirmed. The arXiv abstract (arXiv:0802.3900) was read and supports the statement ("a quasi-one dimensional wire").

The arXiv listing of the paper under review was opened again: one version (v1, 10 December 2026), "20 pages, 5 Figures", no ancillary files. The supplementary figures remain unavailable, as C-01 and A-08 say.

## 2. Numbers

Every figure the review derived that a Major finding rests on was recomputed, and seven others. Constants: Φ0 = 2.068 × 10⁻¹⁵ Wb, RQ = h/4e² = 6.453 kΩ.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, D-06, synthesis I-1 | 21 kΩ is 3.3 times the quantum resistance | 3.27 | 21.1 kΩ / 6.453 kΩ | yes |
| B-08 | residuals of 7 %, 13 %, 83 % (drop of 17 %) | 6.8 %, 13.2 %, 83.1 % | 1.0/14.8; 2.7/20.4; 21.1/25.4 | yes |
| B-03, synthesis I-4 | zero-field ratio 1.37 (37 %) | 1.371 | 14.4 kΩ / 10.5 kΩ | yes |
| D-08, methods Topic 3, I-4 | same-thickness data sets differ by 15–60 % | 15 %, 59 %, 20 % | 10.7/9.3; 14.8/9.3; 20.4/17.0 | yes |
| C-05, C-06, synthesis I-2 | Bc2 of 21–37 T from ξ = 4–3 nm | 20.6 T, 36.6 T | Φ0/(2πξ²) | yes |
| C-05, D-06 | one flux quantum through 1.07–0.39 µm at 1.8–13.7 mT | 1.07 µm, 0.389 µm | √(Φ0/B) | yes |
| C-02, synthesis I-2 | lowest temperature a factor 2.5–5.5 below the turn | 2.5, 5.5 | 1.0 K/0.4 K; 2.2 K/0.4 K | yes |
| C-02 | Ref. 28 reaches a factor of about 40 below its turn | 40.7 | 2.44 K / 0.060 K | yes |
| C-03 | curve values 0.62, 0.98, 1.29, 1.72, 2.06 | 0.62, 0.98, 1.29, 1.72, 2.06 | 0.96 × (2.46 − B)^(−0.6) at 0.37, 1.50, 1.85, 2.08, 2.18 T | yes |
| D-03 | curve reproduces 10.6 at 1.35 T and 2.3 at 2.37 T, overshoots the four high-field points | 10.55, 2.48; 1.53, 1.35, 1.29, 1.28 against 1.3, 1.0, 0.8, 0.7 | 2.65 × (B − 1.25)^(−0.6) | yes |
| D-07 | curve gives 2.9 at 2.2 mT | 2.86 | 1.65 × (2.2 − 1.8)^(−0.6) | yes |
| D-08 | peak crossing field falls by a factor of 160 | 163 | 2.23 T / 13.7 mT | yes |
| D-03, C-05 | Bc* exceeds the coldest crossing by 0.23 T | 0.23 T | 1.25 T − 1.02 T | yes |
| D-02 | fall of the 12 nm crossing field, 3.6 T | 3.66 T | 4.68 T − 1.02 T, with the peak value printed in Fig. 4(c) | no: the peak was taken as 4.66 T; corrected to 4.68 T and 3.7 T |
| B-07, methods Topic 2 | electron temperature 0.6–0.9 K at 10 µA per mm, 0.40–0.44 K at 1 µA per mm | 0.57, 0.67, 0.91 K; 0.40, 0.41, 0.44 K | Te = (Tph⁵ + (I/W)² Rsq/(Σt))^(1/5), Rsq = 15 kΩ, t = 12 nm, Tph = 0.4 K, Σ = 2.4, 1, 0.2 × 10⁹ W m⁻³ K⁻⁵; all 18 table entries recomputed | yes |
| B-06, methods Topic 5 (other) | 58 Ω per tesla (42–73); 0.26 T and 0.52 T; 0.1 % | 57.7 (42.3–73.1); 0.26, 0.52; 0.10 % | 75 Ω/(3.0 − 1.70) T; 15 Ω and 30 Ω divided by 57.7 Ω/T; 15 Ω/15 kΩ | yes |
| A-06 (other) | EJ of 4.5 K and 1.4 K; EC of 56–93 K | 4.54 K, 1.36 K; 55.7 K, 92.8 K | (RQ/2RN) × 1.76 × 12 K at 15 and 50 kΩ; e²/(2 · 4πε0 · 6 · r)/kB for r = 25, 15 nm | yes |
| A-05 (other) | rise of 3.7 % | 3.7 % | (15.56 − 15.0)/15.0 kΩ, values re-read from Fig. 1(b) | yes |
| A-09 (other) | ξ of 3.1 nm and 5.5 nm | 3.07 nm, 5.47 nm | √(Φ0 × 0.2/(2πB)) for B = 7 T and 2.2 T | yes |
| E-04 (other) | gap scale of about 16 K | 15.8 K | 1.76 × 9 K | yes |
| B-05 (other) | nine of twelve crossings at 1.2–2.8 K, 30–70 % of 4 K | 9; 30 %, 70 % | points of Fig. 3(a); 1.2/4, 2.8/4 | yes |
| synthesis section 2 (other) | "All 44 reference records that could be looked up match" | 45 looked up | Phase 1: 45 looked up, 44 match fully and Ref. 27 through its arXiv identifier | no: corrected to 45 |

Values read off figures that a Major finding rests on were read again from panels cropped at 400 dpi (and one at 800 dpi). They agree with the review within its stated reading uncertainty: Fig. 4(e) (zero-field maximum 25.4 kΩ near 2.9 K, shallow minimum near 21.1 kΩ at 0.7–0.9 K, about 21.2 kΩ at the lowest temperature; minima in 2.5–10 mT near 1.05–1.7 K); Fig. 4(g) (11 points, peak 13.7 mT at 2.0 K, coldest 1.4 mT at 0.5 K); Fig. 4(c) (19 points, coldest about 1.02 T at 0.4 K, 1.75 T at 1.0 K); Fig. 4(d) (seven points, 10.6 at 1.35 T, next 2.3–2.4 at 2.37 T; "Bc* = 1.25 T" printed); Fig. 4(h) (seven points, largest 2.4 at 2.2 mT; "Bc* = 1.8 mT" printed); Fig. 3 (peak 2.23 T at 1.0 K, coldest points 1.80 T and 1.70 T; "Bc** = 2.46 T" in panel (b), "Bc* = 1.70 T" in panel (c); 8.8 at 1.81 T, 2.7 at 2.08 T, 2.1 at 2.17 T); Fig. 2(a) and 2(c) (10.5 and 14.4 kΩ at 16 K; about 0.15 kΩ and 1.0 kΩ at 0.4 K); Fig. 4(a) (about 2.7 kΩ at 0.4 K in zero field, 20.4 kΩ near 12 K); Fig. 4(b) (the 0.4, 1.0, 1.2 and 1.4 K isotherms lie within a line width of one another from about 0.6 T to 2.8 T). One value did not agree: the peak of Fig. 4(c) is labelled 4.68 T in the panel, and the review used its pixel reading of 4.66 T.

## 3. Quotations

All were compared. The 43 claim texts were matched against the paper's text by `build_claims.py`: 33 exact, 8 as words only, 2 not found. The ten that were not exact were checked by hand against `paper.txt` and the page images, and all are verbatim. The differences come from the text extraction: superscript citation numbers (B-05, E-05), a line or page break inside the sentence (A-03, B-08, D-01), a hyphen at a line break (D-03, E-02), and symbols lost or changed in extraction (D-05, E-03, E-04: Ω and the italic Js; D-03: the italic zν). Locations (page numbers and figure panels) were checked for every claim against the page markers of `paper.txt`; none was mislocated.

A further 206 quoted strings in the phase files (quotations from the paper and from the sources) were matched mechanically against the paper's text and the texts of the sources opened in this phase. Nineteen were not matched by the program; each was checked by hand. They are verbatim quotations broken in extraction (a page number, a subscript, a two-column layout, superscript powers), text between two quotations picked up by the pattern, or the review's own words in quotation marks ("resistance falls on cooling"). None was not verbatim and none was mislocated.

## 4. Consistency

After the corrections, `build_claims.py` reports 0 problems and `claims.json` was built from the registry and the blocks. Verdict, severity and confidence agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json` for all 43 claims. One row was changed in all three places in this phase: D-03 (Unsupported to Partially Supported). Counts: 9 Supported, 26 Partially Supported, 6 Unsupported, 0 Contradicted, 2 Cannot Evaluate; 0 Critical, 14 Major, 20 Minor. Each of the 14 Major claims appears in exactly one issue heading (I-1 to I-4).

By a count that includes the heading, the quoted claim and the result lines, some blocks are slightly over the rubric's length limits (B-07 and C-05 at about 602 words against 600; A-06, B-03, B-06, C-03, D-03, D-06 and D-08 at 355–390 against 350). They were over before this phase and were not cut further, because nothing in them is redundant; the edits of this phase shortened B-07 and C-05 and lengthened D-03 by eight words.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Both data sets are the 13 nm film, and Figs. 2(b) and 2(d) differ plainly; the 12 nm result shows that the authors know disorder matters. | yes, in the block: the two zero-field curves differ by 37 % at 16 K (re-read: 10.5 and 14.4 kΩ), so the sets are not one film in one state | none; severity re-rated Major: the direction dependence is stated as a result in the Introduction and the Summary and needs both orientations on one sample | — |
| B-05 | A band of crossings instead of one point is the accepted sign of a Griffiths phase (Refs. 17–23, 27), and the paper says only "suggests". | yes, in the block: Ref. 27 pairs the crossings with a diverging exponent [C-003, re-read], and a broad two-step transition gives a band without rare regions [C-002, re-read] | none; Major, since the headline claim C-05 rests on it | — |
| B-07 | The crossing field of isotherms is the usual working definition of a critical field; the anomalous branch of Ref. 28 is also a line of minima; and the 11 nm zero-field curve is a plateau, not a minimum. | in part | answered with evidence: Fig. 4(e) re-read; the zero-field minimum is only about 0.2 kΩ deep, the minima in 2.5–10 mT are 0.5–1.9 kΩ deep, and the block and I-1 now say so. The differences from Ref. 28 (zero resistance, re-entrance only above 3.3 T, a model) were confirmed in the source. Major by the headline rule | — |
| B-08 | Fig. 1(a) and Fig. 2(a,b) show the 13 nm film reaching zero resistance, and the 12 nm film loses 87 % of its resistance. | in part: the block said "None reaches zero" | answered with evidence: the Fig. 2(a) data set falls to about 0.15 kΩ but is the one with no field-driven transition; the set with the transition (Fig. 2(c)) keeps about 1 kΩ. Block, I-1 and section 9 now say so. Major by the headline rule | — |
| C-01 | The collapses are in the supplementary file, and the procedure is the standard one. | yes: the verdict is Cannot Evaluate, not a negative one; the arXiv listing was opened again and has no supplementary file | none; Major, since every exponent of the headline claim C-02 needs this evidence | — |
| C-02 | zν reaches 8.8 and 10.6, more than the 3.42 of Ref. 28; no finite data set shows an infinity; the two 13 nm panels are the two branches of the boundary. | in part: the block counted "one field, two values" as an unexplained inconsistency | answered with evidence for the rest (single points, no uncertainties, collapses unavailable, 2.4 at most for 11 nm). The "one field, two values" objection was withdrawn: Fig. 3(a) shows a dome, so 2.08 T lies on both branches. Major by the headline rule | — |
| C-05 | The analysis and fit are those of accepted reports, and the fitted Bc* agree with the lines within the uncertainty of the coldest crossings. | in part | answered with evidence and wording narrowed: the comparison is of plotted values without uncertainties, between isotherms that nearly coincide; it is now called an inconsistency to resolve. The verdict also rests on the divergence not being shown and on the 11 nm film at 21 kΩ, so it stands. Major by the headline rule | — |
| D-03 | Fig. 4(d) shows zν rising fifteen-fold toward 1.25 T along the fitted curve. | no: Unsupported did not fit the block's own strongest reading, nor the verdict given to C-02 on the same kind of evidence, and it leaned on the comparison of Bc* with the coldest crossing, which is weaker than stated | verdict lowered: Unsupported to Partially Supported. Severity stays Major: the headline claim C-02 has to be narrowed if the 12 nm value is one unverifiable point | Fig. 4(d), p. 10: six points rise from 0.7 at 4.62 T to 2.3 at 2.37 T and a seventh is 10.6 at 1.35 T. The weaker statement, that the effective exponent rises steeply toward low field on the cold branch, is established; the divergence and "hallmark of infinite-randomness criticality" are not |
| D-06 | The paper itself says the 11 nm film saturates near 20 kΩ, and the crossings and the dome are in Fig. 4(f,g). | yes, in the block and in methods Topic 1: the limitation is stated on p. 11, but the Summary goes on to count the film among those with a transition and to quote its critical field | none; Major (a stated limitation that the conclusions ignore is not lowered by the rubric's rule) | — |
| D-07 | 1.8 mT is the fitted value printed in Fig. 4(h), and crossing fields of 1.4–13.7 mT are measured. | yes | none beyond wording ("coldest plotted crossing"); Major: "the critical field is reduced to as low as 1.8 mT" does not stand as written for a film at 21 kΩ | — |
| D-08 | Three films of rising sheet resistance show field scales from tesla to millitesla, and the caption gives each orientation. | yes: mixed orientations, and same-thickness data sets that differ by 15–60 % (re-read) | none; Major: the tuning conclusion of the Discussion and Summary needs same-orientation data | — |
| E-01 | "We attribute" states an interpretation; it rests on the Js trend of Ref. 32 and on the granular structure, and Js cannot be measured on a film at 20 kΩ. | yes, in the block (which notes the last point itself) | none; Major by the headline rule | — |
| E-02 | With only moderate spin-orbit coupling, fluctuations are the remaining candidate. | yes: p. 11 says only "expected to be moderate" and "may not be"; nothing is measured | none; Major: the Summary's exclusion of a cause must be weakened to the hedged form of p. 11 | — |
| F-01 | A new material with the phenomenology of accepted Griffiths systems is a new platform. | yes; blocked by C-05 and B-07 | none; Major by the headline rule | — |

No finding is Critical and no verdict is Contradicted, so nothing rests on an unverified source in the sense of the method's rule.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 was Unsupported, although its block states a narrower form that holds, C-02 is Partially Supported on the same kind of evidence, and the verdict leaned on correction 4 | Verdict set to Partially Supported; summary rewritten to say what holds; counts and group summary updated | 03_scrutiny/group_D.md, 06_synthesis.md (Appendix A, counts, Appendix C), claims.json | D-03 | yes: Unsupported to Partially Supported (severity Major kept) |
| 2 | "One field, 2.08 T, carries two values" was listed as an unexplained inconsistency; the paper's Fig. 3(a) answers it (the boundary is a dome, and Figs. 3(b) and 3(c) are its two branches) | Reworded as a description; what remains is that the paper does not say which isotherms each point comes from | 03_scrutiny/group_C.md (C-02), 05_methods.md (Topic 6), 06_synthesis.md (I-2), 00_extraction.md (Q-10) | C-02 | no |
| 3 | D-02 argued that the cold 12 nm crossings are insensitive to offsets because they lie on the steep part of the isotherms. The sensitivity depends on how fast the difference between two isotherms changes, and these isotherms nearly coincide, as C-02 and D-03 themselves say | Reasoning replaced: the fall is established because the R(T) curves of Fig. 4(a) show the minima directly; the three coldest crossings are marked as less certain | 03_scrutiny/group_D.md (D-02), 06_synthesis.md (section 2), 05_methods.md (Topic 5) | D-02 | no |
| 4 | The statement that the fitted Bc* "disagree with the measured lines" and "cannot" lie above the coldest crossing was given without the caveat that follows from correction 3 | Now "as plotted", with the caveat that neither value has an uncertainty and that the coldest crossings are between nearly coincident isotherms: an inconsistency to resolve, not a disproof | 03_scrutiny/group_C.md (C-05), 03_scrutiny/group_D.md (D-03, D-07), 05_methods.md (Topic 7), 06_synthesis.md (I-2) | C-05, D-03, D-07 | D-03 only (see 1) |
| 5 | The peak of the 12 nm line was given as 4.66 T (a pixel reading); the panel prints 4.68 T | 4.68 T everywhere it is used; the fall becomes 3.7 T | 03_scrutiny/group_B.md (B-07), 03_scrutiny/group_D.md (D-01, D-02), 06_synthesis.md (section 2) | B-07, D-01, D-02 | no |
| 6 | B-08 said "None reaches zero" without the 13 nm data set of Fig. 2(a), which falls to about 0.15 kΩ | The block, I-1 and the section 9 row now say that no data set with the transition reaches zero, and name the Fig. 2(a) set | 03_scrutiny/group_B.md (B-08), 06_synthesis.md (I-1, section 9) | B-08 | no |
| 7 | The zero-field minimum of the 11 nm film was described as "present at zero field" without its depth (about 0.2 kΩ, at the limit of reading; the paper calls it a plateau) | Depth stated for zero field and for 2.5–10 mT; "present at zero field" changed to "runs to zero field" | 03_scrutiny/group_B.md (B-07), 06_synthesis.md (summary, I-1), 05_methods.md (Topic 5) | B-07, D-06 | no |
| 8 | C-009 (Ref. 29) was unverified, record only | Abstract read from the OpenAlex record: access abstract, status confirmed for the existence of the second precedent; E-05 now reports what the abstract says and that it names no spin-orbit cause. Citation verification changed from partial to all | 03_scrutiny/group_E.md (E-05), 04_references/ref_29.md, 06_synthesis.md (header, sections 4 and 6, Appendices B and C), citations.json, run.json | E-05 | no |
| 9 | E-07 said what the paper's Ref. 45 concerns with only its record confirmed, and the source had no entry in the citations table | Abstract read (arXiv:0802.3900); entry C-010 added; block and synthesis cite it | 03_scrutiny/group_E.md (E-07), 06_synthesis.md (section 6, Appendices B and C), citations.json | E-07 | no |
| 10 | Synthesis: "All 44 reference records that could be looked up match"; Phase 1 looked up 45 | Corrected to 45, with Ref. 27 matched through its arXiv identifier | 06_synthesis.md (section 2) | none | no |
| 11 | D-03 said that Ref. 28 gives "several points on the rising part of its curve"; that is a reading of a figure of the source, which the text opened in this phase does not confirm | Replaced by what the text states: an uncertainty on the exponent and data to 60 mK | 03_scrutiny/group_D.md (D-03) | D-03 | no |
| 12 | The E-05 basis line carried a parenthesis that made `claims.json` record the citation id as a location in the paper | Basis line now lists the citation ids only | 03_scrutiny/group_E.md (E-05), claims.json | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

No source was marked as an error. The same search confirmed that no phase file still describes C-009 as unverified or unopened, still uses 4.66 T as the peak (00_extraction.md keeps it as the pixel reading, beside the printed label), or still counts the two values at 2.08 T as an inconsistency.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Three sources were read as abstracts only (C-008, C-009, C-010). One statement of the paper stays unchecked for that reason and is marked so in E-05 and in Appendix C of the synthesis: that Ref. 29 attributes its anomalous boundary to strong spin-orbit interaction. One statement of the review is recalled and marked as such in Appendix C: that high-field superconducting magnets retain fields of mT order (checklist item P-27).
