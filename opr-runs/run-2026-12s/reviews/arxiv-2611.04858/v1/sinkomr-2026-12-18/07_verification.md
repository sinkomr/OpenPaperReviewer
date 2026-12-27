# Verification log

Done in a fresh context: yes
Web access: yes

The paper's work files were read from /root/opr-work/S0004/ (the folder /home/user/opr-work/S0004/ does not exist in this environment; the file names are those given). Phase 7 opened the sources below through Crossref, OpenAlex and Semantic Scholar only; publisher sites were not reachable and were not probed.

## 1. Sources

`verify_citations.py` on `citations.json`: 19 matches and 1 mismatch before repair (C-015, first author "E37 Committee", a corporate author); 26 matches and 0 mismatches after repair. `build_claims.py` (49 claim texts): 49 exact, 0 not found, 0 problems, 0 warnings, before and after repair.

Sources named in the phase files and missing from `citations.json` were searched for (C-0nn ids, bracketed reference numbers, author names). Six were added: C-021 ([6]), C-022 ([8]), C-023 ([11]), C-024 ([40]), C-025 ([41]), C-026 ([24]).

Checked by opening (abstract through OpenAlex or Semantic Scholar): C-001, C-003, C-004, C-009, C-012, C-013, C-020 (recorded quotations found verbatim apart from glyph spacing; access level `abstract` is the level reached), C-010 and C-021 (abstracts read in Phase 7 through Semantic Scholar). The correction notice on [16] is on the Crossref record: original doi:10.1007/s10853-017-1519-2 carries "updated-by" doi:10.1007/s10853-025-11753-1, type correction, title "Correction to Evolution of ω phase during heating of metastable β titanium alloy Ti–15Mo", J. Mater. Sci. 60(46), 24049, 4 Nov 2025. Its text and the article could not be read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | [16] Zháňal et al., J. Mater. Sci. 53, 837 | metadata | could not open | none | stays unverified. Its url pointed at the correction record instead of the source: corrected to the original's record; the correction is described in the note. |
| C-005 | [33] Prima et al., J. Mater. Sci. Lett. 19, 2219 | metadata | could not open (no abstract in OpenAlex or Semantic Scholar) | none | stays unverified |
| C-006 | [35] Šmilauerová et al., Acta Mater. 61, 6635 | metadata | could not open | none | stays unverified; D-02 stays Cannot Evaluate |
| C-007 | [36] Hansen et al., JOM 3, 881 | metadata | could not open | none | stays unverified |
| C-008 | [37] Nejezchlebová et al., Acta Mater. 110, 185 | metadata | could not open | none | stays unverified |
| C-011, C-014 to C-019, C-022 to C-026 | benchmark and uncited-work sources, [8], [11], [40], [41], [24] | metadata | could not open | none | stay unverified (record only) |
| C-014 | NIST SP 960-15 | metadata | error | misattributed | author list (included "Moon", not on the record) and title corrected to the Crossref record; the paper's [31] is a different 2007 chapter. Patched in 01 and citations.json. |
| C-015 | ASTM E228-22 | metadata | error | other | title and corporate author set to the record. Patched in citations.json. |
| C-011 | Sun, Laillé, Gloriant (2010) | metadata | error | misattributed | 01_checklist_and_references.md named "Sun, Prima and Gloriant" (that is the authors of the paper's [18]); corrected to the record. |
| C-010 | [32] Bartha et al. | abstract | status error | other | recorded as `unverified` although the abstract was read; now `confirmed` for what the review says of it (a Ti-15Mo diffraction and resistance study; the 250–300 °C onset is not in the abstract and stays unverified). |
| C-004 | [23] Zháňal et al. (2015) | abstract | valid, with a caution | none | the record prints "196 • C" (minus sign lost); the −196 °C in ref_23.md is a reading, now annotated |
| F-01 text | "refs [25, 27] list [vacancies, defects] as resistance scatterers" | n/a | error | unsupported | [25, 27] were not opened; the paper's Sec. 2.2 lists vacancies and dislocations citing [25, 26] and recovery citing [25, 27]. Re-attributed to the paper's Sec. 2.2 in group_F.md and synthesis I-2. |
| G-07 text | "[6], [40], [41] (none opened; no abstract available)" | abstract | error | other | the abstract of [6] exists and was read (C-021: supports in part, no Mo trend in the abstract). Patched in group_G.md. |

Valid: C-001, C-003, C-009, C-012, C-013, C-020, C-021, and C-004, C-010 as above (9 sources, all at abstract level; for C-001, C-003, C-004 the extension to Ti-12Mo and Ti-18Mo remains outside what they cover, as the review says). Quotations in citations.json were compared with the abstracts: all present.

## 2. Numbers

Fig. 1, 2, 3 values were recomputed from the paper's text or, for plotted values, from my own reading of fig1.png, fig2.png, fig3.png (viewed in this run) and from the digitised arrays in the work folder (fig1_digitized.npz, fig2_digitized.npz).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, G-03: resistance width, 12/15/18Mo | 392, 320, 295 °C | same | 572−180, 560−240, 545−250 (paper pp. 5–6) | yes |
| I-1, G-03: DSC broad exotherm width | 380, 310, 360 °C | same | 500−120, 490−180, 520−160 (p. 8) | yes |
| I-1, G-03: dilatometry width | 440, 390, 390 °C | same | 570−130, 570−180, 560−170 (p. 9) | yes |
| G-03: 15Mo narrower than 12Mo by "50–70 °C" | 50–70 | 72, 70, 50 | 392−320, 380−310, 440−390 | yes (resistance 72, rounded) |
| G-03: 15Mo to 18Mo | −25 resistance, +50 DSC, 0 dilatometry | same | 320−295, 360−310, 390−390 | yes |
| G-03 (not stated before): 12Mo to 18Mo | not given | −97, −20, −50 °C | 392−295, 380−360, 440−390 | added to G-03 and I-1 |
| C-01: DSC integral 110–500 °C | 1570, 1054, 1149 mW/mg·°C | 1570, 1054, 1149 | trapezoid over fig2_digitized.npz | yes |
| C-01: energy | 12 600 to 18 800 J/g | 12 650 (15Mo), 18 840 (12Mo), 13 790 (18Mo) | 1 mW/mg = 1 J/(g·s); 5 °C/min = 0.0833 K/s; E = I / 0.0833 = 12·I | yes |
| C-01: sensible heat and ratio | about 220 J/g; "60 to 85 times" | 215–220 J/g; 57 to 86 times | 0.55 J/(g·K) × 390 K; 12 650/220 and 18 840/220 | yes |
| C-01: heat-capacity signal | 0.05 mW/mg; plotted effects "100 to 500 times" | 0.046 mW/mg; 4 to 25 mW/mg is 87 to 545 times | 0.55 J/(g·K) × 0.0833 K/s | yes (one significant figure) |
| 05 Topic 4: at.% Mo | 6.4, 8.1, 9.9 | 6.37, 8.09, 9.87 | n_Mo = w/95.95, n_Ti = (100−w)/47.867; x = n_Mo/(n_Mo+n_Ti); 12 wt.%: 0.1251/(0.1251+1.8384) | yes |
| B-02, G-06: initial decrease | 0.0136, 0.0232, 0.0132 | 0.0136, 0.0233, 0.0133 | npz: 1.0760−1.0624; 1.0530−1.0297; 0.9891−0.9758; plot reading 1.076→1.062, 1.053→1.030, 0.989→0.976 | yes |
| G-06, I-1: rise to the maximum | 0.0108, 0.0256 | 0.0109, 0.0258 | 1.0732−1.0624; 1.0554−1.0297 | yes |
| G-06: maximum to minimum | 0.073, 0.055, ≈0.0006 | 0.0732, 0.0554, 0.0006 | 1.0732−1.0000; 1.0554−1.0000; Ti-18Mo 1.0006 (516 °C) −1.0000 (543 °C) | yes |
| G-01, G-06: dilatometric deviation at 450–500 °C | −40, −27, −10 µm | −41, −27 to −30, −7 to −12 µm | fig3.png: 12Mo baseline 0.2455 µm/K from (135 °C, 27 µm): 104 µm at 450 °C against curve 63 | yes (±5 µm) |
| 05 Topic 3 / D-01: expansion coefficients | 6.2, 4.5, 4.9 × 10⁻⁶ K⁻¹ | 6.1, 4.5, 4.9 | slopes 0.2455, 0.180, 0.197 µm/K over 40 000 µm | yes |
| C-05, G-06: DSC peaks, endotherm | 5.9, 8.0, 5.7; −3.6, −4.2 | 6.0, 8.1, 5.8; −3.8, −4.3 | fig2_digitized.npz | yes (±0.3) |
| C-05: Ti-18Mo against Ti-15Mo integral | about 9 % | 9.0 % | 1149/1054 | yes |
| C-04, E-03, G-02: DSC rise above local minimum | 26, 6.7, 2.2 | 28.3, 6.8, 2.3 | 24.5−(−3.8); 2.5−(−4.3); 3.6−1.4 | no for Ti-12Mo: 26 corrected to 28 in C-04, E-03 and G-02 (no verdict affected) |
| F-06: DSC centres against resistance maxima | 65, 45 °C before; 80 °C after | same | 285−220, 365−320, 450−370 | yes |
| 00 Q-13, 01 P-24: Ti-18Mo dip | 0.0007 | 0.0006 | 1.0006−1.0000 (npz and plot) | no, corrected to 0.0006 in 00 and 01 (05 and synthesis already had 0.0006) |

No figure value a Major finding rests on changed.

## 3. Quotations

All 49 claim texts match the paper text exactly (script). Every other quoted string in the phase files was matched against paper_raw.txt by script after normalisation of hyphenation, spacing and punctuation, and the unmatched ones were read by hand. Not verbatim, now corrected: "outweighs phonon scattering even in Ti-18Mo" (paper: "outweighs the phonon scattering evolution even in Ti-18Mo"; 00, 05); "sufficient for a fully β microstructure" (paper: "sufficient for obtaining a fully β microstructure"; group_A); "stabilization and growth of ωiso begins …" (paper has "ωiso particles begins"; 01); "formation and growth suppressed" (paper: "formation and growth of ω phase are suppressed"; group_E); "partitioning of Mo between β and ω phases" (paper: "molybdenum"; ref_36); "ω largely dissolved" (not in the paper; paper: "dissolution of the ω phase is already close to completion"; 01 P-36). Paraphrases set in quotation marks were reworded: "all methods, less pronounced" (group_G) and the I-1 heading ("Less pronounced in all methods") in the synthesis. Quotations from sources (abstracts) match the records apart from glyph spacing. Not matchable by the script and not tied to a Major finding: figure-caption fragments split across a page number (ref_34: "A similar superposition …", read by hand and verbatim).

## 4. Consistency

Scrutiny block, Appendix A and claims.json agree on verdict, severity, confidence and tier for all 49 claims (script). Group-summary counts and the totals (26 Supported, 20 Partially Supported, 2 Unsupported, 1 Cannot Evaluate) are right. One rule failure: G-04 states Conclusion 2 (registry line "Conclusion 2: …" maps it to G-04 and G-07) but was marked non-headline, so the headline rule did not apply. Now headline: see section 6. Other headline claims: E-03, F-02, F-03, F-04, G-01, G-02, H-02 are Supported (no severity); F-01, F-08, G-03, G-06 are Partially Supported and Major, as the rubric's headline rule requires.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | The caption summarises the series; between Ti-12Mo and Ti-18Mo the DSC integral falls by 27 %, the α exotherm and the endotherm fall, and Ti-15Mo's route differs | partly (G-06 strongest reading) | answered with evidence: the 12-to-18 comparison added to C-05; Major kept | Fig. 2 and its caption, p. 7: "all thermal effects" is false for the sharper peak (5.9 against 5.7 between 12Mo and 18Mo, 8.0 for 15Mo) and the endotherm in the 12Mo-to-15Mo step; the claim must be narrowed to the integral, α exotherm and endotherm between 12Mo and 18Mo |
| G-06 | "All in-situ methods" holds from Ti-12Mo to Ti-18Mo in every technique; the middle alloy differs in processing (Sec. 2.1, Fig. 4) | yes (strongest reading; Ti-15Mo confound) | none; Major kept | Conclusion 3 says "all in-situ methods", p. 18; resistance (0.0232 and 0.0258 for 15Mo against 0.0136 and 0.0109 for 12Mo) and DSC (8.0 against 5.9) are larger in Ti-15Mo; a headline claim with only a narrower form standing is Major by the rubric's headline rule |
| G-03 | Against Ti-12Mo the interval is narrower in both other alloys (97 and 20 °C in resistance and DSC for 18Mo, 50 °C in dilatometry); Sec. 3.1 p. 6 says the interval "becomes progressively narrower" and Sec. 4.2 p. 16–17 says the early features shift up and the end "slightly" down | no (12 to 18 not given) | answered with evidence: 12-to-18 widths added to G-03 and I-1, the strongest reading and summary corrected ("to 18Mo" was ambiguous: it meant from 15Mo to 18Mo); Major kept | Sec. 3.1 p. 6 and Sec. 4.2 p. 17 state a progression; the numbers give it only in resistance (and weakly in dilatometry), non-monotonic in DSC (+50 °C from 15Mo to 18Mo, beyond the 30 °C uncertainty), so the claim "with increasing Mo" must be narrowed to Ti-12Mo against the others; headline rule gives Major |
| F-01 | Sec. 3.1 p. 6 and Sec. 4.1 p. 14 say the decrease "has previously been attributed" to ωath dissolution [23, 33], Fig. 6 confirms ωath at room temperature "and therefore support[s] the same interpretation", and the dissolution is reversible, so quenched TEM cannot show it | yes (I-2, F-01 block) | none; Major kept | the paper presents it as an attribution (pp. 6, 14), but the Abstract and Conclusion 1 state it as an observed step ("All alloys exhibited…"), so the limitation is ignored by the conclusions; no measurement here follows ωath on heating; the source for it covers Ti-15Mo only (C-004, abstract) |
| F-08 | Agreement is claimed for events seen by more than one technique, and the paper says which are seen by one only (Sec. 4.3 p. 17: ωath not visible in DSC or dilatometry; p. 15: early DSC process has no resistance manifestation); the end of ω dissolution agrees within 25 °C and first features within 10 °C | yes (F-08 block, I-3) | none; Major kept | Secs. 3.3 and 4.1 pair the Ti-12Mo events differently (pp. 9, 15) and the order of the DSC events reverses in Ti-18Mo (p. 8); "excellent" must be narrowed to the high-temperature end; headline rule gives Major |
| G-04 (new Major) | Shifted transformation temperatures at a fixed rate are themselves a kinetic effect; β stabilisation by Mo is established | partly (G-04 block, Minor) | severity raised Minor to Major by the headline rule (it is Conclusion 2); I-4 added | Sec. 4.2 p. 17 infers kinetics from the temperature shifts at one rate; the conclusion must be narrowed to temperatures at 5 °C/min |
| I-1 | see G-03, G-06, C-05 | yes | kept Major | as above |
| I-2 | see F-01 | yes | kept Major | as above |
| I-3 | see F-08 | yes | kept Major | as above |

No severity was lowered: for each Major finding the paper's passage that would answer the objection (pp. 5–6, 14, 17) either states the claim as a result (F-01, G-03, G-06) or leaves the narrower form standing, which the rubric's headline rule rates Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-04 stated in Conclusion 2 but flagged non-headline, so rated Minor | headline: yes; severity Major; issue I-4 added; row added to the headline table and "What would settle" | 02, 03_scrutiny/group_G, 06, claims.json | G-04 | no (verdict stays Partially Supported; severity Minor to Major) |
| 2 | G-03 strongest reading and summary left out the 12-to-18 widths and were ambiguous ("to 18Mo") | added 97, 20, 50 °C; reworded | group_G, 06 (I-1) | G-03 | no |
| 3 | C-05 omitted the 12-to-18 comparison | added | group_C, 06 (I-1) | C-05 | no |
| 4 | DSC rise of Ti-12Mo 26 mW/mg (recomputed 28) | 28 | group_C, group_E, group_G | C-04, E-03, G-02 | no |
| 5 | Ti-18Mo dip 0.0007 in 00 and 01 (0.0006 elsewhere) | 0.0006 | 00, 01 | none | no |
| 6 | Non-verbatim quotations of the paper (section 3) | made verbatim or unquoted | 00, 01, 05, group_A, group_E, group_G, ref_36, 06 | none | no |
| 7 | F-01 and I-2 attributed the defect-scatterer statement to refs [25, 27] (not opened) | re-attributed to the paper's Sec. 2.2 | group_F, 06 | F-01 | no |
| 8 | G-07 said no abstract of [6] was available | [6] read (C-021), "supports in part"; [40], [41] unopened | group_G, 06, citations.json | G-04, G-07 | no |
| 9 | C-011 authors given as "Sun, Prima and Gloriant"; C-014 authors/title not as on the record; C-015 title | corrected to the records | 01, 06 (Appendix B, uncited work), citations.json | H-03 | no |
| 10 | C-002 url pointed to the correction record; C-010 `unverified` although the abstract was read | url corrected; C-010 `confirmed` with the limit stated | citations.json, 06 (section 6, Appendix B) | none | no |
| 11 | Six sources used in the phase files had no entry | C-021 to C-026 added | citations.json, 06 (Appendix B, section 6) | F-02, F-05, G-04, G-07, A-01 | no |
| 12 | ref_23 gave −196 °C although the record lost the sign | annotated | ref_23 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the "[25, 27]" attribution, the "no abstract" statement on [6], the C-011 and C-014 author lists, and the non-verbatim quotations were removed or corrected).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-002 ([16]; A-01, B-01, B-03, B-05, E-11, F-03, with a correction notice of unknown content), C-005 ([33]; F-01), C-006 and C-007 ([35], [36]; D-02, F-02), C-008 ([37]; F-01), C-022 and C-023 ([8], [11]; F-02, F-05), C-024 and C-025 ([40], [41]; G-04, G-07), C-026 ([24]; A-01), the 250–300 °C onset taken from [32], and the benchmark items P-24 to P-36 (C-011, C-014 to C-019, judgement of standard practice). No Contradicted verdict and no Critical severity exists, so none rests on an unverified source.
