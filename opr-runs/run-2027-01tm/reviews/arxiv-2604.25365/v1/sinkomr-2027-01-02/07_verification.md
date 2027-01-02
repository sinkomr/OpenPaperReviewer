# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source the review cites was found to be misattributed, nonexistent or unable to support the statement attached to it. C-005 could not be opened beyond its record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Shoenberg, Nature 142, 874 (1938) | metadata | could not open | — | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (14 sources). Records of all 18 entries matched a DOI or arXiv lookup. C-001 to C-004, C-006 to C-008 and C-013 were compared with the stored full texts or preprints (quotations verbatim). C-009, C-012, C-014 and C-015 were read as abstracts through OpenAlex; C-010 was opened on the publisher's site. C-011's quotation was re-read in its OpenAlex abstract. C-016 to C-018 are records only, added because the reference triage lists them; no statement rests on them.

Added in this phase: C-010, C-012, C-015 to C-018. Reference slips in the paper found on the way: [30] is article 949, not 984; [37] (EuAuAs) is cited in a sentence naming EuAgAs, and its abstract reports no topological Hall effect.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-2: leak fraction, upper peak | 6 % | 17 % | (V(+B) − V(−B))/2 on mismatched branches gives f·Δρzz/2; f = 2 × 0.095/1.1; 0.095 is the height above the −0.025 baseline | no; corrected |
| E-02: leak fraction, lower peak | "more" | about 90 % | 2 × 0.07/0.15 | made explicit |
| E-06: B_eff, cell size | 1.3 T, (56 nm)² | 1.7 T, (49 nm)² | R0 = 3.85×10⁻⁸/7 = 5.5×10⁻⁹ m³/C; ρT/(P R0) = 9.5×10⁻¹⁰/(0.1 × 5.5×10⁻⁹); (h/e)/B = 4.14×10⁻¹⁵/1.73 | no (baseline omitted); corrected |
| E-06: ΔM needed | 0.26–1.1 µB/f.u. | 0.35–2.7 | 0.095 ÷ (0.19, 0.36, 1.5 µΩcm per 5.5 µB) | no; corrected |
| B-01 | factor about 300 | 310–330 | 0.09 × 5/1000 = 4.5×10⁻⁴; 0.14–0.15/4.5×10⁻⁴ | yes |
| B-04, methods: full shielding | 0.003 µB/f.u.; 30 times below Pb step | 0.0028; about 45 times | 4/4π = 0.318 emu/cm³ × 49.1 cm³/mol = 15.6 emu/mol ÷ 5585; step 0.13/0.0028 | first yes; ratio corrected to about 40 |
| C-04: demagnetization | ≤ 0.17 T against 0.8 T | ≤ 0.22 T against 0.9 T | M ≈ 3 µB/f.u. at the upper loop, V = 81.3 Å³, µ0M = 0.43 T, ΔN ≤ 0.5; loop at 3.9 T against about 3 T | no; corrected, verdict unchanged |
| C-06: entropy | +3.8 to 11.4 J/molK, above 17.3 | same | 3.35 × 3.4 = 11.4; C/n for n = 3 to 1; assumes a power law below 3.4 K | yes |
| D-01 | 328 µΩcm at 300 K | 328 | 161 + 304 × (2.222)⁵ × 0.0101 | yes |
| D-02 | 2.1 | 2.12 | 329/155 | yes |
| B-03 | 2.4-fold against 2 % | 2.36; 2.4 % | 13/5.5; 21.0/20.5 | yes |
| A-05 | up to about 8-fold; 53–170 µΩcm at 10 K | 7.6; same | 155/20.5 | yes |

Figure statements re-read at 300 dpi or more: the Fig. 2(e) inset does reach zero and differs from the main panel as stated; Fig. 2(f) and Fig. S1.3(c) show the same data; the upper Hall peaks sit on the hysteretic ρzz transitions; the lower Hall windows contain or overlap the ρzz and M loops and are somewhat wider than the M loop. Only the lower peaks are flat-topped; the review had said all were.

## 3. Quotations

All 34 claim texts were matched with `build_claims.py` against the paper and supplement: 25 exact, 6 as words only (A-01, B-02, B-05, C-06, C-08, D-01; symbols and subscripts), 3 not found (A-04, C-04, C-05). The three were checked by hand: each differs only by a hyphen lost at a line break. Other quotations used by Critical and Major findings are verbatim.

