# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes (arxiv.org, export.arxiv.org, api.crossref.org, api.openalex.org; publisher sites blocked by the environment's network policy)

## 1. Sources

Every outside source cited in phases 1–6 has an entry in `citations.json` (C-001 … C-009; a search of all phase files for citation ids, "doi:", "arXiv:" and author names found no other outside source used as evidence; references of the paper named only by their record titles, such as [30], [34], [40], [44], [49], [50], [57], [58], are described as "not opened" and carry no verdict). The record lookup (`verify_citations.py`) matched 8 of 9; C-005 mismatched on year only, because its arXiv preprint is dated 2015 and the journal article 2016. Its identifier was changed to the journal DOI (doi:10.1063/1.4954969), which matched on Crossref; C-003's journal DOI (10.1103/PhysRevB.92.115202) was also confirmed on Crossref.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Li & Yang, Physica E 145, 115521 (2023) [paper ref. 56] | metadata | could not open | — | Keep as unverified. No verdict rests on what it says: D-05 is judged against C-003, read in full. OpenAlex holds no abstract (rechecked in Phase 7); publisher and SSRN pages blocked. |
| C-009 | Goldsmid & Sharp, J. Electron. Mater. 28, 869 (1999) | metadata | could not open | — | Keep as unverified. Used only as a cross-check in B-09 (Minor), whose Contradicted verdict rests on C-002 and C-003 and on Fig. 3; OpenAlex holds no abstract. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources). C-003 and C-005 were opened in full (local copies of the arXiv full texts): the MFP quotation ("1 to 30 nm", "~ 5 nm"), the 40–60 % anisotropy, the hole masses 1.35/0.21/0.36 m₀, the 1.05 eV gap and the Fig. 3b values (0.9, 2.35, 1.65; single crystal ≈ 1.72; polycrystal ≈ 1.23 W m⁻¹ K⁻¹) and the Fig. 4b accumulation were all found as stated. For C-001, C-002, C-004, C-006 and C-008 each recorded quotation was found verbatim in the OpenAlex abstract, and each supports the specific statement the review attaches to it (C-001: "hole-doped" SnS crystals, PF ~30 at 300 K; C-004: enhancement only for L < Λ; C-006 is used only to say what its abstract does and does not contain).

## 2. Numbers

