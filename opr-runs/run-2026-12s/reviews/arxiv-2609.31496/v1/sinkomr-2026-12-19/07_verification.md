# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind the review)
Web access: yes

## 1. Sources

Mechanical record lookup (`verify_citations.py`): 14 of 14 records match (first author, year, title); no correction or retraction notice reported. 13 entries were in the draft table; C-014 was added in this phase (see section 6).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Chiang et al., Comput. Mater. Sci. 98, 112 (2015) | metadata | could not open | none (no abstract in OpenAlex or Crossref; publisher page HTTP 403) | stays unverified; F-04 stays Cannot Evaluate |
| C-006 | Oviedo de González, García, Surf. Sci. 193, 305 (1988) | metadata | could not open | none (no abstract in OpenAlex) | stays unverified; C-03, E-05 stay Cannot Evaluate |
| C-007 | Kumar, Sarma, Krummacher, Appl. Surf. Sci. 32, 309 (1988) | metadata | could not open | none (no abstract in OpenAlex) | stays unverified; the E-01 statement on [5] stays marked unverified |
| C-012 | Zhang et al., Surf. Sci. 245, 373 (1991) | metadata | could not open | none (no abstract in OpenAlex) | stays unverified; no statement rests on its content |
| C-013 | Wei et al., J. Nucl. Mater. 571, 153992 (2022) | metadata | could not open | none (no abstract in OpenAlex) | stays unverified; the paper's reading of [17] is not checked |

Valid: C-001, C-002, C-003, C-004, C-008, C-009, C-010, C-011, C-014 (9 sources). In each case the recorded quotation was re-read in this phase at the identifier's OpenAlex record (C-002: the open-access page, HTTP 200) and supports the statement the review attaches to it:

- C-001 [12] (abstract): "the less-densely packed Zr(101−0) surface oxidizes more readily than the densely packed Zr(0001) surface"; sputter-and-anneal preparation, 300–450 K at 10⁻⁴ Pa, AR-XPS, and the attribution to diffusivity at T ≥ 375 K are as used in A-02, A-04, A-06, B-05, F-04, F-05, F-06.
- C-002 [20] (full text, keyword-searched): "mechanistic explanations remain contentious, with unresolved discrepancies among researchers"; RXA Zircaloy-4 with stronger {0002} basal texture oxidised more slowly; identical oxide microstructures on ZIRLO with different matrix orientations at 360 °C; 300–1200 °C scope. All as used in F-03. The sub-oxide-identity passage was again not found (F-09 as written).
- C-003 [11]: orientation dependence of oxidation and corrosion rates (F-08). C-004 [3]: chemisorption below 2 L, nucleation 2–60 L, limiting thickness 1.5–2 nm (B-01, B-06, E-02). C-008, C-009, C-010: quotations as in C-01, D-03, D-04. C-011 [24]: abstract as described in E-06.
- C-009: the abstract says angles "between 0° and 50°" without naming the reference direction. The D-03 block said "from the normal" as if from the abstract; it now says this is a recalled convention. The D-03 verdict does not depend on it.

## 2. Numbers

