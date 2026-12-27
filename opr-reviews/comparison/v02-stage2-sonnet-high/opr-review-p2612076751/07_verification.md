# Verification log

Done in a fresh context: yes (a separate agent that had the skill files, the paper and files 00 to 06, but not the reasoning behind them)
Web access: yes (Crossref, arXiv and the APS abstract pages; the publisher hosts for Prog. Theor. Phys., the BIPM and Cambridge University Press were refused by the proxy)

The paper was re-read, and the figure pages behind the numbers below were rendered and read again (Figs. 1, 2, 3, 4, 5, S3, S4, S6). Every source behind a verdict was re-fetched and re-read in this phase, not taken from the earlier files.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hutt et al. (ref. [46]) | full text (arXiv v2) | error in the review's description | unsupported | The review said the source requires a "very small Drude weight" for linear sigma_1. It states a condition on the chemical potential (at the node, 2 mu below the window) and reports the small Drude weight as an observation for its own sample. Wording patched in D-05, ref_46 and the synthesis; D-05 verdict kept. Status corrected. |
| C-006 | Dhital et al. (ref. [43]) | full text (arXiv) | error in the review's description | unsupported | F-01 said both C-006 and C-007 tie reconstruction to a change of magnetic unit cell and come with more direct evidence. C-006 does neither: it raises the possibility for a large positive magnetoresistance in the field-polarized state and says it cannot validate it. F-01 patched (also B-11 and synthesis 3.2.1). Verdicts kept. Status corrected. |
| C-008 | Beck and Anderson (1987) | abstract (Crossref) | error | unsupported | B-08, B-09 and Topic 4 attributed to it, while it was record-only, the point that Hall data fix carrier species only if the conductivity tensor is fitted consistently. Its abstract describes the mobility-spectrum technique and says nothing of the kind. Re-worded as the reviewer's own judgement. Status corrected. |
| C-009 | Hikami, Larkin and Nagaoka (1980) | metadata | could not open | | The publisher host was refused. The title ("...Two Dimensional Random System") supports the one statement made (HLN is a 2D theory); B-04 also rests on the paper's own Fig. S2 and Eq. S1. Unverified. |
| C-010 | Dressel and Gruner (2002) | metadata | could not open | | Named only as a benchmark in Topic 6; no verdict depends on it. Unverified. |
| C-011 | JCGM 100:2008 | metadata | could not open | | Named only as a benchmark in Topic 5; no verdict depends on it. Unverified. |
| C-013 | HoPtSb, J. Alloys Compd. 829, 154467 | metadata | could not open | | Record confirmed in Crossref; not read. Only F-06 (Supported, Low confidence) mentions it, and F-06 rests on the Crossref search, which was repeated here (the only record for "DyPtSb" is the reviewed paper). Unverified. |
| C-014 | Crossref record of the reviewed paper (added in this phase) | metadata | could not open beyond the record | | Record matches the paper (title, 8 authors, Phys. Rev. B 114(15), 154412, 2026-09-14) and lists no update, correction or relation. The publisher page was refused, so notices there were not checked. Unverified beyond the record. |

Valid (8 sources): C-002, C-003, C-004, C-007 (full text, supports what the review says of it); C-005 and C-012 (abstract level, which is as far as the review's statements go; C-005's LuPtSb result and Bi-to-Sb detail remain unread); and C-001 and C-006 once corrected. C-002 was re-checked in detail: the T^2 law is for the Drude width, and Omega_p rises from 5.0 x 10^3 to 6.3 x 10^3 cm^-1 between 5 and 300 K (Fig. 3(a)), so omega_p^2 changes by a factor 1.6. C-003 ("The Drude weight exhibits a quadratic temperature dependence") and C-004 ("n(T) + p(T) ~ T^3", stated for T > T_F) agree with the review. C-007's quotation was checked against a non-layout text extraction because of the two-column layout.

