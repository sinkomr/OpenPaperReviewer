# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the local source copies, but not the reasoning that produced them)
Web access: yes

## 1. Sources

Twenty outside sources are cited across phases 1 to 6. Fourteen already had ids (C-001 to C-014). Six had been described from their bibliographic records but had no entry, and were added in this phase (C-015 to C-020). `verify_citations.py` was run on `citations.json`. All 20 records match on first author, year and title. Two titles carry MathML (C-006, C-018) and were compared by hand. Two lookups hit Crossref rate limits (HTTP 429) and matched on retry. No notices were found. Every recorded quotation from a locally held source was matched against that source's text. Five matched exactly. The others are verbatim, but the two-column extraction interleaves lines (C-004, C-006), a word is hyphenated across a line (C-007), or the font is garbled (C-010).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Flokstra et al., Nat. Commun. 14, 5081 (2023) [30] | full_text | error | unsupported | patch in place: the review called its Pt/Nb films "flat" and said triplets were "observed at flat Pt/Nb"; the source reports no interface roughness either way. Reworded to "Pt/Nb thin films with no reported roughening" (A-08, ref_30.md, synthesis I-4). The A-08 verdict rests on C-003 and on the absence of any SOC measurement, and stands. |
| C-015 | De Vasconcellos Neto et al., ACS Appl. Nano Mater. 9, 8227 (2026) [32] | metadata | could not open | — | publisher page refused (403) and the Crossref record has no abstract; kept as unverified; B-04 no longer leans on it (see C-013, C-016) |
| C-017 | Rao et al., Thin Solid Films 805, 140503 (2024) [38] | metadata | could not open | — | unverified; used only through its title, as the paper's own source that deposition pressure changes Nb microstructure (A-01, B-07, Topic 1); no verdict rests on its content |
| C-018 | Stoeffler & Gautier, PRB 44, 10389(R) (1991) [39] | metadata | could not open | — | unverified; A-04 describes it from its title only |
| C-019 | Basumatary et al., Micro Nanostruct. 174, 207491 (2023) [40] | metadata | could not open | — | unverified; A-04 describes it from its title only |
| C-020 | Bergeret & Tokatly, PRL 110, 117003 (2013) [25] | metadata | could not open | — | unverified; B-03 characterises it from its title only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013, C-014, C-016 (14 sources). C-013 (Jeon et al. [31]) had been record-only and was opened in this phase at abstract level: it supports spin-pumping evidence, worded by its authors as "most likely" a triplet spin supercurrent. C-016 (Paschoa et al. [33]) was opened at abstract level: a magneto-transport study of Nb/Pt. Both led to the B-04 revision (Section 6). C-012 is valid, but its 2AR range comes from a table of non-magnetic N1/N2 pairs. The wording in group C, ref_ext_basspratt2007.md and synthesis I-3 now says so.

Sources opened again in this phase because a Critical or Major finding rests on them: C-001, C-002 (text and Fig. 4 page image), C-003 (Sec. V, Eqs. 65–67), C-004, C-008, C-009, C-010, C-011, C-012.

## 2. Numbers

