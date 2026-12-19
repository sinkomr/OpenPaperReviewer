# Verification log

Done in a fresh context: yes
Web access: yes

Web access was limited to arXiv, the arXiv API and the Crossref API. The arXiv API answered 429 to title searches, so record lookups for arXiv ids went through `verify_citations.py` and Crossref was used for DOIs and bibliographic searches.

## 1. Sources

Sources whose result is error or could not open (`citations.json` holds the rest). None of the review's own statements about a source was found to be wrong. Two records show a year that differs from the review's reference only because the arXiv preprint is dated differently from the journal (C-002, C-005); this is noted in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | [39] Chen et al., PRL 75, 152 (1995) | metadata (Crossref record matches) | could not open | none | stays unverified; only the origin of the sum rules is attributed to it (C-05, Minor) |
| C-008 | [12] Musicó et al., PRMaterials 3, 104416 (2019) | metadata (record matches) | could not open | none | stays unverified; the Fe 650 K end-member value, which carries 84% of every Fe-containing prediction, rests on it and is flagged in B-05, B-02 and the limits |
| C-009 | [10] Sharma et al., Ceram. Int. 50, 48200 (2024) | metadata (Crossref now matches authors, venue, pages; the record title has "new") | could not open | none | stays unverified; Mn, Ga, Al end-member values flagged |
| C-010 | [2] Mathieu et al., PRL 93, 227202 (2004) | metadata | could not open | none | F-04 stays Supported at Low confidence (title-level) |
| C-011 | [35]–[37] Wurmehl 2006; Winterlik 2008; Graf 2011 | metadata (refs. 35 and 37 match; ref. 36 not matched by a bibliographic search) | could not open | none | C-02 stays Cannot Evaluate; the Heusler-title remark is a flag only |
| C-012 | [5] Aamlid et al., JACS 145, 5991 (2023) | metadata (Crossref match, was "none" in Appendix B) | could not open | none | C-01 stays Partially Supported |
| C-013 | [9] Sarkar et al., Acta Mater. 226, 117581 (2022) | metadata (Crossref match, was "none") | could not open | none | no verdict rests on it |
| C-014 | [3] Tian et al., PRB 109, 224405 (2024) | metadata (Crossref match, was "none") | could not open | none | F-04 as above |
| C-015 | [25] Rost et al., Nat. Commun. 6, 8485 (2015) | metadata (record matches by DOI; Phase 1 lookup had been rate-limited) | could not open | none | F-05 (Cosmetic) as before |
| C-016 | [40] Teillet et al., JMMM 123, 93 (1993) | metadata (record matches) | could not open | none | new entry; it was cited for D-06 and in the Phase 1 triage but had no citations row |

Valid (opened in full text, record matched, supporting quotation checked against the downloaded text): C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

Checks of what the opened sources say, against the text in `/root/opr-work/S0119/refs/`:

- C-001 [16]: the abstract says "despite the complex structure and significant disorder, the critical exponents obtained are consistent with the mean field model"; TC = 293 K, wavelength 1.48 Å, "85% Mn3+ / 15% Mn2+", 40% Ni on one site, (200) absent and (400) seen, reduction of moments "attributed to the high disorder and local canting of spins". All as the review states. The supporting quotation recorded in Phase 4 ("It is possible that the high entropy leads to a homogeneous distribution of multiple cations") did not support the mean-field statement; it was replaced in `citations.json` by the abstract sentence above.
- C-002 [11]: Table III has "35 (AFM)" for the Cr end member, Curie-Weiss temperature −467 K, and the text says "shows a long-range antiferromagnetic ordering at 35 K". As stated.
- C-003 [14]: "TC decreases approximately linearly with Ga-concentration", 403 K at 0% and 121 K at 40% Ga, TC by a slope method. As stated. It also gives "−3.73 barns for Mn to 10.3 barns for Ni" for the coherent scattering lengths (unit label evidently a misprint for fm), which closes the Mn gap in D-03 (see section 6).
- C-004 [41]: no high-entropy alloy as subject, and a mean-field Hamiltonian only in a supplementary model of spin orientation ("The Hamiltonian is solved within the mean-field framework"). As stated; E-05 Unsupported (Minor) stands. The caveat that only the preprint was opened remains.
- C-005: Table 1 values for b_j "from Sears (1992)": O 5.803(4), Fe 9.45(2), Co 2.49(2). C-006: "The nuclear coherent scattering length of Ni was obtained as 10.3 fm". As stated.

## 2. Numbers