Scripts in `/root/opr-work/S0132/phase7/calc.py` and `calc2.py`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, dose per langmuir | 7.2 × 10¹⁴ O cm⁻² (3.6 × 10¹⁴ O2) | 7.17 × 10¹⁴ | F = P/√(2π m k T), P = 133.3 × 10⁻⁶ Pa, m = 32 u, T = 300 K → 3.585 × 10¹⁸ m⁻² s⁻¹ ×2 atoms | yes |
| B-01, 0.1 L at 1e-8 | ≤ 7.2 × 10¹³; 0.065 layer | 7.17 × 10¹³; 0.065 | hcp (0001) layer 2/(√3 a²) = 1.105 × 10¹⁵ cm⁻² | yes |
| B-01, film O at 0.1 L | 2.0–2.8 × 10¹⁵; 28–39 × dose (29 Z1, 28 Z2 increment, 39 Z2 as plotted) | 2.10, 2.00, 2.82 × 10¹⁵; 29.3, 27.9, 39.4 | n(Zr in ZrO2) = 5.68/123.2 × 6.022 × 10²³ = 2.78 × 10²² cm⁻³; 8.4, 8.0, 11.3 Å at O/Zr 0.9 | yes |
| B-01, O at.% route | ≈ 35 × dose | 35.0 | O/Zr = 24.5/75.5 = 0.325 over 18 Å × 4.30 × 10²² = 7.74 × 10¹⁵ Zr → 2.51 × 10¹⁵ | yes |
| B-01, 1 L at 1e-7 | 2.0 and 3.9 × 10¹⁵ O, factors 2.8 and 5.4 | 2.0 and 3.5 × 10¹⁵, factors 2.8 and 4.9 (5.4 only at O/Zr 1.0) | 8.1 and 14.0 Å × 2.78 × 10²² × 0.9 vs 7.2 × 10¹⁴ | no (Z2 only); corrected to 3.5 and 4.9 |
| B-01, 10 L at 1e-6 | 3.1 and 5.8 × 10¹⁵ O, factors 0.4 and 0.8 | 2.7 and 4.1 × 10¹⁵, factors 0.38 and 0.57 | 11 and 16.5 Å, O/Zr 0.9, vs 7.2 × 10¹⁵ | no (Z2 only); corrected to 2.7, 4.1, 0.4, 0.6. The 0.1 L finding is unaffected |
| A-03 / B-01, residual gas | 0.3–0.9 L per 10–30 min | 0.3, 0.9 | 5 × 10⁻¹⁰ torr × 600 and 1800 s ÷ 10⁻⁶ | yes |
| A-05, O/Zr from Fig. 1 | 0.72, 1.17, 1.00, 1.56, 1.33, 1.86 | same | O/(100 − O) for 42, 54, 50, 61, 57, 65 at.% (text values of Sec. 3.1) | yes |
| A-05, ceiling 2 × oxidised fraction | 0.73, 0.96, 0.81, 1.12, 0.90, 1.21 | same | 2 × (1 − Zr%/100), Table 2 | yes |
| A-05, excess | factors 1.00–1.53; 1.5–2.1 with sub-oxide stoichiometry | 1.00, 1.22, 1.24, 1.39, 1.47, 1.53; 1.50, 1.91, 1.77, 2.03, 1.97, 2.13 | sub-oxide O/Zr 0.68, 1.21, ZrO2 2 | yes |
| E-01, Table 3 from Table 2 | 10.0, 14.1, 11.4, 17.3, 13.0, 19.3 Å (Λ = 15.59 Å) | same | d = Λ ln(1 + R/0.63), R = (100 − Zr)/Zr | yes |
| E-01, with Λ = 18 Å | 11.6, 16.2, 13.1, 20.0, 15.0, 22.2 Å; Table 3 = 0.868 × | same; ratios 0.867–0.874 | same, Λ = 18 Å | yes |
| F-02, ZrO2/(sub-oxides) | 0.59, 0.55; 0.80, 0.86; 1.11, 1.02 | same | 13.4/22.8, 17.0/30.9, 17.9/22.4, 26.0/30.1, 23.7/21.3, 30.5/30.0 | yes |
| F-02, differences | 7%, 8%, 8%; factor 1.9 with pressure | 0.55/0.59 = 0.93; 0.86/0.80 = 1.075; 1.02/1.11 = 0.92; 1.11/0.59 = 1.9 | ratio of ratios | yes |
| F-02, (ZrO)a/(ZrO)b | 1.07, 1.15, 1.11 (Z1); 1.57, 2.50, 1.75 (Z2) | same | Table 2 | yes |
| B-05, σ of the differences | 1.4, 2.1, 2.2 | 1.41, 2.12, 2.19 | d ÷ (2 √2) Å for d = 4.0, 6.0, 6.2 | yes |
| B-05, gain from the start | 10.1 vs 10.8 (1e-8); 11.4 vs 15.1 (1e-7) | same | Table 3 minus Fig. 5 0 L (3.3, 2.3 Å) | yes |
| D-03, uniform film at 20° / 60° (metal %) | 17.7 / 54.6 (Z1 1e-6); 6.7 / 39.3 (Z2 1e-6); 27.6 / 63.5 (Z1 1e-8); 15.2 / 51.9 (Z2 1e-8) | same | e = exp(−t/(18 sin α)), metal = e/(e + 0.63(1 − e)) | yes |
| D-04, buried sub-oxide fraction | 5/8 Å: 0.32, 0.34, 0.32, 0.31, 0.29; 7/6: 0.20–0.22; 3/10: 0.49 → 0.39; 4/12: 0.45–0.47 | 5/8: same; 7/6: 0.20–0.22; 3/10: 0.49, 0.48, 0.45, 0.41, 0.39; 4/12: 0.42–0.47 | e₁ = exp(−t₁/Λ), e₂ = exp(−(t₁ + t₂)/Λ), fraction = e₁ − e₂ | yes; the "4 points or fewer" holds for the 20° to 60° end-to-end drift (3, 0, 3 points; 10 for 3/10 Å), not for the full range of the 5/8 and 4/12 sets (5 points) |
| A-02, thickness of Fig. 3 0 L state | 3.2 Å | 3.19 | 15.59 × ln(1 + 0.143/0.63) | yes |
| E-04, 10 L comparison | Z1 0.9 Å and Z2 2.4 Å change over two decades | 11.0 − 10.1; 16.5 − 14.1 | Fig. 5 readings | yes |