All rest on Critical or Major findings unless marked "random".

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group C size check; I-3; C-07 | barrier AR ≈ 2–8 fΩm², R ≈ 0.035–0.13 Ω | 2.1–8.1 fΩm²; 0.035–0.135 Ω | bulk 42 nΩm × 30 nm + 33 nΩm × 20 nm = 1.26 + 0.66 = 1.92 fΩm²; interfaces 4 × (0.1–3.1)/2 = 0.2–6.2 fΩm²; R = AR / (300 × 200 nm = 6 × 10⁻¹⁴ m²) | yes |
| Same, ×3 resistivity | up to ≈0.2 Ω | 5.8 + 0.2–6.2 = 6–12 fΩm² → 0.10–0.20 Ω | as above with ρ tripled | yes |
| Same, AΔR | ≈25 fΩm², "two to ten times" the barrier AR | 25.2 fΩm²; 3.1–12× (2.1× with ρ tripled) | 0.42 Ω × 6 × 10⁻¹⁴ m²; 25.2/8.1, 25.2/2.1, 25.2/12 | value yes; ratio range corrected to "three to twelve (twice with ρ tripled)" |
| Reciprocity check (group C; I-1) | violation ≈0.5 Ω; odd part ≈0.25–0.33 Ω | 0.49 Ω; 0.25 and 0.33 Ω | Fig. 4(a) re-read: forward −150 mT ≈0.61, reverse +150 mT ≈0.12 → 0.49/2; forward +35 mT ≈0.02, reverse −35 mT ≈0.68 → 0.66/2 | yes |
| Background slope (group C) | ≈ −1.7 Ω/T | −1.7 Ω/T | (≈0.10 − ≈0.62 Ω)/0.30 T from Fig. 4(a) | yes |
| C-07, C-08, I-1 | ΔR ≈ 0.42 Ω (+I), −0.32 Ω (−I), 25 % asymmetry | 0.42, −0.32; 24 % | Fig. 4(d) re-read; (0.42 − 0.32)/0.42 | yes |
| S2(c) asymmetry | +0.26/−0.13 Ω, 50 % | 50 % | Fig. S2(c) re-read; (0.26 − 0.13)/0.26 | yes |
| E-01, I-6 | factor ≈400, ≈2.6 orders | 400; log₁₀400 = 2.60 | 400 mΩ / 1 mΩ | yes |
| C-02, Sec. 2 | rough/smooth ≥400 | 420 | 0.42 Ω / ≈1 mΩ bound | yes |
| E-02 (C-002) | earlier |ΔR| ≈ 1–1.7 mΩ | ≈1–1.7 mΩ | [34] Fig. 4(c) page image re-read | yes |
| C-10 (random) | sixfold fall 2 → 4 K | 6.0 | 0.42/0.07 from Fig. 4(d) | yes |
| B-01 (random) | suppression 0.17–0.39 K | 0.17–0.39 K | 8.10 − 7.93; 8.10 − 7.71 | yes |
| B-03 (random) | 20 nm drop ≈0.08 K, four times the bars | 0.09 K; 4.5× | 7.93 − 7.84; /0.02 | yes |
| A-04, A-05 (random, Major) | in-plane remanence ≈0.73–0.75 both, same within ≈0.02 | ≈0.72 and ≈0.74 | Fig. 2(c) re-read at H = 0 | yes |
| Synthesis I-2, B-07, Topic 5, D-01 | rough devices "still falling" / "still in a broad resistive transition" at 2 K, ≈0.4 Ω | ≈0.40–0.45 Ω plateau below ≈2.7 K (S2a) and ≈3.5 K (S2b) | Fig. S2(a),(b) re-rendered from page 9 | value yes; "still falling" was a misreading and was corrected (Section 6) |

## 3. Quotations

All 43 claim texts were matched mechanically against `paper_raw.txt` by `build_claims.py`. 37 match exactly. One (D-04) matches as words only, because of a subscript. Five (B-06, C-01, D-01, D-06, D-07) are not found by the plain match. They were checked by hand at paper_raw.txt lines 13–14, 71–73, 225–228 (C-01 continues after the Fig. 3 caption), 298–300 and 315–318. All are verbatim. The misses come from hyphenated line breaks ("spinvalve", "inplane", "singlettriplet") and a page break. Every other double-quoted passage in the scrutiny blocks, the methods file, the reference files and the synthesis was matched against the paper text or the local source texts. Those not found exactly are verbatim on inspection, with layout artifacts only: [28], [36] and [42] are extracted in two columns, Tokura's fonts are garbled, and the paper breaks "Fig.2(a)" across a line. The [33] quotation comes from the Crossref abstract. None is mislocated.

## 4. Consistency

