# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the review folder, and had not seen how the review was made)
Web access: yes (arXiv abstract pages, Crossref records and one publisher abstract page were reached; the publisher pages of APS, Wiley and ACS returned 403, Nature redirected to a sign-in and IEEE did not resolve)

## 1. Sources

Collected by searching phases 0 to 6: the four opened papers (C-001 to C-004), [43], [8], [62] and Kes et al. (C-005 to C-008), and the background references behind F-01 and F-04 ([20], [21], [37], [38], [39]; C-009 to C-013). C-009 had no entry with an identifier in the review; a title search at Crossref in this phase found doi:10.1021/acsami.2c08997, whose record matches. `verify_citations.py` on `citations.json`: 13 of 13 records match (first author, year; the title agrees or is not found in the reference text only because the registry title carries markup).

I opened again the four sources behind the two Major findings: the arXiv abstract pages of 2404.05382, 2606.14588, 2412.17367 and 2303.15912 (records), and the full texts (local text copies, and a second fetched copy of 2303.15912, identical). Every recorded quotation was found in the source and says what the review attaches to it:

- C-001 [40]: "we assume a Gaussian intensity profile with an estimated FWHM beam diameter ∅ ∼ 9 nm" (Sec. IV A 2 and Sec. II); "For SC = 5 used in this study we estimate a beam diameter of FWHM ∅ ≈ 9 nm"; the optimum is D = 10 ki/dot below Dc ≈ 13 ki/dot; D ≤ 3.5 ki/dot shows no dip at B2. New in this phase: Fig. 4a of [40] (the dose series, a = 30 nm) was written with SC = 4, and "a lower SC value widens the beam"; the width at SC = 4 is not given.
- C-002 [52]: "At a fluence of 4.5×10^15 cm−2, no signatures of superconductivity are observed down to 2 K"; Φ = 1.453 × 10^16 cm^-2 × dpa; the channeling discussion is there.
- C-003 [3]: "we obtain an estimate for λab ∼ 200 nm (sample A) and λab ≲ 240 nm (sample B)"; γ ≈ 180; linear ρ(T) "representative of optimally doped Bi-2212".
- C-004 [63]: "It can be modeled by formally increasing γ to infinity in Equation (4), resulting in B|| = Ba cos α"; "fails partially"; γ = 2.1.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [40] Karrer et al., Phys. Rev. Applied 22, 014043 (2024) | full_text | error (the 9 nm beam was applied to every 10 ki/dot benchmark; it holds for spot control 5 only) | other | patched in place: B-04, ref_40 and I-1 now say so; the argument survives (a ratio of 2 to 4 in fluence needs a YBCO beam as wide as 21 nm); status corrected |
| C-005 | [43] Tolpygo et al., Phys. Rev. B 53, 12462 (1996) | metadata | could not open (publisher page 403) | none | stays unverified; no verdict rests on it |
| C-006 | [8] Raffy et al., Phys. Rev. Lett. 66, 2515 (1991) | metadata | could not open (403) | none | stays unverified; no verdict rests on it |
| C-007 | [62] Blatter, Geshkenbein, Larkin, Phys. Rev. Lett. 68, 875 (1992) | metadata | could not open (403) | none | stays unverified; D-01 rests on [63] (C-004) as well |
| C-008 | Kes et al., Phys. Rev. Lett. 64, 1063 (1990) | metadata | could not open (403); suggested from recollection of the field | none | stays unverified; not used against any claim |
| C-009 | [20] Huang et al., ACS Appl. Mater. Interfaces 14, 39489 (2022) | metadata | could not open (403); the record was found and matches | none | stays unverified; F-01 stays Low |
| C-010 | [21] Shokri et al., Adv. Electron. Mater. (2024) | metadata | could not open (403) | none | stays unverified; F-01 stays Low |
| C-011 | [37] Wang et al., IEEE Trans. Appl. Supercond. 31 (2021) | metadata | could not open (host did not resolve) | none | stays unverified; F-04 stays Low |
| C-012 | [38] Charaev et al., Nat. Nanotechnol. 18, 343 (2023) | metadata | could not open (sign-in redirect) | none | stays unverified; F-04 stays Low |

Valid: C-002, C-003, C-004, C-013 (4 sources; C-013 [39] Merino et al.: abstract page read, "exfoliated, two-dimensional cuprate superconductor Bi2Sr2CaCu2O8-δ", "nanopatterning based on light ion irradiation"; helium is not named in the abstract, so it supports the flake part of F-04 and the ion patterning only in general, and F-04 stays Low because [37] and [38] could not be opened). C-001 is corrected and counts as verified.