Figure values re-read at 400 dpi or from the embedded images (only those a Major finding rests on): Fig. 5 first points at 1e-8 torr (Z1 8.4, Z2 11.3 Å) and 0 L Z2 (3.3 Å at 1e-8, 2.3 Å at 1e-7); Fig. 1 O at.% at 0 L for Z2 (≈ 6.5 at 1e-8, ≈ 7 at 1e-6), first points at 1e-8 (24.5, 40) and 1e-6 (≈ 48, ≈ 55); Fig. 3 Z2 1e-8, 0 L (metal 87.5%, (ZrO)a 12.5%); Fig. 4 end values at 20° and 60° for all four panels; Fig. 2a (data above the fitted metal line between about 181.5 and 184 eV). All agree with the review within its stated reading uncertainty.

## 3. Quotations

All 39 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 36 exact, 3 not found (B-07, D-01, F-07). All three were checked by hand against `paper.txt` and are verbatim; the misses are line-wrap hyphenation artefacts ("orientation- dependent", "surface- sensitive", "two- discrete"). Locations were compared with the PDF page text for the Critical/Major claims and the key quotations. Mislocated and corrected: A-01 (Sec. 2.1, p. 2 → p. 3); C-07, D-03, D-04 (Sec. 3.3, p. 7 → p. 8, where the quoted sentences are; D-03 and D-04 blocks now cite pp. 7–8 for the section); the E-06 quotation "remains a valuable direction for future work" (p. 8 → p. 9). Other locations checked (A-02 to A-06, B-01 to B-07, E-02, F-01 to F-04, C-01, F-05, F-06) are correct.

## 4. Consistency

