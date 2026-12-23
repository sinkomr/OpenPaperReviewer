# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes

## 1. Sources

`citations.json` was built from synthesis Appendix B, `01_checklist_and_references.md` and `04_references/`, with a search of every phase file for citation ids (C-001 to C-008; no other outside source is cited). The paper's other references ([1], [3]–[7], [11], [13], [17]–[25]) were triaged in Phase 1 as records only; the review attributes no content to them and relies on none of them, so they have no entry. `verify_citations.py`: 8 of 8 records match (C-002, C-003, C-005 and C-006 report "title not found" only because the registry titles carry MathML or subscript markup; compared by hand, they agree).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Matsuhira et al., JPCM 12, L649 (2000) [ref. 9] | metadata | could not open | — | kept as unverified; A-06 uses only its title, now marked as such in the synthesis |
| C-006 | Thalmeier & Fulde, PRL 49, 1588 (1982) [ref. 2] | metadata | could not open | — | kept as unverified; no verdict rests on its content |
| C-008 | Danilkin & Yethiraj, Neutron News 20, 37 (2009) [ref. 15] | metadata | could not open | — | kept as unverified; A-02 rests on the paper's own statement |

Valid: C-001, C-002, C-003, C-004, C-007 (5 sources). The quotations for C-001, C-002 and C-003 were re-matched against the downloaded full texts. C-004's abstract was re-fetched from Europe PMC and a quotation recorded (Phase 4 gave none). C-007 was upgraded from metadata to abstract: its Crossref record carries the abstract, which supports A-03's use of it.

## 2. Numbers

All recomputed with `verify/calc.py` and `verify/scan.py` (k_B = 0.08617 meV/K, ħ = 6.582×10⁻¹³ meV·s, a = 5.26 Å, c = 7.59 Å as the review assumed).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 (behind I-2, E-04, E-07, C-03) | p₀(650)/p₀(300) = 0.70–0.76, p₀(750)/p₀(300) = 0.67–0.72 (three unlisted doublets at 30–200 meV); 0.80 and 0.78 without them; reduction ≈20–33% | 0.70–0.79 and 0.66–0.76 (grid scan of all three levels over 30–200 meV in 5 meV steps); 0.801 and 0.780 without them; reduction ≈20–34% | p₀ = 1/Σ exp(−Eᵢ/k_BT), levels 0, 5.79, 13.43, 20.47, 25.64 meV from [C-001] | no: upper bounds were too low; corrected (no conclusion changes) |
| B-05 | Bose n+1 ratio for 8–10 meV: 1.97–2.00× (650 K), 2.25–2.29× (750 K) | 1.96–2.00×, 2.24–2.29× | n+1 = 1/(1−e^(−E/k_BT)) | yes |
| B-09, E-07, C-03, I-2 | ratios to 300 K at q = 0.3, 0.4, 0.5: 0.49, 0.58, 0.68 (650 K); 0.26, 0.51, 0.65 (750 K) | same; Fig. 2b re-read at 400 dpi (q = 0.4: 2.48/1.44/1.28k; q = 0.5: 2.37/1.59/1.51k for 300/650/750 K by pixel centroid) | 1.16/2.35, 1.45/2.51, 1.61/2.38; 0.60/2.35, 1.27/2.51, 1.54/2.38 | yes; but synthesis I-2 gave the 750 K range as 0.26–0.68, corrected to 0.26–0.65 |
| C-02 (Contradicted, behind I-3) | slope ratio 0.21 (650 K, q = 0.3–0.5), 0.46 (q = 0.4–0.5), ≈0.06 (750 K net) | 0.21, 0.46, 0.056; and 0.53 for 750 K over q = 0.4–0.5 (CF +0.48, TA 8.85→9.75 meV). Fig. 2a re-read: 650 K CF 11.0–11.07, 11.1–11.2, 11.54 meV; 650 K TA 7.0–7.1 (q = 0.3), ≈9.3 meV (q = 0.5) | 0.48/2.32, 0.43/0.93, 0.14/2.5, 0.48/0.9 | arithmetic yes; the region was misread (see 5) |
| D-02 | v ≈ 2.8 km/s (LA), 3.4 km/s (TA), DFT LA ≈ 5.1 km/s, branch 1.7× steeper | 2.75, 3.40, 5.14 km/s; 1.70 | v = E/(ħ|q|), |q| = 0.2042 (L) and 0.1453 Å⁻¹ (T) at q = 0.1 | yes |
| Group B header | |Q(2,0,4)| = 4.08 Å⁻¹; transverse 4.09–4.16; angle 89°, cos = 0.019 | 4.083; 4.089–4.161; 88.9°, 0.019 | 2π[(h/a)² + (l/c)²]^½ | yes |
| Group D header (random) | longitudinal |Q| = 3.88…3.06 Å⁻¹ | 3.879, 3.675, 3.471, 3.267, 3.062 | as above | yes |
| D-05 (random) | Bose ratio for 3.5 meV: 2.1× and 2.4× | 2.09×, 2.40× | as above | yes |
| D-07 (random) | p₁/p₀ = 0.81, 0.91, 0.92; E₂−E₁ = 7.64 meV with [C-001] levels | 0.815, 0.910, 0.921; 13.43 − 5.79 = 7.64 | exp(−5.3/k_BT) | yes |
| E-06 (random) | DFT transverse ≈60% above measured TA at q = 0.1–0.2 | 63% (5.3 vs 3.25 meV), 51% (8.7 vs 5.75 meV) | (DFT − TA)/TA | roughly (≈50–60%); left as written |