## 2. Numbers

Constants: Φ0 = h/2e = 2.0678 × 10^-15 Wb. All calculations were done with `python3 -I` (script kept in the scratchpad).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1: YBCO peak fluence | 1.09 × 10^16 cm^-2 (10 ki, 9 nm) | 1.090 × 10^16 | 10 000 × 0.8825 / (9 × 10^-7 cm)² | yes |
| B-04, I-1: Bi-2212 peak fluence | 4.0 and 8.0 × 10^15 cm^-2 (20, 40 ki, 21 nm); 5 ki and 10 ki 1.0 and 2.0 × 10^15 | 4.002 and 8.005 × 10^15; 1.001 and 2.001 × 10^15 | N × 0.8825 / (21 × 10^-7 cm)² | yes |
| B-04: ratio to YBCO | 0.37 to 0.73; area ratio 5.4 | 0.367 and 0.735; (21/9)² = 5.44 | 4.002 / 10.90 and 8.005 / 10.90 | yes |
| B-04 sensitivity | 15 nm: 0.7 to 1.4; 18 nm: 0.5 to 1.0 | 0.72 to 1.44; 0.50 to 1.00 | same formula at 15 and 18 nm | yes |
| B-04 (new) | YBCO beam at which the ratio is 2 to 4 | 21.0 nm; at 12 nm the ratio is 0.65 to 1.31 | w = sqrt(0.8825 × 10^4 / (F/2)) | added to the review |
| B-04: [40] amorphization dose | 1.4 × 10^16 cm^-2 (13 ki at 9 nm) | 1.416 × 10^16; 2.02 times the 7 × 10^15 of [52] | 13 000 × 0.8825 / (9 × 10^-7)² | yes ("within a factor of two" is 2.02) |
| A-06, D-03: Bm | 0.2068 T | 0.20678 T | Φ0 / (100 nm)² | yes |
| D-03: dip at 75° | 0.763 T (γ = 12); 0.799 T (γ → ∞ and 180) | 0.7629; 0.7989; 0.7988 | Bm / sqrt(cos²α + sin²α / γ²) | yes |
| D-03: dip at 74° | not stated | 0.7204 (γ = 12); 0.7502 (γ → ∞) | same | for the offset |
| D-03: effect of γ = 12 | 4.5% at 75°, 9.6% at 80°, 1.0% or less to 60° | 4.5%, 9.6%, 1.03% at 60° | 0.7629/0.7989 − 1 etc. | yes |
| D-03: 1° of angle | 6.5% at 75° | 6.5% (tan 75° × 0.01745); 7.0% for a full step 75° to 76° | | yes |
| D-03: offset case | 0.737 (γ → ∞), 0.709 (γ = 12) at α − 1.3° | 0.7368, 0.7085 | at 73.7° | yes; the offset itself is revised, see below |
| D-03 (new) | offset +0.8 ± 0.3° | at 74.2°: 0.7595 (γ → ∞), 0.7285 (γ = 12) | | replaces 1.3° |
| C-06, 05_methods: angles at 1.0 T | 78.1°, 101.9° (Bm); 65.6° (2Bm) | 78.07°, 101.93°; 65.57° | arccos(0.2068) ; arccos(0.4136) | yes; for γ = 12: 79.05°, 100.95°, 66.0° |
| C-03, 05_methods: ρ/R, chip B | 958 nΩ cm per Ω | 958.5 | 98 × 10^-4 cm × 49 × 10^-7 cm / 501 × 10^-4 cm; 0.22 Ω gives 210.9 nΩ cm | yes |
| E-01: Jc from Ic | 0.071 MA/cm² (8% below 0.077) | 0.0708; 8.0% | 3.4 × 10^-3 A / (98 × 10^-4 × 49 × 10^-7 cm²) | yes |
| Random: C-04 ratios | 2.25; 59 | 2.25; 58.6 | 0.090/0.040; 2.05/0.035 | yes |
| Random: D-04 tilted stack | 5.7 nm per layer; 180 nm over 32 layers | 5.75 nm; 184 nm | 1.54 nm × tan 75° (× 32) | yes |
| Random: 05_methods irradiated length | 450 µm against 497 and 501 µm | 450 | 3 × 150 µm | yes |
| Random: B-03 Pearl length | 1.8 µm; exceeds a for λab above 47 nm | 1.78 µm; 47.4 nm | 2 × (200 nm)² / 45 nm; λ = sqrt(a d / 2) | yes |
| Random: C-03 c-axis fields | 0.179 T at 30°, 0.127 T at 52° | 0.1791, 0.1273 | Bm cos α | yes |
| Random: A-08 dpa | 0.31 | 0.3097 | 4.5 × 10^15 / 1.453 × 10^16 | yes |
| Random: D-04 Ic fall | 12 ± 4% | 11.8% (3.4 to 3.0 mA); 77% (3.4/4.4) | | yes |

