# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was misattributed, nonexistent or unopenable. No entry has status corrected or removed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-011 (11 sources). C-012 to C-018 were added in this phase for paper references the review names; they are unverified (not opened). Quotations of C-001, C-002, C-004, C-005, C-007 and C-008 matched the source text mechanically; C-003 and C-006 were matched by hand. The C-003 quotation as first recorded was not the arXiv wording and was corrected. C-009 to C-011 were confirmed at abstract level.

Records: authors, venue and identifiers agree for the sources looked up. The record script reports a year difference for C-003 and C-008 because arXiv gives the posting year (2001, 1999); the journal years cited (2002, 2000) agree with Crossref. Its arXiv lookups for C-002, C-004, C-005 and C-006 timed out or were rate-limited; C-002, C-004 and C-006 were checked against Crossref, and C-005 against the Crossref record of the journal article and the arXiv text.

Other references of the paper appear only by number in the Phase 1 triage; Phase 1 now says they were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | 4.5×10⁵ at γ = 110; Eq. 1 scaling | 4.0×10⁵ with Bσ = 18 T | σab = σc (Bσ √2 π γ² s²/Φ0)² = 0.073 × (18 × 34.99)² = 2.9×10⁴ (4.5×10⁵ uses the plotted 3.3×10⁴) | yes, within reading error |
| D-04 | ≈2×10⁴ (γ=50), 8×10⁴ (70), 7×10⁵ (125) | 2×10⁴, 7–8×10⁴, 7×10⁵ | (γ/110)⁴ × (Bσ(γ)/Bσ(110))² | yes |
| F-01 | ρff ≈ 380 Ω cm | 380 Ω cm | 36/(36+3.3²) = 0.77; × 1/σc (500 Ω cm) | yes |
| F-01 | "about 20 times the normal state just above Tc" | 13–20 times | 380/30 near 80 K; 380/20 at 100–120 K (lat. Figs. 4, 6 read by eye) | no; corrected |
| C-02 | minima at n+0.02 / 0.26 / 0.35 | same | rerun of the Fig. 3D digitisation | yes |
| C-02 | drawn axis w ≈ 5.25 µm | 5.24 µm | ticks 50 and 70 give 0.1700 T per quantum; Φ0/(2 × 11.6 Å × 0.1700 T) | yes; s = 11.55 Å with w = 5.27 µm also reproduces it |
| D-02 | 1.6×10⁵ (70 K), 8×10⁴ (50 K), 3.3×10⁴ (2 K) | same | Fig. 2D re-read | yes |
| B-01 | 22× (Od67K) | 21.8 | 5.35/0.245 | yes |
| B-05 | 2.9; about 2 like-for-like | 2.9; 2.1 | 213/73; 213/100 | yes |
| B-10 | 0.084 Ω cm, ≈80 times | 0.084, 81 | 0.7 × 18/150; 6.8/0.084 | yes |
| C-01 | 1.03 Φ0 | 1.030 | 0.169/(Φ0/(2 × 11.6 Å × 5.43 µm)) | yes |
| C-05 | 1.9 km/s; 299 km/s | 1.88; 299 | 39 µV/(18 T × 11.6 Å); c s/(2λab√12) | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text: 34 exactly. B-07 (a line-break hyphen) and D-04 (a typeset fraction) were checked by hand and are verbatim. The paper quotations used in the Major findings match.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks after repair, and the synthesis table was edited to the same values. The validator's result is the final check. Group E and F verdict counts were updated.

## 5. Defence pass

Every finding rated Major before this phase, and the Contradicted ones.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | γ comes from direct λc measurements; the variation is acknowledged; the low values are a bound and one older fit | no | severity lowered, Major to Minor | p. 5 and Fig. 2 caption (λc = 19 ± 2 µm; shaded γ range), p. 27. No headline or concluding claim rests on 4×10⁵; a missing uncertainty leaves the conclusions standing |
| E-02 | few refers to density; lifetime offsets it in-plane; edge pinning is not damping | partly | verdict Partially Supported to Supported; severity removed (was Major) | p. 4 (quasiparticles gapped except near nodes), p. 6 (density falls, lifetime grows), p. 26 (surface pinning). The mechanism is established theory, tested in BSCCO (C-001, C-002) |
| E-05 | commensurability with the full width needs coherent phase across it | no | verdict Partially Supported to Supported; severity removed (was Major) | p. 7, Fig. 3D, fig. S6. The claim is coherence within the planes, not zero in-plane resistance, which stays under E-06 |
| E-06 | intrinsic pinning: in-plane current cannot move the lattice without Abrikosov-like cores | partly | kept Unsupported, Major; argument added; confidence High to Medium | p. 8 gives the argument, not a measurement |
| F-01 | BSCCO's normal state would rise too, so no excess over it can be shown | partly | verdict Contradicted to Partially Supported; severity Major to Minor; ratio corrected | p. 5 (normal-state insulating behaviour; prior work credited with the principles). The Tl2201 results stand; the novelty framing is judged under F-02 |
| F-02 | on Fig. 4's axis BSCCO cannot be placed above its normal state | no | kept Partially Supported, Major; reply added: it supports a first clean demonstration, a narrower statement | Fig. 4; p. 5 |
| A-02 | "match" may refer to temperature dependence only | no | kept Contradicted, Minor; reply added | p. 3 does not limit the statement to temperature dependence |
| D-02 | end points (normal state and 2 K) are similar | no | kept Contradicted, Minor; reply added; confidence High to Medium | Fig. 2D still shows a peak and a fall between |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 block and ref 7 note said the 85 K device lay outside ref. 7's range | Ref. 7 tabulates devices up to 86 K, and its bulk set includes refs. 4, 13 and 14 | group_A, ref_7, synthesis | A-02 | no |
| 2 | A-01 said ref. 7 did not concern these devices | Its tables list devices of nearly the same size; its structural data are not shown to be from them | group_A | A-01 | no |
| 3 | BSCCO ratio stated as about 20 times just above Tc | Roughly 13–20 times | group_F, ref_10, synthesis | F-01, F-02 | yes (F-01, with the defence pass) |
| 4 | C-02 did not say that the drawn axis puts the minima at integers, or that s rounding explains the offset | Both stated | group_C, synthesis | C-02 | no |
| 5 | Defence-pass outcomes above | Blocks, synthesis sections 1–4, 8, 9 and Appendix A rewritten; checklist close-out updated | groups D, E, F; 05; 06 | D-04, E-02, E-05, E-06, F-01 | yes |
| 7 | Unopened paper references named by the review had no citations entry | C-012 to C-018 added as unverified | citations.json, 06 | — | no |
| 6 | C-003 quotation not verbatim | Replaced with the arXiv wording | citations.json, ref_11 | — | no |

Final sweep: no source has status removed or is marked as an error; no phase file still uses the old issue numbers or the "about 20 times" BSCCO ratio as the reviewer's finding.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. 32 (λab = 168 nm), which enters γ and hence σab (A-05, D-04, C-05); refs. 4, 13 and 14, known here only through ref. 7's comparison (A-02); refs. 22 and 25 (E-07); ref. 58 (microwave benchmark, not used for a verdict). C-005 and the other arXiv sources were read as arXiv versions, not the published ones.