The values read off Fig. 1 (q = 0.5 peak ≈0.3k above background at 300 K, ≈0.5–0.6k at 650 K) were also re-checked on the page image; they agree.

## 3. Quotations

All 47 claim texts were matched mechanically by `build_claims.py`: 42 exact, 5 as words only (A-01, B-03, C-04, D-05, D-13). Those 5 were checked by hand against `paper.txt`. Each is verbatim and correctly located; the only differences are page breaks, subscripts and a hyphenated line break ("CF–/phonon"). Every other quotation in the scrutiny blocks, synthesis and methods was matched by a script. Two quotations in the synthesis were not verbatim and were corrected: "both branches" (I-3) became the paper's "both transverse and longitudinal acoustic phonon branches", and "upward shift to 7 meV" (I-4) became "upward from approximately 5.3 meV to about 7 meV". The remaining unmatched strings were checked by hand. They are quotations from outside sources (C-001, C-002, C-007, the [9] record title), figure axis labels, arXiv metadata ("14 pages, 5 figures"), or single words used as labels ("re-emergence"). None is mislocated.

## 4. Consistency

Before the corrections, verdict, severity and confidence agreed for all 47 claims across the scrutiny blocks, synthesis Appendix A and `claims.json`. After the changes in Sections 5 and 6, `claims.json` was rebuilt from the registry and blocks, and a script compared it with Appendix A. All 47 rows agree, and so do the headline table in synthesis Section 9 and the group summary counts. Appendix A counts: 11 Supported, 26 Partially Supported, 9 Unsupported, 1 Contradicted, 0 Cannot Evaluate. Each Major claim (22) appears in exactly one issue heading of synthesis Section 3; there are no Critical claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Contradicted, Major) | "q > 0.3" means q = 0.4–0.5 only. Over that step the CF rises ≈0.45 meV against ≈0.9 meV for the TA. That is the same sign and half the slope, which is "comparable" within the error bars. | no (the block used q = 0.3–0.5 as "the stated region") | verdict lowered to Unsupported; severity stays Major | Sec. III A p. 5: "Particular attention should be paid to the second CF excitation in the q > 0.3 region… the CF peak centre at q = 0.5 slightly higher in energy than that at q = 0.4". With the error bars of Fig. 2a the slope ratio is ≈0.5 ± 0.25, which is not clearly inconsistent with "comparable". Two points still do not establish phonon-like character, so the hybridization conclusion keeps the same Major narrowing. |
| E-07 (Contradicted, Major) | "Such behaviour" means CF peaks that persist and grow more prominent at high T despite thermal suppression. The narrow peak is taller, so weight has moved into it. | yes, in E-07 and B-09 (the integrated quantity in Fig. 2b is below the thermal expectation; height comes from narrowing) | answered with evidence: added that all six ratios lie below the 0.66–0.80 expectation, with ≈±0.15–0.2 uncertainty each. Excited-state transitions near 12 meV (e.g. 13.43→25.64 meV of [C-001]) would raise the expectation, not lower it. | — |
| D-02 (Major) | The mode is seen in a Q-parallel scan, so it is longitudinal. Velocities along different directions of an orthorhombic crystal need not be ordered. | partly (DFT and convexity arguments stand) | severity lowered to Minor | Sec. III B p. 8: the only conclusion built on the 3.7 meV LA is the hedged "A plausible interpretation is that the first CF excitation merges with the low-energy LA phonon near q = 0.1" (D-12, Minor). The second-CF/LA conclusions (D-10) rest on the DFT LA at q = 0.3–0.5. Every other conclusion stands whatever this mode is. |
| D-11 (Unsupported, Major) | The text follows the first CF at four q values: visible at 0.2, shifted and weaker at 0.3, still seen at 0.4 (650 K), absent at 0.5. The raw scans show this. | no (the block relied on the two plotted points) | verdict lowered to Partially Supported; confidence High → Medium; severity stays Major | Fig. 3b,c and Sec. III B p. 8: the low-energy peak is clear at q = 0.2, weak at q = 0.3 and absent at q = 0.4–0.5, while at 300 K it is seen at every q (Fig. 3a). |Q| falls along this path, so the form factor cannot cause the loss. Spectral weight does vary with q. The energy is known at two points only, so the first-CF renormalization in E-02 is still narrowed (Major). |
| E-01, E-03 (I-1) | The low-q high-T second-CF energies come from broad, barely resolved fits, so the "q-independent" shift is a fit artefact. | no | answered with evidence | Figs. 2a, 4a: the drop of ≈0.5–1.7 meV from 300 K appears at every q where the line is fitted, along both paths, not only at low q. Added to synthesis I-1. |
| B-05 | Thermal effects include broadening and redistribution among many transitions, so "strongly suppress" is fair. | yes (B-05 Alternatives separates broadening from population) | none; Major kept: it is the premise of headline E-04 | — |
| B-09 | The next sentence says "enhanced peak intensity", so peak height is meant, and the raw scans confirm it. | yes (B-09 accepts "taller") | none; Partially Supported kept, because Fig. 2b, captioned "peak intensities", shows lower values at high T | — |
| B-10 | The claim is hedged ("is consistent with"). | yes (the "energies comparable" condition also held at 300 K, where no narrowing occurred) | none | — |
| B-11 | "q > 0.3" is one step and the paper calls it "weak". | partly | text of the strongest reading adjusted; verdict and Major kept (it feeds C-01, C-02, C-04) | — |
| C-01, C-03, C-04, C-05 | Hybridization signatures are listed by perturbation theory [2]. | yes (no coupling constant, no excess weight, conditional avoided-crossing paragraph) | none | — |
| D-07, D-10 | The q = 0.3 departure is what coupling predicts. | yes (wrong sign for repulsion of the first CF; only one q point for the second CF) | none | — |
| E-02, E-04, E-05, E-06, E-08, E-09, E-11 | — (headline or summary claims built on the above) | yes | none; Major by the headline rule (each survives in a narrower form) | — |

