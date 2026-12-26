# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so the whole method, including this phase, was run in a single agent. To reduce the risk of seeing what was expected, quotations were checked by a script against the paper text, every source was re-opened from its saved full text or page, and every number was recomputed rather than copied.
Web access: yes

The run was not resumed: the output folder did not exist at the start.

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). C-001 to C-005 were opened in full text (arXiv PDFs saved in the scratch work directory and searched for the quoted passages); C-006 at abstract level on the APS page, which states the composition unambiguously. Each quote in `citations.json` was found in the source text (C-003's quote spans a line break and hyphenation in the PDF text layer).

Paper references checked for record only (Phase 1, `verify_citations.py`): 17 identifiers, all "matches", no notices. These are the paper's references, not sources of this review, and are not in `citations.json` except where the review relies on them ([1] = C-006, [2] = C-001, [11] = C-005).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | wt% sum 114 | 114 | 80 + 20 + 4 + 8 + 2 | yes |
| A-01, A-03 | Cu 74.8, Zn 18.2, Sn 2.0, Ag 4.4, Au 0.6 at% | 74.81, 18.18, 2.00, 4.41, 0.60 | (wᵢ/Mᵢ)/Σ(wⱼ/Mⱼ), M = 63.546, 65.38, 118.71, 107.868, 196.967 | yes |
| A-03 | ΔS/R = 0.77 | 0.774 | −Σ xᵢ ln xᵢ with the fractions above | yes |
| B-01 | V = 50.468 Å³ | 50.468 | 3.6955³ | yes |
| B-01, B-06 | 2θ(111) at λ = 0.4957 Å: 13.34° | 13.34° | d = 3.6955/√3 = 2.1336 Å; 2 asin(0.4957/4.2672) | yes |
| B-06 | λ implied by (111) at 19.0°: 0.704 Å | 0.7043 Å | 2 × 2.1336 × sin 9.5° | yes |
| B-06 | a implied at λ = 0.4957 Å, 2θ = 19.0°: 2.60 Å | 2.60 Å | d = 0.4957/(2 sin 9.5°) = 1.5017; a = √3 d | yes |
| B-06 | (420) at λ = 0.4957 Å: 34.91° | 34.91° | d = 3.6955/√20 = 0.8263 | yes |
| C-01 | RRR ≈ 2.5 | 2.48 | 29.5/11.9 (read from Fig. 6) | yes |
| Group D shared | full shielding at 0.01 T: −7.96 emu/cm³; −0.88 to −0.94 emu/g | 7.958; 0.936 and 0.884 | 100/(4π); ÷ 8.5 and 9.0 g/cm³ | yes |
| D-08, E-02 | shielding 0.06% (Fig. 3) | 0.053–0.057% | 5.2×10⁻⁴ / (0.884–0.936) | yes (rounded to 0.06%) |
| D-08, E-02 | shielding 0.1% (Fig. 4) | 0.10–0.11% | 9.5×10⁻⁴ / (0.884–0.936) | yes |
| D-05 | FC drop ≈90% of ZFC drop (Fig. 3) | 94% | (2.4+2.5)/(1.5+3.7) ×10⁻⁴ | yes (stated as ≈90%) |
| D-03, E-02 | Pb Tc at 0.01, 0.03, 0.05 T: 6.7, 5.7, 4.4 K | 6.72, 5.69, 4.42 K | 7.186 × √(1 − H/0.08037 T) | yes |
| E-02 | Pb Hc(5 K) ≈ 0.041 T | 0.0415 T | 803.7 G × (1 − (5/7.186)²) | yes |
| Topic 4 | M/H at 50 K: 1.6×10⁻⁶ and 4.4×10⁻⁷ emu g⁻¹ Oe⁻¹ | 1.6×10⁻⁶; 4.4×10⁻⁷ | 1.6×10⁻⁴/100; 4.4×10⁻⁴/1000 (read from Fig. 4) | yes |
| C-03 | lowest ρ point ≈4 K | ≈3.5 K | pixel position in Fig. 6 at 300 dpi: (162−148)/(1345−148) × 300 K | yes (stated as ≈4 K) |

The Pb critical-field values use the parabolic approximation; Suresh and Tallon's fitted form (α = 0.955) changes them by less than 0.1 K.

## 3. Quotations

All 31 claim texts in `02_claims_registry.md` were compared by script with the whitespace-normalized text of the paper (`paper.txt`): all 31 are verbatim, and all are under the 60-word limit (longest 39 words). Locations were checked against the rendered pages. Quotations from the paper inside the scrutiny files (captions of Figs. 3–5, "strong negative MZFC signal", "[35]") were checked against the PDF by eye.

## 4. Consistency

Verdict, severity and confidence of every claim were compared by script between the scrutiny blocks, Appendix A of the synthesis and `claims.json`. One discrepancy arose from the correction below (A-03) and was fixed in all three places; no other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-02 (Critical) | A small, non-percolating signal is exactly what intrinsic local superconductivity would give; the paper says so itself. | yes, in E-02: the review agrees a small fraction is consistent with intrinsic local superconductivity, which is why the verdict is Unsupported, not Contradicted; the problem is that no measurement distinguishes it from an inclusion or contaminant. | none |
| F-01, F-02 (Critical) | "To the best of our knowledge" and "may represent" are appropriately hedged. | yes: hedging does not supply evidence; both depend on E-02. | none |
| A-03 (Critical) | "High-entropy" is used loosely for a five-element alloy. | yes: the paper's own Introduction defines HEAs by the cited sources, and C-001 (its ref. [2]) excludes this composition. | none |
| D-08 (Major) | "Strong" meant a clear, sharp onset, not a large shielding fraction. | partly: the paper uses the word to justify "confirms… intrinsic", where magnitude is what matters; a sharp onset would not confirm intrinsic either. Kept as Contradicted with this noted. | answered with evidence |
| D-01, D-02 (Major) | The transition is seen in both ZFC and FC and shifts with field, so it is superconducting. | yes: the review accepts the transition (narrower reading) and disputes only its size, origin and the Tc value's definition and consistency. | none |
| B-02 (Major) | The asterisked feature is from the capillary or is negligible. | yes: the review says the feature is unidentified, and the verdict rests mainly on the detection limit relative to a 0.1% phase. | none |
| B-04 (Major) | The maps visibly show all elements everywhere. | yes: the narrower reading accepts this at micrometre scale for Cu and Zn. | none |
| E-04, E-05 (Major) | Hc1 and hysteresis are standard type-II indicators. | yes, in D-04 to D-07 and E-05, with the Pb type-I comparison (C-002, C-003) and the paper's own Fig. 4/5 readings. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 (a headline claim, in the title, judged Contradicted) had severity Major, reasoned from its consequence for a different headline (the superconductivity claim). The rubric defines the severity of a headline claim that does not stand as Critical; the HEA label is itself a headline claim and as written does not stand. The validator flagged it; the change was made because the rubric's definition, applied on the merits, gives Critical, not to satisfy the validator. | Severity Major → Critical; synthesis 3.1 gains an A-03 subsection, removed from 3.2 | 03_scrutiny/group_A.md, 06_synthesis.md, claims.json | A-03 | no (severity only) |
| 2 | run.json citation_verification was set provisionally to "partial" | Set to "all": every source the review relies on is confirmed | run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. (Paper references [3], [4], [5] were not read; the review does not rely on them.)
