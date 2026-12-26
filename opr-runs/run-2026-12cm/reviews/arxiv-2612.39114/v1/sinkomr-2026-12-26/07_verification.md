# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records looked up with `verify_citations.py`: C-001 to C-006 match; C-007 has no identifier. The recorded quotations of C-001 to C-005 were matched mechanically against the downloaded preprints; the passages behind the Major findings and Contradicted verdicts (C-003, C-004) were reread.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Pisarev et al. 1971 [52] | none | could not open | — | kept as unverified; no value is taken from it directly |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). C-006 ([32]) had been mentioned without a table entry and was opened in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 colour maxima (Fig. 2, rendered) | 1.3×10⁻⁴, 8×10⁻⁵, 1×10⁻⁵ mV; 13-fold | same | 1.3×10⁻⁴/1×10⁻⁵ = 13 | yes |
| B-01 normalized | 1.8, 2.7, 3.3 ×10⁻⁴; rise 1.8 | 1.81, 2.67, 3.33; 1.84 | maxima / 0.72, 0.30, 0.030 | yes |
| B-04 finesse rise | about 3 | 2.8 to 3.3 | 9.4/3.4; 12.1/3.7 | yes |
| E-05 linewidth (Fig. 3c) | 0.10-0.12 nm, 13-15 GHz | 0.10-0.13 nm, 13-16 GHz | cΔλ/λ² at 1545.3 nm | widened |
| E-05 linewidth (Fig. 5b, the splitting data) | not read | about 0.13-0.19 nm, 16-24 GHz | half-height widths of plotted lines at 600 dpi; rough | added; strengthens finding |
| E-05 splitting | 5 GHz | 5.15 GHz | 0.041 nm | yes |
| B-10 widths | 0.12 and 0.104 nm | OR 0.11-0.129, OD 0.099-0.119 nm | drawn curves, and Lorentzian fits to plotted pixels with free or fixed baseline | no: difference 8-25% |
| D-05 offset | 2.1 GHz | 2.14 GHz | 0.017 nm at 1545.32 nm | yes |
| D-07 estimate (behind D-05) | Δn 4×10⁻⁵; 0.1 GHz; FSR difference below 0.1 MHz | 4.4×10⁻⁵; 0.094 GHz; 73 kHz | 900 MHz scaled by 22.4/2 then 11/994 | yes |
| A-04 Fig. 2a spacing | 1.15-1.17 nm | 1.13-1.15 nm | three-period spans of weak and strong peaks | yes, within ±0.03; neither is 1.21 |
| A-05 reflectances | 0.37%, 13.9%, 10.2%; minimum 0.62 | same | Fresnel and Airy | yes |
| B-07 field at 4 GHz | 800 Oe | 800 Oe | Kittel formula | yes |
| E-03 tuning rate | 0.23 GHz/nm | 0.23 | 0.3 GHz / 1.3 nm | yes |

## 3. Quotations

All 39 claim texts were compared mechanically. A letters-only match found all but A-03, which is split by a page break and figure text in the extraction; it was checked on the rendered pages 3-4 and is verbatim. The others reported by `build_claims.py` differ only in symbols, hyphenation or line breaks. The p.2 passage now cited for E-06 was checked in the text.

## 4. Consistency

A-01 gave the transmission Q as 12,700 in its title and table row and 12,900 in its block and synthesis; now "about 13,000". No other verdict, severity or confidence differed. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Signal peaks on resonance, and Fig. 2a marks it above a "generic MO" level; smaller absolute voltage reflects less transmitted light | partly | answered: the panel is ambiguous and not normalized; per-transmission gain stays unquantified; unit discrepancy between Figs. 2 and 3 added. Major kept | — |
| B-04 | A textbook expectation given as explanation; abstract and conclusion do not state proportionality | partly | answered: p.4 highlights it as the reason for enhancement and gives only a qualitative argument. Major kept, a judgement call | — |
| E-05 | Claim says "potentially"; magnon frequency is field-tunable, so discrete splittings can be matched; DBR mirrors would narrow lines | no | answered in part: the "only in steps" objection dropped from the finding. Linewidth objection stands, as the paper does not compare it with the splitting. Major kept | — |
| E-06 | "Platform for exploring" and "opportunities" claim no efficiency or coupling rate | no | answered: p.2 defines the platform by cavity-enhanced MO and triple resonance; finding now blocked by B-01, E-05. Major kept | — |
| D-05 (Contradicted) | p.6 speaks of an FSR difference, not the mode splitting | no | answered; confidence High to Medium, since it uses a scaled estimate | — |
| B-10 (Contradicted) | "Matches" is loose; both are about 0.1 nm; the difference depends on the baseline | no | verdict lowered to Partially Supported; severity stays Minor | Results p.4 and Fig. 3c: both lines round to the stated 0.1 nm and overlap in shape, so a similar width is established; equality is not |
| A-04 (Contradicted) | 1.21 nm is a slip for the calculated value; the point is that both ladders share a spacing | yes (strongest reading) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-10 read as a 15% contradiction from one baseline choice | range of widths; Partially Supported | 03, 06, 00, claims.json | B-10 | yes: Contradicted to Partially Supported |
| 2 | E-05 gave stepwise availability as a limit, though field tuning allows matching; Fig. 5b widths not used | rewritten | 03, 06 | E-05 | no |
| 3 | E-06 lacked its dependence on B-01 and E-05 | Blocked by added | 03 | E-06 | no |
| 4 | Thousandfold mismatch between Fig. 2 and Fig. 3 voltage labels noted in Phase 0 but not carried forward | added as caveat | 03, 06 | B-01 | no |
| 5 | B-04 said no derivation; p.4 gives a qualitative argument | "no quantitative derivation" | 03, 06 | B-04 | no |
| 6 | D-05 confidence and basis; D-07 wording mixed FSR difference and mode splitting | Medium, C-004 added; reworded | 03, 06 | D-05, D-07 | no |
| 7 | A-01 transmission Q stated inconsistently | about 13,000 | 03, 06 | A-01 | no |
| 8 | [32] and [52] cited without table entries | C-006, C-007 added; E-01 basis extended | citations.json, 03, 06 | E-01, D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Pisarev [52]), which underlies at second hand the Cotton-Mouton scale that [31] (C-004) estimates and that D-05 and D-07 use.
