# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the output folder but not the reasoning that produced them)
Web access: yes

## 1. Sources

Every outside source cited in phases 1 to 6 was collected by searching the files for citation ids, URLs and identifiers: C-001 to C-008. The paper's own reference list was checked as records in Phase 1 (46 of 47 match); those records are statements about the paper's bibliography, not sources of the review, and are not in the citations table.

`verify_citations.py` on `citations.json`: 8 matches, no correction or retraction notice. For C-001 the full author list was taken from the arXiv preprint (the draft gave no authors).

Each source was opened again in this phase, either from the local copy downloaded earlier in the run or from Crossref, and the quotation recorded for it was found in the text:
- C-001 (arXiv:1408.0379): "close to λCFA = 14 × 10−6" (abstract), E = 243 GPa (p. 2), 13.8 × 10^-6 (p. 3).
- C-002 (arXiv:2008.03005): "DFT+U results are in better agreement with the experimentally reported room-temperature values" (Sec. III).
- C-003 (arXiv:1309.6657): Table II, Co2FeAl Co-3d 3.00/4.06/0.66 eV, Fe-3d 3.43/4.49/0.66 eV (U_LDA+U, U, J); abstract quotation found.
- C-004 and C-005: Crossref abstracts fetched again (api.crossref.org); both quotations are verbatim. C-004 is confirmed only for what the review says of it (the abstract concerns spin polarisation, not moments). The question whether the full text supports the paper's citation stays open ("Could not access").
- C-006 (nature.com page): the quotation was found; "Heusler" does not occur in the page text; "saturation magnetization" occurs only in the definition of the exchange length, with no strain dependence.
- C-007 (arXiv:cond-mat/0205129): "Mt = Zt − 24", and Al −0.099 µB in Co2FeAl in its table.
- C-008 (arXiv:1101.4764): the "at most 5 mm … below ∼3%" sentence and the "apparent increase of m of about 6.5%" sentence.

No source was in error and none could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

## 2. Numbers

