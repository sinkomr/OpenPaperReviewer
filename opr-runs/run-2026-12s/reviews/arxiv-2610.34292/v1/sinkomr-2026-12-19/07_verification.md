# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder but not the reasoning behind Phases 0 to 6).
Web access: yes

Model and effort of this context: the model id shown to it is `claude-sonnet-5-5` (Claude Sonnet 5.5), the same as the existing entry in `run.json`. Its reasoning-effort setting was shown only as the bare number 10 (`reasoning_effort`), with no scale or label, and it is recorded as "10" in an additional `run.json` models entry for phase 7. The existing entry (effort "high", phases 0 to 7) was left as it was; for phase 7 the two entries overlap.

## 1. Sources

All outside sources behind a Critical or Major finding were opened again from the live sources in this context (curl through the agent proxy, access reached stated): C-001 (arXiv:2603.06425 PDF, v1, 30 pages with Supplementary Materials, `full_text`), C-002 (arXiv:2011.08601 PDF, v1, `full_text`), C-003 (arXiv:2006.03649 PDF, v1, `full_text`), C-004 (Nature Communications publisher page, open access, `full_text`). Every supporting quotation in `citations.json` and in `04_references/` was matched in those texts. The published versions of C-001 to C-003 were not read (the arXiv titles differ from the published ones for C-001 and C-003).

Records of all 42 entries were looked up by `verify_citations.py` (41 match on first author, year and title; C-042, the CRC Handbook, has no identifier). The only record notice is a Crossref correction relation on C-012 ([29]; reason not read). The scratch copies in `/root/opr-work/S0059/refs/` were not used as proof.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Ding et al., Nat. Commun. 16, 9239 (2025) ([36]) | full_text | valid, but used one-sidedly in I-1 and E-04 as pointing away from Cu–O bonding; the same paper attributes its torque to O–Cu hybridisation at the Cu/CoO interface, with controls showing that both Cu and oxygen are needed | other (use of the source, not the record) | patched in E-01, E-04, F-08, I-1; verdicts unchanged (an attribution in another stack, no bond probe) |
| C-005 to C-007 | Vélez 2016; Nakayama 2013; Kim 2016 (benchmarks named from recall in Phase 1) | metadata | could not open (record matches) | n/a | stay unverified; no Critical or Major finding rests on them |
| C-008 to C-011 | Fuchs 1938; Sondheimer 2001; Gall 2016; Dushenko 2018 (model and parameter sources of S.I. 3) | metadata | could not open (records match) | n/a | stay unverified; D-01 sensitivity covers the parameters |
| C-012, C-013 | Baldrati 2020 ([29], with a correction relation); Grzybowski 2023 ([33]) | metadata | could not open | n/a | stay unverified; B-01, B-03, B-04 checked against [21] only |
| C-014, C-015 | Tanaka 2008; Kontani 2009 ([12], [13]) | metadata | could not open | n/a | stay unverified; used in F-05 only for the remark that Pt has a large predicted orbital Hall effect |
| C-016 to C-041 | The paper's other 26 references with an identifier (background) | metadata | could not open (records match) | n/a | added to `citations.json` in Phase 7; no verdict relies on them |
| C-042 | CRC Handbook ([37]) | none | could not open (no identifier) | n/a | stays unverified; sensitivity tested instead |

