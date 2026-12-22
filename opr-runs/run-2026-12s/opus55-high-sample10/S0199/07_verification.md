# Verification log

Done in a fresh context: yes. Phase 7 ran in a separate, fresh sub-agent context. That agent had the method files, the phase outputs, the paper and the fetched sources, but not the reasoning that produced phases 0–6.
Web access: yes. api.crossref.org, arxiv.org, nature.com and osti.gov were reachable. iucr.org and onlinelibrary.wiley.com are refused by the proxy.

Order of work: a first `citations.json` was written from every citation id in phases 1–6 (C-001 … C-011). Then `verify_citations.py` was run on it (13 records, all match) and `build_claims.py --paper … --write` (56 claims, 0 problems, 12 text-match warnings). Only after that were the sources and the paper read.

## 1. Sources

Two of the paper's references, [66] and [68], were deep-dived in Phase 4 but never given a citation id. They were added as C-012 and C-013: their records were found by a Crossref bibliographic search and matched by `verify_citations.py`, but their content was not opened. No source was found in error, and none was "could not open" beyond its record-only status.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | No source was misattributed, unsupported or nonexistent. |

Valid (opened and supporting): C-001, C-002, C-003 (3 sources).
- C-001 (Chen et al. 2025, the paper's [40]). The Crossref record carries the abstract, and the OSTI record 2484197 was checked. The recorded quotation ("The Mn3+ (S = 2) cations, further confirmed by DC magnetic susceptibility and X‐ray photoelectron spectroscopy, construct three geometrically frustrated sublattices") is verbatim. The abstract also contains "the first Mn‐based magnetoplumbite", "does not show any prominent λ‐anomaly" and the RbSb3Mn9O19 magnetic peaks at 3 K, so it supports every statement the review attaches to it (A-08, E-07, E-10, E-16, F-06). Major finding A-08 and Major claim E-08 cite it, so it was re-opened here. Access: abstract.
- C-002 (Mugiraneza & Hallas 2022). Both quotations are verbatim in the fetched full text (`src/mh.txt`): "As the temperature grows close to ∣θCW∣, the mean field treatment breaks down and deviations from the Curie–Weiss law are expected" and "In 3d magnets, one finds that the magnetic moment is very well approximated by the spin-only moment". They support E-01 and the E-02/A-08 spin-only comparison.
- C-003 (Sharma, Yadav & Mukherjee 2017). The quotation is verbatim in `src/er5pd2.txt`: "in between the values reported for noninteracting ideal superparamagnet (δTf ~ 0.27) and canonical SG system (δTf ~ 0.005) [4]". The same passage gives its own value as ~0.02, "near to that observed for compounds which show superspin glass behaviour". This supports the E-09 ranges, at second hand from Mydosh.

Record only, unverified (10 sources): C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013. Each record matches the reference as given (`verify_citations.py`: 13 matches, no notices). For C-001 and C-011 the reference text in `citations.json` was completed with the record's title. None was opened.

## 2. Numbers

Every review-derived number behind a Major finding or a Contradicted verdict was recomputed, plus five others (A-02, D-08, D-09, E-04, C-08), with a script in the scratch folder. Bond lengths were recomputed from the Table S2 coordinates with the P63/mmc operators.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-08 charge balance (Major, Contradicted) | +37 vs −38; v = 10/3 | +37; v = 10/3 | 1 + 3·3 + 9·3 = 37; O19 = −38; 1 + 27 + 3v = 38 → v = 10/3 | yes |
| A-08 refined site formulas | +36.4 to +35.6 | +36.43 (x = 3.33 %) … +35.57 (x = 25 %) | 1 + 3·(2 Sb1 + 1 Sb2/Mn4 + 2·occ(Mn2) + 6·occ(Mn3) + 1 Mn1); x = 25 %: 1 + 3·(2 + 1 + 1.714 + 5.808 + 1) = 35.57 | yes |
| A-08 / E-02 μeff (Major) | Mn3+ spin-only 4.90 μB; g ≈ 2.18; 4.66 μB at x = 25 % | 4.899; 2.18; 4.664 | 2√6 = 4.899; 5.34/√6 = 2.18; √(0.75·24 + 0.25·15) = √21.75 = 4.664 | yes |
| A-08 bond-valence sums (supporting; recalled R0, unverified) | Sb ≈ 5.3–5.5; Mn1, Mn2 ≈ 1.8–2.0; Mn3 ≈ 2.7 | Sb2 5.52, Sb1 5.35; Mn2 1.87; Mn1 1.96; Mn3 2.66 | b = 0.37. Sb2: 6·exp((1.942−1.973)/0.37). Sb1: 3·exp((1.942−1.930)/0.37) + 3·exp((1.942−2.048)/0.37). Mn2 (x = 0): 3·exp((1.790−2.061)/0.37) + exp((1.790−2.106)/0.37). Mn1 (x = 25 %): Mn1–O3 = √3·0.1941·a = 2.028 Å, Mn1–O5 = 0.101·c = 2.402 Å. Mn3 (x = 0, Mn3+ R0 1.760): 2·0.337 + 2·0.469 + 0.505 + 0.546 | yes |
| B-02, used in I-1 (Contradicted; behind C-06 Major) | maximum Cr-induced Mn3 deficit 0.002–0.019; observed about twice, 1.5–3σ at 5 of 6 | 0.002–0.0025 … 0.015–0.019; observed 0.008, 0.005, 0.015, 0.016, 0.025, 0.032 | deficit = (0.04–0.05)·f with f = 1.5x; excess/σ = 2.0, 0, 1.9–2.3, 1.5–2.0, 2.5–3.0, 1.9–2.4 | yes in the block. The synthesis said "at most 0.04–0.05 of that site's scattering", which is the deficit per unit Cr fraction, not the maximum; corrected (§6, #1) |
| C-03/C-04 geometry (Major, I-1) | Mn2 ±0.49 Å from Sb2 along c | 0.490 Å (x = 3.33 %), 0.487 (10 %), 0.502 (25 %) | z(Mn2)·c = 0.0205·23.898; 0.0204·23.865; 0.0211·23.783 | yes. The synthesis attributed it to C-03; the calculation is in the group C geometry note and C-04; label corrected (§6, #2) |
| C-08 Sb-only equivalent (Major) | f ≈ 0.86 for 26.7 % Mn | 0.864 | 51(1 − 0.267) + 25·0.267 = 44.06 = 51f → f = 0.864 (with ions, 48/22 e: 0.855) | yes |
| D-06 (Major, Contradicted) | Mn3+ 0.645 > Cr3+ 0.615 Å; 7.3–26.7 % Mn on Sb2 | as stated in the paper | p. 8 radii; Table S2 Mn4 occupancies 0.073(7) … 0.267(16) | yes |
| D-03 (behind I-4) | −0.6, −0.18, +0.08 Δo | −0.6, −0.178, +0.082 | Oh: −1.2 − (−0.6). Td: −0.8·(4/9) − (−0.4·4/9) = −0.356 + 0.178. TBP: −0.626 − (2·(−0.272) + 2·(−0.082)) = −0.626 + 0.708 | yes |
| E-09 (Major) | ΔTf ≈ 0.4 K; δTf ≈ 0.016 (0.008–0.024) | ΔTf 0.4–0.5 K; δTf 0.016–0.018 | Fig. 4e (`img/fig4e.png`) re-read at 32.5 px/K: the arrow runs 12.15 → 12.6 K. δTf = 0.4/(12.4·log10(9984/100) = 1.999) = 0.016; 0.2/24.8 = 0.008; 0.6/24.8 = 0.024 | yes |
| E-08 (Major) | χ′ falls 20–35 % with frequency in all three (synthesis); ≈20–30 % for x = 10 %, 16.7 % (block) | x = 10 %: 19–27 %; 16.7 %: 24–31 %; 25 %: 28–46 % | Fig. S4 re-rendered at 300 dpi (`/root/opr-work/S0199-opus55-high/p7/s4crop.png`), 100 vs 9984 Hz at 2 K, the 12 K peak and 30 K. For example, x = 10 % peak 0.385 → 0.31; x = 25 % at 30 K 0.205 → 0.11 | the block agrees. The synthesis range understated x = 25 %; corrected (§6, #3) |
| D-09 / I-4 | R² 0.977; 0.925; 0.68–0.90 | 0.977; 0.925; 0.904 and 0.675 | Pearson r² of Table 2 vacancy vs Δθ; with 9.6 % at x = 6.67 %; and both without x = 0 | yes |
| E-15/E-17 (Major) | x = 25 % ΔSmag 4.05 within 3.4–6.9 J/mol/K | — | Values as read from Fig. 5c in E-12 (4.7, 3.6, 3.4, 5.35, 5.0, 6.9, 4.05). No review-derived arithmetic; not re-read, since the finding does not depend on the exact values | — |
| A-02 (random) | Δa/a ≈ −0.45 % | −0.46 % (PXRD), −0.42 % (SCXRD) | (6.039 − 6.067)/6.067; (6.0313 − 6.0570)/6.0570 | yes |
| D-08 (random) | 97.9 %, 99.6 % | 97.86 %, 99.62 % | 2.061/2.106; 2.076/2.084; Mn2–O1 recomputed 2.0759 Å at x = 25 % | yes |
| E-04 (random) | 3.3 mÅ step, ≈1σ | 3.3 mÅ; σ 3.6 and 1.8 mÅ | (1 − 3·0.1663)·a: 0.5011·6.0401 = 3.0267, 0.5011·6.0336 = 3.0234; σ = 3a·σ(x) | yes |
| C-09 (Contradicted) | 6x vs 9x Cr per f.u. | 6x vs 9x | (Mn1−xCrx)6 vs (Mn1−xCrx)9 | yes |

Fig. 2a was also re-viewed (`img/fig2a.png`), because C-02 and C-03 (Major) rest on reading it. The Cr trace runs between ≈1.3 and ≈2.6 at.%, with no resolved double peaks at the Kag lines. This agrees with the blocks.

## 3. Quotations

All 56 claim texts were matched mechanically against `paper.txt` by `build_claims.py`: 44 exact, 10 by words only, 2 not found.
- The two not found were checked by hand. Both are verbatim; a hyphen at a line break defeated the match.
  - D-08: "ideal-\ntetrahedron" (p. 10).
  - F-03 (Major): "well-\ndefined" (abstract).
- The ten matched by words only differ through dropped symbols (Δ, χ, λ, θ) and quotation marks. E-15 (Major) was checked by hand: verbatim at p. 13 ("the possible reason why ΔSmag/mol(Mn+Cr) drops dramatically…"), with the Δ dropped by extraction and the ellipsis standing for "for KSb3(Mn0.75Cr0.25)9O19,". The other nine (C-05, D-02, D-09, E-02, E-07, E-10, E-12, E-14, F-06) belong to no Major finding and were not hand-checked.

Short quotations from the paper in `06_synthesis.md` were also matched. Three were not verbatim and were corrected (§6, #4):
- "distortion destabilizes Mn3+ … promoting the vacancy" (I-4) is now the full text, "the increasing distortion of the Mn2@O4 tetrahedron destabilizes Mn3+ at this site, thereby promoting the Mn2-site vacancy formation".
- "Size alone cannot explain" (F-04) is now "cannot be explained by ionic size alone".
- "at Sb2" (C-04) was unquoted.

The other quotations match, allowing for case.

## 4. Consistency

Before any change, `build_claims.py` reported 0 problems. Appendix A of the synthesis agreed with `claims.json` for every claim (tier, verdict, severity, confidence). There were 18 Major claims, each in exactly one issue heading (I-1 to I-6). After the one severity change (A-05), the block, Appendix A, the I-2 heading and section 4 were updated, and `claims.json` was rebuilt. It now has 17 Major, 24 Minor, 1 Cosmetic and 14 none, with 0 problems. Appendix B is updated to match `citations.json` (C-012 and C-013 added; status line made final). The tier legend was corrected from "significant" to the rubric's "substantial".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The lattice contraction is systematic with x (p. 5, Fig. 1b), so Cr follows the loading; Cr2O3 is involatile | Partly: A-02 shows the contraction is about the size full incorporation gives, but this was not weighed against A-05 | severity lowered (Major → Minor) | p. 5 and Fig. 1b, Table S1: a falls monotonically with nominal x in PXRD and SCXRD. Cr content therefore rises with loading, and every trend conclusion stands with x read as nominal. The per-Cr quantities (Fig. 2c formula, μeff dilution, entropy per ion) are already Minor findings (C-09, E-02, E-13) |
| A-08 | XPS shows single-component Mn 2p and Sb lines; the parent paper also assigns Mn3+ | yes, in the block and I-2: no single Sb valence balances KSb3Mn9O19 with Mn3+ (arithmetic, recomputed); μeff exceeds spin-only; XPS lacks diagnostics | none | — |
| C-02 | p. 7 already concedes the STEM-EDS "cannot provide definitive conclusion … due to the data noise" | yes, in C-06: the abstract states the preference without that caveat, so the rule on stated limitations does not cap it at Minor; Fig. 2a re-viewed, no resolved Cr double peaks | none | — |
| C-03 | No Cr peak at the PH lines, consistent with no Cr on Mn2 | yes, in the block: no Cr peak is resolved anywhere, and a random share at Mn2 would be ≈0.3 points, below the trace's noise | none | — |
| C-06 | Crystal-field theory, STEM-EDS and the small Mn3 deficit all point to Mn3 | yes, in the block and I-1: the narrower statement (compatible with Cr on Mn3, expected from crystal-field theory) is given; the deficit exceeds what Cr can produce (recomputed) | none | — |
| C-07 | A 7–14 % Mn2 deficit is far beyond what Cr can cause, so vacancies are the simplest reading | yes, in the block, which concedes it; the uncompensated charge (up to −0.86 e per f.u.) and the unmeasured Mn content remain, so the headline stands only as "an Mn2 deficit interpreted as vacancies" | none | — |
| C-08 | Mn/Sb disorder on Sb2 was already reported for the parent [40] | yes, in B-05 and the block: the vacancy alternative is untested, and the valence label conflicts with A-08 | none | — |
| D-06 | The claim is hedged ("plausible to believe"); Sb2–O1 sits at the lower end of the Cr3+–O range | yes, in the block: the paper's own radii (p. 8) make Mn3+ larger than Cr3+, yet p. 9 and Fig. 2b place Mn3+ on Sb2, which a size restriction that excludes Cr3+ would forbid. The paper itself notes Sb2 "can be occupied by Mn3+" (p. 9) without reconciling this | none | — |
| D-10 | Worded as "suggests" | yes, in D-11: the abstract and p. 13 then list strain among the factors that govern selectivity | none | — |
| D-11 | Worded as "suggests" in the abstract | yes, in the block: p. 13 calls the factors "the most crucial factors controlling the cation distribution", and the bonding factor conflicts with D-06 | none | — |
| E-08 | "Frequency-dependent behavior" means a peak shift; the χ′ amplitude drop also appears in the paramagnetic range and at x = 25 %, so it is instrumental | yes, in the block: Fig. S4 shows no resolved shift for x = 25 % either, where Fig. 4e shows one, so S4 cannot show that a ≈0.4 K shift is absent at lower x. Re-reading S4 confirms this | none | — |
| E-09 | A peak shift with frequency is a standard spin-glass signature, as in refs. [69]–[71] | yes, in the block: δTf ≈ 0.016 is consistent with glassy dynamics but unquantified in the paper, and specificity to x = 25 % and the spin- versus cluster-glass character are not shown (Fig. 4e re-read) | none | — |
| E-15 | Worded as a "possible reason" | yes, in E-17: the abstract turns it into "supported by heat capacity measurements" | none | — |
| E-17 | Heat capacity shows no long-range order, consistent with a glass | yes, in the block: no order is not a glass signature, and the entropy drop is within the series' scatter | none | — |
| F-01 | The conclusion is worded modestly: "Possible mechanisms … were proposed" (p. 13) | yes, in the block: the abstract says "establish … in M-type hexaferrites" | none | — |
| F-02 | Mn2 and Sb2 occupancies co-vary with Cr content | yes, in the block: co-variation is credited, but causation ("induce") is not shown | none | — |
| F-03 | A forward-looking framing sentence | yes, in the block: no control or predictive rule is demonstrated, yet the abstract says "establishes" | none | — |
| F-05 | p. 13 also says the mechanisms are "proposed" | yes, in the block and D-11: the same conclusion paragraph calls them "mechanistic evidence", which the analysis does not provide | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-1 said the maximum Cr-induced Mn3 deficit was "0.04–0.05 of that site's scattering" and that observed deficits were twice that. 0.04–0.05 is the deficit per unit Cr fraction; the maximum is 0.002–0.019 | Restated with the correct maximum and the observed 0.005–0.032 | 06_synthesis.md | B-02, C-06 | no |
| 2 | The ±0.49 Å Mn2–Sb2 calculation was labelled "(C-03)" | Relabelled "(group C geometry; C-04)" | 06_synthesis.md | C-03, C-04 | no |
| 3 | The χ′ amplitude drop in Fig. S4 was given as 20–35 % for all three compositions | ≈20–30 % at x = 10 % and 16.7 %, more at x = 25 % | 06_synthesis.md | E-08 | no |
| 4 | Three quotations from the paper in the synthesis were not verbatim | Replaced with the verbatim text, or unquoted | 06_synthesis.md | D-10, F-04, C-04 | no |
| 5 | A-05 severity Major, re-rated in the defence pass | Minor, with a severity note in the block; removed from the I-2 heading (I-2 retitled), listed in section 4, Appendix A updated | 03_scrutiny/group_A.md, 06_synthesis.md, claims.json | A-05 | no (severity only) |
| 6 | Refs. [66] and [68] had deep-dives but no citation id or record check | Records found by Crossref search and verified; entered as C-012, C-013 (unverified, metadata); deep-dive files, section 6 and Appendices B and C updated; D-05 block wording updated | 04_references/ref_66.md, ref_68.md, 03_scrutiny/group_D.md, 06_synthesis.md, citations.json | D-05 | no |
| 7 | Tier legend in Appendix A said "significant" | "substantial", the rubric's name | 06_synthesis.md | — | no |
| 8 | Appendix B was labelled "as expected before Phase 7" | Marked as the status after Phase 7 | 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so no source needed removing. A search of every phase file for "C-0" found only the ids C-001 … C-013 in `citations.json`.

## 7. Outcome

Citation verification: partial.

Sources still unverified, and the statements that rest on them:
- C-004 (Shannon & Prewitt 1970, the paper's [65]): the six-coordinate radii in D-01. D-01 is Supported with Medium confidence.
- C-005 (Brese & O'Keeffe 1991): the recalled R0 values behind the A-08 bond-valence sums. These are supporting only; the Contradicted verdict rests on the charge-balance arithmetic and Fig. 4b.
- C-006, C-007 (Dunitz & Orgel 1957; McClure 1957): the octahedral-site-preference context for C-06, D-03 and D-11.
- C-008 (Kothleitner et al. 2014): the standard for quantitative atomic-column EDS (C-02, Topic 2).
- C-009 (Biesinger et al. 2011): the XPS diagnostics standard (A-08, Topic 4).
- C-010 (Shannon 1976): the note in ref_65 and section 6.
- C-011, C-012, C-013 (the paper's [67], [66], [68]): the Cr3+–O range in D-05, which is Cannot Evaluate as a result.

No Contradicted verdict and no Critical severity rests on an unverified source.
