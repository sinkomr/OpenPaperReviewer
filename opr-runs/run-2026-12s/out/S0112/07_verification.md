# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes (api.crossref.org, arxiv.org and export.arxiv.org reachable; publisher sites and zenodo.org not used)

## 1. Sources

Mechanical checks run: `verify_citations.py` on `citations.json` (10 entries: 10 matches; after the additions below, 15 entries: 15 matches) and `build_claims.py --write` (33 claims). Every outside source named in phases 1 to 6 was collected by searching the files. Five sources were named in the synthesis or Phase 1 (refs. 11, 15, 27, 41, 43: record notices, incomplete entry) but had no entry in `citations.json`; they were added as C-011 to C-015 (metadata, unverified). Ref. 11 had been flagged as a mismatch in Phase 1 only because of how the surname was typed; with the spelling Skjærvø the record matches.

Sources behind Major findings or Contradicted verdicts: none of the Major findings (D-02, D-07) rests on an outside source; there are no Contradicted verdicts and no Critical findings. The three opened sources were nevertheless re-opened:

- C-001 (Liu et al. 2021, arXiv:2108.01272v1, full text): the quotation "the switching current density decreases rapidly at φ ~ 21 deg, which indicates that the magnetization dynamics transform from type-x to type-y behavior" is verbatim; also confirmed: Jc0 4.63 → 1.19 → 1.00 × 10¹¹ A/m² (|φEA| = 1.2°, 33.9°, 80.3°), pulses 50 ms to 1 s, "more gradual trend and a larger threshold canting angle", and the sentence citing the Takahashi et al. nanodot-array work. Valid; "supports in part" for the paper's use is correct.
- C-002 (Liu et al. 2020, arXiv:2002.09104v1, full text): "|ξDL^eff| ≈ 0.32 is estimated for devices with 2.0 nm ≤ tCo-Fe-B ≤ 3.5 nm" is verbatim (abstract and text); the value 0.25 does not occur in the text. The paper's SI cites this work (its ref. 4) for θHall = 0.25. Valid; the review's remark stands.
- C-003 (Takahashi et al. 2019): Crossref record and abstract re-read; the quotation "the dependence of threshold switching current on the easy-axis direction significantly varies with the pulse width" is verbatim; abstract level only.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| (none) | | | | | No source was marked as an error. |

Valid (opened, supporting quotation recorded): C-001, C-002, C-003 (3 sources; C-003 at abstract level).
Could not open, record only, status unverified: C-004 to C-015 (12 sources). Records confirmed by Crossref. None carries a Critical or Contradicted verdict, and none carries a Major finding.

## 2. Numbers

Recomputed: all figures on which the Major findings (D-02, D-06 as first rated, D-07) rest, and five or more others.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 steps | +6.7, −4.0, +9.5 mΩ; half steps 3.35, 2.0, 4.75 | same | 25.5−18.5 = 7.0 (stated 6.7 from plateaus), 22−25.5 = −3.5 (−4.0 read at the step ends), 31.5−22 = 9.5; I re-read the panel at 400 dpi: ① 18.5, ② 25.5, ③ 22, ④ 31.5, ⑤ 23, ⑥ 27.5 mΩ | yes, within ±1 |
| D-02 eight levels | −10.1, −6.1, −3.4, −0.6, +0.6, +3.4, +6.1, +10.1 | same | ±3.35 ± 2.0 ± 4.75: 3.35+2.0+4.75 = 10.1; 3.35−2.0+4.75 = 6.1; 3.35+2.0−4.75 = 0.6; 3.35−2.0−4.75 = −3.4; and the negatives | yes |
| D-02 compensated pair spacing | 1.2 mΩ predicted; 2.5 ± 1.4 observed | same | 0.6 − (−0.6) = 1.2; observed ② 25.5 − ⑤ 23 = 2.5; ± 0.7·√2·√2 ≈ 1.4 | yes |
| D-02 state ⑦ | observed −7.5 mΩ against **predicted −10.6** | **predicted −7.0** | ⑦ differs from ① only by the pink sublattice (the text: ③ → ⑦ → ① on the negative sweep): ⑦ = ① + (−4.0) = −3 − 4.0 = −7.0 mΩ (middle panel, re-read: ① −2.5 to −3, ⑦ −7.5) | **No: error in the review, corrected.** The observation agrees with the prediction within ±1 mΩ; the number −10.6 was wrong. No verdict depends on it. |
| D-06 table, θH = 90° | ΔR(②) expected +3.6 mΩ | observed +4.9 (②) and −5.6 (⑤) about the mid-point | Read at 400 dpi (±1 mΩ): ① −23.5, ④ −25.3, mid-point −24.4; ② = −19.5 (blue step +4.0 from ①), ⑤ = −30 (blue step −4.7 from ④); ② − mid = +4.9, ⑤ − mid = −5.6; ② − ⑤ = 10.5 | yes in sign and order of magnitude; the observed values are 1.4 times the Fig. 2e prediction, in line with the 25 to 60% larger steps already noted in D-01 |
| D-06 at −60° | ② +0.5, ⑤ −2.0 (± 1.2) about the mid-point of ① and ④ | same | mid = (18.5+31.5)/2 = 25.0; 25.5−25.0 = +0.5; 23−25.0 = −2.0 | yes |
| B-01 / methods (a) current density | 0.98 × 10¹² A/m² at 48 mA | same | 0.048 / (6 × 10⁻⁶ × 8.2 × 10⁻⁹) = 0.048 / 4.92 × 10⁻¹⁴ = 9.76 × 10¹¹; 36 mA: 7.3 × 10¹¹; 24 mA: 4.9 × 10¹¹ | yes |
| B-01 / methods (d) Joule heating | 343 K (ρ = 100 µΩ·cm, 48 mA); 86 K at 24 mA | same | ΔT = 2ρJ²d√(t/π)/e = 2 × 10⁻⁶ × (9.76 × 10¹¹)² × 8.2 × 10⁻⁹ × 5.64 × 10⁻⁵ / 2.57 × 10³ = 341 K; e = √(3 × 2.2 × 10⁶) = 2569; ∝ I²: 341/4 = 85 K | yes (the resistivity and substrate values are recalled, not sourced; the review says so) |
| B-02 ratio | 1.99 ± 0.07; ends 2.3 and 2.4 | same | 47.2/23.7 = 1.992; 1.992 × √((0.7/47.2)² + (0.7/23.7)²) = 0.066; 50/22 = 2.27; 49.7/20.7 = 2.40 | yes |
| B-03 | fall 7.7 mA (32%); slopes 0.19 and 0.59 mA/° | same | 23.7 − 16.0 = 7.7; 7.7/23.7 = 32.5%; 7.7/40 = 0.19; (47.2 − 23.7)/40 = 0.59; ratio 3.1 | yes |
| B-06 Oersted field | 5.0, 3.8, 2.5 mT; ratio 0.58 | same | μ0I/(2w) = 4π × 10⁻⁷ × 0.048/(2 × 6 × 10⁻⁶) = 5.03 mT; × 36/48 = 3.8; × 24/48 = 2.5; 3.5/6 = 0.58; 3.5/5.0 = 0.70 (30% lower) | yes |
| B-05 spin Hall angle | simulated currents fall by 22% with 0.32 | same | Ic ∝ 1/ξDL: 0.25/0.32 = 0.78 | yes |