Valid: C-001, C-002, C-003, C-004 (4 sources, all opened and confirmed as "Supports in part" in the sense of the rubric's citation verdicts, which `04_references/` records).

## 2. Numbers

Fuchs–Sondheimer inputs from S.I. 3 (p. 18): ρ_Cu,bulk = 1.68 × 10⁻⁸, ρ_Pt,bulk = 1.06 × 10⁻⁷ Ω m, ℓ_Cu = 39 nm, ℓ_Pt = 10 nm, ρ(d) = ρ₀(1 + 3ℓ/8d). Script `calc.py` in the Phase 7 scratch folder was run; results below.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01: ρ_Cu(3 nm), ρ_Cu(6 nm), ρ_Pt(2 nm) | 9.87, 5.78, 30.5 × 10⁻⁸ Ω m | 9.87, 5.78, 30.5 × 10⁻⁸ | 1.68 × 10⁻⁸ × (1 + 3·39/(8·3)) = 9.87 × 10⁻⁸; × (1 + 117/48) = 5.78 × 10⁻⁸; 1.06 × 10⁻⁷ × (1 + 30/16) = 3.05 × 10⁻⁷ | yes |
| D-01: sheet resistances | 32.9 Ω (3 nm), 9.6 Ω (6 nm), 152 Ω (Pt); paper 33 and 10 Ω/sq | 32.9, 9.63, 152.4 Ω | R_s = ρ/d: 9.87 × 10⁻⁸/3 × 10⁻⁹ = 32.9; 5.775 × 10⁻⁸/6 × 10⁻⁹ = 9.63; 3.0475 × 10⁻⁷/2 × 10⁻⁹ = 152.4 | yes (the paper rounds 9.6 to 10) |
| D-01: Cu current fractions | 0.822 (paper 82 %), 0.941 (94 %) | 0.822, 0.941 (25 nm: 0.993) | 152.4/(152.4 + 32.9) = 0.822; 152.4/(152.4 + 9.63) = 0.941 | yes |
| D-01: with measured bilayer resistivities | 41 % (3 nm), 93.5 % (6 nm) | 0.412, 0.935 | R_s,Cu = 50.4 × 10⁻⁸/3 × 10⁻⁹ = 168 Ω, R_s,Pt = 23.5 × 10⁻⁸/2 × 10⁻⁹ = 117.5 Ω: 117.5/285.5 = 0.412; Cu(6): 4.9 × 10⁻⁸/6 × 10⁻⁹ = 8.17 Ω: 117.5/125.7 = 0.935 | yes |
| D-01: sensitivity, ℓ_Cu 20–60 nm, ℓ_Pt 5–20 nm | 3 nm: 0.68–0.93; 6 nm: 0.885–0.976 | 3 nm: 0.683–0.928; 6 nm: 0.885–0.976 | grid of nine (ℓ_Cu, ℓ_Pt) pairs with the same formula | yes |
| D-03 | Pt −22 %, Cu(6) −16 % | −22 % (23.5 against 30.0, or −23 % against 30.5), −16 % (4.9 against 5.8 or 5.78: −15.5 %) | (23.5 − 30)/30 = −0.217; (4.9 − 5.78)/5.78 = −0.152 | yes (the Cu value rounds to −15 or −16 %) |
| D-02 | 5.1 times | 5.09 | 50.4/9.87 | yes |
| A-07, 1.3 nm dislocation period | 1.28 nm (strained CoO), 1.19 nm (bulk CoO) | 1.275 nm, 1.194 nm | p = d_Cu d_CoO/(d_CoO − d_Cu), d_Cu = 3.615/2 = 1.8075 Å; d_CoO = 2.106 Å: 1.8075 × 2.106/0.2985 = 12.75 Å; d_CoO = 2.130 Å: 1.8075 × 2.130/0.3225 = 11.94 Å | yes |
| A-06 misfit | −14 % (Cu(200) against MgO(200)); Pt(200) −7 % | −14.2 %; −6.8 % | (1.8075 − 2.106)/2.106 = −0.142; (3.924/2 − 2.106)/2.106 = −0.068 | yes |
| B-08: expected R_xx and implied amplitudes (one square, R_xx = 1/(1/R_s,Cu + 1/R_s,Pt)) | R_xx ≈ 9.05 Ω at 6 nm; −7.1 × 10⁻³ implies 64 mΩ | R_xx = 9.053 Ω; 7.10 × 10⁻³ × 9.053 = 64.3 mΩ | 1/(1/9.625 + 1/152.4) = 9.053 | yes |
| B-08: hysteretic implied amplitudes | 24.9 (3 nm), 23.4 (6 nm), ≈ 2.0 (25 nm) mΩ | 24.9, 23.4, 1.99 mΩ | R_xx(3 nm) = 27.06 Ω × 0.92 × 10⁻³ = 24.9; 9.053 × 2.58 × 10⁻³ = 23.4; 1.058 × 1.88 × 10⁻³ = 1.99 | yes |
| B-08: sinusoid at 25 nm and 0 nm | 5.6 mΩ against about 4 mΩ swing; 19.8 against 21 mΩ | 1.058 × 5.26 × 10⁻³ = 5.56 mΩ; 152.4 × 0.13 × 10⁻³ = 19.8 mΩ | as above; raw swings re-read from Fig. S1(h) (+2.2 to −2.0, 4.2 mΩ) and Fig. 2(b) (+10 to −11, 21 mΩ) in a 300 dpi render | yes |
| B-08: raw swing of the 6 nm sinusoid | about 22 mΩ peak to peak (+12 to −10); factor about 3 | Fig. 2(d) re-read: maximum +12.5 at 135°, minima −10 (45°) and −6 (225°); swing 22.5 mΩ; 64.3/22.5 = 2.9 | 22.5 mΩ/9.053 Ω = 2.5 × 10⁻³ against the plotted 7.1 × 10⁻³ | yes (factor 2.9) |
| Fig. 3 values read off the plot | 0.13, 0.12, 0.05, −0.02, −0.28, −7.10, −5.26 (sinusoid); 0.00, 0.33, 0.46, 0.92, 1.00, 2.58, 1.88 (hysteresis), ±0.03 × 10⁻³ | Sinusoid at 3, 4, 6, 25 nm: −0.021, −0.285, −7.13, −5.264. Hysteresis at 0, 1, 2, 3, 4, 6, 25 nm: −0.006, 0.334, 0.452, 0.910, 0.991, 2.570, 1.876. Sinusoid at 0, 1, 2 nm hidden partly behind green squares: about +0.12, +0.07, +0.04 | 400 dpi render of p. 9; axis calibration from tick marks (y: 80.6 px per 10⁻³, 0 at row 706.5; x: 35.2 px per nm); marker centroids by connected-component analysis | yes for all within 0.03; the first three sinusoid values agree within about 0.05 (stated now in `00_extraction.md`) |
| F-02: current fraction ratios | × 1.15 (3 → 6 nm), × 1.06 (6 → 25 nm) | × 1.144, × 1.056 | 0.9406/0.8224; 0.9931/0.9406 | yes (1.14 rounds to 1.15 within the rounding of the paper's own fractions) |
| F-02: hysteretic ratios | × 2.8 (3 → 6 nm), × 0.73 (6 → 25 nm) | × 2.80, × 0.729 | 2.58/0.92; 1.88/2.58 | yes |
| F-03: 27 % and 26 % declines | hysteretic 27 %, sinusoidal 26 % | 27.1 %, 25.9 % | 1 − 1.88/2.58; 1 − 5.26/7.10 | yes |
| F-03: interface source ∝ 1/t | × 0.24 | 0.24 | 6/25 | yes |
| F-03: bulk SMR-type (λ/t) tanh²(t/2λ), f(25)/f(6) | 0.29, 0.41, 0.59, 0.81, 1.06 for λ = 2–6 nm | 0.293, 0.413, 0.590, 0.810, 1.056 | evaluated numerically | yes |
| C-01 amplitude ratio | 7.10/2.58 = 2.75 | 2.752 | | yes |
| C-04 | 36 times | 35.9 | 0.28/0.0078 | yes |
| C-02 | 0.26 against 0.25 % is 4 % | 4 % | 0.26/0.25 = 1.04 | yes |
| C-05 | 0.10 % at 4 nm is about a third of 0.32 % | 0.31 | 0.10/0.32 | yes |
| F-06 | SMR part of the 6 nm signal about 1 % | 0.77 % | 0.002/0.26 | yes (about 1 %) |
| Fig. S2 Cu 10–90 % rise (I-1, E-01, E-04, A-06, Topic 5) | about 2 nm (8.1 to 10.0 nm) | **about 1.3 nm (8.15 to 9.45 nm)** | 500 dpi crop of p. 20; calibration 48.98 px per nm (x), 6.625 px per at.% (y) from tick marks; cyan curve crosses 10 % at 8.15, 50 % at 8.80, 90 % at 9.45, 97 % at 9.8 nm | **no: corrected to 1.3 nm**; the conclusion stands because the width is still about six times the 0.2 nm of an interface bond layer and three probe steps of 0.4 nm |
| E-01 oxygen against cobalt in the transition | O falls with Co, no tail into Cu | O exceeds Co by 0.9–2.9 at.% between 7.8 and 9.2 nm, then falls below | green and magenta curves read at 0.2 nm steps; the same offset exists in MgO (O about 55 against Mg about 45 %) | yes; no O excess attributable to Cu is resolved (added to E-01) |

Other figure re-readings: Fig. S1(g), (h) swings as in the review; S1(f) is the 5 nm sample; Fig. S1(h) is labelled "d)".

## 3. Quotations

- `build_claims.py --paper` on `paper_raw.txt`: 40 of 44 claim texts matched exactly, 3 matched only with numbers and symbols ignored (B-02, C-02, E-02), 1 not found (C-06). All four were checked by hand and are verbatim: B-02, C-02 and E-02 are split by a page break and a page number (pp. 16–17, 7–8, 9–10), and C-06 reads "OAM-dominated" in the PDF with a line-end hyphen that the extraction joined as "OAMdominated". The page of each claim's first words was compared with its Location line mechanically; all agree (B-02 is on p. 16, S.I. 1).
- The "Claim (verbatim)" strings in the 27 scrutiny blocks that carry one equal their registry texts.
- Every other double-quoted passage of four words or more in the synthesis, scrutiny blocks, methods file and registry was matched against the paper (page numbers removed) and against the four opened sources. Not verbatim and corrected: two paraphrases in the plain-language paragraph set in quotation marks (quotation marks removed); "originate from the interfacial OREE" in I-2 (now "originate from the interfacial orbital Rashba–Edelstein effect"); two phrases attributed to [21] in group C (C-03), one paraphrase and one splice ("predominantly at the surface") (now the source's words "the interaction between orbital current from Cu* and unquenched orbital magnetization in CoO" and "predominantly originates at the surface of the oxidized Cu layer"). "disentangle[s]" in I-3 is a bracketed grammatical change of the abstract's "disentangle" and was left. The remaining matches the script could not make are line-break and symbol artefacts (for example "inversion-symmetry" in the synthesis against the source's "inversion symmetry", and the registry coverage-table first words of Conclusion 8 across a line break).
- Quotations from outside sources: the four supporting quotations in `citations.json` and the further quotations in `04_references/` and the blocks (the 36-fold ratio, 0.25 %/0.002 %, "gigantic", the absence of "colossal" in [22], "increases linearly with the applied magnetic field", the 0.32 %/0.22 % Cu* values, the Néel temperature, the λS·L term) were found in the opened sources. Not matched: none.

## 4. Consistency

Every claim's verdict, severity, confidence and tier in the scrutiny blocks, the Appendix A table of `06_synthesis.md` and `claims.json` agree (44 rows compared by script; `claims.json` was built by `build_claims.py --write` from the registry and the blocks). Counts: 25 Partially Supported, 13 Supported, 6 Unsupported; 1 Critical, 10 Major, 20 Minor, 13 none. Each Critical or Major claim (E-04, E-05, F-05, F-06, F-07, F-08, F-09, F-10, G-01, G-02, G-03) is in exactly one issue heading of section 3 (I-1 to I-5). No claim differed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-08 (Critical) | The Cu is capped and oxide-free, so CoO is the only oxygen source; [22] and [36] tie an OREE to O–Cu hybridisation; the conclusion only says the results "point to" bonds | partly: [36] was read one-sidedly in I-1 and E-04 | answered with evidence and balanced; severity kept Critical | Conclusion, p. 10: "The generation of the larger orbital signals can thus be traced to this formation of an interfacial Cu-O chemical bonding" states the bond as a result, and the abstract says "show"; Fig. S2(b) (Cu 10–90 % rise 1.3 nm, O excess over Co 1–3 at.%) cannot resolve a 0.2 nm bond layer; [22] is a free oxygen layer on Cu(111), [36] a torque attribution in a stack made the other way round. Re-rated on the rubric: the narrower form that the evidence supports is carried by F-07 and F-09 (Major); the bond-specific claim has none, so Critical stands |
| E-04 (Major) | Same reply, and "point to" is hedged | yes, now balanced | none | as F-08; Conclusion, p. 10. Major because it is a substantial conclusion that is not evidenced and survives as a hypothesis |
| E-05 (Major) | "In line with" is not "shown by"; [22] does show that O–Cu hybridisation gives a gigantic OREE, and the CoO/Cu interface is the analogous case | yes, in E-05 and I-1 (free oxygen layer on Cu(111), "gigantic", and the warning of weak inversion-symmetry breaking at a Cu-oxide/Cu interface, opened in Phase 7) | none; severity kept: the sentence presents the only theoretical support for the mechanism, so the mechanism conclusion is weakened if it is removed | p. 10: "theoretical predictions that an ultrathin oxygen layer at the CoO/Cu interface is sufficient to induce a colossal OREE [22]" describes a prediction for CoO/Cu that [22] does not make |
| F-05 (Major) | The 6 nm signal is 100 times the CoO/Pt SMR, opposite in sign and equal to CoO/Cu*, whose orbital origin was established in [21] with an α-Fe₂O₃/Cu* control | yes, in F-05 and I-2 | none | Fig. 3 and p. 9 show a Cu-related MR dominating; its orbital nature rests on [21] and the paper has no control of its own (no cap or oxide variation). Narrower form stands, so Major |
| F-06 (Major) | Fig. 3 shows both components changing with t_Cu; the 0 nm and 6 nm samples are the pure SMR and OMR cases | yes, in F-06 and I-3 | none | Fig. 3 and Conclusion 1 ("both orbital and spin Hall MR, contribute"): the limits are shown, the intermediate samples (1–5 nm) are not decomposed, and the 3 nm current share is 0.41–0.93. Major by the headline rule |
| F-07 (Major) | Cu-related MR with no top oxide, Pt cap and no Cu oxide at the Cu/Pt interface leave the CoO/Cu interface as the source; [36] supports an interface OREE | yes, in F-07 and I-2 | none | Figs. 3, S2 and p. 9–10 exclude a top oxide of about 1 nm or more; the Pt cap, the Cu/Pt interface and non-orbital interface scattering are not varied (no control with another cap or a quenched-orbital oxide). Narrower form stands: Major |
| F-09 (Major) | "Alone" refers to the absence of a surface oxide, as the sentence continues "without relying on natural and uncontrolled surface oxidation" | yes, in F-09 | none | p. 10: the sentence reads "the CoO/Cu interface alone is sufficient for generating large orbital currents and producing a giant OMR, without relying on natural and uncontrolled surface oxidation"; the Pt layer and the Cu/Pt interface are in every sample. Narrower form stands: Major |
| F-10 (Major) | "Solely" follows from a capped, oxide-free Cu | yes, in F-10 and I-2 | none | p. 10: "Since the Cu surface is fully capped by a continuous Pt layer and no oxidation of Cu is detected at Cu/Pt interface, the generation of dynamic OAM can be attributed solely to the OREE effect at the CoO/Cu interface"; the Pt cap itself and the milled sidewalls (A-04) are open |
| G-01 (Major) | "Ambient conditions" means air exposure, and the devices were patterned in air and still show the effect | not before; added in Phase 7 | answered with evidence; severity kept | S.I. 1 (patterning in air) supports tolerance of air exposure for an unstated time; the text gives no replicate, ageing or room-temperature data (Figs. 2, 3, S1 are 200 K, 11 T, one series); S.I. 2 itself calls the 6 and 25 nm samples "very similar" while their raw swings differ by about 6. Narrower form stands: Major |
| G-02 (Major) | The abstract states a consequence of the results, and the interface source follows from F-07 | yes, in G-02 and I-5 | none | Abstract: "identify Cu–oxide interfaces as efficient sources ... and clarify the microscopic mechanism"; the paper reports no Cu oxide in the stack (Fig. S2) and no mechanism measurement. Narrower form stands: Major |
| G-03 (Major) | [21] argues that the orbital exchange in CoO is non-relativistic and that the dipole-to-quadrupole conversion does not require spin-orbit interaction | partly; the main-text statements of [21] were not mentioned | answered with evidence (added to G-03); severity kept | Abstract: "does not require relativistic spin–orbit coupling or orbital-spin interconversion processes"; [21] states it as a model argument ("does not in principle require spin-orbit interaction"), its Hamiltonian has a λS·L term, the paper's stack contains Pt and the 0 nm reference needs SOC (Fig. 2(b)); no device is made. Narrower form (a candidate system) stands: Major |

No verdict or severity changed. Re-rating each finding on the rubric's tests alone gave the same value in all eleven cases.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Cu 10–90 % rise in Fig. S2(b) was read as about 2 nm (8.1 to 10.0 nm); a 500 dpi re-read gives 1.3 nm (8.15 to 9.45 nm) | value and range replaced; the added O-over-Co comparison recorded | `00_extraction.md`, `03_scrutiny/group_A.md`, `group_E.md`, `05_methods.md`, `06_synthesis.md` | A-06, E-01, E-04, F-08 | no (1.3 nm is still far wider than a 0.2 nm bond layer) |
| 2 | [36] was cited in I-1, E-01 and E-04 only as evidence pointing away from Cu–O bonding; the same paper attributes its torque to O–Cu hybridisation at Cu/CoO and shows that Cu and oxygen are both needed | both readings stated; defence of the authors recorded in F-08 and I-1 | `group_E.md`, `group_F.md`, `06_synthesis.md`, `citations.json` (C-004 note) | E-01, E-04, F-08 | no |
| 3 | `citations.json` did not exist; 38 further sources (the paper's other references, the CRC Handbook) were cited in Phase 1 without table entries | `citations.json` built with 42 entries | `citations.json`, `06_synthesis.md` (Appendix B rows, Appendix C) | none | no |
| 4 | Quotation marks around paraphrases or spliced text (plain-language paragraph, I-2, C-03) | replaced by verbatim wording or the quotation marks removed | `06_synthesis.md`, `03_scrutiny/group_C.md` | C-03, F-07 | no |
| 5 | G-01 did not answer the reading of "ambient conditions" as air exposure; G-03 did not mention that [21] argues for non-relativistic orbital exchange | both added | `03_scrutiny/group_G.md` | G-01, G-03 | no |
| 6 | The first three sinusoidal values in Fig. 3 are partly hidden behind green squares; the quoted ±0.03 × 10⁻³ understated their uncertainty | stated as about 0.05 × 10⁻³ | `00_extraction.md` | B-05, B-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the earlier "about 2 nm" EELS width and no use of [36] that leaves out its attribution to the Cu/CoO interface; no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 to C-007 (benchmark judgements of P-24, P-25), C-008 to C-011 (the FS model and its parameters in D-01; the sensitivity covers them), C-012 and C-013 (the spin-flop field and CoO/Pt behaviour of B-01, B-03, B-04, checked only against [21]), C-014 and C-015 (a remark in F-05), C-016 to C-041 (background references; nothing relies on them), C-042 (the bulk resistivities in D-01). No Critical or Major finding and no Contradicted verdict rests on an unverified source; the four sources behind them (C-001 to C-004) were opened in this context at the access level `full_text`, in their arXiv v1 or publisher-page form.

Not checked: the published Science, PRB and PRL versions of C-001 to C-003; whether the figure values of Fig. S2(b) and Fig. 3 would change with the raw data (not supplied).
