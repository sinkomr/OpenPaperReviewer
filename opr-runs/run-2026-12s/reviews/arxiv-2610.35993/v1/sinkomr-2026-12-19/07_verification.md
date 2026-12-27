# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder and the paper's text and images, but not the reasoning that produced the review)
Web access: yes (Crossref, OpenAlex, Semantic Scholar and the arXiv API only; publisher pages were not tried)

Mechanical checks, in the order SKILL.md gives: `verify_citations.py` on a `citations.json` assembled from Appendix B of the synthesis and `04_references/` (7 records match, 1 has no identifier: the Chu et al. book); `build_claims.py --paper … --write` (34 claim texts found verbatim in the paper text, 0 problems; re-run after each change to a block).

Collection: a search of phases 1 to 6 found eight outside sources, C-001 to C-008, all already in the citations table; none was missing. The paper's own references that Phase 1 record-checked (refs. 1–27 etc.) are the paper's citations, not sources the review relies on, and have no entry.

## 1. Sources

All eight were checked. Those with result error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Holmes et al., Phys. Rev. Mater. 3, 083403 (2019) | abstract | could not open (full text) | none | B-06 and F-05 stay Cannot Evaluate; status set to confirmed for scope only, with the 64 % figure explicitly unverified (see citations.json note) |
| C-006 | Claverie et al., Appl. Phys. A 76, 1025 (2003) | metadata | could not open | none | D-03 stays Supported with Low confidence, D-02 does not rest on it; marked unverified |
| C-007 | Chu, Mayer, Nicolet, Backscattering Spectrometry (1978) | metadata | could not open (book, no identifier) | none | only an "unverified judgement" benchmark; marked unverified |
| C-008 | Schroder, Semiconductor Material and Device Characterization (2005) | metadata | could not open (book) | none | only an "unverified judgement" benchmark; marked unverified |