Values read again from the figure because a Major finding rests on them: Fig. 4a, all three panels, cropped from page 24 and rendered at 400 dpi (`/root/opr-work/S0112/verify/f4a_left-24.png`). The values of D-01, D-02 and D-06 in the table above agree with those in the review within ±1 mΩ, except the one error corrected above.

## 3. Quotations

All 33 claim texts were matched mechanically against `paper_plain.txt` (27 exact, 2 matched as words only, 4 not found). The six that were not exact were checked by hand: A-03 (symbol "µ0Hprobe" spacing), C-01 (page break between "each" and "corresponding"), B-01 ("single-orientation" is printed "singleorientation" at a line end), C-02 ("SOT-induced" printed "SOTinduced"), C-04 ("two-orientation" printed "twoorientation") and E-03 ("side-by-side" printed "sideby-side"). All six are verbatim except for line-end hyphen loss in the extraction. D-02, D-06 and D-07 (the Major findings) matched exactly. Locations of D-02 (p. 9–10; the ⑧ sentence on p. 10), D-06 and D-07 (p. 11) were checked against the page footers in the text. Quotations from sources (C-001, C-002, C-003) were checked in section 1. No quotation was found mislocated.

## 4. Consistency

Before Phase 7 the verdict, severity and confidence of every claim agreed between its scrutiny block, Appendix A and `claims.json` (rebuilt from the blocks with `build_claims.py`). After the change below they still agree, and the headline table (section 9) and section 3 follow the blocks. The counts in the summary (two Major findings, no Critical) match `claims.json` (verdicts 15 Partially Supported, 14 Supported, 3 Unsupported, 1 Cannot Evaluate; severities 2 Major, 15 Minor, 2 Cosmetic).

## 5. Defence pass