Figure values were checked against Fig. 4 (page 5), Fig. 2 (page 3) and Fig. 5 (page 5), rendered again at 400 dpi. Fig. 4(a) gives 10.22, 10.18/9.47/7.98 (tension) and 10.05/10.38/11.65 (compression) × 10^5 A/m. Fig. 4(b) gives 0.88, 0.715/0.655/0.50 and 0.81/0.77/0.96 × 10^6 J/m³. Fig. 4(c) has points (6.3, 0.71), (25.7, 0.65) and (53.8, 0.50) on a "Stress(σ)" axis with no unit. In Fig. 5(b), Al2CoFe has 1.98 at 0%, 1.48 at +1% and ≈ 1.40 from +2% to +5%, and ≈ 3.14–3.15 under compression. In Fig. 2(c) the 0% loop saturates near 10–12 mT, and the +0.25% loop reaches only ≈ 0.55 at 30 mT. All of these agree with the values in the review.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, C-01, E-01 (Major) | model Ms ≈ 4.0 × 10^5 A/m | 3.99 × 10^5 | 4 × 1.98 × 9.274e-24 / (5.69e-10)^3 = 7.345e-23 / 1.842e-28 | yes |
| A-01, C-01 | Co2FeAl ≈ 9.9 × 10^5 A/m | 9.86 × 10^5 | 4 × 5 × 9.274e-24 / (5.73e-10)^3 | yes |
| C-01, E-01 | compressed model ≈ 6.3 × 10^5 A/m | 6.32 × 10^5 | 4 × 3.14 × 9.274e-24 / 1.842e-28 | yes |
| C-01 | 2.7–3.3 µB per Co/Fe atom | 2.70–3.27 | 1.02e6 / (0.48 × {8.5, 7}e28 × 9.274e-24) | yes (densities are a stated assumption) |
| C-01 | d ln Ms/dε ≈ 88 and 56 | 87.7 and 56.0 | (7.98 − 10.22)/10.22/0.0025; (11.65 − 10.22)/10.22/0.0025 | yes |
| C-01 | sagitta ≈ 0.6 mm | 0.625 mm | L²/8R = 25/40 mm | yes |
| B-10 | µ0Hk ≈ 1.7 T (0%), 1.25 T (+0.25%) | 1.72, 1.25 T | 2 × 0.88e6/1.022e6; 2 × 0.50e6/0.798e6 | yes |
| B-10 | µ0Ms²/2 ≈ 6.6 × 10^5 J/m³ | 6.56 × 10^5 | 1.2566e-6 × (1.022e6)² / 2 | yes |
| B-12 | slope −4.4 × 10^3 per unit; λ 2.9 × 10^-3 (MPa) | −4.42 × 10^3; 2.95 × 10^-3 | (0.50 − 0.71) × 10^6 / (53.8 − 6.3); /1.5/1e6 | yes |
| B-12 | stress/strain ≈ 21 000–21 500 | 21 000, 21 417, 21 520 | 6.3/0.0003, 25.7/0.0012, 53.8/0.0025 | yes |
| B-12 | λ ≳ 1.2 × 10^-4 (21.5 GPa), 1.1 × 10^-5 (243 GPa) | 1.24 × 10^-4, 1.10 × 10^-5 | 1e4/(1.5 × E × 0.0025) | yes |
| D-06 (Major, Contradicted) | Co + Fe at 0% and tension: 1.18; 1.59, 1.89, 1.75, 1.65, 1.41 | 1.179; 1.592, 1.885, 1.746, 1.654, 1.408 | Table I sums | yes |
| D-06 | Al + interstitial "−0.11 to −0.48 µB under tension", "−0.49 under compression" | −0.01 to −0.48; −0.38 to −0.50 | Fig. 5(b) total − Table I sum: 1.48 − 1.592; 1.41 − 1.885; 1.40 − 1.408; 3.14 − 3.637; 3.15 − 3.526 | no: ranges corrected (see §6, #3); the conclusion is unchanged |
| D-05 | compressed Co + Fe 3.53–3.64 | 3.526–3.637 | 0.861 + 2.665; 0.908 + 2.729 | yes |
| E-01 | +59% and −25% | +58.6%, −25.3% | 3.14/1.98; 1.48/1.98 | yes |
| D-08/D-09 (Major) | UFe about 1 eV above cRPA; U − J = 3.40/3.83 | 1.07 eV; 3.40, 3.83 | 4.5 − 3.43; 4.06 − 0.66; 4.49 − 0.66 (C-003, Table II) | yes |
| Random: A-03 | R ≈ 42, 10.4, 5.0 mm | 41.7, 10.4, 5.0 mm | t/(2ε), t = 25 µm | yes |
| Random: D-01 | site sum 5.30 µB | 5.302 | 2 × 1.169 + 2.964 | yes |
| Random: C-01 | volume change ≈ 0.1% | 0.10% | (1 − 2 × 0.3) × 0.25% | yes |
| Random: E-03 | Fe change 30–45% | +32%, +45% | 2.492/1.887; 2.729/1.887 | yes |
| Random: B-01 | Hc ≈ 1.5 → 4.5 mT | ≈ 1.5, ≈ 4.5 mT | read off Fig. 2(a) | yes |

## 3. Quotations

`build_claims.py --paper paper_flow.txt` matched 37 of 45 claim texts exactly. The eight it could not match (B-03, B-07, B-13, D-04, D-12, E-01, E-06, F-03) were checked by hand against the two-column text. All are verbatim. The misses come from line-end hyphenation in the flowing text ("hard-axis-like", "strain-induced", "strain-programmable", "crystal-field") and from column interleaving ("This behavior", "∼ - 0.708 µB"). Their locations are correct. The paper quotations used in the synthesis were found verbatim: "The deposited CFA films are amorphous", "do not represent the exact amorphous structure of the experimental films", "does not impact the results significantly", "not fitted to the DFT data", "enables reversible tuning", "the updated SM SI9", "inverse-Huesler" and the Table I caption "leading to a reduced net moment under tensile strain". So were the Fig. 1 caption and the mold sentence behind the A-03 remark. None was mislocated.

## 4. Consistency

`claims.json` was built from the registry and the blocks; the script reports 0 problems. The verdicts, severities and confidences in the synthesis Appendix A match the blocks for all 45 claims, both before and after the changes in §6. One drift was found: the "Consequence" sections of ref_24, ref_25 and ref_26 said C-02 was "Unsupported", while the group_C block and the synthesis have it as Partially Supported. The reference files were corrected (§6, #4).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 (Critical) | "Inverse-Heusler-like" names the local motif the model is meant to capture, and the SM's "detailed structural analysis" (Figs. S4–S5) supports it | yes, in I-1: the main text calls the films amorphous (p. 2), names no local-structure probe among its methods, and says the models "do not represent the exact amorphous structure" (p. 4), yet the title and abstract describe the films; the open SM is reflected in Medium confidence | none: re-rated on the rubric, the claim stands in no narrower form, and the conclusions ignore the stated limitation, so Critical holds | — |
| A-01 (Major) | EDXS over multiple regions confirms 52 at.% Al; the ordered model is not meant to give the film's absolute moment | yes, in I-2: besides the model comparison, 1.02 × 10^6 A/m needs 2.7–3.3 µB per Co/Fe atom at 48 at.% transition metal, above any Fe–Co alloy, so either the composition or the normalisation is off | none | — |
| B-09 (Major) | The strain series of Fig. 3(a) passes through both signs, which implies a return through zero | yes: the paper does not say whether one piece was bent both ways, and no flat-after-bent data are shown (p. 2 mentions separate pre-bent depositions) | none; "reversible tuning" is a stated conclusion (p. 6) that lacks evidence | — |
| B-10 (Major, Contradicted) | Ku was read from the hard-axis saturation field, and the paper calls the out-of-plane configuration the hard one; out-of-plane fields of 1–2 T give Ku ≈ 10^6 J/m³ | partly: the block noted the out-of-plane reading but treated it as excluded | verdict lowered (Contradicted → Unsupported) and severity lowered (Major → Minor) | pp. 2–3: out-of-plane SQUID loops show "higher saturation field and reduced remanence" (SM Fig. S8), and p. 3 names no axis for Ku, so the in-plane loops cannot contradict the values. The abstract (p. 1) and summary (p. 6) state only the easy-axis rotation and a positive λ, which rest on Figs. 2–3 (B-08, B-11), so every conclusion stands without Ku |
| B-12 (Major) | λ was extracted as described in SM S8, which may use a different Ku definition or modulus | yes: the slope has the wrong sign and does not reproduce 4.8 × 10^-6 under any unit choice | severity lowered (Major → Minor) | abstract (p. 1) and summary (p. 6) use only the sign of λ; the value appears only on p. 3 and in Fig. 4(c), and the comparison that uses it (B-13) is already Minor. The block itself says the conclusions rest on the sign |
| C-01 (Major) | The 22% drop is several times the ≈ 3–6.5% systematic errors of [C-008], and the trend is monotonic under tension | yes, in I-2: no replicate, no reference film, no same-piece cycle, and an implausible absolute Ms; separate depositions per strain are possible | none | — |
| C-02, C-04, F-01 (Major) | The paper's own Co2FeAl DFT shows the conventional trend in the site moments, and the band-width picture is textbook | yes, in I-4: this is acknowledged, but the cited sources do not support "commonly reported", and only one composition was measured | none | — |
| D-02 (Major) | The paper states that the models are not exact | yes: the conclusions then say the calculations "reveal" the origin (abstract, p. 6), so the exception to the stated-limitation rule applies | none | — |
| D-05, D-07, D-08 (Major) | Self-consistent DFT+U solutions are routinely reported without energy comparisons; U insensitivity was tested ("It is seen", p. 2) | yes, in I-5: the result is a sign flip at a magnetic instability, and no energies or U data are shown | none | — |
| D-06 (Major, Contradicted) | Table I lists only Co and Fe; Al and interstitial moments make up the Fig. 5(b) totals | yes: reconciling them needs +0.80 µB at 0% and down to −0.48 µB under tension on Al plus interstitial, against −0.1 µB for Al in Co2FeAl [C-007] (ranges corrected in §6) | none | — |
| D-12 (Major, Cannot Evaluate) | The PDOS in SM Fig. S9 shows it | yes: the SM is not available, hence Cannot Evaluate with Low confidence | none | — |
| E-01, E-02, E-03, F-02 (Major) | "Consistent with" claims qualitative agreement only, and the model is explicitly not exact | yes, in I-6: the abstract turns sign agreement into a causal "reveal … originates", and the sublattice picture is never measured in the films | none | — |
| F-03 (Major) | A demonstrated strain-switchable anisotropy on a flexible substrate is what "promising platform" means | partly, in I-7 | none: "strain-programmable" needs repeatable switching, which is not shown (B-09); borderline Minor, kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-10 was rated Contradicted/Major, but the hard axis is not stated, the paper calls out-of-plane the hard configuration (pp. 2–3), and no conclusion uses the Ku values | verdict changed to Unsupported, severity to Minor; Strongest reading and Summary rewritten | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-10 | yes (Contradicted → Unsupported; Major → Minor) |
| 2 | B-12 was rated Major, though the abstract and summary use only the sign of λ | severity changed to Minor | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-12 | no (severity only) |
| 3 | The D-06 residual Al + interstitial ranges were misstated (−0.11 to −0.48 under tension; −0.49 under compression) | corrected to −0.01 to −0.48 and −0.38 to −0.50 µB; the argument and the verdict are unchanged | 03_scrutiny/group_D.md | D-06 | no |
| 4 | ref_24/25/26 said C-02 was Unsupported | changed to Partially Supported, matching group_C and the synthesis | 04_references/ref_24.md, ref_25.md, ref_26.md | C-02 | no |
| 5 | Synthesis I-3 sat among the Major findings | moved to Section 4 as a Minor point with the reason; the Summary sentence, item 6 of Section 8 and Appendix A updated | 06_synthesis.md | B-10, B-12 | as in #1–2 |
| 6 | Group B summary counts | updated to 3 Unsupported, 1 Contradicted | 03_scrutiny/group_B.md | — | — |

Final sweep: after the corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and no remaining "I-3" entry under Major findings.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 and C-005 were read at abstract level and are confirmed only for the statements the review makes about those abstracts. Whether the full text of [24] supports the paper's citation remains open, as the review says.