Values from Figs. 5, 7 and 8 were re-read on the 300 dpi crops and the embedded images and agree with `00_extraction.md` within the stated reading uncertainty. Fig. 6(a) and (c) were re-read for A-06: in (c) the 300, 400 and 500 K data lie within about 0.02–0.03 of each other, as stated. Script: `/root/opr-work/S0021-opus-high/phase7/recompute2.py`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, D-08, I-1 | 82 vs 813 nm: PF −32 %, κ −28 % (300 K); −34 %, −29 % (600 K) | −32.5 %, −27.6 %; −34.3 %, −28.6 % | 23.3/34.5, 2.1/2.9; 13.8/21.0, 1.0/1.4 | yes |
| E-01 | 82 nm lowest ZT at 300, 350, 450, 500 K | yes; also below 813 nm at every T (by 8–33 %); 199 nm highest at 350–450 K, 1–7 % above 813 nm | Fig. 8 values | yes; detail added (correction 3) |
| B-04, E-04, I-2, ref_18 | Λ = 3.7–9.6 nm; films 8–200 × Λ | 3.70 nm (1.35 m₀), 7.17 nm (0.36 m₀), 9.39 nm (0.21 m₀); 9.62 nm only for 0.20 m₀, not a C-003 mass; 82/9.39 = 8.7, 813/3.70 = 220 | Λ = h/√(2π m* k_B T), T = 300 K | no, small: corrected to 3.7–9.4 nm, about 9–220 × (correction 1) |
| B-02, C-02, I-3 | p_crystal/p_film ≈ 3.5, μ ratio ≈ 1.7 (616 nm), ≈ 0.9 (82 nm) | 3.50, 1.70; 82 nm: 1.92, 0.92. Full single parabolic band with Fermi–Dirac integrals (acoustic scattering): 3.76, 1.83; 2.01, 0.96 | exp(ΔS/(k_B/e)), k_B/e = 86.17 μV/K; μ ratio = (σ_f/σ_c)(p_c/p_f) | yes for 616 nm; the synthesis and Topic 5 applied "~3.5×" to all films, where 82 nm gives ≈ 1.9× (correction 4) |
| B-07, I-3 | fixed-p rise ≈ 90 μV/K, 300→600 K | 89.6 μV/K; observed 616 nm +88, 813 nm +88 | (3/2)(k_B/e) ln 2 | yes |
| D-11, I-4 | ZT(616 nm, 550 K) = 1.02; 1.5× crystal | 1.01 (from S = 392, σ = 18 × 10³, κ = 1.5); crystal 19 × 10⁻⁴ × 550/1.575 = 0.66; ratio 1.53 | S²σT/κ | yes |
| D-11, E-03, I-4 | in-plane κ 1.5–2.5 × cross-plane → ZT 0.67–0.40 | "40–60 % lower" gives a ratio of 1/0.6–1/0.4 = 1.67–2.5 → ZT 0.61–0.41 | 1.015/1.67, 1.015/2.5 | no, small: corrected (correction 2); conclusion strengthened (below the crystal's 0.67) |
| D-11, I-4 | ZT uncertainty ≈ ±15 % | 15.0 % | √(10² + (2×5)² + 5²) | yes |
| E-03 | 82 nm within 2–16 % of crystal; 616/813 nm 20–55 % above at 450–600 K; 199 nm 4–33 % | 82 nm: +2.5 % (500 K) to +16 % (600 K), +15 % at 400 K (not listed, inside the range); 616/813: +26 to +54 %; 199 nm: +4 to +33 % | crystal ZT linearly interpolated at film temperatures | yes |
| D-02 | films 12–36 % below crystal κ at 300 K | 12 %, 36 % | 2.9/3.3, 2.1/3.3 | yes |
| D-04 | κ(300)/κ(600): 82 nm 2.1, 813 nm 2.1, crystal 2.5 | 2.10, 2.07, 2.54 | Fig. 7 | yes |
| A-06 | κ change 30–43 % where curves overlap | 616 nm 300→500 K −43 %; 82 nm 300→400 K −29 %, 300→500 K −38 % | Fig. 7 | yes (29 % rounds to 30) |
| B-09 (Contradicted) | n_i(550 K, 1.1 eV) ≈ 6 × 10¹⁴ cm⁻³; E_g ≈ 0.36 eV from 2eS_maxT_max | 5.5 × 10¹⁴; 0.361 eV | 6 × 10¹⁹ exp(−1.1/0.0948); 2 × 361 μV × 500 K | yes |
| Random: D-01 | κ_e 0.15 (300 K), 0.13 (600 K, 82 nm) | 0.148, 0.134 | Lσ T, L = 1.49 × 10⁻⁸ | yes |
| Random: D-10 | κ-driven part of ZT rise 8–26 % | 8–25 % | [ZT(600)/ZT(300)]/2 per film | yes |
| Random: D-13 | ZT recomputed from PF/κ matches Fig. 8 | 616 nm 300 K 0.37; 82 nm 600 K 0.83; from S, σ, κ: 82 nm 0.33, 813 nm 0.36 at 300 K | PF T/κ | yes |
| Random: A-04 | d_p ≈ 160–270 nm (10 MHz), 290–500 nm (3 MHz) | 160–276, 291–505 nm with the stated C = 1.25 × 10⁶ J m⁻³ K⁻¹; with Dulong–Petit C ≈ 1.68 × 10⁶, 138–234 and 251–428 nm | √(κ/(Cπf)) | yes for the stated inputs; conclusion the same for either C |
| Random: C-04 / extraction | PF(616 nm, 300 K) from S, σ = 33.9 vs plotted 34.6 | 33.9 | (318 μV/K)² × 33.5 × 10³ | yes, within reading |

## 3. Quotations

All 52 claim texts were matched mechanically against the paper text by `build_claims.py`: 52 exact. A further 81 quoted strings in the scrutiny blocks, the methods file and the synthesis were matched against the paper and the source texts after normalising punctuation; every miss was checked by hand and was either an artefact of pairing quotation marks across passages, a page-number break inside a source quotation (C-003 "heat is mainly carried …"), a subscript ("w 0" in C-005) or a review label in quotation marks ("lower than bulk" in D-02 Alternatives). No quotation was found to be non-verbatim or mislocated.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Before the corrections, the Appendix A table of the synthesis agreed with `claims.json` on tier, verdict, severity and confidence for all 52 claims. After lowering A-05 to Minor, the block, the Appendix A table and `claims.json` (rebuilt) agree again. The registry carries no severities.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical, Contradicted) | "Low-dimensionalization" means making nanofilms rather than bulk; every film beats the crystal (Fig. 8), and the 199 nm film has the highest ZT at 350–450 K. | partly: the external-benchmark confound is answered (B-02, D-13); the 199 nm point was not | answered with evidence: 199 nm leads 813 nm by only 1–7 %, within ±15 %, while 82 nm is below 813 nm at every T by 8–33 % | — |
| E-04 (Critical, Contradicted) | Confinement may act at the grain scale (grains of tens of nm in the thin films, Fig. 1a–b), not across the film thickness. | yes, in B-04 (no feature below the grain size) and E-04 (trend) | none: even 20–50 nm grains are several times Λ (3.7–9.4 nm), and the finest-grained film has the lowest S, PF and ZT | — |
| E-05 (Critical, Unsupported) | Filtering is a standard explanation for nanostructured films; higher S than bulk is its usual signature. | yes, in B-02, B-03 (lower p explains the S; S lowest in the film with most boundaries) | none | — |
| A-03 (Major) | EDS shows Sn and S; the transport values are typical of SnS. | yes (Alternatives: off-stoichiometric films give similar values) | none | — |
| A-05 (Major → Minor) | The measured σ itself shows that no Al layer or conducting substrate shunted the films. | no (the Al shunt was left open as an alternative) | severity lowered | Fig. 4 (p. 9): σ = 31–35 × 10³ S/m for all four films at 300 K. A 100 nm Al layer would raise the apparent σ about a thousandfold, and a conducting substrate would make σ scale as 1/thickness; neither is seen, so the remaining gap is an undocumented geometry and a missing uncertainty, and every conclusion stands as written. |
| A-06 (Major) | The fits in Fig. 6 are excellent, and error bars of ±10 % are shown in Fig. 7. | yes (a good fit does not fix κ; overlapping curves at very different κ) | none | — |
| B-02 (Major) | The comparison with [32] is true as plotted; "undoped" is only a label. | yes: the label matters because it is the benchmark for every headline comparison | none | — |
| B-03 (Major) | as E-05 | yes | none | — |
| B-04 (Major, Contradicted) | as E-04 | yes | none | — |
| B-07 (Major) | The rise in S with T is consistent with filtering. | yes: the boundary-free crystal rises too, and the thick films match the fixed-p estimate | none | — |
| C-02 (Major) | Thin polycrystalline films normally have lower mobility than crystals. | yes: the S and σ data favour lower p under stated assumptions, and the verdict is Unsupported, not Contradicted | none | — |
| C-09 (Major) | The thick films' PF exceeds the crystal's, which shows the trade-off was beaten. | yes: higher S with lower σ is movement along the trade-off | none | — |
| D-02 (Major) | κ is below the plotted bulk curve at 300–450 K. | yes: the narrower form is stated | none | — |
| D-04 (Major) | The claim concerns grain boundaries ("due to the polycrystalline nature"), not film surfaces, and the thin films have tens-of-nm grains. | no: the magnitude argument used film boundaries only | answered with evidence: on C-003's spectrum grain boundaries of tens of nm could remove 10–25 %, but the 82 nm film's deficit is the same at 300 and 600 K (28 %, 29 %), whereas boundary scattering should matter less at high T; Unsupported and Major stand | — |
| D-05 (Major, Contradicted) | [56] reports these MFPs; calculated spectra differ between methods. | yes: an order-of-magnitude difference would be unusual; [56] could not be read; confidence Medium | none | — |
| D-06 (Major) | as D-05 | yes | none | — |
| D-08 (Major, Contradicted) | "Not compromised" could mean relative to bulk. | yes: the sentence speaks of "thickness modulation"; the thickness series decides it (Figs. 5, 7) | none | — |
| D-11 (Major) | The arithmetic is right and the crystal was measured the same way. | yes: the arithmetic is confirmed; the direction of the crystal data is not stated | none | — |
| D-13 (Major) | Polycrystalline films might be nearly isotropic. | yes: texture unknown, morphology columnar (A-03) | none | — |
| E-03 (Major) | All four films lie above the crystal curve in Fig. 8. | yes: the 82 nm film is within 2–16 %, inside ±15 % | none | — |
| E-06 (Major) | Lower κ in all films below 450 K shows enhanced phonon scattering. | yes: the narrower form is stated | none | — |
| E-07 (Major) | as E-01 | yes | none | — |