Readings of figures at 300 dpi (crops of hi-06.png and hi-07.png; marker centres located by pixel position against the dashed grid lines):

| Quantity | Review | Re-read here | Within the stated uncertainty? |
|---|---|---|---|
| Fig. 4b, dips marked * (Ic maxima at 1.0 T) | 79 ± 1° and 103 ± 1° | 79.0° and 102.5° (± 0.4°) | yes |
| Fig. 4a, dips marked * | 80 ± 1° and 103 ± 1° | 79 ± 1° and 102.5 ± 0.5° (the label positions of * lie about 1° beyond the markers) | yes for the right dip; the left dip is at the edge, now corrected to 79° |
| Fig. 4, extremum at 90° | 91 ± 1° | 91.0 ± 0.3° (R and Ic) | yes |
| Fig. 4a/4b values: R(0°), R(90°) at Bm; Ic plateau, Ic peak | 0.090, 0.040 Ω; 3.4, 4.4 mA | 0.09, 0.04 Ω; 3.4, 4.4 mA; Ic at * 2.9 and 2.55 mA | yes |
| Fig. 5a, 75° dips | 0.763 T and 0.742 T (mean 0.7525) | +0.762 T and −0.753 T (mean 0.757 ± 0.01; the calibration is the dashed integer lines, 68.4 px per Bm) | yes (inside ± 0.02) |
| Fig. 5a, 60° and 45° dips | 0.41 ± 0.02 T at 60° | 0.406 T (60°); 0.288 T (45°) | yes |
| Fig. 5c, Ic maxima | 0.41 (60°), 0.75 (75°) ± 0.02 T | 0.402 (60°), 0.750 (75°), 0.285 (45°), 0.235 (30°) | yes |
| Beam widths | 21 nm (this paper, p. 8); 9 nm ([40]) | "an estimated FWHM of about 21 nm" in Sec. IV.B; "∅ ∼ 9 nm" in [40] Sec. II and IV A 2 | yes |

The offset from the review is revised, not rejected. The review gave about +1.3 ± 0.7° from marker labels; the markers themselves give +0.9° and +0.6° for the two dips against the γ → ∞ angles and +1.0° for the extremum, so about +0.8 ± 0.3°. For γ = 12 the dips would need offsets of 0.0° and +1.5°, which one offset cannot give. A least-squares comparison of seven readings (dips and Ic maxima at 30°, 45°, 60°, 75°; assumed uncertainty 1%) from Figs. 5a and 5c: γ → ∞ with an offset of 0.9° gives χ² = 2.0; γ = 15 with 0.6° gives 3.3; γ = 12 with 0.3° gives 4.9; γ = 12 with none gives 13; γ = 8 or less is disfavoured (χ² above 16). So the data fix γ only to "about 10 or more".

One more difference: the paper's text (p. 4) puts the dips at "∼ 79°" and "∼ 101°"; the markers of Fig. 4 lie at 79.0° and 102.5°.

## 3. Quotations

`build_claims.py` matched the 36 claim texts against `paper_plain.txt`: 31 exact, 2 as words only (A-04, F-01), 3 not found (A-01, A-02, D-07). All five were checked by hand against the page images: A-01 and A-02 (line-break hyphens "post-annealing" and "He-FIB-irradiated"), D-07 (a page break between "as" and "perfectly [63]", seen on p. 5), A-04 (subscripts and a page break) and F-01 (the line break "Bi-" / "2212", seen on p. 1) are verbatim. The two Major claims' texts (B-04 on p. 6, D-03 on p. 4 and p. 6) match exactly, and their locations were checked on the pages (p. 3 for II.B, p. 8 for the beam, p. 4 for Eq. 1 and γ = 12, p. 6 for Sec. III).

