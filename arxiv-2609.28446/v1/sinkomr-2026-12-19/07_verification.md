# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files and the paper's text and figure crops, not the reasoning that produced them. The texts in `/root/opr-work/S0118/refs/` (the arXiv versions of C-001 to C-007) were re-read and count as opened sources; the journal records were looked up in this phase through Crossref and the arXiv listing.

Order of work: first `verify_citations.py` on a citations.json built from the Phase 4 files and the paper's reference texts (result: 2 matches, 5 mismatches, all of them differences between the preprint and the journal in year, and for C-007 also in title), then `build_claims.py --paper … --write` (40 claim texts, all exact in the paper text), then the reading below.

## 1. Sources

Result "error" or "could not open" only. No source of the review was found misattributed, nonexistent or unsupported. One statement taken from a source was wrong (the review's own conversion of the α orbit of C-005, see §2 and §6); the source itself was cited correctly, so it is recorded in §6 and in the C-005 note and is not a source error. One record note was corrected (C-007).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Terashima et al. [44] | full_text | valid, but the review misreported one number from it (α ≈ 60 T) | none for the source | patched in B-04, D-01, E-05, E-06, I-2, ref_44: α ≈ 0.14 kT, m* ≈ 4.4 me (Table I, MEM); the argument of D-01 and E-06 rests mainly on C-004 and C-007 and survives |
| C-007 | Coldea et al. [38] | full_text (arXiv v1 preprint) | valid; the Phase 4 note said the preprint was only inferred to be the earlier version | none | confirmed: arXiv listing of 1611.07424 gives "npj Quantum Materials volume 4, Article number: 2 (2019)", and Crossref has doi:10.1038/s41535-018-0141-0 with the title cited by the paper; note updated in ref_38 and citations.json; the preprint text, not the journal text, was read |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources, all opened in full text in this run; quotations confirmed by searching the source text files; all seven journal records confirmed in Crossref: doi:10.1103/PhysRevResearch.2.013309, 10.1103/gbfx-x9w1, 10.1103/PhysRevB.96.024511, 10.1038/s41567-019-0694-2, 10.1103/PhysRevB.93.094505, 10.1038/415299a, 10.1038/s41535-018-0141-0).

Added as unverified (records only; Crossref confirmed author, title, year, but the works were not opened): C-008 [29] Sun 2016, C-009 [30] Matsuura 2017 (background for G-01, G-02, F-03), C-010 [43] Kasahara 2012 (benchmark for the torque comparison in C-03 and C-05), C-011 [66] Vannette 2008 (TDO convention in C-01). Their absence from the first citations table was an omission: statements in the review leaned on them. Other papers named only as "not opened" ([1]–[4], [22], [36], [41], [42], [48], [49], [57] and the background list) carry no statement of the review and are not recorded.

Re-opened for Major findings and the quotation check:
- C-002 (I-1, I-3, I-4): "suggesting the stabilization of a spin-density wave phase, which competes with superconductivity"; the introduction lists weak localisation and the Kondo effect, and "Only local probes using Mossbauer and µSR spectroscopy detect a small ordered magnetic moment in FeSe" — found.
- C-003 (I-3, F-03): "no magnetic ordering is found in the substitution-temperature phase diagram"; "is less pronounced in the in-plane resistance"; "the point of the highest slope" — found.
- C-004 (I-2, D-01): "we attribute this Lifshitz transition, caused by the change in topology of the Fermi surface"; "exceeding 40 kbar" — found.
- C-007 (I-2, D-01): "this prominent low frequency could also originate from the inner hole band centered at the Z point"; "in stark contrast to the reconstructed Fermi surface detected in FeSe under applied external pressure" — found.
- C-005 (I-2, E-06): "less than two oscillation periods" — found; the Table I values of α were read, which led to the correction above.
- C-006 (I-4): "M2(H/Hc2 )ln(Hc2 /H)", "just below Tc(H=0T)"; no activation energy and no H^0.5 law — found, and the search for "0.5" as an exponent gave nothing.
- C-001 (I-1): the Kohler's-rule caption is found (with curly apostrophes, which defeated the first plain-text search); it covers x = 0, 0.17, 0.25 as the review says.

