# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, including this phase, ran in one agent (SKILL.md allows this). To compensate, every number was recomputed from Table I with a script rather than taken from the earlier phase files, every claim quotation was compared mechanically with a fresh text extraction of the PDF, and every outside source was re-checked with `scripts/verify_citations.py`.
Web access: yes
Resumed run: no (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Hamilton, Acta Cryst. 18, 502 (1965) | metadata | could not open | — | kept as an unverified pointer; no verdict rests on it; marked unverified in the synthesis |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). Each record re-checked with `verify_citations.py` on `citations.json` (10 of 10 records match). Each quotation in `citations.json` was copied from the text opened in this run (nature.com HTML for C-001, arXiv PDF for C-002, OpenAlex abstracts for C-003 to C-008, arXiv API abstract for C-009). C-004, C-005 and C-006 are cited only for what their abstracts do or do not contain; the deep-dive verdict for the paper's use of them is "Could not access".

## 2. Numbers

All bond lengths use Ru1 at (0,0,0) and O1 at (x,y,0) in Bbem; d1 = |(x a, y b)|, d2 = |((1/2−x) a, (1/2−y) b)|; uncertainties by Monte Carlo (20 000 draws) from the Table I standard uncertainties, coordinates treated as independent.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | RRR ≈ 25 | 205/8 ≈ 26 | values read from Fig. 2(d) | yes (paper's 25 within reading error) |
| B-05 | V(RT, quoted) ≈ 864.5 Å^3 | 864.55 | 5.50198 × 5.50763 × 28.53017 | yes |
| B-05 | V(SCX 250 K) = 868.70 Å^3 | 868.70 | 5.51341 × 5.51284 × 28.58078 | yes |
| B-05 | V(PND 1.5 K) = 865.20 Å^3 | 865.20 | 5.50056 × 5.50029 × 28.59735 | yes |
| B-05 | c differs by ~0.1%, (a+b)/2 by ~0.16% | 0.11%, 0.16% | (28.56 − 28.530)/28.56; (5.5135 − 5.5048)/5.51 with Fig. 6 values read at 300 K | yes |
| B-05 | b − a = +0.0057 Å (quoted); a − b = +0.0002 to +0.0006 Å (PND, SCX) | +0.00565; +0.00019 (PND 60 K), +0.00057 (SCX 250 K) | from text and Table I | yes |
| C-04 | V rise 60 → 1.5 K ≈ 0.2 Å^3, σ ≈ 0.02 | 865.20 − 865.00 = 0.20; σ ≈ 0.019 | Table I; relative errors added in quadrature | yes |
| C-06 | ΔV/V(SCX 250 → 90 K) = 32·10^-4 | 32.3·10^-4 | (868.70 − 865.89)/868.70 | yes |
| C-06 | ΔV/V from Fig. 6(e) ≈ 37–38·10^-4 | 38·10^-4 | (868.3 − 865.0)/868.3, values read from Fig. 6(e) | yes |
| C-08 | Ru2 elongation 1.033 (SCX 250 K) | 1.033 | mean apical (2.0091, 2.0382)/mean in-plane 1.9590 | yes |
| C-08, C-09 | Ru1 elongation 0.990, 0.9915(9), 0.9921(18), 0.9968(17) | 0.9901(10), 0.9915(9), 0.9921(18), 0.9968(17) | z(O3)·c / mean(d1, d2) | yes |
| C-09 | change 0.0047 ± 0.0025 (~1.9σ) | 0.0047 ± 0.0025 | 0.9968 − 0.9921; √(0.0018² + 0.0017²) | yes |
| C-10 | Ru1–O1 splitting: SCX 250 K −0.002(4), SCX 90 K −0.002(4), PND 60 K 0.048(11), PND 1.5 K 0.019(11) | −0.0024(43), −0.0015(43), 0.0477(111), 0.0186(114) | d1 − d2 | yes |
| C-10 | x + y of O1: 0.4997, 0.4998, 0.5062, 0.5024 | same | Table I | yes |
| C-10 | SCX 90 K vs PND 60 K differ by ~4σ | 0.049/0.012 = 4.1σ | √(0.0043² + 0.0111²) | yes |
| C-10 | 60 K vs 1.5 K enhancement ~1.8σ | 0.029/0.016 = 1.8σ | √(0.0111² + 0.0114²) | yes |
| C-10 | SCX coordinate uncertainties about three times smaller | 0.0011/0.0004 ≈ 2.7 | Table I | yes |
| C-07 | SCN coordinates imply ~1–2° on α | δ(x) = 0.007 on a displacement of ~0.05 (in fractional units) → ~14% of an ~11° angle ≈ 1.5° | order-of-magnitude estimate | yes |
| E-07 | Ru1 2.7σ, Ru2 1.4σ | 2.73σ, 1.39σ | (1.30 − 0.95)/√(0.10² + 0.08²); (0.83 − 0.68)/√(0.09² + 0.06²), PND values read from Fig. 12 | yes |
| E-09 | (0,0,4) magnetic intensity about half of (0,0,2) from Lorentz factor | 2θ(002) = 5.55°, 2θ(004) = 11.10° at 1.383 Å; sin 2θ ratio 0.192/0.097 ≈ 2 | Lorentz factor 1/sin 2θ | yes |
| E-09 | in-plane component ≲ 0.3–0.4 µB | 1.23 · sin 16° = 0.34 µB | from E-08 values | yes |
| E-10 | 0.98 µB/Ru; inner only 0.41 | 0.981; 0.41 | (1.23 · cos 16° + 2 × 0.88)/3; 1.23/3 | yes |

## 3. Quotations

All 47 claim texts in `02_claims_registry.md` were compared with a fresh `pdftotext` extraction of the PDF after removing whitespace and line-break hyphenation: 41 matched directly; the other 6 (A-04, A-05, B-05, C-05, C-06, D-05) were checked by hand and differ only by page or column breaks, a line-break hyphen inside "good-metal", the stacked fraction in "∆V/V(295K)", or the Ångström character's encoding. None was mislocated. Quotations of sources in `citations.json` and in the reference files were checked against the downloaded texts.

## 4. Consistency

Verdict, severity and confidence of every claim were compared across the scrutiny blocks, Appendix A of `06_synthesis.md` and `claims.json` (generated by script from the scrutiny files); no differences. Totals: 23 Supported, 12 Partially Supported, 8 Unsupported, 4 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-10 (Major) | X-rays are weakly sensitive to oxygen; PND is the reliable probe for O1 positions, so the SCX coordinates should not be weighed against PND. | yes, in C-10: the SCX refinement reports O1 uncertainties about three times smaller than PND, and the paper itself plots SCX angles beside PND in Fig. 7(a); the 35 K point is an independent problem. The verdict was already set at Partially Supported (not Contradicted) to credit the narrower PND statement. | none |
| E-09 (Major) | Rwp falls from 9.0% to 7.1% and the canting is 16(5)°, more than 3σ, so a canted moment is established. | yes, in E-09: that addresses canting vs none, not inner-only vs uniform (7.1 vs 7.8%), and the persistent (0,0,2) gain below T* undercuts the magnetic attribution. | none |
| E-09 (Major) | The structural correction from PND removes non-magnetic intensity changes. | yes, in E-09: the paper says structural changes do not change (0,0,2) significantly, so the gain below T* remains unexplained under Γ3. | none |
| F-01 (Major) | The abstract says "consistent picture", not proof. | yes, in F-01: the abstract also says elongations "determine" the anisotropies, and the consistency rests on C-09, C-10 and E-09. | none |
| F-08 (Major) | The tilted FM model of [61] is in spirit the authors' model, so the controversy is clarified. | yes, in F-08: then the paper narrows rather than settles the question relative to [61]; the narrower reading is what the verdict credits. | none |
| C-06 (Contradicted, Minor) | The ~12·10^-4 could be a different measure. | partly: Δc/c from 300 K to 1.5 K is ~13·10^-4, close to 12·10^-4, which suggests the number may refer to c, but the sentence is explicitly about volume decrease. Added to the C-06 consideration here; verdict stands. | none |
| B-05 (Contradicted, Minor) | The RT PXRD was taken on a different set-up from the low-T XRD. | yes, in B-05: the quoted values disagree with both the paper's PND and SCX data, not only with Fig. 6's XRD. Confidence kept Medium. | none |
| F-04 (Contradicted, Minor) | The authors may mean that the observed change is not continuous. | yes, in F-04: the sentence derives non-continuity from symmetry ("which implies"), which is the step contradicted. | none |
| F-05 (Contradicted, Minor) | "Crossover" may describe the gradual suppression on approaching T*. | yes, in F-05: the gradual approach is compatible with a continuous transition, but the change of magnetic space group still requires a transition. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-10 block said SCX coordinate uncertainties were "four times smaller"; recomputed ratio is ~2.7 | changed to "about three times smaller" | 03_scrutiny/group_C.md | C-10 | no |
| 2 | Two `claims.json` basis entries pointed to other claims as "paper: see claims …" | removed; the claim dependencies stay in the blocks | claims.json | F-01, F-06 | no |

Final sweep: no source was found in error, so no file uses one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Hamilton 1965), named in `01_checklist_and_references.md`, `05_methods.md` and the synthesis only as an example of a standard significance test; no verdict rests on it. In addition, the numbers the paper takes from [100] and [34] and the B-centred cell of [52] were not checked (abstracts only), as stated in Appendix C of the synthesis.
