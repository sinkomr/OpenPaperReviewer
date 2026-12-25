# Verification log

Done in a fresh context: yes (the checker had the phase files and the paper, not the reasoning that produced the review)
Web access: yes (zenodo.org blocked)

## 1. Sources

No source was found in error. Sources not opened beyond the bibliographic record:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Pimminger and Grasserbauer (1983) | metadata | could not open | none | kept, marked as record only |
| C-012 | Zenodo record 23348079 | metadata | could not open | none | kept; F-05 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). C-001 (full-text XML searched: no derivative or steepest-rise wording) and C-002 (page re-read through a web fetch) were reopened for F-01 and F-02. C-011 was unverified before; its abstract was read on the Crossref record in this phase. Record lookup: 11 records match; C-012 has no Crossref record (a DataCite DOI).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, E-01, I-2 | Tier 1 field error 35–60 nm; field RMS about 15 nm | about 90–105 nm at the end; RMS about 50 nm | surface -2.4 - 239 x (30/53 to 30/49) = -138 to -149 nm; field corners in the AFM image about -241 nm (Fig. S7b colour scale; 242 nm depth in S7c), not -183 nm (Fig. 6e) | no; finding withdrawn |
| D-06 | TE-line TaOx/Ta about 12 nm | 11–14 nm | Fig. 6e TE heights: scan 85 = 1.5, 115 = -10, 135 = -13 nm | yes |
| D-06 | BE-line bottom Pt about 25 nm | 24 nm | scan 70 = 22, scan 109 = -2.4 nm | yes |
| D-06 | BE-line Ti about 3 nm | 3 nm away from the device; more where the trench is (up to about 10 nm at 0.65 µm, cycle 135) | scan 128 = -5 nm; Fig. S2 | not robust; dropped from the finding |
| D-06 | device 57/28/26/12 nm | 57/28/26/13 | scans 85, 152, 198, 215: 51, 23, -3, -16 nm | yes |
| A-05 | at most about 14 nm | 13.7 nm | Fig. S2 at 0.65 µm | yes |
| D-02 | device no slowdown vs following interval | 0.32 and 0.32 nm per cycle; about 2 against longer windows | Fig. 6e | partly |
| B-03 | 65, 55, 105 nm | same | 140/215 x (100, 85, 162) | yes |
| C-01 | nominal 0.500 | same | 39/78 | yes |
| C-02 | lines 37–44 nm low at cycle 135 | 37, 44 | linear interpolation of Fig. 6e end points | yes |
| A-04 | natural Pt 0.36:0.37:0.27 | 0.358:0.368:0.274 | natural abundances | yes |
| D-03 | device-TE step 93 nm at end | 94 | -38 - (-132) | yes |

## 3. Quotations

All 34 claim texts were matched mechanically: 30 exact, 3 as words only (B-03, D-03, E-01: numbers and symbols), 1 not found (F-03, a Table 1 cell; checked by eye, present). None of these four belongs to a Major finding or a Contradicted verdict.

## 4. Consistency

After the corrections, claims.json was rebuilt from the registry and the blocks; the synthesis appendix was updated to match. No difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Table 2 and the field values are read on the AFM-image corners, which end far lower than the field of Fig. 6e | no | verdict Unsupported to Partially Supported; severity Major to Minor | VIII-B and IX (field entries come from corners inside the AFM image, in the trench zone), Figs. S7b,c; the conclusion that depth is unconstrained below the last interface stands, only the 136 nm value is not reproduced |
| E-01 | Same as B-05 | no | verdict Partially Supported to Supported (Major removed) | IX, Table 2 and the paragraph on field entries; Fig. S7 |
| D-06 | "Structure" means stack continuity and level substrate (IX); VIII-B and XI say accurate surfaces do not guarantee thicknesses; line heights in Fig. 6e are away from the device and the trench changes them | partly | Major kept; answered in I-1; BE-line Ti dropped (trench-sensitive) | the passages narrow the claim but the Abstract is unqualified and the TE-line film is not disclosed |

Contradicted verdicts:

- A-05: the authors could say "within 1 µm" includes points closer than the first plotted one (0.65 µm), or that the figure pools both sides. The cited Fig. S2 still shows at most about 14 nm. Kept, Minor; S7d noted.
- D-02: "before and after" can mean the whole profile on either side, not the adjacent interval (Fig. 6e, cycles 0–110 and 135–239); then the device also slows about twofold. Changed to Partially Supported, Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Tier 1 field recalculated against Fig. 6e far-field heights, while Table 2 uses image-corner heights | finding I-2 removed; B-05 and E-01 re-judged | group_B, group_E, 05, 06 | B-05, E-01, B-06 | yes |
| 2 | D-02 Contradicted rested on one choice of comparison interval | re-judged | group_D, 06 | D-02 | yes |
| 3 | BE-line Ti value sensitive to the trench | removed from I-1 | group_D, 06 | D-06 | no |
| 4 | B-04 treated a statement about stack heights as a test of the correction | re-judged; Table 2 entry kept as a note | group_B, 05, 06 | B-04 | yes (Unsupported to Supported) |
| 5 | E-02 sensitivity rested on a steepest-rise point the paper identifies as noise | re-judged, note kept | group_E, 06 | E-02 | yes (Partially Supported to Supported) |
| 6 | A-05 called the 4–8 µm value wrong; reading supports it | statement removed | group_A | A-05 | no |
| 7 | F-01 omitted that ref. 27 notes mixed-component enhancement; B-07 quoted 0.87 for the paper's 0.86 | corrected | group_F, group_B | F-01, B-07 | no |
| 8 | C-011 unverified | abstract read, confirmed | citations.json, ref_17, 06 | D-06 | no |

Added in this phase: a note that the field heights of Fig. 6e and of the image corners (Figs. 6c, S7) differ by about 58 nm at the end, more than the stated trench (05, 06, B-05). It is not given a verdict.

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the withdrawn 35–60 nm or 15 nm figures.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the note that ref. 14 appears to be published); C-012 (F-05, data and code not opened). No Major or Contradicted finding rests on either.
