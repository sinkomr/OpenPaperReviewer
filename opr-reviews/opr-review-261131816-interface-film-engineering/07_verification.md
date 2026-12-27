# Verification log

Done in a fresh context: no. No sub-agent tool was available in this run, so the whole method, Phase 7 included, ran in one agent, as SKILL.md allows. To make up for that, sources were re-opened from the downloaded copies and the claim texts were compared with the paper by script, not from memory.
Web access: yes

Run status: fresh run (not resumed); the output folder did not exist at the start.

## 1. Sources

No source has an error or could not be opened. Two sources were reached only as abstracts (C-005, C-006). Each is confirmed only for the statement the review attaches to it, which is that the abstract does not give the values the paper takes from it. The paper's uses of these sources (A-08, D-05) stay unchecked and are judged Cannot Evaluate and Unsupported for that reason.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

Checks made in this phase:
- C-001: Extended Data Table 1 of arXiv:2002.10581 re-read. LD4a: wPt 95 nm, tPt 10 nm, tCoFe 19 nm, 30.6 ± 3.1 mΩ. LD5: wPt 110 nm, 32.0 ± 0.6 mΩ. LD1: wPt 65 nm, 300 ± 50 mΩ. LD4b: 135 nm, 23.7 ± 2.7 mΩ. LD3a–g: 270 nm, 9.0–13.8 mΩ. LD4c: 230 nm, 14.4 ± 1.2 mΩ. LD7: 250 nm, 5.0 mΩ. The table header says room temperature ("experimental spin Hall signals measured at room temperature"). The abstract of the published version (nature.com) gives the same 0.3 Ω headline. The published Extended Data table was not opened, so the values rest on the arXiv version.
- C-002, C-003, C-004: the quotations were found verbatim in the arXiv texts.
- C-005, C-007, C-008, C-009: the quotations were found verbatim in the Crossref or nature.com abstracts. C-006's quotation was found in the OpenAlex abstract.
- verify_citations.py was run on the paper's 49 DOIs in Phase 1. citations.json holds only sources opened in this run, and each of them has a full-text or abstract quotation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 | ρ(GeTe1) 2.39×10^−4 Ω cm | 2.39×10^−4 | 1/(3.52e20 × 1.602e−19 × 74.25) = 1/4187 | yes |
| A-07 | ρ(GeTe2) 7.39×10^−4 Ω cm | 7.39×10^−4 | 1/(3.80e20 × 1.602e−19 × 22.24) = 1/1354 | yes (Table 1: 7.40) |
| A-07 | n from Fig. 1f ≈ 3.5×10^20 cm−3 | 3.5×10^20 | slope 0.18 Ω/T × 1e−7 m = 1.8e−8 m3/C; 1/(1.602e−19 × 1.8e−8) = 3.5e26 m−3 | yes (read-off value) |
| A-05, A-06 | mobility ratio 3.3 | 3.34 | 74.25/22.24 | yes |
| A-09, Topic 4 | 10 nm GeTe1 ≈ 239 Ω/□ | 239 | 2.39e−4 Ω cm / 1e−6 cm | yes |
| C-04 | 24.3/12.9 = 1.9 | 1.89 | 24.337/12.894 | yes |
| C-05 | sample 3 mean 19.8, s.d. 4.7 | 19.8; 4.7 | (15 + 20 + 24.3)/3; sqrt((4.8² + 0.2² + 4.5²)/2) | yes |
| C-05 | sample 2 mean 9.5, s.d. 2.1 | 9.5; 2.08 | (7 + 9 + 10 + 12)/4; sample s.d. | yes |
| C-06 | ratios 8, 6.2, 7.1 | 8.0; 6.19; 7.12 | 24/3; 19.8/3.2; 24.337/3.42 | yes |
| C-06 | Welch t (1 vs 2) 5.1 | 5.07 | 6.6/sqrt(0.8²/5 + 2.5²/4) = 6.6/1.302 | yes |
| C-06 | Welch t (2 vs 3) 3.3, df ≈ 2.8 | 3.29; 2.8 | 10.0/sqrt(2.5²/4 + 4.8²/3) = 10.0/3.04; df = 9.24²/(1.5625²/3 + 7.68²/2) = 85.4/30.3 | yes |
| C-09 | AHE at 100 nm ≈ 2.3 mΩ | 2.33 | linear interpolation 2.5 (90 nm) → 2.0 (120 nm) | yes (read-off) |
| C-09 | AHE shares 73%, 24%, 12% | 72.8%, 23.8%, 11.8% | 2.33/3.2, 2.33/9.8, 2.33/19.8 | yes |
| C-09 | S7c vs S7b factor ≈ 4 | 3.9 | 2.33/(2 × 0.3) | yes (read-off) |
| D-03 | θ/ρ ≈ 630 and 405 (ħ/e) S cm−1 | 628; 405 | 0.15/2.39e−4; 0.30/7.40e−4 | yes |
| E-02 | Pt 30–32 mΩ > 24.3 mΩ; GeTe2 mean about 50% lower than Pt | 30.6/19.8 = 1.55; 32.0/19.8 = 1.62 | from C-001 | yes ("about 50%" is about 35% below Pt, or Pt about 55% above; wording in E-02 corrected, see §6) |
| E-04 | 3.6 orders | 3.61 | log10(100/0.0243) = log10(4115) | yes |

