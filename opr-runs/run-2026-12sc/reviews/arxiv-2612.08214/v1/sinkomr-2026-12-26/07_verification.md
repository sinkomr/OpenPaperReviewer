# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wolff et al., APL 2021 | abstract | error | unsupported | D-13 said it showed that lengths and films differ; the abstract gives neither. Sentence removed. The 9.8 ns use is confirmed. |
| C-002 | Publisher's Note to C-001 | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-014 | Ma et al., arXiv:2210.15215 | full_text | error | unsupported | resistivity range "660–920" corrected (table 569–823, text 813–924 µΩ·cm) |

Valid: C-003 to C-013 (11 sources). C-003 was raised from abstract to full text (Europe PMC, PMC7555505), which changed D-12. C-009 and C-010 were read only in part and are recorded as abstract.

Record lookup: all identifiers matched except arXiv:2506.07029 (C-004), where the lookup failed twice (rate limit, timeout); title and authors were checked against the first page of the downloaded PDF. The record of C-001 carries the correction notice C-002.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, C-05 | 2.4×10⁻⁴, −36 dB | 2.39×10⁻⁴, −36.2 dB | 5.0×10⁵ / (0.78 nW / hc/532 nm = 2.089×10⁹ /s) | yes |
| D-05, I-2 | 89 nH (87–95) | 89 (87–95) nH | τ × 50 Ω | yes |
| D-06, D-09 | 57 nH | 57.0 nH | ħ·363 kΩ / (π·1.76 k_B·8.8 K) | yes |
| D-08 | 1.8 kΩ/sq, 1.3×10³ µΩ·cm | 1815 Ω, 1.27×10³ µΩ·cm | 363 kΩ/200; × 7 nm | yes |
| D-08 | 260 Ω/sq; 8 nH; 0.17 ns | 264 Ω; 8.3 nH; 0.17 ns | 231×8/7; 57 nH × 52.8/363; /50 Ω | yes |
| A-02 | wire about 70 µm from the scatterer; up to a tenth of the signal | about 110 µm; at most a few percent | Fig. 1a scale bar; 2/(2π·110²) = 2.6×10⁻⁵, times absorption | no, corrected |
| D-02 | 3.3 ns | 3.33 ns | 1.78 ln(11.0/1.69) | yes |
| E-03 | 77% | 76.9% | 72²/82.1² | yes |
| E-05 | 3.5 ps narrower, 11 ps earlier | 82.1 → 78.6 ps; −11.1 ps | numerical first-event density convolved with 39.5 ps Gaussian | yes |
| E-07 | 39.5 ps; 30–48 ps for ±5 ps | 39.5; 28.5–47.4 ps | √(82.1² − w²), w = 67, 72, 77 | range corrected to 28–47 |

## 3. Quotations

All 40 claim texts were matched against the paper's text by `build_claims.py`: 35 exact, 4 as words only (C-01, D-06, D-12, F-03; symbols and reference numbers), 1 not found (A-05; "zero-phonon" is split across a line in the extraction, checked by hand and verbatim).

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for A-02, D-08 and D-12; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (was Partially Supported, Major) | Laser focused on a grating about 110 µm from the wire, polarization matched to the coupler; direct illumination is not possible and direct scatter is small | no (the estimate used 70 µm) | verdict raised to Supported; severity Major → none; missing map kept as a note in synthesis Sec. 4 | Fig. 1a (scale bar) and p. 3 (objective focused on the grating coupler). The claim, as written, is about the launch, which geometry and aiming support. The guided share is still unmeasured, hence Medium confidence. |
| C-05 (Major) | By elimination: absorption above 99.9%, saturated efficiency, short guide | no | answered with evidence in the block; severity kept | — (p. 3 itself says efficiency cannot be separated from coupling loss; the abstract omits this) |
| D-08 (was Unsupported, Major) | Leads near the wire are wide and add few squares; high-inductance NbTiN films exist | partly | verdict → Partially Supported (upper value); severity Major → Minor | Fig. 1a (lead widths) and p. 4 (remainder may come from leads and readout). With the assumption stated, no conclusion changes beyond what D-09 already records: its narrowing rests on 57 against 89 nH. |
| D-09 (Major) | Only 200 squares, so the short wire keeps inductance low; p. 4 states the remainder | partly | kept Major, because abstract and p. 5 summary drop the p. 4 proviso; the low-film-resistance scenario (8 nH) was toned down | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Stray-light estimate used 70 µm instead of about 110 µm | recomputed; finding removed from main problems | group_A, 06 | A-02 | yes: Partially Supported/Major → Supported |
| 2 | Sheet-resistance finding overstated; lead widths and Ref. 32 not weighed | rewritten as an upper value | group_D, 06 | D-08, D-09 | yes: D-08 Unsupported/Major → Partially Supported/Minor |
| 3 | D-12 judged Cannot Evaluate although Ref. 32 is open access | full text read: 869 ps, about 20 µm wire | group_D, ref_32, 05, 06 | D-12 | yes: Cannot Evaluate/Minor → Supported |
| 4 | D-13 attributed differing lengths and films to Ref. 7's abstract | sentence removed | group_D | D-13 | no |
| 5 | ref_7 gave NbTiN as read in the abstract | wording corrected | ref_7 | D-10 | no |
| 6 | Resistivity range from C-014 wrong | corrected | group_D | D-08 | (see 2) |
| 7 | E-07 range 30–48 ps | 28–47 ps | group_E, 06 | E-07 | no |
| 8 | C-05 did not address the elimination argument | added | group_C, 06 | C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (Publisher's Note to Ref. 7); only the statement that its content was not checked (D-10, synthesis Sec. 4).