After the corrections, `build_claims.py --write` reports 0 problems. A script compared every row of synthesis Appendix A with `claims.json`, and all 43 rows agree on tier, verdict, severity and confidence. B-04's change was made in its block, in Appendix A, in Section 2 and in Section 4. The group B summary counts were updated. Section 9 (headline assessments) agrees with the verdicts. No blocked claim is Supported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Switching at the Ni field, sign reversal with current, absence in smooth devices and the two D-08 arguments together single out the triplet moment; USMR would also appear in smooth Pt/Ni devices. | yes: C-05, D-08–D-10 (CPP spin-Hall also needs roughness; D-09 argument fails), I-1, I-2 | none; the rough devices' 2 K state was re-described (Section 6) and the argument survives on Fig. 4(a) (R swings 0.02–0.68 Ω with field) and S1 (smooth 2 K R(H) flat within 0.2 mΩ) | — |
| D-05 (Critical) | The rough/smooth contrast, in devices designed to differ in conversion efficiency, is the evidence of the dependence. | yes: D-05 block, I-2 (no efficiency measured; contrast confounded by growth pressure and superconducting state) | none | — |
| E-04 (Critical) | The device concept is new whatever the mechanism. | yes: E-04 block (the claim is about using triplet pairs, blocked by D-01) | none | — |
| C-07 (Major) | In [34] a pillar from the same route had a 4.8 K junction resistance ≈0.42–0.49 Ω attributed to the Ni–Pt bilayer, so ΔR ≈ 0.42 Ω need not exceed the barrier resistance. | no | answered with evidence: the smooth Ni 20 nm device of the same stack and area sits at ≈0.07 Ω (Fig. 4a, right axis), and the rough forward branch falls to ≈0.02 Ω. Added to C-07 and I-3. | — |
| C-05 (Major) | A pinned-layer spin valve gives exactly single, opposite steps; MS is the pinned layer. | yes: C-05 block | none | — |
| E-01 (Major) | "An order of magnitude" was conservative; the controlled comparison is rough vs smooth in the same stack at 2 K (Fig. 4a,b). | in part: the controlled comparison is cited in E-01 | answered: added that ×400 understates the size, so the finding concerns attribution, where growth pressure and the superconducting state confound it (Topic 1, I-2); severity unchanged | — |
| B-02 (Major) | A normal Pt spacer should raise Tc above Nb/Ni (it separates Nb from Ni), and inverse proximity would make Tc fall with dPt, yet Tc is lower and rises with dPt; so an extra pair breaker such as triplet drainage is needed. | in part: alternatives include a different Nb/Ni vs Nb/Pt interface transparency and run-to-run Nb variation | none: a transparency difference at the Nb/Ni interface explains a higher bilayer Tc without triplets. No Nb/Pt or same-run Nb reference exists (Fig. 1). | — |
| A-04 (Major) | The higher closure field and wider 10 K MR peaks are the signatures reported in [39]–[41]. | yes: A-04 (no out-of-plane measurement; same remanence, Fig. 2c, re-read ≈0.72 vs ≈0.74) | none | — |
| A-08 (Major) | Roughness tilts the local interface normal, so E × p becomes finite for perpendicular current. | yes: A-08 (no SOC measurement; [27] keeps Rashba terms at flat interfaces in this geometry, re-read Eqs. 65–67) | none; C-008 wording corrected, not relied on | — |
| E-03 (Major) | Fig. 4(d) shows that at fixed field the resistance state depends on current sign, i.e. current control. | yes: E-03 (no fixed-field toggle; narrower form stated) | none | — |
| D-02, D-03, D-04, D-07, D-08, D-12 (Major) | Each is part of the model the paper presents, not a separate claim. | yes: each block states what is not measured and which conclusion needs it | none: each is a substantial conclusion or a premise of a headline claim that lacks evidence, so Major holds on the rubric's test | — |

