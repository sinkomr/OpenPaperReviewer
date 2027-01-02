# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 9 of 9 records match; titles the script could not compare (C-002, C-003, C-006, C-008, containing markup) agree by eye. Source texts were checked in the copies read in Phase 4.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wimmer et al. 2021 (arXiv:2011.07052v2) | full_text | error | unsupported | The review quoted the source's summary of earlier work and said the source contradicts the paper's prediction statement. The source's own calculation finds ideal antiferromagnetic MnSb2Te4 a topological insulator. E-04 redone; citation corrected. |
| C-006 | Murakami et al. 2019 | metadata | could not open (Phase 4 search logged) | — | stays unverified; no verdict rests on it |
| C-007 | Orujlu et al. 2021 | metadata | could not open (Phase 4 search logged) | — | stays unverified; no verdict rests on it |
| C-008 | Kochetkova et al. 2025 | metadata | could not open (Phase 4 search logged) | — | stays unverified; no verdict rests on it |
| C-009 | Kruger and Moser 1967 | metadata | not opened | — | stays unverified; only a remark on its title rests on it |

Valid: C-001, C-002, C-004, C-005 (4 sources; quotations found in the source texts).

## 2. Numbers

Figure values were re-read from pages rendered at 220 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-3 | gap: Mn 17, Sb 32, Te 51 at% | Mn 17, Sb 32, Te 51 | Fig. 3b at 1.35 nm; sum 100 | yes |
| B-02 | Mn at gap shows no distinct peak | small local maximum, about 1 at% above flanks (15.5-16.3), at each gap | Fig. 3b | no; block and I-3 reworded |
| B-04, I-1 | Sb planes 39.5 / 37 at% Sb, 18 / 20 at% Mn | 39.5 / 37, 18 / 20 | Fig. 3b | yes |
| B-04 | Table S5.2.2 about 1σ (Mn), 0.6σ (Sb) | 1.0, 0.63 | 1.75/√(1.29²+1.18²); 2.57/√(2.79²+2.96²) | yes |
| B-05, I-1 | 0.70 Δx; 7 % for Δx = 0.1 | 0.702; 7.0 % | 1 − (25/51)^1.7 = 1 − 0.298 | yes |
| C-07, synthesis §2 | H = 764, 712, 630, 664, 641 A/m; about 0.85 mT | 764, 720, 630, 667, 644 A/m; mean 0.86 mT | (H/m from Fig. 4e: 0.55, 0.85, 1.38, 1.86, 2.80 ×10¹¹) / (1/m from Fig. 4f: 0.72, 1.18, 2.19, 2.79, 4.35 ×10⁸); µ0H = 4π×10⁻⁷ H | yes, within reading error |
| C-07 | moment changes sixfold | 6.0 | 4.35/0.72 | yes |
| C-05 | slopes 3.3e9, 1.9e9 per K | 3.3e9, 1.9e9 | 4e11/(145−23.3); 3.77e11/(200−4.1) | yes |
| A-02 | MnSb4Te7 (003) near 11.2° | 11.16° | d = 23.76/3 Å; 2 asin(1.5406/2d) | yes |
| A-04 | Mn 14.5, 14.7, 17.5 at% | same | Fig. 3d; Sec. 3.1; Table S5.2.1 | yes |

## 3. Quotations

All 48 claim texts were matched against the paper: 46 exact, 1 as words only (D-09), 1 not found (A-05). A-05 and D-09 were checked by hand: both are verbatim and split by a page break in the text extraction. Source quotations for C-001 to C-005 were found in the source texts (C-003 replaced, see above).

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found beyond those made and propagated in section 6. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Te planes show no asymmetry, which a tilt or scan artefact might also produce; it recurs in all layers and a second region | partly | answered: counts in their favour but is not a control; Major kept | — |
| B-02 | Mn has a small maximum at every gap | no | answered: it mirrors a Te dip in percentages summing to 100; confidence High to Medium; Major kept (shown as a finding in Fig. 3b and Sec. 3.1) | — |
| B-08 | 62 days at 600 °C makes a kinetic origin unlikely (Sec. 3.1) | yes (slow cooling, no series) | none | — |
| D-11 | "Suggests", and "it" means the asymmetry, not seen in the film (Sec. 3.2); "suppressed" can mean reduced; Mn appears only in the middle layer of the film (S5.3) | partly | verdict Contradicted to Unsupported: some mixing in the film does not contradict suppression. Major kept: the Conclusion's growth-condition statement still lacks evidence | Supporting Information S5.3 and Fig. S5.3 caption; Sec. 3.2, p.5: no measurement shows more mixing in the film than the claim allows |
| C-10 | Only consistency with published ferrimagnetism is claimed (Sec. 4.1, p.7; Conclusion) | partly | answered; confidence High to Medium; Major kept because the headline wording "strong evidence" needs narrowing | — |
| C-12 | The coupling is hedged and no conclusion uses it | no | severity Major to Minor; verdict unchanged. The identification itself is already carried by B-02 | Sec. 4.1, p.7 ("may further enhance"); Conclusion, p.7, rests the ferrimagnetic properties on [27] and does not mention interstitials, so every conclusion stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Wimmer misread as contradicting the paper | E-04 rewritten; source status corrected; reference note, synthesis and group count updated | group_E, ref_30, 06, citations, claims | E-04 | Contradicted to Partially Supported (Minor kept) |
| 2 | D-11 judged Contradicted without data that contradict it | Block and I-2 rewritten | group_D, 06, claims | D-11 | Contradicted to Unsupported |
| 3 | Gap Mn maximum not acknowledged | Block and I-3 reworded | group_B, 06, claims | B-02 | no; confidence Medium |
| 4 | Te-plane reply unanswered | Added to block and I-1 | group_B, 06 | B-05 | no |
| 5 | Consistency-claim reply unanswered | Added to block | group_C, 06, claims | C-10 | no; confidence Medium |
| 6 | C-12 rated Major for a hedged remark that duplicates B-02 | Severity lowered | group_C, 06, claims | C-12 | no; Major to Minor |
| 7 | Remark on [48] not marked as resting on an unopened source | Marked | 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the erroneous reading of C-003.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (mentioned in C-10 as reporting ferrimagnetism, marked not read), C-007 (reference XRD pattern, not relied on), C-008 (mentioned in B-02 and C-12, marked not read), C-009 (remark that reference [48]'s title does not match its use).