Re-rating on the rubric's tests alone left E-01, E-04 and E-05 at Critical (headline claims that do not stand in any narrower form that keeps the dimensional attribution; each has a basis in the paper) and the other Majors at Major, except A-05.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Upper de Broglie wavelength 9.6 nm used m* = 0.20 m₀, not the C-003 mass 0.21 m₀; the ratio range "8–200" understated the maximum (220) | 3.7–9.4 nm; about 9–220 × (82 nm film 9–22 ×) | group_B.md, group_E.md, 06_synthesis.md (Summary, I-2), 05_methods.md (Topic 6), 04_references/ref_18.md | B-04, E-04 | no |
| 2 | "Cross-plane 40–60 % below in-plane" gives in-plane/cross-plane 1.67–2.5, not 1.5–2.5 | 1.7–2.5 ×; ZT at 550 K 0.61–0.41, below the crystal's 0.67 | group_D.md (D-11), group_E.md (E-03), 06_synthesis.md (I-4) | D-11, E-03 | no |
| 3 | E-01 did not address the 199 nm film's lead at 350–450 K, and understated that 82 nm is below 813 nm at every T | Added both, with the ±15 % comparison | group_E.md, 06_synthesis.md (I-1) | E-01 | no |
| 4 | "~3.5× lower hole concentration" applied to all films; 82 nm gives ≈ 1.9× | "2–3.5× (≈ 3.5× for 616 nm, ≈ 1.9× for 82 nm)" | 06_synthesis.md (I-3), 05_methods.md (Topic 5) | B-02, C-02 (wording only) | no |
| 5 | A-05 left an Al or substrate shunt open, although the paper's σ excludes both | Shunt excluded with evidence; severity Major → Minor; summary revised; I-6 heading and text, Appendix A and the Minor list updated | group_A.md, 06_synthesis.md, 05_methods.md (Topic 2) | A-05 | severity only |
| 6 | D-13 said S and σ were measured either on other films or on Al-coated ones | The σ data exclude Al-coated films; S and σ came from uncoated films or before Al deposition | group_D.md | D-13 | no |
| 7 | D-04's magnitude argument treated only film surfaces, while the claim names grain boundaries | Added a grain-boundary estimate and the temperature test that still runs against it; summary revised; I-5 updated | group_D.md, 06_synthesis.md (I-5) | D-04, E-06 | no |
| 8 | C-005 identifier (arXiv) gave a year mismatch with the 2016 journal reference | Identifier set to doi:10.1063/1.4954969 (confirmed on Crossref); arXiv URL kept | citations.json | A-04, A-06, D-13 | no |

`claims.json` was rebuilt with `build_claims.py --write` after the block edits (52 exact claim texts; 0 problems).

Final sweep: no source was found to be in error, so none needed removing. A search of every phase file found C-007 and C-009 used only as marked unverified (D-05 Literature, B-09 Internal evidence, Appendices B and C).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-007 (Li & Yang 2023, paper ref. [56]): what the paper cites it for (SnS phonon MFPs of 50–150 nm) is not known from the source. D-05's Contradicted verdict rests on C-003, which was read in full, not on C-007.
- C-009 (Goldsmid & Sharp 1999): the 2eS_maxT_max band-gap estimate in B-09, a cross-check only; B-09's verdict rests on C-002, C-003 and Fig. 3.