There is no Critical finding. Findings rated Major in the review: D-02, D-06, D-07.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (Major; no absolute ΔR zero, so a non-vanishing signal in the compensated state is not shown) | ΔR is defined as R(+5 mT) − R(−5 mT) (Eq. 1), so a constant background drops out; ② and ⑤ are the reverse of each other under reversal of all three sublattices, so for any state-independent term c their signals are c + x and c − x and their difference 2x needs no zero. Fig. 4a (bottom, θH = 90°) shows ② and ⑤ about 10 mΩ apart (±5 mΩ about the mid-point of ① and ④), and Fig. 4a (top) at −60° shows them within 2.5 mΩ, so the amplitude is "tuned by varying θH (Fig. 4a)", as written. | No: the review had read the 90° panel only as "does not label the compensated states" and did not read the levels. | **Verdict raised from Partially Supported to Supported; severity Major → none** (a missing null reference is an optional control, a note; unstated offsets and missing labels are presentation points). Confidence stays Medium: the 90° states are unlabelled and assigned by colour and sequence, and the reading rests on the reversal symmetry. | Results p. 10 ("At θH = 90° (bottom plot of Fig. 4a), all three switching events are again resolved, but with a clearly different ∆R response from θH = −60°") and p. 11 ("whose amplitude can be further tuned by varying θH (Fig. 4a)"); Eq. (1), p. 5–6; Fig. 4a, bottom and top panels (my 400 dpi reading in section 2). The conclusion survives because the offset-free difference is non-zero at 90°. |
| D-07 (Major; "direct electrical readout of a compensated state … central open challenge in AFM spintronics") | The sentence is about the ASI's compensated state, which the paper has just written and imaged ("for this compensated magnetic configuration"); the Abstract and Discussion present the ASI as a "mesoscale platform" and say the response is only "reminiscent of" altermagnets; the paper does not say that the crystal-antiferromagnet problem is solved. | Partly: the review already reads the sentence as a narrower statement about the ASI that stands (D-05) and states that the relation to antiferromagnets is not shown. | none. The rubric test for Major is met: the sentence, a headline claim of significance, presents a capability that "remains one of the central open challenges in antiferromagnetic spintronics" as achieved, while the readout works through three differently oriented, separately switchable sublattices and a probing field (Fig. 2e, C-04), neither of which the paper says is specific to the design; the claim must be narrowed to the ASI to stand. The paper's other conclusions (the ASI platform, D-05, D-08) stand as written. | none cited (the passages p. 11 and Discussion p. 11–12 were read and do not state the limit) |
| D-02 (Major; "all eight states": no ΔR curve or image of ⑧) | The protocol of Fig. 4c is deterministic and each of its operations (a one-sublattice reversal at its own current window, in either direction) is shown elsewhere in Fig. 4a; ⑧ is the reverse of ⑦, which is shown, so "access" to ⑧ follows from sublattice independence (C-02, C-04) and the text describes how it is reached. | Yes: D-02 already says that seven states are shown electrically, that ⑧ follows from the protocol, and that it is not shown by data. | none. The paper itself calls it a demonstration ("demonstrate access to all 2³ = 8 magnetization states", p. 9–10; "sequential access to all eight magnetization states", Fig. 4 caption); the state is not read or imaged, and the rubric treats the missing evidence for a headline claim as Major (the claim survives for seven states). | none cited (p. 10 and Fig. 4a, 4c were re-read and show no curve or label for ⑧) |

Changes of severity or verdict from this pass: D-06 only (Partially Supported, Major → Supported, none). D-07 and D-02 unchanged. Claims that listed D-06 as blocking (D-07, E-01) no longer do: D-07 fails on its own grounds and E-01 on the looseness of the analogy; both keep their verdicts (D-07 Partially Supported, Major, Medium; E-01 Partially Supported, Minor, Low).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02: ⑦ "predicted −10.6" from ① at −3; the prediction is ① − 4.0 = −7.0, which the observation (−7.5) matches | Corrected the number and said they agree | 03_scrutiny/group_D.md | D-02 | no |
| 2 | D-06 and I-1: the review said Fig. 4a does not show a non-zero ΔR in the compensated state; the 90° panel does, as an offset-free difference of ≈10 mΩ between ② and ⑤ | D-06 re-judged Supported / none / Medium; I-1 re-headed and limited to D-07; summary, "what the paper establishes", section 3.2, minor points (note), section 8, section 9, Appendix A and the plain-language paragraph patched; "Blocked by: D-06" removed from D-07 and E-01; E-01 text adjusted; methods Topic 1 and the "effect on verdicts" line updated | 03_scrutiny/group_D.md, 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md, claims.json | D-06, D-07, E-01 | **yes: D-06 Partially Supported, Major → Supported, none**; D-07 and E-01 keep verdict, severity and confidence, lose the blocked-by link |
| 3 | Five outside sources named in phases 1 and 6 (refs. 11, 15, 27, 41, 43) had no entry in `citations.json` | Added C-011 to C-015 (metadata, unverified) and listed them in Appendix B and section 6 of the synthesis; ref. 11 mismatch explained | citations.json, 06_synthesis.md | none | no |
| 4 | Headline count in the summary ("Three findings are Major") | Now "Two" | 06_synthesis.md | D-06 | see 2 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error), and no remaining use of the value −10.6 or of "Blocked by: D-06" (checked with grep).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (Mihajlović 2016; checklist benchmark P-26), C-007 (Feng 2022; benchmark P-28), C-005 (Feng 2022 altermagnet; E-01), C-006 (Spaldin 2008; E-02), C-008 and C-009 (Hu 2023, Kubota 2025; E-06), C-010 (Lehmann 2019; E-03), C-011 to C-015 (background and notices only). The statements resting on them are marked unverified in the synthesis (E-01, E-02, E-03, E-06 and the benchmarks of P-26 and P-28). The Zenodo data record (ref. 45) was not opened. C-001 and C-002 were read as arXiv v1 preprints, not the published versions; C-003 at abstract level.