Values read off Fig. 5c were checked against the page images by pixel calibration of the axes (y: 3.25 px/K, x: 5.65 px/K on the 300 dpi crop) and the table beside the plot was read directly from page 6 (Cr 35, Mn 88, Fe 650, Ga 0, Al 0).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 measured TC (Fig. 5c) | 82, 296, 192, 145, 135 K | 82.5, 296.6, 192, 145.4, 135.2 K | pixel positions of the markers against the axis ticks | yes |
| B-02 predicted TC | 61.5, 257.7, 193.2, 154.6, 154.6 K | same | (35+88)/2; 773/3; 773/4; 773/5 (Ga, Al, Ti = 0); x-positions read at 61, 257, 193, 154 K | yes |
| B-02 differences | +20.5, +38.3, −1.2, −9.6, −19.6 K | +20.5, +38.3, −1.25, −9.6, −19.6 K | measured − predicted | yes |
| B-02 RMS | 21.8 K | 21.76 K (21.2 to 22.7 K for ±3 K reading error) | sqrt(mean of squared differences) | yes |
| B-02 regression | slope 1.08, intercept −8 K | 1.085, −8.2 K | least squares, measured on predicted | yes |
| B-02 drawn error bars | about ±5–7 K | ±5.4 to ±6.3 K | bar heights in pixels / 3.25 | yes |
| B-02 "four of five beyond the bars" | four | MnCr 20.5, MnCrFe 38.3, Al 9.6, Ti 19.6 K against about ±6 K; MnCrFeGa 1.2 K inside | | yes, but see section 6 (wording) |
| B-02, E-01, E-06 Fe share | 84% | 650/773 = 0.841 | Fe share of the sum of end-member TCs, equal for every Fe-containing average | yes for every Fe-containing average; not for "every predicted TC" (MnCr has no Fe): corrected |
| B-02 Fe-fraction baseline | 32 K RMS | 31.7 K (slope 589 K per unit Fe fraction, intercept 54 K) | least squares of the five TCs on the Fe fraction (0, 1/3, 1/4, 1/5, 1/5) | number agrees, conclusion drawn from it did not (see section 6) |
| B-04 | 4/5 scaling by a zero-TC component | 193.25 × 0.8 = 154.6 K | | yes |
| B-06 J means | 2.84, 3.19, 2.58, 2.21 (plot +0.20, +0.29, +13%) | 2.84, 3.18, 2.575, 2.21; 0.29/2.21 = 13% | J values read from Fig. 5b by pixel calibration (211 px per unit): Al/Ga 0.74, Cr 2.50, Mn 3.17, Fe 3.87, plotted mixtures 2.85, 3.22, 2.78, 2.49, 2.53 | yes |
| B-06 TC from Fig. 5b | Fe about 650 K, Mn 88, Cr 35 | 654, 89, 36 K | y-axis calibration (0.8 px/K) | yes |
| D-04 Mn site fractions | 43% tetrahedral (NPD) against 55% (XAS) | 0.17/0.40 = 42.5%; 0.23/0.40 = 57.5% octahedral | Table II occupancies; XAS from p.7 | yes |
| D-02 occupancy sums | 0.98 (A), 2.02 (B) | 0.22+0.20+0.20+0.12+0.17+0.07 = 0.98; 0.31+0.40+0.23+0.08+0.20+0.40+0.40 = 2.02 | | yes |
| D-06 A-site spin-only sum | 1.76 µB, 44% | 0.20×1 + 0.12×3 + 0.17×5 + 0.07×5 = 0.20+0.36+0.85+0.35 = 1.76; 0.78/1.76 = 44% | ionic spin-only values assumed (Cu2+ 1, Co2+ 3, Mn2+ 5, Fe3+ 5) | yes |
| D-06 B-site spin-only sum | 4.31 per formula unit, 2.16 per site, 89% | 0.31×5 + 0.40×3 + 0.23×4 + 0.08×3 + 0.20×2 = 1.55+1.20+0.92+0.24+0.40 = 4.31; 1.91/2.155 = 89% | assumes Table II's 1.91 µB is per B site (the table says "B-site magnetic moment") | yes, with that assumption stated here |
| D-07 weighted XMCD moments | 0.56 µB (octahedral), about 0 (tetrahedral) | 0.1604+0.2080+0.1916−0.0044 = 0.556 (0.529 with octahedral Co 0.08×−0.333); tetrahedral −0.040−0.003+0.043 = 0.000 | Table I per-atom moments × Table II occupancies | yes (Co term added to the block) |
| D-07 net NPD moment | about 3.0 µB per f.u. | 2×1.91−0.78 = 3.04 | | yes |
| D-03 scattering lengths | paper values are one tenth, O sign wrong | Ni 1.03 vs 10.3; Fe 0.945 vs 9.45; Co 0.249 vs 2.49; O −0.5803 vs +5.803; Mn −0.373 vs −3.73 | C-005, C-006, C-003 | yes; Mn now also checked (was "unverified") |
| C-05 hole counts | Co2+ 3 (paper 4), Mn mixture 5.45 (paper 5) | 0.45×6 + 0.55×5 = 5.45; 3/4 = 0.75 (Co moment 25% smaller); 5.45/5 = 1.09 | d-electron counts: Co2+ d7, Mn3+ d4, Mn2+ d5, Ni2+ d8 (2), Fe3+ d5 (5), Cr3+ d3 (7) | yes |
| D-05 peak positions | (111) near 17.5°, (200) 20.35°, (400) 41.2° | 17.55°, 20.32°, 41.3° | Bragg's law with a = 8.3950 Å and λ = 1.48 Å (λ from C-001; not stated in the paper) | yes |
| D-05 (111) gain at 3 K | two to three times the 300 K peak | about 2.3 | peak height above background in Fig. 7b, 128 against 55 px | yes |
| A-03 Shannon average radius | about 0.626 Å (Ti sample) | (0.615+0.645+0.645+0.620+0.605)/5 = 0.626 Å | recalled Shannon radii, CN 6 (unverified recollection; stated as "by my estimate" in the block) | yes, as an estimate |