## 3. Quotations

All 42 claim texts in claims.json were compared by script with the paper's extracted text, after normalizing case, punctuation and line breaks. Each ellipsis-separated part is in the paper, except E-06. Its pdftotext output interleaves the two columns; the sentence was checked visually against the page-2 image and is verbatim. Quotations of the paper inside the scrutiny blocks (S1 "gives the sheet resistance of the whole stack…", S3 "a thick CoFe layer…", p. 3 "different compositions and properties") were checked the same way. Locations were checked against per-page text: supplementary pages were mislocated in Phase 0 and Phase 2 (see §6).

## 4. Consistency

Verdict, severity and confidence agree for every claim between the scrutiny blocks, the synthesis Appendix A and claims.json. claims.json is generated from the scrutiny files by script, and Appendix A was compared row by row. Totals are 21 Supported, 11 Partially Supported, 8 Unsupported, 1 Contradicted and 1 Cannot Evaluate, and they agree in all three places.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-02 (Critical) | "Comparable device size" could mean devices whose CoFe and channel widths are both 100 nm, whereas [38]'s 95–110 nm Pt devices had wider CoFe (240–300 nm). | yes, in E-02: [38] shows the signal does not depend on wCoFe and scales as 1/wPt | none |
| E-02 | The published version of [38] could differ from the arXiv numbers. | partly: the published abstract gives the same 0.3 Ω headline; the published Extended Data table was not opened (limit stated) | none; limit recorded in Appendix C |
| E-02 | At 250 nm GeTe2 (12–13 mΩ) is at or above several Pt devices (9–14 mΩ, 5 mΩ for LD7). | yes: the strongest reading credits rough parity at 250 nm; the abstract's claim is "exceeding", and at 100 nm it does not hold | none |
| C-10 | TiN, a 2 nm Ti layer and an Sb residue of a few ångströms have weak or negligible spin-orbit conversion, so GeTe is the only plausible converter. | yes: Ti has a measured orbital Hall effect (C-009), Sb2Te3 converts (C-002), and none of this is measured; the verdict already grants plausibility | none |
| C-08 | Reciprocity together with the S4 AHE simulation excludes spurious signals. | yes, in C-09 and C-10 | none |
| D-01 | The sentence only lists possible origins and claims nothing. | yes: put as possibilities it is untestable, and the abstract turns it into "interface quality … key lever" (D-04) | none |
| D-03, A-06 | S4 accounts for resistivity in the FEM and finds that θ doubles, so the improvement is intrinsic. | yes, in D-03/D-05: FEM inputs not stated; with the Table 1 resistivities θ/ρ decreases | none |
| C-06 | 3 mΩ and 24 mΩ are the values of the devices shown in Fig. 4a and 4c, and Table 2 gives the means. | yes: the verdict is Partially Supported, and the means stand | none |
| A-05 | XRD is the only difference the authors claim to see. | yes: the paper itself says the compositions differ | none |
| B-06 | Absence of Co/Fe in GeTe is direct evidence. | yes: evidence of absence with Ti, not of Ti's role, without the control | none |
| E-03 | "Viable" means integrable, which is shown. | partly: the strongest reading grants integrability; the Pt comparison offered in support fails, and E-04 shows the output gap | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Supplementary pages given as pp. 14–18; S2 located on p. 14 and S4 on p. 16 | pp. 12–18; S2 p. 12; S4 p. 15 (Fig. S7 p. 17) | 00_extraction.md, 02_claims_registry.md, claims.json | C-08, C-09 | no |
| 2 | Citation id C-010 left a gap after C-008 | Renumbered to C-009 throughout | 03_scrutiny/group_B.md, group_C.md, group_D.md | B-07, C-10, D-01 | no |
| 3 | Group C summary miscounted Supported (6 instead of 7); registry report said 10 headline claims | Corrected to 7 Supported; 7 headline claims | 03_scrutiny/group_C.md, 02_claims_registry.md | none | no |
| 4 | E-02 said GeTe2 mean is "below by about 50%" | Reworded: Pt values are about 55–60% above the GeTe2 mean | 03_scrutiny/group_E.md | E-02 | no |
| 5 | run.json citation_verification set provisionally to partial | Set to all, as computed from citations.json | run.json | none | no |

Final sweep: no source is marked as an error, so no use of an error source can remain. A search of the phase files found citation ids C-001 to C-009 only, all present in citations.json.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in citations.json. The following paper references were not opened beyond their bibliographic records, and the review relies on none of them for a verdict: [25], [33], [34], [36], [43], [44] and the background references. The specific values the paper takes from [30] (transport) and [S2] (λ = 9 nm) remain unchecked (A-08 Cannot Evaluate; D-05 Unsupported).
