# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. Valid: C-001 to C-013 (13 sources).

Records: `verify_citations.py` reported 12 matches for C-001 to C-012. C-013 (paper reference [4], cited by the review but missing from the table) was added after its title, authors, volume, year and abstract were opened through OpenAlex. Its record carries an author correction (doi:10.1038/s41467-024-48325-x), opened: it only adds a funding acknowledgement. Two entries were tightened without being errors: the access level of C-003 (only abstract and introduction had been read) and the quotation of C-006 (it was the opening sentence of the abstract, not the one about the bottleneck).

## 2. Numbers

Figure 2 was rendered at 450 dpi and the ZFC curves were digitized again, independently (median blue pixel per column, linear fits).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-01: flat slope at 140 K | 0.090 μemu cm⁻² K⁻¹ | 0.092–0.102 | fits over 30, 20, 10 K windows | yes, within reading error |
| I-1, D-01: rippled slope at 140 K | 0.081 | 0.082–0.101 | same | yes |
| D-01: rippled/flat at 140 K | about 0.8–1.1 | 0.88–0.99 | ratio per window | yes |
| I-2, B-04: maximum over following minimum | about 20 % | 15–23 % | flat curve, 30 and 20 K windows | yes |
| B-04: film ratio | nearly fourfold | about 4 | 0.109/0.027 | yes |
| D-01: shallow maximum in (b) | about 0.016 | 0.012–0.018 | 0.093–0.095 minus 0.081–0.077 | yes |
| I-1: plotted derivatives at 140 K | factor about 7 | about 7 | (184n/10)/2.6n; the value in (c) is small and read to about ±1n | yes; wording clarified |
| D-01: slope over plotted value | 5–6 and 22–38 | about 5 and 30 | 0.095/18n; 0.084/2.6n | yes, roughly |
| B-01, I-3: 300 K over 5 K Msat | 42 % and 31 % | 42 % and 31 % | 390/930; 370/1180 (Fig. 3 read again) | yes |
| B-01: moment per formula unit | 4.1 and 1.7 μB | 4.1 and 1.7 | 930e-6/1.1e-6 cm × 45.3 Å³ / μB | yes |
| C-01: average pump power | 18 mW | 18.1 mW | 450 μJ/cm² × π(4 μm)² × 80 MHz | yes |
| C-01: heating | 2–15 K; 15–60 K | 2–15 K; 15–61 K | P/(πκa); AF/(Cd) with the stated assumptions | yes |
| A-04: thickness | 115 Å | 115 Å | λ/(Δ(2θ) cos θ) | yes |
| A-03, A-05: peak angles | 32.10°, 67.14°, 112.1° | same | Bragg law, c = 5.572 Å | yes |
| E-02: 200 K excess | 10–15 % | 12–17 % | 1040/930; 1040/890 | no; corrected |

## 3. Quotations

All 39 claim texts were matched against the plain-text extraction. 36 matched directly; B-02, C-02 and C-06 matched once line-break hyphens were removed, so all are verbatim. Quotations of the paper in the blocks of Critical and Major findings were checked; one in the synthesis ("same qualitative features") was not verbatim and was corrected. The Cooley passages behind F-02 and B-01 were read in the source text.

## 4. Consistency

`build_claims.py` found no difference between blocks and `claims.json` before the corrections; `claims.json` was rebuilt afterwards. F-04 confidence changed from High to Medium in the block, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | The flat membrane has a maximum near 141–150 K followed by a fall (Fig. 2(b)); the rippled piece has none (Fig. 2(c)), which is suppression. | partly | none: the difference is real in the digitized curves but small, seen in one piece each, with no strain value; the pieces also differ above 240 K (no tail or step in (c)), so rippling is not isolated | — |
| D-02 (Critical) | A deliberately rippled piece behaves differently; a first demonstration needs no dose series (Sec. II, "first demonstration"). | yes, in D-01 and D-02 | none: "first demonstration" does not supply the missing attribution | — |
| D-03 (Critical) | A platform statement is forward-looking; release and magnetism of the membranes are shown (Figs. 1(d), 2(b), 3(b)). | yes, in D-03 | none: the claim says "establish" for both detection and strain tuning; neither is shown on a membrane, and release with retained magnetism is not a narrower form of that claim | — |
| B-04 (Major) | The derivative of (b) peaks at 141 K. | yes, I-2 | none: a weak maximum survives, which is why the claim is Partially Supported and not Unsupported | — |
| B-05 (Major) | Sec. II itself reports a more heterogeneous response and pinched loops. | partly | none: the text places the difference near 200 K and does not mention the changes at 5 K (ZFC sign, coercivity, remanence ratio) | — |
| B-01 (Major) | Only "key features" (onset, 140 K kink) are claimed to match, not coercivity or moment. | yes | none: the moment above Tc bears on what the magnetometry measures and is not addressed in the paper | — |
| A-01 (Major) | The in-plane lattice constant comes from a reciprocal space map (Sec. II); exfoliation preserves crystals. | yes, A-01 | none: the map is of the supported film and was not supplied; no diffraction after release | — |
| C-01 (Major) | The 147 K point has small error bars and stands well above its neighbours (Fig. 2(a)). | yes | none: position and heating are still open | — |
| C-03 (Major) | The claim is of compatibility with small volumes (Sec. III). | yes | none: no membrane or null sample was measured | — |
| C-06 (Major) | The paper says "putative" and concedes that reorientation also affects scattering (Sec. II). | yes | none: it still says the data "favor" SDW over reorientation; the hedged form is what survives, which is Major rather than Critical | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The account of the derivative scaling was unclear and did not mention that unstated sample area could explain the offset | Reworded | group_D, synthesis | D-01 | no |
| 2 | Msat excess at 200 K given as 10–15 % | 12–17 % | group_E | E-02 | no |
| 3 | Inexact quotation "same qualitative features" | "same qualitative magnetic features" | synthesis | B-05 | no |
| 4 | Paper reference [4] cited without a table entry | Added C-013, abstract opened; synthesis sections 6, Appendix B and C updated | citations.json, synthesis | D-04 | no |
| 5 | C-003 recorded as full text | Recorded as abstract; F-04 confidence Medium | citations.json, ref_2, group_F, synthesis | F-04 | no (confidence only) |
| 6 | C-006 quotation did not show the supported statement | Replaced with the bottleneck sentence | citations.json | C-04 | no |
| 7 | 5 K moment above the bulk value not discussed | Note added to B-01 literature | group_B | B-01 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read at abstract level only (see `citations.json`); the supplementary material of the paper was not available, which is a limit of the review rather than an outside source.
