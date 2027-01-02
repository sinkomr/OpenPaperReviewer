# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Some sentences the review attached to sources were tightened (section 6).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019 (19 sources).

Records: all 19 match on lookup (verify_citations.py). The journal records of C-009, C-010 and C-011 were confirmed on Crossref and their DOIs added. Supporting quotations were matched against the downloaded arXiv texts. C-002 and C-007 did not match mechanically (two-column layout, symbols) and were confirmed by reading the passage. The sources behind the Major findings (C-002, C-003, C-004, C-005, C-007, C-008) were opened again at the relevant passages.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-2: QM′ Hall residual | about +40, +10, −35 Ω | +36, +6 to +12, −35 Ω | Fig. 3e rendered at 600 dpi, pixels mapped to its colour bar | yes |
| C-07, I-2: QM Hall residual | about −80 to −100 Ω | −65 to −99 Ω | same; −65 at n 0.75–0.85, −98 at n 0.66–0.75 | yes, roughly |
| C-07, I-2, methods: ordinary term | 600–800 Ω | 805–908 Ω in QM′ | 0.8 T / (n e), n = 0.55–0.62 ×10¹⁶ m⁻² | no, corrected |
| C-07, I-2: slope error matching QM′ signal | 5–10% | 4–5% | 36/905 to 36/805 | no, corrected |
| D-04, I-3: g_orb for a valley switch | 0.45–0.96 | 0.45–0.96 | 42/(115.8 × 0.80); 80/(115.8 × 0.72) | yes |
| D-04, I-3: λ_I needed for g_orb = 3 | about 280 µeV | 278 µeV | 3 × 92.6 | yes |
| D-05 | 92.6 µeV | 92.6 µeV | 2 × 57.88 × 0.8 | yes |
| C-04, I-1: SCH density range | 0.52–0.63 ×10¹² cm⁻² | about 0.52–0.65 | read from Fig. 2a between 0.72 and 1.6 T | no, corrected |
| C-01 | 620 Ω | 624 Ω | 0.8/(8×10¹⁵ × 1.602×10⁻¹⁹) | yes |
| B-03 | 1.14 | 1.14 | 1.6/1.4 | yes; the synthesis wording "15% below" was corrected |

The level structure behind D-06 was also rederived from the paper's formula: with g_s = 1, a valley switch needs 0 < g_orb < 1, and g_orb > 1 gives a spin switch.

## 3. Quotations

All 44 claim texts were compared with the paper by build_claims.py: 35 exact, 2 as words only (C-03, D-06), 7 not found (A-05, C-07, D-02, D-03, D-04, D-05, F-03). The nine were compared by hand with the layout text and are verbatim apart from extraction of symbols. Locations were checked against PDF pages; C-04, C-05, C-06, D-02, D-03, D-05, D-06, E-03, E-04, E-05 and F-01 were mislocated by about one page and are corrected.

## 4. Consistency

No claim differed between its block, the synthesis table and claims.json before the changes below. claims.json was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Extended Data Fig. 3d–f shows the overlap | yes: the figure is not in the PDF | none | — |
| C-04 | Extended Data Fig. 3a,b shows fans in range; SC1's density range overlaps Fig. 3b | partly | density wording corrected | — |
| C-05 | f_ν ≈ 1 on both sides and a continuous boundary | yes, I-1 | none | — |
| C-07 | The 4 K check validates the subtraction; a 1/n error cannot flip the sign with D | partly; 4 K check is absent | second point added to the block | — |
| C-10, C-11, E-06 | QM′ borders SCH and its Hall sign differs from QM's | yes, I-1 and I-2 | none | — |
| D-03 | The sentence is only a side corroboration; the mechanism rests on the Hall sign and the level model | no | severity lowered Major to Minor | p. 11: the SQUID value is offered as "also compatible", after the choice of scenario is made from the Hall sign. The mechanism's weakness is carried by D-04 and D-06, so correcting this sentence leaves every conclusion as it stands |
| D-04 | The net moment may differ from the calculated one | yes, I-3 | none | — |
| D-06 | The sentence says the Hall data favour a valley change, which they do | no | verdict lowered, Contradicted to Partially Supported; severity stays Major | p. 11: the claim is about what the sign reversal favours, "rather than from parent states differing in spin polarization". That part stands as far as C-10 does; the tension is with the quoted moments, not with the paper's measurements |
| E-01, E-02 | The assignment is given "for example" and CSC is used phenomenologically | yes, I-4 | none | — |
| E-05 | "Opposite chirality" means the parents' valley chirality; p. 14 states the limit | partly | verdict changed, Contradicted to Unsupported; severity stays Major | p. 14: the paper says the data do not establish opposite order-parameter chirality. That is an absence of evidence, not data against the statement; the Discussion goes on without the caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 rated Contradicted, though the paper's data do not oppose the sentence | Partially Supported | group_D, synthesis | D-06 | yes |
| 2 | E-05 rated Contradicted on the absence of evidence | Unsupported; authors' reading added; "two paragraphs earlier" fixed | group_E, synthesis | E-05 | yes |
| 3 | D-03 rated Major | Minor; issue I-4 moved to section 4 and I-5 renumbered I-4 | group_D, synthesis | D-03 | severity only |
| 4 | Ordinary Hall term and error fraction understated or overstated | 800–900 Ω; 4–5% | group_C, synthesis, methods | C-07 | no |
| 5 | SCH density range too narrow | 0.52–0.65 | group_C, synthesis | C-04 | no |
| 6 | Bilayer splitting given as 60–80 µeV from C-005 | about 60 µeV, with the 40–80 µeV range it quotes | group_D, synthesis | D-01, D-04 | no |
| 7 | g_s = 1 attributed to the paper's formula without saying it is not stated | stated as the value for an electron spin | group_D, synthesis | D-04, D-06 | no |
| 8 | C-008 quotation defined f_ν but did not support the criterion | quotation replaced by the source's statement of its meaning; sentence reworded | citations, group_C | C-05 | no |
| 9 | Page locations off | corrected (section 3) | registry, group_D, group_E, synthesis, extraction | those listed | no |
| 10 | B-03 percentage in the synthesis | "1.6 T is about 14% higher" | synthesis | B-03 | no |
| 11 | DOIs and years missing in some source entries | added | citations | F-02, E-04, F-03, F-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of works read as arXiv preprints were not opened, and background references of the paper on which no finding rests were not opened (synthesis, Appendix C).