Valid: C-001, C-002, C-003, C-004 (4 sources): record confirmed by identifier lookup, abstract opened this run, and the recorded quotation matches the abstract word for word and supports the specific statement the review attaches. No Critical finding or Contradicted verdict rests on any outside source (F-01 rests on the paper's own figures and tables). The Major findings rest on the paper; the outside sources they mention are used for context only (C-003 as an alternative mechanism, C-006 not relied on).

Small errors found in the notes on valid sources, corrected in place (not citation errors):
- C-001 (`ref_36.md`): the review said the paper's "60 s" is "within 'longer than 1 min'". It is at the boundary, not within it. Reworded; the 95 %/90 % numbers are right.
- C-004 (`ref_33.md`): the review described the regime as "150 keV class implants". The abstract says "high energy" and gives no energy. Reworded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2, Topic 3 (Major) | Surface energies for 1 MeV He at 165°: Bi 0.9275, As 0.810, Ge 0.805, Ga 0.798 MeV | same | K = [(√(M²−m²sin²θ)+m cosθ)/(M+m)]², m = 4.0026: Bi 0.9275, As 0.8104, Ge 0.8050, Ga 0.7977, Zn 0.7858, Cu 0.7804 | yes. The paper (p. 14) puts the detector 15° from backscattering, so θ = 165° |
| D-01 | feature at 0.80 MeV is 166–198 nm below the Bi peak, 205–244 nm below the surface | 198 nm below the peak with [S]_Bi = 0.9275·0.28 + 0.285/0.966 = 0.555 keV/nm | (0.91 − 0.80) MeV / 0.555 keV/nm = 198 nm; + about 20 nm to the surface = 218 nm | yes; the paper's "approximately 220 nm" is consistent with the figure's top axis |
| D-02 | excess area about 8 % of the main peak, 0.5–0.8 × 10^13 cm^-2 if Bi, ± 50 % | 8–10 %; 0.6–0.8 × 10^13 | excess 0.05 × 40 ch = 2.0; main peak 0.85 × 23 ch × 1.064 = 20.8 (review: 25); 2.0/20.8 = 9.6 %; × 7.8 × 10^13 = 0.75 × 10^13. The review's "cross-section ratio of 1.3" is not derived; I get (0.995/0.938)² = 1.13 (stopping 0.28 keV/nm over 220 nm), which lowers the Bi estimate by about 12 % | yes, within the stated ± 50 %; the factor 1.3 is loose but immaterial |
| D-02 (added in Phase 7, defence) | – | As needs 6.3 times the atoms of Bi for the same yield | Rutherford yield ∝ Z²: (83/33)² = 6.3, Ge (83/32)² = 6.7, Ga (83/31)² = 7.2; 6.3 × (0.5–0.8) = 3.2–5.1 × 10^13 cm^-2 = 5–7 % of a Si(100) monolayer (6.8 × 10^14) | added as the authors' reply and the review's answer |
| D-02 / Phase 7 correction | Fig. 4c Bi-only spectrum is not a control | Bi at 220 nm would be at about 0.42 MeV in the glancing detector | Bi surface edge read at 0.981 MeV from the figure's own axes, 2.55 keV/nm: 0.981 − 0.0255 × 220 = 0.42 MeV, below the Si edge (K_Si(97.5°) = 0.7228, 0.72 MeV) under a Si yield of about 35 | yes |
| C-04, I-3 (Major) | Hall − substitutional: +1.9 (Si-pre 650), +3.1 (Si-pre 750), +1.1 (Bi-only 950), −1.1 and −1.0 (Bi-only 650, 750) × 10^13 | same | Table S1: 9.0 − 7.1 = 1.9; 6.7 − 3.6 = 3.1; 3.1 − 2.0 = 1.1; 6.0 − 7.1 = −1.1; 5.6 − 6.6 = −1.0. At 850 °C: 3.6 − 4.1 = −0.5, 3.8 − 4.3 = −0.5. Fig. 4a read at 400 dpi: 7.1 / 7.1, 6.6 / 3.6, 4.1 / 4.35, 2.0 | yes |
| C-04, I-3 | about 3.5σ in three cells | 3.4–3.8σ | 1.9/0.5 = 3.8; 3.1/0.9 = 3.4; 1.1/0.3 = 3.7 (RBS bars only) | yes |
| C-01 | difference 0 ± 0.7 | 0 ± 0.71 | √(0.5² + 0.5²) = 0.71 | yes |
| C-04 | Hall difference 3.0 is about four times 0.7 | 4.3 | 3.0/0.7 | yes |
| C-03 | 3.0 ± 1.0, about 3σ | 2.9σ | (6.6 − 3.6)/√(0.5² + 0.9²) = 3.0/1.03 | yes |
| C-07 | 0.7 ± 1.3, 0.5σ | 0.52σ | 0.7/√(0.9² + 1.0²) = 0.7/1.34 | yes |
| C-06 | 7.1/0.91 and 7.1/0.89 give 7.8 and 8.0 × 10^13, leaving about 2 × 10^13 | 7.80, 7.98; 2.0–2.2 | direct | yes |
| B-01 | 60 % and 90 %; reference 0.07 % of signal | 60 %, 90 %; 0.069 % | 6.0/10 and 9.0/10; 4.15 × 10^10 / 6.0 × 10^13 = 6.9 × 10^-4 | yes |
| C-04, F-02, Topic 1 | sheet resistance 671 and 867 Ω/sq at 650 °C | 671, 867 | 1/(q N μ) = 1/(1.602 × 10^-19 × 6.0 × 10^13 × 155) = 671; 1/(1.602 × 10^-19 × 9.0 × 10^13 × 80) = 867; mobilities read at 300 dpi from Fig. S1b: about 160 and 80 | yes (values); see the correction to their meaning in §6 |
| Topic 1, Fig. S1a | reference 6 × 10^3 Ω cm; implanted points correspond to about 0.1 µm | 6.2 × 10^3 Ω cm; 0.11 µm | reference Rs = 1/(1.602 × 10^-19 × 4.15 × 10^10 × 1210) = 1.24 × 10^5 Ω/sq × 0.05 cm = 6.2 × 10^3; implanted d = ρ/Rs = 7.5 × 10^-3 / 671 = 1.1 × 10^-5 cm | yes |
| A-01 | 177 ± 35 nm from 87 channels at 1.06 keV; 31 and 39 nm from 43 and 55 channels at 1.82 keV | 177; 31, 39 | 87 × 1.06 = 92 keV / 0.52 = 177; 43 × 1.82 = 78 keV / 2.55 = 31; 55 × 1.82 = 100 / 2.55 = 39. Channel counts re-read from the crops (Fig. 2c: edge 400, step midpoint about 357; Fig. 2d: edge about 470, step about 385) | yes |
| A-02 | Gaussian integral 1.2 × 10^14 cm^-2 | 1.1–1.2 × 10^14 | N × 1.064 × FWHM = 7.5–8 × 10^19 × 1.064 × 14 × 10^-7 | yes (consistent with 9.7 × 10^13 within the reading uncertainty) |
| A-04 | aligned/random 0.23 (Si-pre, 650 °C), 0.03 (Bi-only) | 1.8/7.8 = 0.23 read at 60–140 nm | Fig. 2d crop | yes |

All numbers a Critical or Major finding rests on were recomputed. The one value read off a figure that a Major finding rests on (the 0.04–0.06 excess near 0.80 MeV in Fig. 4b, against scatter of about 0.03) was re-read at 400 dpi and agrees.

## 3. Quotations

`build_claims.py` found all 34 registry claim texts verbatim in the paper text. A script then compared every quoted string of 20 characters or more in phases 1 to 6 with the paper text: the strings it did not find were stray quote pairings, quotations from the arXiv listing abstract (checked against `abs.html`: all four found) and three paraphrases that were in quotation marks. Those were reworded: "Highest over the investigated range" (B-02 block, now the paper's wording), "does not determine lattice site" (Topic 5, now the paper's wording) and "depth governs redistribution" (F-01 block, now unquoted). Locations of the claims were spot-checked against the text; no mislocation found.

## 4. Consistency

Every row of Appendix A of the synthesis was compared with `claims.json` (tier, verdict, severity, confidence): no difference. `build_claims.py` reports 0 problems and 0 warnings. The count of verdicts (17 Supported, 10 Partially Supported, 5 Unsupported, 2 Cannot Evaluate) and severities (11 Minor, 5 Major, 1 Critical) agree with the blocks. The headline table in section 9 of the synthesis agrees with the verdicts. Headline rule: every headline claim judged Partially Supported or Unsupported is Major or Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | Fig. 4b shows a buried feature only for the Si-preimplanted sample, Fig. 4c shows no tail for the Bi-only sample at 650 °C, and SI S2 reports strong redistribution of the Si-preimplanted sample at 950 °C: redistribution differs with depth | in part (different samples, panels and temperatures); the glancing-detector point was missing | answered with evidence (added to the F-01 block); Critical kept | the Bi-only spectrum of Fig. 4c is from the glancing detector, where Bi at 220 nm lies near 0.42 MeV under the Si signal, so it is not a control; SI S2 gives no spectrum or number for the 950 °C Si-preimplanted sample; at 850–950 °C every measured output agrees between routes (Table S1, Fig. 4a) |
| D-02 (Major, headline) | the text says "consistent with" and names As as unlikely; As is unlikely on yield grounds | in part (the paper's hedge and the missing control were covered; the Z² argument was not) | answered with evidence (added to the D-02 block); Major kept | p. 10 names only As; the Z² arithmetic gives 3–5 × 10^13 cm^-2 of surface contaminant, not excluded without a control spectrum; the abstract and D-04 use the feature as Bi without the hedge |
| D-04 (Major) | the feature sits at about 220 nm, at or beyond the 177 ± 15 nm interface, and is absent in the Bi-only sample | yes (single unidentified feature, Si dose not separable); comparability of the Bi-only spectrum added | answered with evidence; Major kept | as for F-01 and D-02 |
| D-06 (Major, headline) | the text (p. 12) and the Fig. 4c caption already state the two-temperature, one-route basis | in part | considered a lowering to Minor and rejected: a headline claim of which a narrower form stands is Major under the rubric rule and `build_claims.py` enforces it, and the abstract and conclusion state the claim without the scope; the block now records this | p. 12 and Fig. 4c caption state the scope; abstract and Conclusion ("increasing surface segregation at higher annealing temperatures") do not |
| F-02 (Major, headline) | preamorphization is the standard way to vary depth, everything else is the same (p. 13), and the claim is only that depth and geometry "influence" activation | yes (co-varying Si dose, no Si-only control) | none; the reply is now written in the block | Experimental Section p. 13 states the common conditions; it does not remove the 10^16 cm^-2 Si dose as a co-variable |
| F-03 (Major, headline) | at 850–950 °C surface segregation and depletion (Fig. 4c) go with the loss of substitutional and active Bi (Fig. 4a, Fig. 1d) | in part (D-05, D-07 accepted; the "during regrowth" point not made) | answered with evidence (added to the F-03 block); Major kept | the redistribution is after regrowth, the routes converge there, and it does not explain the 650 °C difference |

Severity re-rated on the rubric's tests alone for each of the six: F-01 Critical (a headline claim without a narrower supported form), D-02, D-04, D-06, F-02 and F-03 Major (a headline claim or substantial conclusion survives only in a narrowed form). No severity or verdict was changed by the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The sheet-resistance argument was presented as a consistency check that raises doubt about the Hall values. SI S1 defines μ_H = \|R_H,s\|/R_s, so R_s, N and μ are not independent: a higher R_s with a higher N is the lower mobility restated, which fits defect scattering and mixed conduction alike | reworded to "lower Hall mobility, not separable"; the numbers (671, 867 Ω/sq) are right and kept | `03_scrutiny/group_C.md` (C-04), `group_F.md` (F-02), `05_methods.md` (Topic 1), `06_synthesis.md` (I-3) | C-04, F-02 (reasoning only) | no |
| 2 | D-02 said no Bi-only spectrum in the window is shown; Fig. 4c does show the Bi-only 650 °C spectrum, from the glancing detector | clarified why it is not a control (Bi at 220 nm falls near 0.42 MeV under the Si signal) | `group_D.md` (D-02), `05_methods.md` (Topic 3) | D-02, D-04, F-01 | no |
| 3 | Defence replies missing from the blocks (Z² argument, glancing detector, scope of Fig. 4c, "influence" wording, high-temperature redistribution) | added a "Defence (Phase 7)" paragraph to D-02, D-04, D-06, F-01, F-02, F-03 | `group_D.md`, `group_F.md` | D-02, D-04, D-06, F-01, F-02, F-03 | no |
| 4 | `ref_36.md`: "60 s" said to lie within "longer than 1 min" | reworded (boundary difference; does not affect the numbers) | `04_references/ref_36.md` | B-03 | no |
| 5 | `ref_33.md`: "150 keV class implants" is not in the abstract | reworded to "high energy" | `04_references/ref_33.md` | none | no |
| 6 | Three paraphrases in quotation marks | rewritten as the paper's words or unquoted | `group_B.md`, `group_F.md`, `05_methods.md` | B-02, F-01 | no |
| 7 | Appendix B listed C-005 as "confirmed (abstract only; numbers unverified)" and C-007 with access "none" | C-005: "confirmed for its scope only", 64 % figure stated as unverified; C-007: access "metadata" (existence seen in a secondary item) | `06_synthesis.md`, `citations.json` | B-06, F-05 | no |
| 8 | Section 6 of the synthesis did not record Phase 7 | one sentence added | `06_synthesis.md` | none | no |

Judgement points left as the review had them, for a reader to weigh: A-01 is Supported although the review's own reading of Fig. 2c gives 30–39 nm for the Bi-only layer against the paper's 47 nm (the review states this and the interface criterion is not given); D-03 is Supported with Low confidence on an unread source and field knowledge (not prohibited, and flagged).

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error), and no remaining use of the sheet-resistance argument as a consistency check.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-005 (full text not read): the 64 % maximum activation attributed to ref. 31 (B-06, Cannot Evaluate), the novelty statement about the role of amorphous depth (F-05, Cannot Evaluate) and the "benchmark" use in P-26. Confirmed only for scope from its abstract.
- C-006: "end-of-range defects act as sinks for mobile impurities" (D-03, Supported, Low confidence); D-02 does not rest on it.
- C-007 and C-008: standard-practice statements on RBS and Hall measurement (checklist items, Topics 1 to 3), marked as unverified judgement; no verdict rests on them.