## 2. Numbers

Readings off figures were redone on the 400 dpi crops with marker detection (centroids of filled markers; axis calibration from the tick marks) for Fig. 4b, c, and by eye for Fig. 2a–c, f.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, F-01, B-01 (Fig. 2a, b) | +30–55 % upturn at 16 T | +55 % (S1), +32 % (S2) | S1: 42.5/27.5 − 1 = 0.545; S2: 37/28 − 1 = 0.321 | yes |
| B-03, I-1 (Fig. 2c) | ≈ 70 µΩcm between ≈ 15 K and ≈ 2 K at 60 T | 70 µΩcm | 163 − 93 = 70 | yes |
| I-1 (Fig. 4b) | TMI/Ts(H → 0) ≈ 0.22–0.26 vs Tc(0)/Ts ≈ 0.21–0.25 | 0.226 (S1) vs 0.216; ≈ 0.26 vs 0.25 (S2) | S1: t(TMI, 5 T) = (607 − 376)/1065 = 0.217, slope −0.0019/T × 5 T → 0.226; Tc marker at 0 T: (606 − 376)/1065 = 0.216 | yes (difference ≈ 0.01, below the reading error of ≈ 0.01–0.02) |
| I-2, B-04 | ≈ 2.9 periods, resolution ≈ 28 T (83 T, 20–68 T) | 2.93, 28.3 T | Δ(1/B) = 1/20 − 1/68 = 0.03529 T⁻¹; 83 × 0.03529 = 2.93; 1/0.03529 = 28.3 | yes |
| I-2, E-04 | ≈ 1.8 periods, resolution ≈ 39 T (70 T, 20–41 T) | 1.79, 39.0 T | Δ(1/B) = 1/20 − 1/41 = 0.02561; 70 × 0.02561 = 1.79; 1/0.02561 = 39.0 | yes |
| E-06 | masses differ by ≈ 4 combined errors | 4.3 | (1.53 − 1.30)/√(0.05² + 0.02²) = 0.23/0.0539 | yes |
| I-2, B-04 (α orbit of [44]) | "≈ 0.2 % of the zone (≈ 60 T)", conversion with a = 3.77 Å | ≈ 116 T with the one-iron zone of [44] (a = 2.67 Å); Table I: α = 0.139(9) kT | F = (ħ/2πe)·0.002·(2π/a)²: a = 3.77 Å gives 58.2 T; a = 2.67 Å gives 116.0 T | **no**: wrong zone; corrected everywhere |
| E-07 (Fig. 4b, S1, Ts = 52.4 K), TMI | ≈ 0.08 ± 0.07 K/T; p. 2: 1 K/11 T ≈ 0.09 | 0.10 K/T; 0.091 K/T | TMI/Ts 0.2169 (5 T) → 0.1962 (16 T): 0.0207/11 × 52.4 = 0.098; 1/11 = 0.0909 | yes for TMI |
| E-07, Tc line | ≈ 0.67 K/T (t 0.145 → 0.055) | 0.73 K/T | Tc/Ts 0.1474 (5 T) → 0.0498 (12 T): 0.0976/7 × 52.4 = 0.731 | roughly |
| E-07, T*ρ line (not used by the review) | not considered | 0.36 K/T (5–16 T); 0.33 K/T (5–14 T) | T*ρ/Ts 0.199 (5 T) → 0.124 (16 T): 0.075/11 × 52.4 = 0.358; 0.057/9 × 52.4 = 0.333 | new |
| E-07, ratios | "≈ 7 times 0.09, ≈ 3 times 0.22, not 2" | Tc/TMI = 7.4; Tc/T*ρ = 2.0; the paper's 0.22 against 0.33–0.36 for T*ρ | 0.731/0.098 = 7.4; 0.731/0.358 = 2.04 | **no**: "twice" holds for T*ρ; verdict changed (§5, §6) |
| E-07, S2 check | not given | T*ρ ≈ 0.31, Tc ≈ 0.60 K/T, ratio ≈ 1.9 | open markers, Ts = 39.5 K: (0.228 − 0.141)/11 × 39.5 = 0.31; (0.142 − 0.096)/3 × 39.5 = 0.60 | consistent with S1 |
| E-08 (Fig. 4c, P1, Ts = 33.6 K) | 0.04 ± 0.02 K/T | 0.037 (TMI); 0.051 (T*ρ) | TMI/Ts 0.4662 (0 T) → 0.4484 (16 T): 0.0178/16 × 33.6 = 0.037; T*ρ 0.4268 → 0.4025: 0.0243/16 × 33.6 = 0.051 | yes (the paper's 0.05 matches T*ρ) |
| C-04 | 81–87 % of 0.035 | 80.9 %, 86.6 % | 2.83/3.5; 3.03/3.5 | yes |
| E-09 | 0.2–0.5 meV = 2.3–5.8 K | 2.32–5.80 K | 0.2/0.08617; 0.5/0.08617 | yes |
| C-03 | plateau within ≈ 0.3 % | 0.1–0.3 % | Fig. 2f: points at ≈ 3.027, 3.030, 3.030 (× 10⁻²) at 6–10 K; 0.01/3.03 = 0.33 % at most | yes |

The Contradicted verdict (E-07) did not survive the recomputation: it compared the quoted slope with TMI only and left out T*ρ, which is plotted in Fig. 4b and which p. 2 ties to the SDW anomaly.

## 3. Quotations

- All 40 claim texts match the paper's text exactly (`build_claims.py`: 40 exact, 0 as words only, 0 not found).
- 155 quoted strings in 06_synthesis.md, 03_scrutiny and 04_references were matched mechanically against the paper's text and the seven source texts (after normalising quotes, minus signs and spaces). Every quotation attached to a Major finding matched, with these exceptions that were fixed or accepted: in the C-02 block "development of an electronic order" was a paraphrase in quotation marks (now the verbatim "development of a field-induced intrinsic electronic order"); in C-03 "close to the other anomalies" omitted a word (now "close to the other field-induced anomalies"). Accepted, not verbatim, none in a Major finding: "gaps below 1 meV" (D-03 summary and the minor list; the paper has "the gaps are relatively small (below 1 meV)"), "field-revealed" and "nematic A/B" (the review's own labels), "Static antiferromagnetic correlations in the vortex state" and "once superconductivity is quenched" (capitalisation), and the extraction of "H 0.5" as "H^0.5".
- Locations: the pages and figure panels for the Major findings were spot-checked against the paper text (Abstract; p. 2 for the "consistent with previous studies" sentence; p. 3 for the TDO skin-depth sentence; p. 4 for the torque and oscillation sentences; p. 5 for ∆m and the H^0.5 sentence; p. 6 for the slopes; p. 7 for "can contribute to the pairing interaction"). No mislocation found.