Re-rating on the rubric's tests alone gave the same severity for every Critical and Major finding. No severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 judged Supported, although "experimentally proved" rests on four sources and three had not been opened. In this phase [31] (C-013) was opened at abstract level: it is hedged ("most likely"). [33] (C-016) is magneto-transport, not magnetization. [32] (C-015) could not be opened. | B-04 set to Partially Supported, Minor, Medium. The narrower statement: µSR evidence [30] as cited; spin-pumping and magneto-transport evidence reported, not proof. | 03_scrutiny/group_B.md (block, summary counts), 06_synthesis.md (Sec. 2, Sec. 4, Sec. 6, App. A, App. B, App. C), claims.json | B-04 | yes: Supported → Partially Supported (Minor) |
| 2 | C-008 described as a study of "flat" Pt/Nb films; the source does not describe interface roughness. | Reworded to "Pt/Nb thin films with no reported roughening". | 03_scrutiny/group_A.md (A-08), 04_references/ref_30.md, 06_synthesis.md (I-4, Sec. 6, App. B) | A-08 | no |
| 3 | Rough devices said to be "still falling" or "still in a broad resistive transition" at 2 K. Fig. S2(a),(b) show a ≈0.4–0.45 Ω residual, roughly flat below ≈2.7–3.5 K. | Re-described as a ≈0.4 Ω residual reached through a broad transition, six times the smooth devices' residual, with a 2 K resistance that varies 0.02–0.68 Ω with field (Fig. 4a) while smooth devices' 2 K R(H) is flat (S1). The confound argument rests on that. | 06_synthesis.md (Summary, I-2), 03_scrutiny/group_B.md (B-07), group_C.md (C-05), group_D.md (D-01, D-06), 05_methods.md (Topic 5), 00_extraction.md (Q-4) | D-01, D-05, D-06, B-07, C-05 | no |
| 4 | AΔR said to be "two to ten times" the barrier AR; it is 3–12 times (about twice with ρ tripled). | Range corrected. | 03_scrutiny/group_C.md, 06_synthesis.md (I-3) | C-07, D-01 | no |
| 5 | Bass & Pratt's 2AR range presented as for "metal/metal interfaces"; it comes from their table of non-magnetic pairs, and F/N interfaces are not tabulated. | Stated, with the assumption made explicit. | 03_scrutiny/group_C.md, 04_references/ref_ext_basspratt2007.md, 06_synthesis.md (I-3) | C-07 | no |
| 6 | The defence from [34]'s ≈0.42–0.49 Ω junction resistance was not answered. | Answer added, from Fig. 4(a) (smooth Ni 20 nm device ≈0.07 Ω; rough forward branch ≈0.02 Ω). | 03_scrutiny/group_C.md (C-07), 06_synthesis.md (I-3) | C-07 | no |
| 7 | E-01 and I-6 read as if ×400 contradicted "an order of magnitude"; it understates. | Clarified that the finding concerns comparison and attribution. | 03_scrutiny/group_E.md, 06_synthesis.md (I-6) | E-01 | no |
| 8 | Six sources described from their records had no citation entry; "[C-AVAILABILITY card]" in 05_methods looked like a citation id. | Added C-015 to C-020 as unverified, or as confirmed at abstract level (C-016); reworded the card reference. | citations.json, 06_synthesis.md (App. B, App. C), 05_methods.md | B-03, B-04, A-01, A-04, B-07 | no |
| 9 | Appendix B statuses read "pending Phase 7". | Real statuses set. | 06_synthesis.md | — | no |

Final sweep: after the corrections, a search of every phase file for "flat Pt/Nb", "still falling", "still-falling", "still in a broad", "two to ten" and "metal/metal interfaces of" found no remaining use, apart from the Phase 7 revision note in B-07 that records the old wording. C-008 now appears only with the corrected wording. The citation verification line in the synthesis header is "partial".

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:
- C-015 ([32] De Vasconcellos Neto et al.): part of the B-04 citation check. B-04's verdict now rests on C-008, C-013 and C-016.
- C-017 ([38] Rao et al.): used through its title only, as the paper's own source for pressure-dependent Nb microstructure, in B-07 (Minor), A-01 and methods Topic 1.
- C-018, C-019 ([39], [40]): described as other systems, from their titles, in A-04. The A-04 verdict rests on Fig. 2(c) and C-004.
- C-020 ([25]): characterised from its title in B-03 (Minor).

No Contradicted verdict and no Critical severity rests on an unverified source.