Paper's reference list (Phase 1): `verify_citations.py` was re-run on `citations.json` (14 entries, 14 record matches). The Phase 1 table of 63 DOI records (61 matches, 2 form differences: [45] diacritic, [55] book-review record) agrees with the saved output.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 2.0 low, 1.7 high, 0.4 high (at.%) | same | 33.3 - 31.3; 35 - 33.3; 33.7 - 33.3 | yes |
| A-02 | defect level of about 3 x 10^-4 per formula unit at 10^18 cm^-3 | about 7 x 10^-5 | 10^18 / (4 / (6.6 x 10^-8 cm)^3 = 1.4 x 10^22 f.u. cm^-3) | no; corrected to "of order 10^-4" with the assumed lattice parameter stated |
| A-04 | C = 13.55; 1/chi(300 K) = 23.2 | same | 0.12505 x 10.41^2 = 13.55; (300 + 14)/13.55 = 23.2 | yes |
| A-04 | plotted line: 26.5 at 300 K, intercept 1.0, mu_eff 9.7 mu_B | 26.7-26.8, intercept 1.0-1.2, 9.7 | slope (26.7 - 1.0)/300 = 0.0857; C = 1/0.0857 = 11.7; mu_eff = sqrt(8 x 11.7) = 9.7 | yes (re-read from a 300 dpi render of Fig. 1(b)) |
| B-01 | factor 1.85 | 1.85 | 8.4 / 4.55 | yes |
| B-04 | alpha = -3.4 x 10^7 m^-1 (2 K); -1.1 x 10^7 (15 K) | -3.4 x 10^7; -1.0 x 10^7 | B_phi = hbar/(4 e L^2) = 0.0165 T (100 nm); bracket psi(1/2 + B_phi/B) - ln(B_phi/B) at 0.4 T = 1.42; e^2/(2 pi^2 hbar) = 1.23 x 10^-5 S; alpha = -600/(1.23 x 10^-5 x 1.42). At 15 K, L = 47 nm: B_phi = 0.0745 T, bracket 0.45 | yes (the 15 K value depends on the read L_phi) |
| B-06 | mu B = 1.8 at 4 T, 3.6 at 9 T for 4 x 10^3 cm^2 V^-1 s^-1 | 1.6 and 3.6 | 0.4 m^2 V^-1 s^-1 x 4 T = 1.6; x 9 T = 3.6 | no (1.8 was a slip); corrected |
| B-08 | n = 1.3 x 10^18 cm^-3 | same | 9 T / (1.602 x 10^-19 C x 4.2 x 10^-5 Ohm m) = 1.34 x 10^24 m^-3 | yes |
| B-09 | sigma(0) = 1.54 x 10^3 S/cm, rho = 0.65 mOhm cm | 1.536 x 10^3; 0.65 | 1.602 x 10^-19 x (1.3e18 x 691 + 1.16e18 x 3873 + 9.18e17 x 4571) = 1.602e-19 x 9.585e21 | yes |
| B-09 | factor 6.6 against 2.2-2.3 x 10^2 S/cm | 6.6-7.0 | 1536 / 232 (rho(2 K) = 4.3 mOhm cm) | yes |
| B-09 | rho_xx(9 T) = 4.0 mOhm cm, MR +520% | 4.08; +527% | sigma_xx(9 T) = 196 S/cm, sigma_xy(9 T) = 98 S/cm; rho_xx = 196/(196^2 + 98^2) = 4.08 mOhm cm | yes. New: sigma_xy(9 T) of 98 S/cm agrees with the plotted 103 (Fig. S3(a)), and rho_xx(9 T) is within 5% of the measured value, so the parameters fail at low field only; added to B-09 |
| B-09 / S3(f) | 297 S/cm predicted at 4 K | 297 | 1.602e-19 x (1.2e18 x 1200 + 7.5e16 x 5500) = 230.7 + 66.1 | yes |
| B-11 | factor about 12 in n_e | 12.2 | 9.18e17 / 7.5e16 | yes |
| D-02 | 26% at 295 K; 1.85 and 1.26; factor 3 | 26% (36% in the other ratio); 1.85; 1.26; 3.3 | (0.220 - 0.162)/0.220; 0.220/0.119; 0.162/0.129; 0.85/0.26 | yes |
| D-02 | Eq. 3 gives 135 S/cm | 135 | 1452^2/(60 x 260) = 2.108e6/15600 | yes (plotted 133) |
| D-02, D-07 | omega_p^2 changes 4% over 5-35 K; factor 0.70 to 295 K | 0.96; 0.70 | (176.5/180)^2; (150.5/180)^2 | yes |
| D-03 | 4.8; 8-9; 23 | 4.84; 7.7-9.3; 23.4 | 1452/300; 278/(300/sqrt(100) to 300/sqrt(70)); (1452/300)^2 | yes at 5-10 K. New: the ratio depends on temperature (GdPtBi's edge moves from about 25 to about 250 cm^-1 between 10 and 300 K, read from Fig. 2(b) of [46]); D-03 reworded |
| D-04 | sigma_1 about 0.02 x 10^3 near 600-1000 cm^-1 | about 0.045 x 10^3 | read from a 500 dpi render of the Fig. 4(b) inset | no; corrected (verdict unaffected: the trough is flat, with no linear rise) |
| D-05 (added) | 2 mu of a few hundred cm^-1 for 10^18 cm^-3 and v = 10^5 m/s | 330 cm^-1 | k_F = (3 pi^2 x 10^24 m^-3)^(1/3) = 3.1 x 10^8 m^-1; mu = hbar v k_F = 20 meV; 2 mu = 41 meV | illustrative only; stated as an inference |
| D-09 | 19500 cm^-1 = 2.4 eV; 18000 = 2.23 eV; 2000 = 0.25 eV | 2.42; 2.23; 0.248 | cm^-1 / 8065.5 | yes |
| E-01 | nine-fold | 9.3 | 0.25 / 0.027 | yes |

## 3. Quotations

All 51 claim texts were matched against `paper.txt` with `build_claims.py --paper`: 46 exact, 2 matched only with symbols ignored (A-07 "TN", B-07 "rho_xy(B)": subscripts), 3 not found (B-05 and D-01, split by a page break or a hyphen at a line end; D-08, "massless-Dirac" hyphenated across a line). All five were checked by hand and are verbatim. Locations were checked against the page markers of `paper.txt`: no mislocation found. Every other double-quoted string in files 01 to 06 (about 150) was matched mechanically against the paper and the six fetched preprints, with punctuation, ligatures and hyphenation ignored; the unmatched ones were checked by hand. Not verbatim, and fixed: F-07 ("Relatively small changes in polarization" lacked "magnetic"); the synthesis and Topic 5 put "Both components change sign near 4 T" in quotation marks, which is a paraphrase (now the abstract's words). Left as is: D-05's quotation from [46] drops "(nu)" and "[42]" inside an ellipsis-marked passage, and the "decreases slowly..." quotation from [52] spans a two-column hyphenation; both are faithful.

## 4. Consistency

The verdict, severity, confidence and tier of every claim agree between its scrutiny block, the Appendix A table of the synthesis and `claims.json` (built from the registry and the blocks with `build_claims.py --write`; compared again by script after the edits below). Counts: 29 Supported, 11 Partially Supported, 9 Unsupported, 2 Contradicted; severities 13 Minor and 9 Major; 11 headline claims. Found and fixed: F-05 and F-06 gave their basis as "reference: C-005" and "reference: C-013", which is not a valid form (now "C-005", "C-013"); the group D summary counts changed with D-02; the synthesis header said citation verification "none (Phase 7 not yet run)".

Checked and left: C-04 and C-05 carry the same quotation, judged for the four-fold and the two-fold component. C-05 is marked not headline. The rubric's headline rule (a headline claim that does not stand is Critical, or Major if a narrower form stands) would otherwise apply, so this was considered on the merits: the abstract sentence is the only place that makes the two-fold claim; Secs. IV and V draw on the four-fold sign change alone ("the sign reversal of the four-fold contribution around 4 T", p. 9); and the 4 T field scale comes from C_4 and the MR minimum. The abstract's conclusion therefore stands without it, and Minor (an abstract correction after which every conclusion stands) is kept. C-04 and C-05 are quoted from the same sentence, and their locations say which part each judges.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-06 (Major) | "Somewhat unexpected" is hedged; the text already explains positive MR at high T by multiband transport. | In part. The argument used mobilities that the review itself shows to be unreliable, and said an orbital MR of order unity follows from mu B alone (not so: a single carrier type gives none; size depends on compensation). | Reasoning corrected (see 6, items 1 and 2); verdict and severity kept: the finding, if right, narrows the headline F-01, which is Major by the rubric's test. |
| B-09 (Major) | A fit to sigma_xy alone is standard; the fit is excellent (Fig. S3(a)); a fixed-parameter model cannot be expected to hold across the antiferromagnetic crossover. | In part. | Added that the parameters do reproduce sigma_xy and rho_xx at 9 T and fail at low field; confidence lowered from High to Medium (an expert could dispute the zero-field check across T_N); verdict Unsupported and severity Major kept, because the paper reads these parameters as the Fermi surface of the AFM state (B-11, F-02). |
| B-11 (Major) | The two-band to three-band change is reported as "possible" reconstruction and "hypothesis". | Yes (Unsupported, blocked by B-09; sources C-006 and C-007 read). | none |
| D-02 (Major, headline) | The paper itself states that the minimum and temperature dependence are "more pronounced in the transport data, but the overall trend is reproduced" (p. 7); both curves share the 35 K minimum and agree within 11% at 5 K and 26% at 295 K; the Hall-vs-optics comparison is not something the abstract claims. | No: the review quantified the differences but did not say that the paper discloses them, and used the Hall-density trend (which comes from fits the review itself rates as unreliable) against the optics. | Verdict lowered from Partially Supported to Supported, severity from Major to none, confidence Medium kept. On the rubric's tests a limitation the paper states, and a gap that leaves every conclusion standing, is at most Minor; a headline claim that is Partially Supported would be Major by the headline rule, so the verdict had to move with the severity. The caveats stay in the block, in Topic 6 and as a Minor point in the synthesis. |
| D-05 (Major) | "Suggests" is hedged; the paper says the comparison "should not be overinterpreted" and that Dirac-like contributions "cannot be excluded"; Sec. V concludes only that DyPtSb "lies close to the boundary". | In part; the review overstated that the Fermi level "lies well away from any node". | Inference now hedged (mu is not estimated; at 10^18 cm^-3 and a plausible velocity, 2 mu lies inside the measured window). Verdict and severity kept: the sentence "lacks the three-fold band crossings" is a stated conclusion of Sec. III D that has to be narrowed to "no linear sigma_1 is seen", and the Pauli-blocking condition is not a limitation the paper states. |
| E-01 (Major, headline) | The body states the dependence on functional and lattice parameter; the MBJGGA result is the one the paper's calculation was run to give. | Yes (the review notes the body admits it and the abstract does not). | none |
| E-06 (Major) | "Can account for" is hedged; Sec. IV says a Fermi-surface description is "beyond the scope". | Yes (the review cites the same concession), and the Sec. V conclusions go on to use the link, so the stated-limitation cap does not apply. | none |
| F-01 (Major, headline) | The abstract says only "suggesting"; the coincidence of scales is real. | Yes (the review agrees on both). | Source description corrected (C-006, C-007). |
| F-02 (Major) | "Likely" is hedged. | Yes. | none |
| F-04 (Major, headline) | "Closely tied" is a summary of the whole paper. | Yes. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06: mu B written as 1.8 at 4 T (should be 1.6) | corrected | 03_scrutiny/group_B.md | B-06 | no |
| 2 | B-06: argued that mobilities of about 4 x 10^3 cm^2 V^-1 s^-1 imply an orbital MR of order unity, which depends on compensation and rests on parameters the review rates as unreliable (B-09) | argument rewritten (a growing orbital term is expected in a two-carrier system; its size is not known; the paper does not estimate it); summary line adjusted; synthesis 3.2.2 adjusted | group_B.md, 06_synthesis.md | B-06 | no |
| 3 | B-08, B-09, Topic 4: a statement attributed to C-008 (not opened) that its abstract does not make | re-worded as the reviewer's judgement; C-008 cited for the mobility-spectrum technique | group_B.md, 05_methods.md | B-08, B-09 | no |
| 4 | F-01: C-006 described as tying reconstruction to a magnetic-unit-cell change and as coming with more direct evidence | corrected to what C-006 and C-007 each say; B-11 and synthesis 3.2.1 worded to match | group_F.md, group_B.md, 06_synthesis.md | F-01, B-11, F-02 | no |
| 5 | D-05 and ref_46: C-001 said to require a very small Drude weight; Fermi level stated to lie "well away from any node" as fact | wording of the source's condition corrected; the node inference hedged and its basis shown (similar Hall density, larger Drude weight, no estimate of mu) | group_D.md, ref_46.md, 06_synthesis.md | D-05 | no |
| 6 | D-03: comparison with GdPtBi given at 5-10 K only, although the edge of GdPtBi moves strongly with temperature | temperature dependence added (similar near 300 K); verdict Partially Supported and Minor kept | group_D.md, ref_46.md | D-03 | no |
| 7 | D-04: sigma_1 trough read as 0.02 x 10^3 instead of 0.045 x 10^3 | corrected | group_D.md | D-04 | no |
| 8 | D-02: severity Major on a stated limitation, and a comparison that leans on the Hall fits rated unreliable in B-09 | defence pass (section 5): Partially Supported/Major to Supported/none; synthesis section 3.2.3 removed and the following two renumbered; Section 2, Section 4, Section 9 and Appendix A updated; group D summary and Topic 6 adjusted | group_D.md, 06_synthesis.md, 05_methods.md | D-02 | yes: Partially Supported to Supported; severity Major to none |
| 9 | B-09: High confidence did not allow for the AFM-crossover reply | high-field check added; confidence High to Medium | group_B.md, 06_synthesis.md | B-09 | confidence only |
| 10 | A-02: defect level of 3 x 10^-4 per formula unit | about 10^-4, with the assumed lattice parameter | group_A.md | A-02 | no |
| 11 | F-05, F-06: basis written "reference: C-0xx" | "C-005", "C-013" | group_F.md | F-05, F-06 | no |
| 12 | F-07 and Topic 5 / synthesis: quotation marks around non-verbatim words | made verbatim | group_F.md, 05_methods.md, 06_synthesis.md | F-07 | no |
| 13 | Synthesis header, Appendix B (statuses) and Appendix C (limits) described Phase 7 as not run and the sources as read/unread only | updated with the citation statuses (partial) and the benchmarks that stay unread; C-014 added | 06_synthesis.md | none | no |
| 14 | Topic 6 and the synthesis said the optical and Hall parameters disagree as if against the optics; Topic 6 "Effect on verdicts" said no verdict changed | worded to match items 8 and 9 | 05_methods.md | D-02 | no |

Final sweep: after the corrections, a search of every phase file for the phrases in the corrected statements ("very small Drude weight", "magnetic unit cell", "more direct evidence", "well away from any node", "1.8 at 4 T", "0.02 x 10", "record only" next to C-008, "reference: C-0") found no remaining use of a description marked as an error. C-009, C-010, C-011, C-013 and C-014 stay unverified and are marked so in the synthesis.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the statement that HLN is a two-dimensional theory in B-04, which the record title supports and the paper's own Fig. S2 does not need); C-010 and C-011 (named as benchmarks only; no verdict rests on them); C-013 (the remark that HoPtSb work exists, under F-06); C-014 (the absence of notices on the paper, beyond the Crossref record). C-005 and C-012 are confirmed at abstract level only. No Contradicted verdict and no Critical severity rests on an unverified source (there is no Critical; the two Contradicted verdicts, C-05 and D-09, rest on locations in the paper).

Other limits of this verification: the published (journal) versions of C-001 to C-004, C-006 and C-007 were not read, only the arXiv preprints; the references [53], [54] and [57]-[60] cited by the paper were not opened; figure values are read by eye from page renders at 110-500 dpi; and the verifier could not re-run any fit or calculation of the paper.