## 4. Consistency

Scrutiny blocks, Appendix A and `claims.json` agree after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | Ref. [22] found a canted non-collinear state by neutrons and ac-susceptibility features; the Hall peaks track the transitions; three backgrounds; analogues | partly; [22]'s neutron result was missing | answered with evidence; stays Unsupported, Critical | — (zero field only; ac evidence called indirect by [22]) |
| E-07 | [22] itself proposed I ∥ [001] as the configuration to test; the claim says only "suggests" | yes for the confound | answered with evidence; stays Unsupported, Critical; "blocked by" removed because it also fails on its own | — |
| E-02 | Bumps are in ρyz itself, survive three backgrounds, antisymmetrization is stated | yes, but the leak estimate was wrong | estimate corrected; stays Partially Supported, Major | — (sweep pairing is nowhere stated) |
| E-03 | The abstract claims one additional specific-heat feature, not one per Hall peak | no | verdict raised to Supported, severity removed | Abstract, "an additional feature in field-dependent specific heat"; p. 7, "this peak arises in the same temperature and field window"; Figs. 3(b,d), 4(c), 5(c). The coincidence holds; the Hall-odd question stays under E-02 |
| A-01 | "Suppresses", not "eliminates"; optimized growth is specified; 450 °C contamination is disclosed | no | verdict raised to Supported, severity removed, confidence Medium; claim text narrowed to the suppression clause ("high-quality" is A-05) | p. 3, "optimized crystal growth using Pb-flux effectively suppresses"; S1.3, Fig. 2(d), S1.3(d). Bi-flux crystals show Au2Bi at every centrifuge temperature, Pb-flux 515 °C crystals show none |
| A-05 | Pb is surface flux, which the paper states; "impurity" means Au2Bi | yes | none; the conclusion says "impurity-free" without that limit | — |
| B-03 | No sharp step; the low-temperature decrease is gradual or instrumental | yes | claim split: "no drop near 2 K" is now B-06 (Supported); B-03 stays Contradicted, Major | — (no instrumental cause is stated) |
| B-04 | No Meissner step down to 1.8 K; no drop in S1.3(d); [22] saw no transition | yes | none | — |
| B-05 | 450 °C (Au2Bi, drop) against 515 °C (neither) is a control | partly | credited in the block; stays Partially Supported, Major; confidence Medium | — ([24]'s Hc2 and volume fraction are not addressed) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Leak fraction omitted the antisymmetrization factor 1/2 and the baseline | 17 % and about 90 % | group_E, synthesis | E-02 | no |
| 2 | B_eff and ΔM omitted the baseline | 1.7 T, (49 nm)²; 0.35–2.7 µB | group_E, synthesis | E-06 | no |
| 3 | Demagnetization used M below the upper loop | ≤ 0.22 T against 0.9 T | group_C, synthesis | C-04 | no |
| 4 | Shielding ratio; "impossible" stronger than shown | about 40; "cannot be right as labelled" | group_B, methods, synthesis | B-01, B-04 | no |
| 5 | All Hall peaks called flat-topped; windows said to "match" | lower peaks only; "contain or overlap" | group_E, synthesis | E-02, E-03 | no |
| 6 | Ref. [22]'s neutron result left out | added | group_E, ref_22, synthesis | E-06, E-07 | no |
| 7 | C-02 implied no cited analogue concerned crystals; [30] does | [30] read and credited | group_C, checklist, synthesis | C-02 | no |
| 8 | B-03 held two statements with different outcomes | split; B-06 added | registry, group_B, synthesis | B-03, B-06 | new claim |
| 9 | Defence pass on A-01 and E-03 | see section 5 | registry, groups A and E, synthesis | A-01, E-03 | yes, both to Supported |
| 10 | "Contradicted in spirit"; "indicate" superconducting inclusions; "carry no information"; "no in-field probe" worded too broadly | reworded | group_A, methods, synthesis | A-05, E-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Au2Bi superconductivity as cited by the paper; B-02 rests on Fig. S1.2 instead); C-016 to C-018 (records only; no statement). The RRR of EuCuAs in [33] was not checked. The published PRB version of the paper was not opened.