Verdict, severity and confidence agree between each scrutiny block, the Appendix A table and `claims.json` for all 39 claims after the changes in section 6 (claims.json was rebuilt with `build_claims.py --write`; it reports 12 Major, 23 Minor, 4 none; 24 Partially Supported, 7 Unsupported, 4 Supported, 3 Cannot Evaluate, 1 Contradicted). Before this phase there was no difference. Each Critical or Major claim appears in exactly one issue heading in section 3.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Sec. 2.1 says sputtering continued until C 1s and O 1s were undetectable; the 0 L points are one background-limited state | yes (A-02 alternatives; the figures disagree with each other) | none | — |
| A-04 | Same parent crystal and simultaneous dosing remove bulk composition; sputter damage that depends on orientation is part of the orientation effect; the ordering repeats at three pressures | yes (strongest reading; A-03, A-04) | none | — |
| A-05 | Sec. 2.3 says the 2–3% is dominated by signal-to-noise, i.e. a precision, and the thicknesses and metal fractions use Zr 3d only, not O 1s | partly (the block notes the ordering survives a common factor) | severity lowered Major → Minor | Table 2 (metal fraction 52.0 vs 63.7, 43.8 vs 59.6, 39.4 vs 55.0) and Table 3 / Sec. 3.4 (thickness from the metallic Zr 3d attenuation) carry the Z2 > Z1 ordering without the O 1s quantification; Sec. 2.3 (p. 3) already states the 2–3% as noise-dominated. No headline claim must be narrowed, only a caveat on the absolute O at.% added |
| A-06 | Laue-confirmed single crystals, sputter-cleaned; the Discussion does not claim LEED | yes (strongest reading) | none (the Conclusions, p. 11, repeat "well-defined single-crystal surfaces", so the gap is not ignored) | — |
| B-01 | 1 L = 10⁻⁶ torr·s is a definition; gauge dosing is nominal; thickness and at.% are equivalent quantities; the paper makes no sticking claim | yes (alternatives a–d; the 10 L and higher points are said to be compatible) | none | — |
| B-05 | At every step after 0 L Z2 has higher O, lower metal fraction and thicker film; the abstract says "faster" only in the sense of more at each exposure | yes (strongest reading limits to this) | none | — |
| B-06 | Sec. 3.1 says "after the first exposure step", and Fig. 1 shows the difference at that step | yes | none | — |
| B-07 | The sentence itself calls it "an internal consistency check"; Sec. 2.1 and the Abstract state two samples | partly | severity lowered Major → Minor | Sec. 3.1 (p. 5): "providing an internal consistency check"; Abstract (p. 1): "Two samples". The reader is not told of independent specimens, and the replication gap is carried in full by A-04 and F-01, so no conclusion changes because of this wording |
| C-01 | Table 1 values are stable across all steps, pressures and orientations; the number of sub-oxides is debated; the paper says the components are characterised only by electronic signature | yes (strongest reading; C-008, C-010) | none (the "solely by their electronic/chemical signature" caveat, p. 10, does not address fit uniqueness, and the Conclusions go on to say the compounds are "confirmed") | — |
| D-04 | "Nearly homogeneously" is the reading of constant fractions over 20°–60°; the paper itself places ZrO near the interface | yes (the calculation with buried layers; the paper's own interface statement) | none | — |
| E-02 | Thicknesses are reproducible from Table 2 under the stated method and fall in the 1.5–2 nm range of [3]; the ±2 Å is stated | yes (E-01 reproduces them; the block gives them as equivalent end values) | none | — |
| E-06 | The text says "can be attributed" and later "a further indication"; the texture-resolved comparison is called future work | partly | severity lowered Major → Minor | Sec. 3.4 (p. 9): "remains a valuable direction for future work"; Sec. 4 (p. 11): "a further indication". The attribution is a hedged supporting argument; the nuclear-texture conclusion rests on a separate finding (F-03), so every headline claim stands or falls without it |
| F-01 | The direction agrees with [12] and [11]; the Conclusions say "a determining factor", not "the" factor | yes | none | — |
| F-02 | "Balance" means the split of the sub-oxides ((ZrO)a vs (ZrO)b, which Sec. 3.2 says differs by orientation), not the ratio to ZrO2 | yes (the block says this reading would make the statement correct) | confidence lowered High → Medium; verdict and severity kept | Sec. 3.2 (p. 6): "(ZrO)a ... in Z2, saturated at roughly twice the concentration of (ZrO)b". On the plain reading (sub-oxides against ZrO2) Table 2 contradicts the statement, but the reading is a judgement an expert could weigh differently |
| F-03 | The wording is "central to understanding", which is not a claim of proof, and Sec. 4 (p. 10) itself says the texture question is unsettled | yes (the block cites that passage; the Conclusions still say "clear evidence" and extend to "nuclear applications") | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated Major on a caveat the paper's Zr 3d-based results survive | severity Major → Minor; I-4 heading removed, A-05 moved to section 4, issues renumbered I-5…I-8 → I-4…I-7, section 8 renumbered | group_A.md, 06_synthesis.md, claims.json | A-05 | severity only |
| 2 | B-07 rated Major for wording the paper itself qualifies | severity Major → Minor; removed from I-2 heading, bullet in section 4 | group_B.md, 06_synthesis.md, claims.json | B-07 | severity only |
| 3 | E-06 rated Major for a hedged supporting argument | severity Major → Minor; I-6 heading now F-03 only, bullet in section 4 | group_E.md, 06_synthesis.md, claims.json | E-06 | severity only |
| 4 | F-02 confidence High although the verdict depends on how "balance" is read | confidence High → Medium | group_F.md, 06_synthesis.md, claims.json | F-02 | confidence only |
| 5 | B-01: Z2 factors at 1 L (1e-7) and 10 L (1e-6) did not follow the stated O/Zr ≈ 0.9 | 2.0 and 3.5 × 10¹⁵ (factors 2.8 and 4.9); 2.7 and 4.1 × 10¹⁵ (factors 0.4 and 0.6; sticking above about 0.6) | group_B.md, 06_synthesis.md (I-3) | B-01 | no |
| 6 | Page locations wrong | A-01 p. 3; C-07, D-03, D-04 p. 8; the E-06 quotation p. 9 | 02_claims_registry.md, group_A/C/D/E.md, claims.json | A-01, C-07, D-03, D-04, E-06 | no |
| 7 | Missing citation: the F-05 statement about [7] (Bakradze 2011) had no entry | C-014 added (abstract, confirmed); F-05 block cites it; Appendix B and C updated | citations.json, group_F.md, 06_synthesis.md | F-05 | no |
| 8 | D-03 attributed the angle convention of C-009 to its abstract | marked as recalled convention in the block and the C-009 note | group_D.md, citations.json | D-03 | no |
| 9 | C-002 note said the text was not read line by line only | note extended to say the texture passages were re-read in this phase | citations.json | F-03, F-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error: all 14 records match and every opened source supports its statement; the five unverified sources are marked as such wherever used). The superseded B-01 factors (5.4, 0.8) and the old issue numbers I-8 no longer occur in the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (F-04, the DFT statement, Cannot Evaluate); C-006 ([4]: C-03 and E-05, both Cannot Evaluate; the polycrystal values); C-007 ([5]: the E-01 remark on the thickness expression); C-012 ([6]: no statement rests on it); C-013 ([17]: the paper's reading of the ZrO phase in D-03 and D-04; neither verdict depends on it). No Critical severity and no Contradicted verdict rests on an unverified source: F-02 rests on Table 2 of the paper.
