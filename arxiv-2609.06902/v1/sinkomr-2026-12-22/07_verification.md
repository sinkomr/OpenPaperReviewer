# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-010 (10 sources). Each recorded quotation was found mechanically in the arXiv text. `verify_citations.py` gave 7 matches and 3 year mismatches (C-001, C-009, C-010): the references give the journal year and the arXiv record the preprint year. The journal records were confirmed on Crossref (C-001: 2024; C-010: volume 89, 2014; C-009: volume 114, pages 14–49, issued online 2013, cited as 2014).

C-011 (added in this phase) is the Crossref record for Phys. Rev. 52, 1178, which the review cited without a table entry. Record only, so it is unverified. The record gives "On the Anisotropy of Cubic Ferromagnetic Crystals", as the review says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | plotted slope 0.306; point at 59 K² about 2.7 below β = 0.352 | 0.307; 2.7 | Fig. 2b viewed again: line from 6.9 to 25.0 over 59 K²; 6.88 + 0.352 × 58.98 = 27.64 against 24.94 | yes |
| B-04 | θD 302 K and 317 K | 302.2, 316.7 K | [12π⁴ × 5 × 8.314 / (5β)]^(1/3) | yes |
| E-03 | about ±0.024 Å in Ru–O | 0.022–0.024 Å | 1500 Gaussian draws from Table 1 errors | yes |
| A-02, A-03, A-04 | σ² 150.09; 150 ± 15; BVS 3.828 ± 0.24 | 150.09; 68 % 137–167; 3.828 ± 0.24 | same draws | yes |
| E-03 | onset above about 2.3 eV | same | Fig. 3e viewed again: Δ ≈ 0 at 2.0–2.3, +0.055 eV at 2.5 | yes |
| C-03 | Δ moves 0.34 eV with SOC, 0.01 without | 0.34, 0.01 | Fig. 3e end points | yes |
| D-03 | 0.031–0.032 μB predicted at 7 T | 0.0306–0.0319 | 0.0228 + Brillouin term 0.0078 (S = 1) or 0.0091 (S = 1/2) | yes |
| D-05 | RW 17–20 | 17.1–19.7 | 1.61 and 1.86 × 10⁻³ / 9.4 × 10⁻⁵ | yes |
| B-02 | ρ ∝ T^−0.57 from the main panel | 0.572 | ln(19/8.6)/ln 4 | yes |

## 3. Quotations

All 35 claim texts were matched by `build_claims.py` against `paper_flat.txt`: 29 exact, 2 as words only (A-06, F-02), 4 not found (A-01, B-04, C-04, C-08). The four were compared by hand with the layout text: they differ only through overlines, subscripts and column breaks. A-06 and F-02 were not checked further (neither is Major). The paper passages used in the defence pass were read in the layout text.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` was found before the changes below. After them, `claims.json` was rebuilt from the blocks.

## 5. Defence pass

No finding is rated Critical. B-04 (Contradicted) was also tested.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Major) | The sentence denies only a metal that is both simple and robust; χ needing RW ≈ 17–20 already excludes a simple one, and the paper claims neither an insulator nor the absence of a metal | no | verdict raised from Partially Supported to Supported; severity Major to none | Sec. A defines the robust state (including Pauli-like susceptibility); Sec. C.4 shows Pauli is insufficient and allows an enhanced itinerant response; Sec. C.2 says the conclusion "is deliberately limited". The review's narrower reading is what the paper already says |
| E-03 (Major) | A statement about the calculated state: at an ordinary U of 2.5 eV it gaps; U is declared a control parameter and the structure is stated | partly | answered with evidence; verdict and severity kept | Sec. B states the control-parameter U and the experimental structure, and C-006 shows 2.5 eV in use for a 4d ion. Neither gives the dependence of the onset (about 0.2 eV below 2.5) on the poorly fixed oxygen positions, and the relaxed structure is not shown, so the conclusion still needs that condition |
| E-04 (Major) | "Correlation and sample sensitive" covers the grain effects the paragraph names; nothing else rests on the sentence | partly | severity lowered Major to Minor; verdict Unsupported kept | Sec. D, same paragraph (grain barriers, porosity, tunnelling; no sharp transition) and Sec. E (apparent pellet resistivity "does not define a unique conduction law"). Conclusions stand without the sentence |
| B-04 (Contradicted, Minor) | Misprint in β or a plotting scale error that leaves γ intact | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated Partially Supported, Major, although the paper's wording already carries the narrowing | Supported, no severity; block, synthesis, methods checklist and ref. [10] note updated | group_E, 06_synthesis, 05_methods, ref_10 | E-02 | yes |
| 2 | E-04 rated Major for a sentence no conclusion rests on | Minor; moved to the minor points | group_E, 06_synthesis | E-04 | severity only |
| 3 | I-1 did not say what the paper states or that 2.5 eV is a usual value | Rewritten around E-03; E-03 block extended; C-006 use recorded | group_E, 06_synthesis, citations.json | E-03 | no |
| 4 | The Phys. Rev. 52 record was cited without a citations entry | C-011 added, unverified | citations.json, 06_synthesis | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (metadata only), for the statement that ref. [27]'s printed title does not match the record at the volume and page given. Outside the table and also unverified: the RuO2 lattice constant used for the hypothesis in A-06 (recall, flagged there) and the checklist items marked unverified judgement.