## 4. Consistency

Before the corrections every claim had the same verdict, severity and confidence in its scrutiny block, in Appendix A of the synthesis and in claims.json (`build_claims.py`: 0 problems). After the corrections Appendix A, the blocks and the rebuilt claims.json agree again for E-07, C-05 and F-04. Issue headings of section 3.2 now name every claim with severity Major: C-02 and F-01 (I-1), D-01 and E-06 (I-2), F-02 (I-3), E-11 (I-4), F-03 (I-5). Totals in claims.json: 20 Partially Supported, 10 Supported, 6 Unsupported, 4 Cannot Evaluate, 0 Contradicted; 7 Major, 23 Minor; 6 headline claims, all Partially Supported and Major as the rubric's headline rule requires.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | The paper itself says Tp reflects "an increased skin depth due to changes in resistivity" (p. 3); the point of the TDO is that a contactless probe on a third crystal sees the same feature, so it is bulk, and a bulk field-induced anomaly in two probes is what "intrinsic order" means; UTe2 [41] is a precedent. | yes (C-02 block, I-1): TDO shows a bulk resistive feature, but it tracks resistivity, so it is not a second kind of evidence for an order | none; severity kept Major: the sentence states firmly that the anomalies "reflect" an order, its narrowing (to a bulk resistive feature) changes the Results-level conclusion that feeds F-01 | — |
| C-05 (was Major) | The paper calls the anomaly "weak" and says it is only "consistent with" an incipient order (p. 4) and that the order "may also be responsible" (p. 6); the torque is one strand, with the BaFe2(As1−xPx)2 precedent [43]. | partly: the review shows the plateau is ≈ 0.3 % at one field and can be a paramagnetic anisotropy, but rated it Major | severity lowered to Minor (verdict stays Unsupported) | p. 4 "the weak anomaly in the torque amplitude at Tτ is consistent with …" and p. 6 "may also be responsible for the anomaly observed in the torque data": the paper hedges the inference, and F-01 stands or falls on the upturn and the missing magnetic probe (I-1), which keeps its Major rating; with the torque argument removed every conclusion stands as written |
| D-01 (Major, headline) | The same slow orbit marks the reconstruction in FeSe under pressure [44]; [38, 39] found it in the nematic B phase; the paper says "consistent with", not "proves"; m* = 1.53 me is light, as for a small pocket. | yes (D-01 block, I-2): [39] and [38] give it a normal-state origin in samples with no order expected, and no orbit is followed across TMI; the review also relied on a wrong α value from [44], now corrected (α ≈ 0.14 kT, m* ≈ 4.4 me, different from 83 T, 1.5 me), which removes one supporting sentence but not the argument | none (headline, narrower form stands: Major) | — |
| E-06 (Major) | 83 T and 70 T are "strikingly similar", the paper writes "implying", not "proving"; both are very slow oscillations that appear only in the nematic phase near its end. | yes (E-06 block): 13 T difference is within the 28–39 T resolution of the windows, masses differ by ≈ 4 σ, and the same orbit exists in nematic samples without SDW [39] | none; kept Major: it is the oscillation leg of the F-02 comparison and equates two ground states | — |
| E-11 (Major, headline) | A factor-10 smaller ∆m with an H^0.5 law is a quantitative statement about the weakness of the order, hence "incipient"; the paper says "establish the incipient nature". | yes (E-11 block, I-4): ∆m shows a weaker upturn, not an SDW; the precedent [45] does not contain the law (C-006) | none (headline) | — |
| F-01 (Major, headline) | The abstract says "evidence for", "incipient"; three probes agree; the pressure case [27] is the same group's established assignment; the Discussion calls the SDW "fragile". | yes (F-01 block, I-1): no magnetic probe, alternatives untested, [27] calls its own assignment a suggestion (C-002) | none (headline) | — |
| F-02 (Major, headline) | The abstract says "Direct experimental comparisons … demonstrate"; the pressure SDW in FeSe0.96S0.04 is published [27, 35]. | yes (F-02 block, I-3): both SDW assignments rest on resistivity; differences in zero-field upturn, ∆m, TMI/Ts and slopes | none (headline) | — |
| F-03 (Major, headline) | Ts falls from ≈ 90 K (FeSe) through 52 and 40 K to 34 K under pressure while the feature appears and strengthens; the Discussion says chalcogen height and disorder also matter. | yes (F-03 block, I-5): three states only; P1 and S2 have similar Ts and different features, so Ts does not set the strength | none (headline) | — |
| F-04 (was Major) | The Discussion states it as "can contribute to the pairing interaction" (p. 7) and "could coexist" (p. 6); the abstract clause is an outlook. | partly: the review notes the hedge but rated it Major | severity lowered to Minor (verdict stays Unsupported, High) | Discussion p. 7 "can contribute to the pairing interaction": no conclusion (title, F-01, F-02, F-03) depends on the abstract clause, so removing it leaves every conclusion standing |
| E-07 (Contradicted, Minor) | "Resistivity anomaly" in Fig. 4b can be T*ρ; its slope is ≈ 0.3 K/T and the Tc line moves twice as fast. | no: the review compared TMI only | verdict changed from Contradicted to Partially Supported (Minor kept) | p. 2 (T*ρ "previously used to define the SDW anomaly in resistivity in BaFe2As2 [40]", "similar trends") and Fig. 4b (T*ρ markers): "twice" holds for T*ρ (ratio 2.0); the value 0.22 K/T is 30–40 % below the Fig. 4b slope and the anomaly is not named, so the claim is only partly supported |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-07 was judged Contradicted by comparing the quoted slope with TMI only; Fig. 4b also plots T*ρ (≈ 0.36 K/T), for which "twice as fast" holds | Block rewritten with the Phase 7 readings; verdict Partially Supported, Minor, Medium; group summary counts corrected (0 Contradicted) | 03_scrutiny/group_E.md, 06_synthesis.md (section 4 bullet, Appendix A), 00_extraction.md (Q-3 note), claims.json | E-07 | yes: Contradicted → Partially Supported |
| 2 | The review gave the α orbit of [44] as ≈ 0.2 % of the zone ≈ 60 T (two-iron cell); [44] uses the one-iron zone and lists α ≈ 0.14 kT with m* ≈ 4.4 me | Value corrected; the claim that "a pocket of this size exists without SDW" removed; the argument rests on C-004 and C-007 | 03_scrutiny/group_B.md (B-04), group_D.md (D-01), group_E.md (E-05, E-06), 06_synthesis.md (I-2), 04_references/ref_44.md | B-04, D-01, E-05, E-06 | no |
| 3 | C-05 rated Major although the paper hedges it ("weak", "consistent with", "may also be responsible") and the conclusions stand without it | Severity lowered to Minor with the severity note; removed from the heading of I-1; added to the minor list | group_C.md, 06_synthesis.md (heading I-1, text, section 4, Appendix A), claims.json | C-05 | severity only |
| 4 | F-04 rated Major although it is an abstract outlook the paper hedges in the Discussion and no conclusion depends on it | Severity lowered to Minor with the severity note; removed from the heading of I-5; added to the minor list | group_F.md, 06_synthesis.md (heading I-5, text, section 4, Appendix A), claims.json | F-04 | severity only |
| 5 | Sources [29], [30], [43], [66] carried statements of the review but had no citation entry; the Phase 1 record lookups were incomplete; the C-007 note said the preprint relation was only inferred | C-008 to C-011 added as unverified (metadata); all seven journal records confirmed; C-007 relation confirmed; Appendix B, section 6 and Appendix C of the synthesis updated | citations.json, 06_synthesis.md, 04_references/ref_38.md | — | no |
| 6 | Two quotation marks in the C-02 and C-03 blocks were paraphrases | Replaced by the verbatim wording | 03_scrutiny/group_C.md | C-02, C-03 | no |
| 7 | I-3 quoted the ambient slope as ≈ 0.08 K/T | "≈ 0.08–0.10 K/T" (TMI, Fig. 4b readings 0.10; p. 2 text 0.09) | 06_synthesis.md | F-02 | no |