## 3. Quotations

All 38 claim texts were matched against `paper_raw.txt` and `paper.txt` with `build_claims.py` and by hand. The script found 27 exactly, 4 as words only (B-04, C-01, C-02, D-07, which differ in numerals, subscripts or the citation marker) and could not find 7 (A-01, A-02, B-01, B-03, B-06, D-02, D-06). I checked those 7 and the 4 by hand against the text in reading order and the page images:

- A-01 and A-02 are verbatim; the two-column extraction interleaves a neighbouring column sentence between their words (p.3, "All diffraction patterns confirm the formation / of phase-pure materials. Rietveld refinement of the / RT-XRD reveals ... space group F d3m"). The registry has "Fd3m" for "F d3m" (spacing only).
- B-01 is verbatim except that the extraction drops the line-break hyphen ("welldefined"; the layout text shows "well-" at a line end).
- B-03 matched once whitespace was normalised; B-06 is verbatim except for the symbol Σ x_i J_i (extracted as "i xi Ji" with the summation sign on a separate line).
- D-02 ends "detectable oxygen vacancies" across a column break ("de-" and "tectable"); verbatim.
- D-06 is verbatim across a page break ("Yafet–Kittel-" on p.8, "type canting, while the pronounced (400) reflection at 2θ = 41.21° supports a collinear ferrimagnetic configuration" on p.9).
- B-04, C-01, C-02 and D-07 are verbatim (checked after normalising numerals; C-02 omits only the trailing "[35–37]" citation marker; D-07 reproduces the paper's "(Table 1)").

All claim locations were checked as given. Critical or Major findings: none Critical; the Major ones (B-01 to B-04, D-08, E-01, E-02, F-01 to F-03) have verbatim claim texts, and the paper phrases the review quotes in them were checked too ("closely match", "effective medium parameter arising from the ensemble average of competing local exchange interactions", "effective-medium scaling law", "the organizing principle", "beyond conventional dilute or ordered systems", "inaccessible in conventional ordered materials", "emergent predictability", "remain paramagnetic", "globally coherent"). One was not verbatim: the registry and `05_methods.md` put "was constrained" in quotation marks for the NPD refinement; the paper says "To constrain the refinement, X-ray absorption spectroscopy (XAS) and X-ray magnetic circular dichroism (XMCD) results were incorporated" (p.8). Corrected (section 6).

Not matched mechanically and not otherwise needed: none beyond the above.

## 4. Consistency

I compared the verdict, severity, confidence and tier of all 38 claims between the scrutiny blocks (through `claims.json`, rebuilt by `build_claims.py --write`) and the Appendix A table of `06_synthesis.md`: no differences before or after the repairs, except those I introduced deliberately (D-07 changed in the block and in Appendix A together). The seven headline claims (B-02, B-03, B-04, D-05, E-02, F-01, F-02) follow the headline rule (Partially Supported gives Major, Supported gives none). Counts after repair: 22 Partially Supported, 7 Supported, 7 Unsupported, 1 Contradicted, 1 Cannot Evaluate; 10 Major, 20 Minor, 1 Cosmetic, 7 without severity; group D summary updated to 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted. `citations.json` computes partial (6 confirmed, 10 unverified), and the synthesis header and `run.json` say partial.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | The transitions in Fig. 5a are sharp and the paper says they are well defined; NPD for the most complex sample (Fig. 7) and for MnCrFe in [16] shows k = 0 collinear order; the maxima near 30–45 K are the normal canted-ferrimagnet downturn. | partly: "strongest reading" gave the narrower statement, but it said neutrons covered one sample; MnCrFe has neutron data in [16] | none (wording fixed: MnCrFe also has neutron data in [16]); Major stays: MnCr, MnCrFeGa and MnCrFeGaAl rest on one FC curve each, the paper states no such limitation, and the TC comparison needs them to be long-range transitions | p.5 and Fig. 5a only (no ZFC, M(H) or AC in the main text) |
| B-02 (Major, headline) | "Closely" is relative to a 60–300 K range; the rule has no free parameter; the scatter of about 20 K is comparable to uncertainty in TC from the broad transitions; the reviewer's own dilution baseline fits worse. | yes, in the block; the last point was mishandled and is corrected (section 6) | none; severity stays Major by the headline rule (a narrower form stands) | Fig. 5c and its caption; the paper states no error budget or TC definition |
| B-03 (Major, headline) | The caption says "linear, nearly arithmetic"; a slope-1 line through five points is what "linear" means here. | yes (strongest reading) | none | Fig. 5 caption, p.6 |
| B-04 (Major, headline) | The Ti end member is not needed: Ti4+ (d0) is non-magnetic, so zero is the physical value, as for Ga and Al. | partly: the block says the Ti end member is an assumption | none; the paper's own statement that the Ti L2,3 spectrum is "characteristic of Ti4+ in octahedral environment" (p.7) supports a zero magnetic contribution from Ti, but not a measured TC of a Ti end member, and the sample is still 20 K below the line by more than its bar; narrower form (dilution step reproduced to about −10 and −20 K) stands, hence Major | p.7; Fig. 5c |
| D-08 (Major) | "Direct microscopic validation" means that the ordered structure is coherent and consistent with a statistically averaged Jex; no claim that Jex was measured. | yes (block: no exchange constant extracted, any k = 0 ferrimagnet gives the pattern) | none; the sentence is used in the Conclusions as "microscopic evidence" for the scaling law, so a substantial conclusion must be narrowed | p.9, "these results provide direct microscopic validation of an effective exchange interaction governing the system" |
| E-01 (Major) | "Naturally explains" is qualitative; mean-field behaviour in this family is shown in [16]; the arithmetic mean follows from an averaged Jex and averaged J. | yes (quadratic J(J+1), unmeasured Jex, Fig. 5b shows TC is not a function of J, [16] is one composition) | none | pp.5–6; Fig. 5b |
| E-02 (Major, headline) | "Can arise from" is permissive (disorder is compatible with order); high-entropy stabilization is what allows the five cations to coexist, so the order does arise from it. | yes (persistence shown; no low-entropy control; TCs lowered by dilution) | none; the narrower form stands, hence Major | Abstract; p.9 ("demonstrating that robust ferrimagnetic order can arise from, rather than be hindered by, extreme configurational disorder") |
| F-01 (Major, headline) | The abstract says the rule is a "pathway"; the relation is tested over five compositions with no fit parameter, and the Conclusions speak of a "framework", not a proof. | yes | none | Abstract; Conclusions p.9 |
| F-02 (Major, headline) | "Emergent" here only means that a collective property is predictable from components. | yes | none | p.6 |
| F-03 (Major) | A sentence in the Conclusions about phase formation, not a result. | yes (nothing shows an inaccessible property) | none; it repeats and extends the headline "beyond conventional ordered systems" in the Conclusions, so a substantial conclusion must be narrowed | p.9, "magnetic behavior inaccessible in conventional ordered materials" |
| D-07 (Contradicted, Minor) | The sentence does not claim equality with a particular element; Ni 0.802 µB/atom (Table I) is close to M(Td) = 0.78 µB. | no (the block asserted that no normalization works) | verdict lowered from Contradicted to Unsupported, severity stays Minor | p.9 sentence names no value or normalization; Table I (p.7) lists per-element moments only, so any comparison needs a construction the paper does not give; the Ni/M(Td) coincidence is recorded in the block |
| D-03 (Contradicted, Minor) | The qualitative statement (large contrast) is right and the values may be typographical in the text only. | yes (the block says the contrast is larger with the correct values and that it is unknown whether the refinement used the quoted values) | none; Contradicted stays because the claim as written gives the values as the examples and three opened sources disagree with all five | p.8 |

No severity was changed. One verdict was changed (D-07).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 was Contradicted although the sentence names no XMCD value or normalization and one element (Ni 0.802 µB/atom against M(Td) 0.78 µB) is close; the contradiction depended on a comparison the review constructed | Unsupported (Minor, Medium); block, synthesis section 4 and Appendix A, group D counts rewritten; Co term added to the weighted sum | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-07 | yes: Contradicted to Unsupported |
| 2 | The review used "a two-parameter line in the Fe fraction alone leaves 32 K RMS" to say the rule adds little over dilution; the dilution line fits worse (32 K) than the parameter-free rule (22 K), so the inference was backwards (the block also referred to a "sensitivity check below" that did not exist) | The baseline is now reported as not beating the rule; the finding is restated as "no baseline tested by the authors, so the comparison is open" in B-02, E-01, I-1, the summary and `05_methods.md`; severity and verdicts unchanged | `03_scrutiny/group_B.md`, `03_scrutiny/group_E.md`, `06_synthesis.md`, `05_methods.md` | B-02, E-01 (text only) | no |
| 3 | "Fe supplies 84% of every predicted TC" is wrong for MnCr (no Fe) | "every Fe-containing predicted TC" | `06_synthesis.md`, `05_methods.md`, `03_scrutiny/group_E.md`, `04_references/ref_12.md` | B-02, E-01, B-05 (text only) | no |
| 4 | "four of five points miss the drawn error bars by 10–38 K" confuses the distance from the line with the distance beyond the bars (bars about ±6 K) | "lie 10–38 K from the line, beyond their drawn error bars"; summary line of B-02 reworded | `06_synthesis.md`, `03_scrutiny/group_B.md`, `claims.json` | B-02 | no |
| 5 | "The Al and Ti curves have long tails" in Fig. 5a: the Ti curve falls sharply near 120–135 K; only the Al curve has a long tail | Reworded | `03_scrutiny/group_B.md`, `06_synthesis.md` (I-2) | B-01 | no |
| 6 | I-2 and B-01 said neutron evidence exists for one sample; MnCrFe also has neutron data in [16] (the same sample), already used in the strongest reading | I-2 title and text say "in this paper", name MnCrFe/[16], and list the three samples that rest on one FC curve (MnCr, MnCrFeGa, MnCrFeGaAl) | `06_synthesis.md`, `03_scrutiny/group_B.md` | B-01 | no |
| 7 | "was constrained" put in quotation marks; not the paper's words | Replaced by the paper's sentence | `02_claims_registry.md`, `05_methods.md` | D-04 (text only) | no |
| 8 | D-03 said four of five values were wrong and the Mn value was "unverified"; C-003 (opened) gives Mn −3.73 and Ni 10.3 | All five values are a tenth of the reported ones; C-003 added to the basis; limits and Phase 4 file updated | `03_scrutiny/group_D.md`, `06_synthesis.md` (section 4, Appendix C), `04_references/ref_scattering_lengths.md` | D-03 | no (Contradicted, Minor, High stand) |
| 9 | Supporting quotation for C-001 recorded in Phase 4 did not support the statement it was filed under | Abstract sentence on mean-field exponents recorded in `citations.json` | `citations.json` | E-04, E-05 | no |
| 10 | [40] was cited for D-06 and listed in Phase 1 but had no citations row; Appendix B listed C-011 to C-015 at access "none" although records had been (or now were) confirmed by lookup | C-016 added; Appendix B updated (C-011 to C-016 metadata) | `citations.json`, `06_synthesis.md` | D-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, and no remaining use of the superseded statements (84% "of every predicted TC", "miss the drawn error bars by 10–38 K", "was constrained" in quotation marks, "long tails" for the Ti curve, the dilution-baseline inference).

Left as they are, as judgement calls: F-04 stays Supported at Low confidence although [2] and [3] were seen only at record level (titles match the statement; flagged unverified in the synthesis); A-03 stays Supported although the radius inputs are not given.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-008 [12] and C-009 [10] (the Fe 650 K, Mn 88 K, Ga and Al zero end-member TCs in B-02, B-03, B-04, B-05, E-06); C-007 [39] (the sum rules, C-05); C-011 [35]–[37] (C-02); C-012 [5] (C-01); C-013 [9] (D-03 citation); C-010 [2] and C-014 [3] (F-04); C-015 [25] (F-05); C-016 [40] (D-06). No Critical finding exists, and the one Contradicted verdict (D-03) rests on confirmed sources (C-005, C-006, C-003).