A second sweep took every quoted string of four words or more in all phase files (154) and looked for it in the paper and in the four opened papers: 133 were found. The 21 not found were: the claim texts above; "available upon reasonable request" (a page break splits it); text that is not a quotation from a source (file names, check phrases); and seven real misquotations, all corrected here: the D-04 phrase "pancake vortices confined along tracks" (a paraphrase in quotation marks; replaced by the paper's words), the D-05 and D-06 paraphrases in quotation marks (replaced by the paper's words), the [63] quotation in D-07 ("the high-field data appear to converge", source "the highfield data Ba > B2 appear to converge"), the [52] quotation in ref_52 (the word "the" was missing), the checklist phrase "ΔTc proportional to number of defects" (paraphrase, quotation marks removed), the title of I-1 (the paper says "two to four times larger than for YBCO", the heading quoted "two to four times more ions than YBCO"; now the paper's words), and the two quotations of [39] added in this phase (found only on the web page, not in the local texts; they were copied from the page). None of these is part of a Major finding's argument.

## 4. Consistency

Compared for all 36 claims by program: tier, verdict, severity and confidence of Appendix A of the synthesis against the scrutiny blocks and against `claims.json` (built by `build_claims.py --write`). Before the repairs there was no difference. After lowering D-03 and rebuilding, there is none: 20 Supported, 10 Partially Supported, 6 Unsupported; severities 20 none, 15 Minor, 1 Major; 5 headline claims. The group summaries (counts by verdict) are unaffected. Section 3.2 of the synthesis lists the one Major claim (B-04) in an I-heading.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (I-1) | (a) "The claim is about ions per spot, the quantity the operator sets, and 20 to 40 against 10 ki/spot is exactly two to four times." | partly: the review already says the claim stands as nominal ions per spot; it judges "required to create comparable matching effects and pinning strengths", which is a statement about damage | none; answered with evidence | Sec. II.A p. 2 to 3 argues in fluence and dpa ("an ion fluence approximately three times higher than that required for YBCO", SRIM with a "Gaussian fluence profile of 21 nm full-width at half maximum"); Sec. II.B p. 3 calls the same result "the higher fluence requirement"; [40] itself states "Apart from the number of impinging ions, the lateral intensity profile of the He ion beam is also crucial". Ions per spot stands for fluence only at equal beam width. |
| B-04 (I-1) | (b) "The two beam widths are rough estimates by different groups of beam, not comparable, so the area ratio proves nothing." | yes, in the Sensitivity paragraph: both are estimates, 15 nm turns 2 to 4 into 0.7 to 1.4, and the sign is not robust to a 30% change; added: a fluence ratio of 2 to 4 needs the YBCO beam to be as wide as 21 nm | none (the verdict is Partially Supported, not Contradicted, for this reason) | the paper gives no beam estimate for the YBCO comparison at all (Sec. IV.B p. 8 only the 21 nm); the 21 nm is used in the paper's own SRIM (Sec. II.A) |
| B-04 (I-1) | (c) "[40] reports 10 ki/dot at 9 nm only for part of its data; the matching was also seen with the SC = 4 beam, so 9 nm may be the wrong benchmark." | no (found in this phase) | answered with evidence and patched | [40] Sec. IV A 2 and Fig. 4a: the dose series at SC = 4 has an unstated, wider beam. With 12 nm (a guess) the ratio is 0.65 to 1.3; it is 2 to 4 only at 21 nm. The finding stands; the "reversal" holds for the SC = 5 arrays, and elsewhere the ratio is not established. |
| B-04 (I-1) | Severity: the paper hedges ("appears to require", Sec. II.B), and the comparison supports no headline claim. | partly | severity kept at Major, by the rubric test: a substantial conclusion (one of three numbered results in Sec. III, p. 6, and the basis of the mechanism in B-05) has to be narrowed to "nominal ions per spot" and its sign is not established. The paper states no limitation about the beam, so the "paper states it" rule does not apply; the Conclusion (p. 6) drops the hedge. | Sec. III p. 6: "about two to four times larger than for YBCO films" |
| D-03 (I-2) | (a) "γ is only a convenient scaling parameter; the paper says so (a fit parameter) and draws only that the field component along the defects controls the dynamics." | yes, in part (the review's strongest reading and its note that the collapse and D-06 are established) | severity lowered Major to Minor | Sec. II.C p. 4: "using γ = 12 as a fit parameter" and "it implies that the vortex dynamics and pinning are predominantly determined by the field component aligned with the columnar defects"; Sec. III p. 6; Figs. 5b and 5d. The conclusion holds for any γ above about 10 and for γ → ∞ (the readings disfavour γ below about 8, χ² above 16). What changes is a missing interval for γ and the gloss "combines layer and CD anisotropies" (D-05 is already Minor): a caveat and a correction. |
| D-03 (I-2) | (b) "The matching dips at 75° pin the angle scale, and they sit at the γ = 12 value." | partly: the review compared 0.763 T with the read 0.75 T | answered with evidence | One dip position fixes only a combination of γ and α. At 75° the dips are at 0.757 ± 0.01 T: γ = 12 with no offset gives 0.763, γ → ∞ with the Fig. 4 offset of 0.8° gives 0.759. Fig. 4 (extremum at 91.0°, dips at 79.0° and 102.5°) fixes the offset, and γ = 12 cannot match both dips (needs 0.0° and +1.5°). The text's "∼ 101°" is 1.5° off the plotted dip. The value of γ stays unfixed. |
| D-03 (I-2) | (c) "The offset in Fig. 4 belongs to that cool-down; Fig. 5 was taken with the correct zero." | no (the paper does not say) | none needed: with no offset Fig. 5 alone is fitted by γ = 12 (χ² 5 with 0.3°, 13 with none, against 2 for γ → ∞ with 0.9°) | Unknown either way; the paper states neither the angle zero nor a correction (Sec. IV.C p. 8). The finding is that γ is not fixed, which holds. |
| D-03 (I-2) | (d) "The collapse itself is perfect, so γ must be right." | yes (D-02 is Supported; the collapse is dominated by the cos α factor) | none | Fig. 5b, 5d: curves coincide for γ = 12, and for γ → ∞ with an offset they would coincide to the same accuracy at 0° to 60° (differences of 1% or less) |

Severity re-rated on the rubric tests alone, as if the ratings had not been seen: B-04 Major (kept); D-03 Minor (lowered). The only change of severity in this phase is D-03, Major to Minor. No verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 9 nm beam of [40] was applied to every 10 ki/dot benchmark; the dose series of its Fig. 4a used spot control 4 (wider, width not given) | stated for spot control 5 only; the SC = 4 case and the YBCO width at which the ratio would be 2 to 4 (21 nm) added; C-001 marked corrected (error: other) | 03_scrutiny/group_B.md (B-04), 04_references/ref_40.md, 06_synthesis.md (I-1, section 6, Appendix B), citations.json | B-04, B-05 | no (Partially Supported, Major kept) |
| 2 | Fig. 4 angle readings taken from the labels (80° and 103°, offset +1.3 ± 0.7°) and Fig. 5a dips 0.742 and 0.763 T | markers re-read at 300 dpi: 79.0° and 102.5°, extremum 91.0°, offset +0.8 ± 0.3°; 75° dips 0.753 and 0.762 T; Ic maxima added; the fit comparison added | 03_scrutiny/group_C.md (C-06), 03_scrutiny/group_D.md (D-03), 00_extraction.md, 05_methods.md, 06_synthesis.md | C-06, D-03 | no |
| 3 | D-03 rated Major | lowered to Minor (defence pass, section 5); I-2 removed from section 3.2 and moved to section 4; summary, plain-language paragraph, section 8 and Appendix A updated; claims.json rebuilt | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-03 (D-05 depends on it, already Minor) | no verdict; severity Major to Minor |
| 4 | Misquotations and paraphrases in quotation marks (section 3) | replaced by the source's words | 03_scrutiny/group_D.md, 04_references/ref_52.md, 01_checklist_and_references.md, 06_synthesis.md | D-04, D-05, D-06, D-07 | no |
| 5 | [20] had no identifier and was listed as not looked up; [39] had not been opened; Kes et al. had no entry with an identifier | [20] found at Crossref (record matches); abstract page of [39] read and noted in F-04; citations.json written for C-001 to C-013 | 03_scrutiny/group_F.md, 06_synthesis.md, citations.json | F-04 (stays Low) | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the 9 nm beam as a benchmark for the SC = 4 dose series, no remaining statement of the first angle readings (80°, 103°, +1.3°, 0.742 T), no "I-2" heading or reference to two Major findings, and no use of a source marked as an error without the correction.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 [43] (A-04, B-04 context; no verdict rests on it), C-006 [8] and C-008 Kes et al. (D-04 context; not used against any claim), C-007 [62] (D-01, Medium, through [63]'s use of the same equation), C-009 [20] and C-010 [21] (F-01, Low), C-011 [37] and C-012 [38] (F-04, Low). No Contradicted verdict and no Critical severity exists. Phase 7 was done in a separate agent. Problems not resolved: the journal versions of [3], [40], [52] and [63] were not read; the paper's angle zero and the excitation current are not stated, so whether the Fig. 4 offset applies to Fig. 5 cannot be settled from the paper.