Final sweep: after corrections, a search of every phase file for "≈ 60 T", "0.2 %", "3.77", "Contradicted", "0.08 K/T" and the old severities of C-05 and F-04 found no remaining use of the wrong α value, and the only mentions of Contradicted are the note in the E-07 block recording the change and the rubric-style counts of 0; no source is marked as an error.

## 7. Outcome

Citation verification: partial.

Seven sources (C-001 to C-007) were opened in full text and confirmed, with journal records confirmed in Crossref. Four sources are recorded as unverified (records only): C-008 [29] and C-009 [30] (background to G-01, G-02, F-03), C-010 [43] (torque benchmark in C-03 and C-05, both now Minor or lower in weight), C-011 [66] (TDO convention in C-01). No Critical severity and no Contradicted verdict remains, so none rests on an unverified source. Statements that rest on unverified sources: the torque benchmark in C-03/C-05, the TDO reading in C-01, the background in G-01, G-02, F-03, and G-04 (Supported, Low confidence, rests on the field's general knowledge since [1]–[4] were not opened).

Left unresolved: the supplementary figures S1–S13 and Table S1 were never available, so A-03, B-04, E-04 and E-09 stay Cannot Evaluate; the journal text of C-007 was not read (preprint only); the readings off Fig. 4b, 2 and 3 carry the stated reading uncertainties.
