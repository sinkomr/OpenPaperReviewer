# Verification log

Done in a fresh context: yes
Web access: yes (some hosts are blocked by the session's network settings; no block was worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Hild et al., Surf. Sci. 512, 117 (2002) | metadata | could not open | none | kept as unverified; no verdict rests on its content |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-014 (13 sources).

- Record lookup (`verify_citations.py`): 13 records match. C-006 was reported "not found" because the script cuts its DOI at "<"; the full DOI was confirmed on OpenAlex (authors, title, year, volume, pages).
- Quotations for C-002, C-003, C-004, C-005 and C-009 were matched against the full texts. Abstracts of C-001, C-006, C-007, C-008, C-011 and C-012 were re-read on OpenAlex. C-010 and C-014 rest on the recorded abstract quotations (no Major or Contradicted finding depends on them alone).
- C-012: the Crossref and OpenAlex records list no author; the author name was confirmed from a web search result for the article PDF.
- C-005: Fig. 6(a) of the source was viewed; the correlation lengths are in Å (about 160-175 before oxygen).
- Ref. 44 (C-011), cited jointly with Ref. 45 for A-03, was read as an abstract only. A full-text copy found by search is on a host this session does not allow. A-03 confidence lowered to Medium.
- A statement attributed to Ref. 42, which was not read and had no citations entry, was removed from the C-11 block.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08 | 69.0% area, 0.64 ML | 68.97%, 0.641 ML | f = tan 8.47° / tan 12.27° = 0.685; area = (f/cos 12.27°)/(f/cos 12.27° + 1 − f); 0.690×0.48 + 0.310×1.00 | yes |
| B-10 | 0.37 ML, 0.84, 0.47 ML | 0.371, 0.845, 0.47 | 2 Au per 3.84 Å × 17.9 Å against 12.76 Å² per ML; same area formula with tan 10.02°; 0.84×0.37 + 0.16 | yes |
| B-09, I-1 (Fig. 2(c)) | 0.48 ML peaks; gaps about 18 and 25 | strong peaks −81, −64, −43, −25, 0, 18.5, 44, 61, 85; gaps 17, 21, 18, 25, 18.5, 25.5, 17, 24 | crop, 4.65 px per %SBZ | yes in substance; wording widened to 17-18 and 21-26, weaker features at −58 and −8 added |
| B-06, Topic 2 | 14.7 and 20.7 %SBZ; ratio 1.41 | 0.56 ML gaps 19-22; 20.7/14.7 = 1.41 | same crop | yes |
| C-02 (Figs. 3(d,f)) | dashed line 189 ± 5 meV | 187 meV (d), 190 meV (f) | energy ticks 0, 300 meV at 300 dpi | yes |
| C-07, C-11, C-14, C-16 (Fig. 4) | 0.32 ML 390 meV at 0.10 Å⁻¹; ratio 1.4; span 50% | 375, 550/375 = 1.47, 595/375 = 1.59 | 1.24 meV per px | no; corrected |
| D-05 (Fig. 4(b)) | outside continuum below 0.05 and above 0.11 Å⁻¹ | below about 0.065, above about 0.115 | intersections of the 0.64 ML curve with the hatched edges | no; corrected |
| D-01, D-02 (Fig. 5(a)) | maxima 0.047-0.057 and 0.031 Å⁻¹; widths 0.03 and 0.02 | the same; 0.035 and 0.021 | read from the plot | yes |
| D-03, D-04 (Figs. 5(b), S3) | intercept 12 meV; 190-210 meV at 420-430 meV | the same | read from the plots | yes |
| A-06 | 960 Å gives 0.0065 Å⁻¹ | 0.00654 | 2π/960 | yes |

## 3. Quotations

All 48 claim texts were matched by `build_claims.py`. Corrected: D-02 (the unit's "−1" was missing), D-01 ("long-range" had lost its hyphen), B-13 and B-14 ("(331)-oriented", same cause). Not matched mechanically and checked by hand against the text or page image: A-01 (column layout), B-03 (page break), D-01 (line-break hyphen), D-02 (superscript); all are verbatim. Matched as words only, symbols checked by eye: A-05, B-07, B-10, B-13, B-14, C-12, C-14. Quoted fragments in the synthesis ("as evident from", "compatible", "fully compatible", "dominant mechanism", "insulating or has very low conductance") are in the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. After the changes, the synthesis table, the blocks and `claims.json` agree on verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | 19 %SBZ matches the (332) period, the area and Au budget close, Fig. S2(b) shows the pattern; a tilted facet's spots need not fall on multiples counted from (00) | partly | answered: a single facet still gives equal spacing; Major kept | — |
| B-12 | The text says only "compatible with" and that these facets are not well ordered | yes: abstract and Sec. IV drop the hedge | Major kept | — |
| B-13 | (775) and (553) are clear, the trend to steeper facets is monotonic | yes, narrower form stated | Major kept | — |
| B-14 | The ordered structures that stabilize the facets are Au chains | yes: no test of a role for one-dimensionality | Major kept | — |
| B-15 | Geometry requires (111) area, and the text says it is invisible in LEED at 0.48 ML | no | answered in block and I-3; Major kept, since the abstract names √3 diffraction as evidence for the whole range | — |
| B-16 | The claim does not say the 2D areas are metallic; the √3 areas are two-dimensional and anisotropic (split and elongated spots) and coexist with the wire facets | no | verdict lowered from Partially Supported (Major) to Supported, Low | Sec. III B, p. 5 (splitting in [110], elongation in [112]); the mixing holds as a structural statement |
| B-17 | The text hedges ("it seems"), says LEED cannot tell a double from a triple chain, and leaves a third row open in Sec. IV | no | severity lowered Major to Minor | Sec. III B, p. 5 ("cannot be distinguished here by LEED") and Sec. IV last paragraph; no abstract or concluding statement rests on the unchanged double strand |
| C-08 | Sec. III C states it "According to our identification with LEED" | yes, blocked by B-09 | Major kept | — |
| C-12 | The claim includes "very low conductance", compatible with the weak metallicity in C-009 | partly | answered: non-detection does not measure conductance, and abstract and Sec. IV say "insulating"; Major kept | — |
| C-14 | The sentence is a suggestion ("may arise") | yes: Sec. IV uses it as a (331) fingerprint | Major kept | — |
| C-15 | Dispersions are offered as "further" identification alongside LEED | yes: (331) not distinct, (332) inherited | Major kept | — |
| D-05 | Sec. III C is tentative and Sec. IV says "fully compatible" | yes | Major kept: the abstract asserts dominance | — |

Contradicted verdicts (all Minor) were also checked. C-02: the figure marks about 190 meV, not 240. D-01: the text states the 0.48 ML exception itself, but "always" is still inconsistent with Fig. 5(a). A-03, A-06, D-06: the quoted sources say what the blocks report.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 0.32 ML energy read as 390 meV; ratio and span followed | 375 meV; 1.47; about 60% | group_C, 00, 06 | C-07, C-11, C-14, C-16 | no |
| 2 | Continuum crossing points | 0.065 and 0.115 Å⁻¹ | group_D | D-05 | no |
| 3 | 0.48 ML peak description; an inference from the peak at −25 | gaps and weak features restated; equal-spacing argument | group_B, 00, 06 | B-09 | no |
| 4 | B-16 read "properties" as a 2D electronic response | Supported as a structural statement; out of I-3; moved in Secs. 2 and 9 | group_B, 05, 06 | B-16 | yes |
| 5 | B-17 severity ignored the limit the paper states | Minor; out of I-2; listed under minor points | group_B, 06 | B-17 | severity |
| 6 | A-03 confidence High with one cited source unread | Medium | group_A, 06 | A-03 | confidence |
| 7 | (111) defence not addressed | added to B-15, C-12 and I-3; "weakly metallic" in the summary | group_B, group_C, 06 | B-15, C-12 | no |
| 8 | Unlisted, unread source (Ref. 42) attributed a result | sentence removed | group_C | C-11 | no |
| 9 | Three claim texts not exactly verbatim | fixed | 02, group_B, group_D | B-13, B-14, D-01, D-02 | no |
| 10 | Citation notes | C-006, C-011, C-012 notes added | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is marked as one).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Ref. 5), of which only the record was confirmed; the review says no more than that the paper cites it for earlier (331) facets. Refs. 42, 50-52 and 55 of the paper were not read and the review attributes nothing to them. Ref. 44 was read as an abstract only.