Severity re-rated on the rubric's tests alone: D-02 Major → Minor (above). The others stay Major: each, if right, forces a headline claim or a substantial conclusion of Sec. III C or IV into a narrower form. No finding qualifies as Critical: in every case a narrower form survives.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Thermal-population upper bounds (0.76, 0.72) inconsistent with the stated 0.80/0.78 limit; range rounding | 0.70–0.79 and 0.66–0.76; "20–33%" → "20–34%"; "0.67–0.80" → "0.66–0.80"; B-06 "20–30%" → "20–34%" | group_B, group_C, group_E, 05_methods, 06_synthesis | B-05, B-06, B-09, C-03, E-04, E-07 | no |
| 2 | Synthesis I-2 gave the 750 K ratio range as 0.26–0.68 | 0.26–0.65 | 06_synthesis | B-09, E-07 | no |
| 3 | C-02 judged over q = 0.3–0.5, but the paper's "q > 0.3" is q = 0.4–0.5 | block rewritten; Contradicted → Unsupported; synthesis Summary, I-3, Appendix A and counts updated; C-04 wording | group_C, 06_synthesis, claims.json | C-02, C-04 | yes |
| 4 | D-02 rated Major, though only a hedged Minor scenario rests on it | Major → Minor; moved from I-4 heading to Section 4; Appendix A | group_D, 06_synthesis, claims.json | D-02 | severity only |
| 5 | D-11 ignored the raw-scan evidence that the first-CF weight changes with q | Unsupported → Partially Supported, confidence Medium; D-12 wording; synthesis Sections 2 and I-4, Appendix A, counts | group_D, 06_synthesis, claims.json | D-11, D-12 | yes |
| 6 | I-1 did not acknowledge the large error bars on the low-q high-T energies | sentence added: the drop appears at every fitted q along both paths | 06_synthesis | E-01, E-03 | no |
| 7 | B-11 strongest reading did not note that "q > 0.3" is a single step | added | group_B | B-11 | no |
| 8 | Two non-verbatim quotations in the synthesis | replaced with the paper's words | 06_synthesis | E-11, D-07 | no |
| 9 | C-007 recorded as record only; C-004 had no quotation | C-007 abstract read (confirmed); C-004 quotation recorded; A-03 text, Appendix B, Section 6 and Appendix C updated | citations.json, group_A, 06_synthesis | A-03, A-06 | no |
| 10 | A-06 in Section 4 stated [9]'s content without saying it rests on a record | marked "judged from its title; record only, unverified" | 06_synthesis | A-06 | no |
| 11 | run.json incomplete | finished, citation_verification, verification_context, phase 7 added | run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error). The unverified sources C-005, C-006 and C-008 are cited only as records, and are marked so in the synthesis.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-005 ([9], Matsuhira et al. 2000): A-06 (Cosmetic). The statement that [9] is a magnetic study rests on its title. The finding also stands on C-002 and C-004.
- C-006 ([2], Thalmeier & Fulde 1982): no statement rests on its content. B-04 and C-01 say only that it could not be read.
- C-008 ([15], Danilkin & Yethiraj 2009): A-02 cites its record only. The verdict rests on the paper's own statement.
